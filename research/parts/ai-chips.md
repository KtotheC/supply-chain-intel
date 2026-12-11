# AI accelerator chips (GPUs and custom ASICs with HBM memory) from the packaged accelerator down to wafers, lithography, process materials, gases and their equipment: who supplies each part (from SEC filings)

Built 2026-12-11 from SEC EDGAR filings made 2023-12-12 to 2026-12-11. A filer is listed when its reports use the part's name near wording such as "we manufacture" or "we supply". "Hits" counts matching filings: more hits means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed separately as buyers.

236 parts searched, 165 with at least one SEC filer, 478 companies, 427 with a ticker.

## Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming)

The compute chip itself: billions of transistors printed in layers on a silicon wafer. Nvidia and AMD GPUs and Broadcom/Marvell custom ASICs for Google, Meta and others are made almost entirely by TSMC; Samsung and Intel are small alternatives. A single wafer takes about three months and several hundred process steps, repeated lithography, deposition, etch, implant and cleaning cycles.

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [supplies inputs or tools]
  Checked: cleaning chemistry, filtration, deposition materials and wafer containers for leading-edge fabs
  > We intend to continue investing in the following priorities: • Manufacturing equipment and facilities with leading-edge process technology, including advanced cleanroom and cleaning procedures; • Automated manufacturing, statistical process controls and quality and supply chain management systems; and • A skilled, agile organization capable of rapid design, prototyping and high volume manufacturing ramp while promptly responding to customer requirements.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- INTEL CORP (INTC) 6 hits, 10-K filed 2026-01-23 [makes it]
  Checked: leading-edge logic wafer fabrication (own products and foundry)
  > Our leading-edge process technology, which we use to manufacture our CCG and DCAI product offerings and also offer to external customers, is an important tenet of our strategy.
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- ADVANCED MICRO DEVICES INC (AMD) 5 hits, 10-Q filed 2026-11-04 [buys it]
  https://www.sec.gov/Archives/edgar/data/2488/000000248826000191/amd-20260926.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 2 hits, 20-F filed 2026-04-16 [makes it]
  Checked: 2nm/3nm leading-edge logic wafer fabrication
  > In 2026 , we anticipate our capital expenditures to focus primarily on the following: • installing and expanding capacity, mainly for 2-nanometer and 3-nanometer nodes, including building/facility expansion for Fab 20, Fab 21 and Fab 22; • expanding capacity for specialty technologies and advanced packaging, including building/facility expansion for Fab 24; and • investing in research and development projects for new process technologies.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm

## HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill)

High-bandwidth memory (HBM) is the fast memory sitting right next to an AI accelerator die. Instead of one flat DRAM chip, 8 to 16 thin DRAM dies are stacked vertically on a logic 'base die', and thousands of tiny copper-filled holes (through-silicon vias, TSVs) pass signals and power straight up through the stack. To make a stack, each DRAM wafer is etched with TSVs, thinned to a few tens of microns, tipped with micro-bumps, cut into dies, and the dies are bonded one on top of the other with heat and pressure (thermo-compression bonding, TCB), then sealed with an epoxy underfill (a film placed between dies, NCF, or a liquid molded underfill, MUF). The next step, hybrid bonding, joins bare copper pads directly without bumps and is expected from roughly HBM4E/HBM5 generations to fit more layers in the same height. Only three companies stack HBM at scale: SK hynix, Samsung and Micron (China's CXMT is early). The difficulty is yield: one bad die or void in a 12-16 layer stack scraps all the dies in it, and the bonders, thinning and inspection tools are made by very few firms. The finished stack is then handed to the 2.5D packager (CoWoS-class) next to the GPU die.

- Ultra Clean Holdings, Inc. (UCTT) 18 hits, 10-Q filed 2026-10-28 [only mentions it]
  > high bandwidth memory) necessary for cloud, artificial intelligence (“AI”) and machine learning (“ML”) applications.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026067880/uctt-20260925.htm
- MICRON TECHNOLOGY INC (MU) 17 hits, also in our research, 10-K filed 2026-10-09 [makes it]
  Checked: HBM3E DRAM stacks
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: wafer processing tools for HBM manufacturing
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- KLA CORP (KLAC) 15 hits, 10-Q filed 2026-10-29 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: probe cards for HBM testing
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- APPLIED MATERIALS INC /DE (AMAT) 8 hits, 10-K filed 2025-12-12 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm
- NETLIST INC (NLST) 7 hits, 10-K filed 2026-03-19 [only mentions it]
  > ​ Further, other volatile memory solutions are being developed to accommodate the industry’s increasing need for bandwidth, such as the development of technologies pioneered by Netlist, like DDR5 Dual Inline Memory Module (“DIMM”) intelligent on-module power management, and high-capacity High Bandwidth Memory (“HBM”).
  https://www.sec.gov/Archives/edgar/data/1282631/000110465926032152/nlst-20251227x10k.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20 [buys it]
  > Some FCBGA products incorporate 2.5D technology, which utilizes high density silicon interposers to enable the integration of high-performance chips, such as high bandwidth memory and graphics processors, into a single package.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [supplies inputs or tools]
  Checked: inspection and metrology systems for HBM
  > A good example is High Bandwidth Memory (HBM) of DRAM dice stacked on top of each other enabling higher bandwidth at less power consumption.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 4 hits, 10-K filed 2026-02-19 [only mentions it]
  > The portfolio spans PCI Express, Universal Accelerator Link, Compute Express Link, multiple memory interfaces such as High Bandwidth Memory and Graphics Double Data Rate, and other industry standards.
  https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 4 hits, 10-K filed 2026-11-19 [supplies inputs or tools]
  Checked: thermo-compression bonders (APTURA)
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm
- Nano Labs Ltd (NA) 4 hits, 20-F filed 2026-04-13 [only mentions it]
  > Our Cuckoo 1.0, Cuckoo 2.0 and Cuckoo 3.0 strategically target the ASIC-resistant mining algorithms of cryptocurrencies such as Ethereum Classic and Grin, which requires high speed, high bandwidth memory in exchange for mining efficiency.
  https://www.sec.gov/Archives/edgar/data/1872302/000121390026042816/ea0282601-20f_nanolabs.htm
- SuperX AI Technology Ltd (SUPX) 4 hits, 20-F filed 2026-10-29 [buys it]
  > supx-20260630 Unlimited U.S. GAAP 1 http://fasb.org/us-gaap/2026#IncomeLossFromDiscontinuedOperationsNetOfTax http://fasb.org/us-gaap/2026#UsefulLifeShorterOfTermOfLeaseOrAssetUtilityMember http://fasb.org/srt/2026#ChiefOperatingOfficerMember Unlimited 0001897087 false FY 0001897087 us-gaap:SubsequentEventMember supx:CalibreOpto-SemiPte.LtdMember 2026-09-28 0001897087 us-gaap:SubsequentEventMember supx:SuperXOpticalCommunicationsPte.LtdMember 2026-09-28 0001897087 srt:ScenarioForecastMember 2026-09-01 2026-09-01 0001897087 us-gaap:SubsequentEventMember supx:SuperXJapanMember 2026-08-14 2026-08...
  https://www.sec.gov/Archives/edgar/data/1897087/000121390026113814/ea0308507-20f_superx.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 3 hits, 10-Q filed 2026-11-06 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026071659/aosl-20260930.htm
- ChangXin Memory Technologies (CXMT) (no ticker) [research]
  > Developing domestic HBM3 (knowledge, unverified)
- SK hynix (000660) [research]
  > HBM3E/HBM4 stacks, MR-MUF process; incumbent leader
- Samsung Electronics (005930) [research]
  > HBM3E/HBM4 stacks using NCF TCB; HBM4 shipping since 2Q26

Buyers (they say they purchase it): ARM HOLDINGS PLC /UK (ARM); AIRGAIN INC (AIRG); CHIPMOS TECHNOLOGIES INC (IMOS); GCT Semiconductor Holding, Inc. (GCTS, GCTS-WT)

## 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding)

A modern AI accelerator is not one chip. It is a large GPU or ASIC compute die sitting side by side with several stacks of HBM memory. CoWoS (Chip-on-Wafer-on-Substrate) is the packaging process that connects them. Compute and memory dies are bonded face-down onto a thin slab of silicon, the interposer, which carries thousands of very fine wires and through-silicon vias. That assembly is then mounted on a large organic (ABF) package substrate. Without this step the memory cannot be wired to the processor at the needed bandwidth. TSMC invented and dominates it, and its CoWoS-S/R/L variants carry nearly all Nvidia and most custom ASIC volume. The front end (interposer making and chip-on-wafer bonding) uses semiconductor-fab techniques. The back end (wafer-on-substrate, molding, ball attach) is the part Amkor, SPIL and ASE already do. It is hard because interposers keep getting larger (multiple-reticle sizes), yield losses on expensive known-good dies are costly, and capacity needs scarce bonders, wet-process tools, inspection tools and ABF substrates. Capacity has been a gating factor on AI accelerator shipments since 2023.

- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 10 hits, also in our research, 20-F filed 2026-04-16 [makes it]
  Checked: CoWoS advanced packaging services
  > tsm-20251231 false FY 0001046179 2025 xbrli:shares iso4217:TWD iso4217:USD iso4217:TWD xbrli:shares iso4217:USD xbrli:shares xbrli:pure iso4217:JPY tsm:vote tsm:patent tsm:segment 0001046179 2025-01-01 2025-12-31 0001046179 dei:BusinessContactMember 2025-01-01 2025-12-31 0001046179 2025-12-31 0001046179 2024-12-31 0001046179 2023-01-01 2023-12-31 0001046179 2024-01-01 2024-12-31 0001046179 tsm:AmericanDepositarySharesMember 2023-01-01 2023-12-31 0001046179 tsm:AmericanDepositarySharesMember 2024-01-01 2024-12-31 0001046179 tsm:AmericanDepositarySharesMember 2025-01-01 2025-12-31 0001046179 ifr...
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- SCHMID Group N.V. (SHMD, SHMDW) 8 hits, 20-F filed 2026-05-15 [supplies inputs or tools]
  Checked: PCB and substrate manufacturing technology/equipment
  > While concepts such as chiplet-based architectures and advanced packaging (e.g., CoWoS) continue to evolve, SCHMID primarily benefits from upstream PCB and substrate manufacturing technologies required to support these architectures.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465926062643/shmd-20251231x20f.htm
- Marvell Technology, Inc. (MRVL) 6 hits, 10-K filed 2026-03-11 [buys it]
  > Advanced packaging techniques like Chip on Wafer on Substrate (“CoWoS”), Integrated fanout (“InFo”), Embedded Interconnect Bridge (“EMIB”) along with advanced substrates, thermal solutions enable large 2.5D/3D/3.5D interposers for complex accelerated compute ASICs.
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- NVIDIA CORP (NVDA) 6 hits, 10-K filed 2026-02-25 [buys it]
  > We utilize CoWoS technology for semiconductor packaging.
  https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
- ASE Technology Holding Co., Ltd. (ASX) 4 hits, also in our research, 20-F filed 2026-04-01 [makes it]
  Checked: 2.5D/CoWoS-class advanced packaging services
  > Our expertise in packaging technology has enabled us to develop sophisticated solutions such as 2.5D/FO-MCM/FO-EB/ CoWoS/CoPoS/CoWoP/CPO/3D IC, flip chip packaging, bump chip carrier packaging, stacked die packaging, leading-edge advanced packaging and fine-pitch wire bonding.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AMTECH SYSTEMS INC (ASYS) 1 hits, 10-K filed 2026-12-09 [supplies inputs or tools]
  Checked: thermal processing equipment for advanced packaging
  > BUSINESS OUR COMPANY We operate through two reportable segments, Thermal Processing Solutions and Semiconductor Fabrication Solutions, which serve the advanced packaging and electronics assembly markets and the semiconductor fabrication consumables and services markets, respectively.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- Amkor Technology (AMKR) [research]
  > Back-end (wafer-on-substrate) steps for CoWoS under TSMC licence; own 2.5D/S-SWIFT and fan-out; copper hybrid bonding in development
- Samsung Electronics (I-Cube, X-Cube) (005930.KS) [research]
  > I-Cube 2.5D interposer packaging
- Siliconware Precision Industries (SPIL) (no ticker) [research]
  > CoWoS wafer-on-substrate back end; building chip-on-wafer lines
- UMC (United Microelectronics) (2303.TW, UMC) [research]
  > Silicon interposer wafers (merchant interposer supplier for 2.5D; historically for Xilinx and others)

Buyers (they say they purchase it): Credo Technology Group Holding Ltd (CRDO)

## Accelerator wafer sort, final test, burn-in and system-level test

Every chip, and every finished package, is electrically tested. Probe cards touch the die at wafer level to find good ones (known good die) before stacking, then automatic test equipment runs the full package through speed and power checks, burn-in runs it hot to weed out early failures, and system-level test runs real software. With HBM and 2.5D, a single bad die ruins a package worth thousands of dollars, so testing before assembly pays.

- AEHR TEST SYSTEMS (AEHR) 18 hits, 10-Q filed 2026-11-06 [supplies inputs or tools]
  Checked: wafer-level test and burn-in equipment
  > ORGANIZATION AND SIGNIFICANT ACCOUNTING POLICIES Organization Aehr Test Systems (the “Company”) was incorporated in California in May 1977 and develops and manufactures test and burn-in equipment used in the semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 18 hits, 20-F filed 2026-04-01 [makes it]
  Checked: final test and burn-in services
  > We provide multi-die-module and SiP testing through integrated bench solutions or via automatic test equipment.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- TRIO-TECH INTERNATIONAL (TRT) 12 hits, 10-Q filed 2026-11-12 [supplies inputs or tools]
  Checked: burn-in and reliability test equipment and services
  > The Company provides comprehensive electrical, environmental, and burn-in testing services to semiconductor manufacturers in Asia.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 9 hits, 10-Q filed 2026-10-27 [makes it]
  Checked: burn-in, system-level and final test services
  > We provide turnkey solutions that include package design, wafer bump, wafer probe, wafer back-grind, packaging, burn-in, system level and final test and drop shipment services.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- CELESTICA INC (CLS) 6 hits, 10-K filed 2026-02-27 [only mentions it]
  > The technologies we use include high-speed functional testing, optical, burn-in, vibration, radio frequency, and in-circuit and in-situ dynamic thermal cycling stress testing.
  https://www.sec.gov/Archives/edgar/data/1030894/000103089426000011/cls-20251231.htm
- CISCO SYSTEMS, INC. (CSCO) 6 hits, 10-K filed 2026-09-02 [only mentions it]
  > The manufacturing process also uses automated testing equipment and burn-in procedures, as well as comprehensive inspection, testing, and statistical process controls, which are designed to help ensure the quality and reliability of our products.
  https://www.sec.gov/Archives/edgar/data/858877/000085887726000132/csco-20260725.htm
- GSI TECHNOLOGY INC (GSIT) 6 hits, 10-K filed 2026-06-05 [only mentions it]
  > Our products serve a broad range of applications, including networking and telecommunications equipment, such as routers, gateways, Ethernet switches and wireless base stations, military/defense and aerospace systems such as radar, guidance systems and satellites, test and measurement instruments such as burn-in chambers and high-speed testers, high-performance computing applications such as high-volume trading, and medical devices such as ultrasound and CAT scan equipment .
  https://www.sec.gov/Archives/edgar/data/1126741/000110465926070962/gsit-20260331x10k.htm
- SEQUANS COMMUNICATIONS (SQNS) 6 hits, 20-F filed 2026-05-11 [only mentions it]
  > In addition, we provide our customers with design support, in the form of reference designs that specify recommended methods for interconnecting our chips to surrounding devices, such as host processors, memory and RF front-end components as well as tools to integrate with products from major automatic test equipment vendors.
  https://www.sec.gov/Archives/edgar/data/1383395/000138339526000082/sqns-20251231.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26 [only mentions it]
  > The manufacturing tools that we use in the back-end process include bonders, burn-in ovens, testers and other specialized equipment.
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- VICOR CORP (VICR) 6 hits, 10-K filed 2026-03-02 [only mentions it]
  > Our quality assurance practices include rigorous testing and, as necessary, burn-in and temperature cycling (i.e., extended operation of a product to confirm performance) of our products using automated equipment.
  https://www.sec.gov/Archives/edgar/data/751978/000119312526085102/vicr-20251231.htm

Buyers (they say they purchase it): LFTD PARTNERS INC. (LIFD); Nuvectis Pharma, Inc. (NVCT); CHIPMOS TECHNOLOGIES INC (IMOS); TD SYNNEX CORP (SNX); NEXTNRG, INC. (NXXT); Vroom, Inc. (VRM, VRMWW); 3 E Network Technology Group Ltd (MASK); Bionano Genomics, Inc. (BNGO)

## HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die

The DRAM dies and the HBM4 logic base die come from advanced fabs.

- KLA CORP (KLAC) 21 hits, 10-Q filed 2026-10-29 [supplies inputs or tools]
  Checked: process control and inspection equipment for DRAM/HBM fabs
  > klac-20260930 false 2027 Q1 0000319201 06-30 http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#Secu...
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- MICRON TECHNOLOGY INC (MU) 18 hits, 10-K filed 2026-10-09 [makes it]
  Checked: DRAM dies and HBM4 on 1-beta node
  > mu-20260903 0000723125 --09-03 2026 FY False P1Y http://fasb.org/us-gaap/2026#DebtCurrent http://fasb.org/us-gaap/2026#DebtCurrent http://fasb.org/us-gaap/2026#LongTermDebtAndCapitalLeaseObligations http://fasb.org/us-gaap/2026#LongTermDebtAndCapitalLeaseObligations http://fasb.org/us-gaap/2026#SecuredOvernightFinancingRateSofrOvernightIndexSwapRateMember one P3Y P6M http://fasb.org/us-gaap/2026#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#ResearchAndDevelo...
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: thin film process equipment for memory fabs
  > ​ In the memory market, we continue to expand our presence as there is significant long-term opportunity as AI-driven computing architecture accelerates demand for Dynamic Random Access Memory (“DRAM”) and NAND technologies.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ACM Research, Inc. (ACMR) 15 hits, 10-Q filed 2026-11-06 [supplies inputs or tools]
  Checked: wafer cleaning/process tools for DRAM fabs
  > We have designed these tools for use in fabricating foundry, logic and memory chips, including dynamic random-access memory, or DRAM, and 3D NAND-flash memory chips.
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20 [supplies inputs or tools]
  Checked: semiconductor process equipment for DRAM fabs
  > amat-20260726 APPLIED MATERIALS INC /DE 0000006951 --10-26 2026 Q3 false http://fasb.org/us-gaap/2026#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#DeferredIncomeTaxesAndOtherAssetsNoncurrent xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure amat:segment 0000006951 2025-10-27 2026-07-26 0000006951 2026-07-26 0000006951 2026-04-27 2026-07-26 0000006951 2025-04-28 2025-07-27 0000006951 2024-10-28 2025-07-27 0000006951 2025-10-26 0000006951 us-gaap:CommonStockMember 2026-04-26 0000006951 us-gaap:AdditionalPaidInCapitalMember 2...
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- Corsair Gaming, Inc. (CRSR) 13 hits, 10-Q filed 2026-11-05 [buys it]
  > Includes our high-performance power supply units, cooling solutions, computer cases, DRAM modules, as well as high-end prebuilt and custom-built gaming PCs and laptops, and AI workstations , among others.
  https://www.sec.gov/Archives/edgar/data/1743759/000119312526449777/crsr-20260930.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: probe cards/test equipment for DRAM wafers
  > form-20251227 0001039399 FALSE 2025 FY 91 http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet 1 1 http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2...
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- LAM RESEARCH CORP (LRCX) 9 hits, 10-K filed 2026-08-07 [supplies inputs or tools]
  Checked: etch and deposition equipment for DRAM fabs
  > Our customer base includes leading semiconductor memory, foundry, and integrated device manufacturers (“IDMs”) that make products such as non-volatile memory (“NVM”), dynamic random-access memory (“DRAM”), and logic devices.
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [supplies inputs or tools]
  Checked: inspection and metrology equipment for memory fabs
  > This includes ICs to enable information processing and management (logic ICs), memory storage (NAND, 3D-NAND, and DRAM), analog devices (e.g., Wi-Fi and 5G radio ICs, power devices), MEMS sensor devices (accelerometers, pressure sensors, microphones), CMOS image sensors, and other specialty end markets including components for hard disk drives, LEDs, and power management devices.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20 [buys it]
  > Memory Products: Memory packages consist of either standalone packaging and testing or a combination of NAND Flash, DRAM or a memory controller IC using a variety of packaging technologies, including FC, SCSP, SiP and other advanced packaging technologies.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > 34 Table of Contents Package Types Number of Leads Description End-Use Applications Small Outline Plastic Package (SOP)/Thin Small Outline Plastic Package (TSOP) 8-56 Designed for memory devices including static random access memory, or SRAM, dynamic random access memory, or DRAM, fast static RAM, also called FSRAM, and flash memory devices.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [supplies inputs or tools]
  Checked: EUV lithography systems for DRAM fabs
  > We have seen strong execution of our technology roadmap across the business, most particularly in EUV with our TWINSCAN NXE:3800E system w hich conti nues to be adopted by advanced Logic and DRAM customers due to its higher productivity and cost of technology benefits .
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26 [only mentions it]
  > Types of semiconductor chips include dynamic random-access memory 2 Table of Contents (“DRAM”) and “Not AND” (“NAND”) Flash memory; logic devices to process information; and “system on chip” devices (which have both logic and memory features).
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [only mentions it]
  > The global demand for electronic components has experienced a sharp increase, with a growing number of industries dramatically increasing their demand and consumption.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm

Buyers (they say they purchase it): Texas Roadhouse, Inc. (TXRH); Alarm.com Holdings, Inc. (ALRM); Gogo Inc. (GOGO); VISTEON CORP (VC); ARK RESTAURANTS CORP (ARKR); Aramark (ARMK); Bloomin' Brands, Inc. (BLMN); CHIPMOS TECHNOLOGIES INC (IMOS)

## Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers

A silicon interposer is a thin, blank slice of silicon, sized like a large postage stamp or bigger, that sits underneath an AI processor die and its HBM memory stacks. It has no transistors (or only simple capacitors). Instead it carries several layers of microscopic copper wiring on its top side, plus copper-filled vertical holes (through-silicon vias, TSVs) that connect down to the package substrate. The wiring is far finer than any circuit board can make, which lets the GPU and the memory talk over thousands of short, fast connections. It is made on ordinary 300 mm silicon wafers with mature-node chip-fab steps: lithography, copper plating and polishing, TSV etch and fill, then thinning of the wafer. Because each interposer must be as big as several reticle fields (now roughly 2 to 3.5 times the largest single exposure), the wiring has to be exposed in stitched pieces and few interposers fit on a wafer, so one defect costs a lot. Today most are made by TSMC itself. TSMC has outsourced part of the work to Vanguard (VIS) and UMC, and in October 2026 signed a $2 billion deal for GlobalFoundries to make them in New York. The difficulty is size, stitching accuracy, TSV reliability and fragile thin wafers, not leading-edge transistor technology. The wider bottleneck is the chip-on-wafer assembly step that follows, not the interposer wafer itself.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, also in our research, 20-F filed 2026-04-01 [makes it]
  Checked: 2.5D (silicon interposer) packaging
  > Meanwhile, we are developing cost-effective solutions to 3D packages, such as FOCoS (Fan-out Chip-on-Substrate) and 2.5D (silicon interposer), to fulfill current low-cost and high-performance requirements in parallel with 3D IC with TSV (Through Silicon Via) technology.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, also in our research, 20-F filed 2026-04-30 [makes it]
  Checked: 2.5D silicon interposer wafers
  > 26 Table of Contents We have successfully integrated deep trench capacitors (DTC) into our 2.5D Si interposer solution and have already shipped wafers to major customers, enabling excellent power integrity for various applications in high-performance computing (HPC), cloud computing, and large language models (LLMs) for artificial intelligence (AI).
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- Amkor Technology (AMKR) [research]
  > Fine-line RDL interposer and silicon bridge, molded interposer (organic alternatives)
- GlobalFoundries (GFS) [research]
  > Silicon interposers for TSMC CoWoS, US-based, customer-specific designs
- Intel (Foveros / EMIB) (INTC) [research]
  > Silicon bridge (EMIB) and silicon base-tile interposer technology, mostly captive
- Nhanced Semiconductors (being acquired by Quantum Computing Inc.) (no ticker) [research]
  > Advanced packaging and 2.5D/3D integration services, small scale
- Samsung Electronics (Foundry, I-Cube) (005930) [research]
  > I-Cube silicon interposer packaging, mostly captive for HBM-plus-logic
- Silicon Box (no ticker) [research]
  > Panel-level fan-out and chiplet interposer-class packaging
- SkyWater Technology (SKYT) [research]
  > Interposer technology licensed from IMEC at Florida facility; early-stage
- TSMC (2330, TSM) [research]
  > CoWoS-S/L/R silicon interposers and RDL in its own advanced packaging fabs; outsources part to VIS, UMC, GF
- Vanguard International Semiconductor (VIS) (5347) [research]
  > Interposer production outsourced from TSMC (confirmed only by a TSMC 6-K sentence)

## ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates)

An ABF substrate is a small, thick circuit board, about the size of a postage stamp up to a playing card, that sits under the GPU or ASIC package. It fans the chip's thousands of tiny connections out to the larger connections of the board, and carries power in. It is built in layers: a glass-fiber-reinforced core, then 8 to 20 or more thin insulating layers of Ajinomoto Build-up Film (ABF, an epoxy-silica film) with copper wiring laser-drilled and plated between them. AI accelerators need very large, very high-layer-count substrates, which are hard to make at good yield. Cores increasingly use low-expansion T-glass cloth so the substrate does not warp as it heats against the silicon. Ajinomoto makes essentially all ABF film, and Nittobo makes essentially all T-glass cloth, so the two materials are the real chokepoints. Substrate makers are Ibiden and Shinko in Japan, Unimicron, Nan Ya PCB and Kinsus in Taiwan, Samsung Electro-Mechanics and LG Innotek in Korea, and AT&S in Austria. They have to add capacity against 30-month equipment lead times and a glass-cloth shortage.

- ASE Technology Holding Co., Ltd. (ASX) 18 hits, 20-F filed 2026-04-01 [buys it]
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AT&S Austria Technologie & Systemtechnik AG (ATS) [research]
  > ABF IC substrates (Kulim, Malaysia) and HDI PCBs.
- Daeduck Electronics, Shennan Circuits, Zhen Ding, Simmtech, Korea Circuit, Victory Giant (not researched) (no ticker) [research]
  > IC substrates and PCBs, with ABF scale-up in progress at some (hypothesis).
- Ibiden Co., Ltd. (4062) [research]
  > High-end FC-BGA substrates for GPUs and CPUs, historically a major Nvidia GPU substrate supplier, also supplies Intel.
- Kinsus Interconnect Technology Corp. (3189) [research]
  > ABF and BT substrates, reported to gain Nvidia high-end substrate share in 2027 with Rubin.
- LG Innotek (011070) [research]
  > FC-BGA substrates, plus camera modules and others.
- Nan Ya Printed Circuit Board Corp. (8046) [research]
  > ABF and BT IC substrates, and reportedly some glass cloth weaving for Nittobo-type cloth.
- Samsung Electro-Mechanics (009150) [research]
  > FC-BGA substrates for AI, servers and CPUs, plus MLCCs and camera modules.
- Shinko Electric Industries (Fujitsu group; taken private by JIC in 2025, hypothesis) (no ticker) [research]
  > FC-BGA and other IC substrates, named as an EMIB substrate partner.
- Unimicron Technology Corp. (3037) [research]
  > ABF FC-BGA substrates for CoWoS-class AI packages, also PCBs.

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## Low-expansion electronic glass cloth (T-glass / low-CTE glass fabric) and glass yarn

Glass cloth is a very thin woven fabric made from glass threads (yarn). Inside an ABF package substrate, it is the stiff 'rebar' of the core board: resin alone would swell and warp as the chip heats and cools, and a big AI accelerator package would crack solder joints or bend. T-glass is a special glass recipe (more silica and alumina than ordinary E-glass) whose thermal expansion is much lower, so the board stays flat and matches the silicon better. It is made by melting glass batch in a furnace, pulling hundreds of fine filaments through platinum-rhodium nozzles (bushings), twisting them into yarn, weaving the yarn on looms into cloth only about 10 to 30 microns thick, then heat-cleaning and treating it with a silane coupling agent so resin bonds to it. Nittobo (Japan) makes both the T-glass yarn and most of the cloth, with an estimated ~90% share per press, and in 2025-26 it is the tightest single input behind accelerator substrates. The difficulty is a tiny qualified supplier base: the glass composition, furnace and bushing know-how, ultra-thin weaving and customer qualification at substrate makers and chip designers all take years to replicate.

- Silicon Motion Technology CORP (SIMO) 1 hits, 20-F filed 2026-04-30 [buys it]
  > Other factors that could materially adversely affect our business and results of operation include, but are not limited to, our foundries and subcontractors being unable to secure the necessary raw materials from their suppliers, such as packaging component shortages, including T-Glass substrate, experience power outages, lack sufficient capacity to manufacture our products or 14 Table of Contents suffer other disruption or reduction in efficiency.
  https://www.sec.gov/Archives/edgar/data/1329394/000119312526197184/d17718d20f.htm
- Asahi Kasei (Asahi-Schwebel) (3407) [research]
  > Ultra-thin glass cloth for substrates via Asahi-Schwebel (Taiwan, Japan); reported entering low-CTE; not confirmed
- Chien Jung / Jian Rong (建榮, Baotek) (5340) [research]
  > Weaves T-glass and other high-end cloth from Nittobo yarn; has no own yarn plant
- Chinese weavers (e.g. Honghe/Grace Fabric, China Jushi, Sinoma Science & Technology/Taishan Fiberglass) (no ticker) [research]
  > Standard E-glass electronic cloth at scale; low-CTE T-glass reportedly lagging in yield and stability
- Fulltech Fiber Glass (富喬 / Fu Chiao) (1815) [research]
  > Glass yarn and cloth; shifting capacity to low-Dk high-end; high-end share 45% to 60%; Thailand plant H2 2027
- Fulong Glass Fiber (福隆玻纖), Chiayi, Taiwan (no ticker) [research]
  > Glass yarn (T-glass) from Taiwan furnace; Taiwan's only T-glass yarn site per press
- Nan Ya Plastics (1303) [research]
  > Weaves Nittobo yarn into glass cloth; reported to handle about 20% of Nittobo cloth by 2027; also makes own electronic glass cloth and copper-clad laminate
- Nitto Boseki Co., Ltd. (Nittobo) (3110) [research]
  > T-glass yarn and ultra-thin low-CTE glass cloth for IC substrates (about 90% share per press); also low-Dk NE-glass cloth, glass fibre and other specialty glass
- Taiwan Glass Industry Corp. (1802) [research]
  > Electronic glass yarn and cloth including Low-Dk and Low-CTE; claims world number two in high-end cloth
- Unitika (3103) [research]
  > Ultrathin low-expansion glass cloth for smartphone chip substrates

## ABF insulating film and its epoxy, silica filler and resin inputs

ABF (Ajinomoto Build-up Film) is a thin, pale epoxy sheet loaded with ultra-fine silica particles. It is laminated onto the core of a chip package substrate, then laser-drilled and copper-plated, layer after layer, so it forms the electrical insulation between the many copper wiring layers that connect a GPU or ASIC to the board. Ajinomoto, a Japanese food and amino-acid company, developed it from its own fatty-acid and amino-acid chemistry in the 1990s and now supplies nearly every high-end substrate maker (Ibiden, Unimicron, Shinko, AT&S, Nan Ya PCB, Kinsus, Samsung Electro-Mechanics and others). The film is made by coating a resin varnish (epoxy, hardener, silica filler) onto a carrier film, drying it and covering it with a protective film. The hard part is the recipe: the film must flow into fine features, then cure to a layer with very low thermal expansion, smooth surface for fine copper lines and stable behaviour over many heating cycles. Years of customer-specific qualification, tight control of ultra-fine spherical silica and proprietary resin chemistry keep competitors small. Media estimates put Ajinomoto at roughly 90-95% share (hypothesis), so substrate output is effectively capped by Ajinomoto's film output.

- ASE Technology Holding Co., Ltd. (ASX) 12 hits, 20-F filed 2026-04-01 [only mentions it]
  > Specifically, the Ajinomoto Build-up Film (ABF) substrate, a crucial component for manufacturing high-performance chips, may face a higher risk of supply shortages or extended lead times due to potential strong demand for AI, elevated manufacturing difficulty, and heavy capital requirements for capacity expansion.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- Ajinomoto Co., Inc. (Ajinomoto Fine-Techno makes the film) (2802) [research]
  > ABF build-up film (GX series etc.), the dominant supplier; produced at Gunma and Kawasaki sites via Ajinomoto Fine-Techno
- Chinese and Korean entrants (e.g. Taiwan/China resin-film developers; Doosan, Kukdo-type epoxy houses) (no ticker) [research]
  > Developing or sampling build-up dielectric films; none confirmed in volume for AI-grade substrates
- Resonac Holdings Corporation (4004) [research]
  > Photosensitive and other dielectric films and resin materials for packaging; not confirmed as an ABF-class build-up film supplier at scale
- Sekisui Chemical Co., Ltd. (4204) [research]
  > Build-up/insulating films for substrates (reported few percent share)

Buyers (they say they purchase it): KKR FS Income Trust (no ticker); Sanara MedTech Inc. (SMTI); KKR FS Income Trust Select (no ticker); FS KKR Capital Corp (FSK); ARCBEST CORP /DE/ (ARCB); FEDEX CORP (FDX); Blackstone Secured Lending Fund (BXSL); First Phosphate Corp. (FRSPF, PHOS)

## Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D

Chips stacked in an HBM memory tower, and the large GPU-plus-memory packages built on silicon interposers, are joined by thousands of tiny solder or copper bumps separated by gaps only 10-30 micrometres tall. Special epoxy materials fill those gaps and wrap the stack. They glue the dies together, protect the joints from moisture and the stress of heating and cooling, and (in better versions) help move heat out of the stack. Methods differ by memory maker: Micron and Samsung stack with thermo-compression bonding using a pre-applied non-conductive film (NCF) or paste (NCP); SK hynix uses mass reflow with a liquid molded underfill (MR-MUF) poured around the stack. Ordinary epoxy mold compound (EMC) encapsulates the outside of packages and capillary underfill seals large flip-chip joints. All are epoxy systems loaded with 60-90 percent ultra-fine spherical silica (sometimes alumina) plus hardeners and adhesion promoters. Making them is formulation and process know-how more than heavy plant: purified resin and filler are mixed, dispersed, filtered, and for NCF coated as thin film. The hard part is qualification: each formulation must flow without voids, cure with low warpage and survive years of thermal cycling in a specific customer's line. That locks in a handful of mostly Japanese and Korean formulators. In this session I could not open primary documents on shares or capacity, so most of this node is hypothesis-class.

- TTM TECHNOLOGIES INC (TTMI) 2 hits, 10-K filed 2025-02-21 [buys it]
  > We continue to invest in state-of-the-art equipment for precision microelectronic assembly processes including custom ceramic substrate manufacturing, eutectic die attach, precision flip chip die attach, underfill, automated epoxy dispense, wire bonding, lid attach, and lead forming.
  https://www.sec.gov/Archives/edgar/data/1116942/000095017025024839/ttmi-20241230.htm
- Henkel (Loctite) (HEN3) [research]
  > Capillary underfill, NCP and encapsulants
- Namics Corporation (4971) [research]
  > Capillary and NCF/NCP underfill, die attach and encapsulants for advanced packaging; widely cited as a leading HBM/2.5D underfill supplier
- Resonac Holdings (4004) [research]
  > NCF for TC bonding, epoxy mold compound, liquid compression molding compound, TIM
- Samsung SDI / Hanwha / Dongjin / Korean EMC makers (no ticker) [research]
  > Unverified possible EMC/NCF localisation for Samsung and SK hynix
- Sumitomo Bakelite (4203) [research]
  > Epoxy mold compound (largest EMC supplier per 2021 report), liquid molding compounds

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer

HBM is a tower of 8 to 16 thin DRAM chips joined by thousands of tiny connections. A bonder is the machine that picks up each chip, lines it up to about a micron, and presses and heats it onto the stack. A thermo-compression bonder (TCB) uses a heated, force-controlled head to fuse solder micro-bumps through a film or paste between layers, one die at a time. A hybrid bonder uses no bumps: two ultra-flat surfaces with copper pads and oxide are pressed and annealed so copper fuses to copper, allowing finer pitch and thinner stacks. It is expected from HBM4E or later and for 3D logic. Every bonder is a precision motion, vision and heat-control machine; the hard parts are alignment accuracy, particle-free handling of paper-thin dies, and throughput, which sets how many stacks a fab can make. Hanmi (Korea) leads TCB at SK hynix and Micron, ASMPT is gaining at SK hynix, Hanwha Semitech and Samsung's SEMES serve Korean buyers, and Besi (Netherlands) leads hybrid bonding with Applied Materials as partner and rising shareholder.

- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [only mentions it]
  > The bumps and hybrid bonding are becoming the main interface instead of the conventional wire bonding.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 6 hits, also in our research, 10-K filed 2026-11-19 [makes it]
  Checked: fluxless thermo-compression bonders (APTURA)
  > ASTERION™ TW uses a solid-state bonding process and is intended for high-reliability power applications, including renewable energy, transportation and data center applications Our advanced packaging portfolio including the APTURA™ fluxless thermo-compression bonding technology, supports high-density heterogeneous integration and emerging applications such as high-performance computing, high-bandwidth memory and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [buys it]
  > We have launched a wafer-level 3D wafer-to-wafer (W2W) hybrid bonding solution that offers advantages in both bandwidth and form factor reduction, addressing the growing trend of edge computing and the miniaturization requirements of mobile devices.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- FORMFACTOR INC (FORM) 4 hits, 10-K filed 2026-02-20 [only mentions it]
  > We believe that this high-frequency capability also enables us to compete favorably in HBM testing, which is a stack of eight, twelve, or even sixteen individual DRAM die assembled with advanced packaging processes like through-silicon-vias and thermo-compression bonding.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- Adeia Inc. (ADEA) 3 hits, 10-K filed 2026-02-26 [only mentions it]
  > Our semiconductor portfolio generally covers fundamental technology areas, hybrid bonding (or Direct Bond Interconnect (DBI ® )), advanced processing nodes, and advanced packaging solutions.
  https://www.sec.gov/Archives/edgar/data/1803696/000119312526076549/adea-20251231.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 2 hits, 10-K filed 2026-02-20 [buys it]
  > 10 Table of Contents • Copper hybrid bonding: Developing an emerging 3D integration technique that directly joins copper interconnects between stacked chips or wafers, enabling extremely dense, ultra fine pitch interconnects to provide performance and power advantages over traditional microbump interconnects.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- INTEL CORP (INTC) 2 hits, 10-K filed 2026-01-23 [buys it]
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- Quantum Computing Inc. (QUBT) 2 hits, 10-Q filed 2026-11-09 [buys it]
  > based packaging foundry with expertise in hybrid bonding, chiplet architectures, silicon interposers, photonic device integration, advanced semiconductor packaging and manufacturing.
  https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm
- SkyWater Technology, Inc (SKYT) 2 hits, 10-K filed 2025-03-14 [buys it]
  > Our Florida facility adds unique interposer technology licensed from IMEC, and we expect it to also accelerate our roadmaps for other key technologies in this category including hybrid bonding, FOWLP, and assembly/test.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997425000010/skyt-20241229.htm
- ASMPT (0522) [research]
  > TCB (including SK hynix HBM4 orders) and hybrid bonders
- Applied Materials (AMAT) [research]
  > Hybrid bonding partner and Besi shareholder; own wafer-bonding/CMP tools
- BE Semiconductor Industries (Besi) (BESI) [research]
  > Hybrid bonders (leader), die attach, TCB
- EV Group, SUSS MicroTec, Toray Engineering, SET (France), Finetech, LG Electronics (no ticker) [research]
  > Wafer bonders and W2W/D2W bonding and TCB or hybrid R&D tools (hypothesis, from knowledge)
- Hanmi Semiconductor (042700) [research]
  > Dual TC bonders for HBM (SK hynix, Micron); developing hybrid bonders
- Hanwha Semitech (no ticker) [research]
  > TC bonders for HBM; in patent dispute with Hanmi
- SEMES (no ticker) [research]
  > TC bonders for Samsung HBM; developing hybrid bonders

Buyers (they say they purchase it): e.l.f. Beauty, Inc. (ELF); CRYO CELL INTERNATIONAL INC (CCEL); HARTE HANKS INC (HHS); Antares Private Credit Fund (no ticker); Infinera Corp (INFN); Sunnova Energy International Inc. (NOVA)

## Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM

An HBM memory stack is a tower of 8 to 16 DRAM chips glued on top of each other and wired together by thousands of tiny copper-filled vertical holes (through-silicon vias, TSVs). To keep the tower short enough to sit beside a GPU, each DRAM wafer, normally about 775 microns thick, is ground down to roughly 30-50 microns, thinner than a sheet of paper. A wafer that thin cannot be handled, so it is first glued face-down to a rigid carrier (temporary bonding), ground, processed on the back, then peeled off (debonding, increasingly with a laser) and mounted on tape. A saw or laser then cuts it into single dies. The holes are cut with deep silicon etchers and filled with copper in electroplating tools. By my knowledge Disco of Japan dominates the grinders, dicers and laser saws; temporary bond/debond is led by EV Group (Austria, private) and SUSS MicroTec (Germany), with Tokyo Electron also active. TSV etch and fill come from the big etch and plating toolmakers (Lam, Applied, TEL, AMEC, ACM Research). It is hard because breaking or warping a 30 micron wafer destroys a die that already carries expensive DRAM processing, and one bad die ruins a whole stack.

- AMKOR TECHNOLOGY, INC. (AMKR) 12 hits, also in our research, 10-K filed 2026-02-20 [makes it]
  Checked: TSV advanced packaging and assembly (OSAT)
  > Our advanced packages may incorporate Through Silicon Via (TSV) interconnects and silicon interposers, enabling the integration of high-bandwidth memory and graphics processors into a single package.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [makes it]
  Checked: 3D IC with TSV packaging and assembly (OSAT)
  > Meanwhile, we are developing cost-effective solutions to 3D packages, such as FOCoS (Fan-out Chip-on-Substrate) and 2.5D (silicon interposer), to fulfill current low-cost and high-performance requirements in parallel with 3D IC with TSV (Through Silicon Via) technology.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [only mentions it]
  > These contact elements are designed to provide a specific range of forces on and across a chip’s bond pad, solder bump, micro-bump, through-silicon-via (TSV), or copper pillar, during the test process, and maintain their shape and position over a range of compression levels.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- VEECO INSTRUMENTS INC (VECO) 6 hits, also in our research, 10-K filed 2026-02-25 [supplies inputs or tools]
  Checked: WaferEtch wafer-thinning equipment
  > In addition, we have developed a state-of-the-art solution with the WaferEtch ® platform to address the requirements of wafer thinning.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- ACM Research, Inc. (ACMR) 4 hits, also in our research, 10-K filed 2025-03-03 [supplies inputs or tools]
  Checked: Ultra ECP 3d TSV copper-fill plating tool
  > Product extensions include the Ultra SFP ap tool for advanced packaging solutions, the Ultra C VI 18-chamber single wafer cleaning tool for advanced memory devices, and the Ultra ECP 3d platform for through-silicon-via, or tsv, application.
  https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm
- Akoustis Technologies, Inc. (AKTS) 4 hits, 10-K filed 2024-10-08 [makes it]
  Checked: wafer thinning, TSV via reveal and dicing-before-grinding foundry services
  > The services offer tight tolerances for TTV and final thickness accuracy, 3DICs/TSV with via reveal or grinding into interposer, DBG for ultra-thin die or increased die strength.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- LAM RESEARCH CORP (LRCX) 3 hits, also in our research, 10-K filed 2026-08-07 [supplies inputs or tools]
  Checked: SABRE 3D TSV copper-fill electroplating tools
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- MICRON TECHNOLOGY INC (MU) 3 hits, 10-Q filed 2026-06-25 [buys it]
  > DRAM products include High-Bandwidth Memory (“HBM”), which is a 3D stacked DRAM architecture that utilizes through-silicon via (“TSV”) connections for more efficient communication giving it the ability to achieve a higher bandwidth while consuming less power compared to other memory types.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm
- CAMTEK LTD (CAMT) 2 hits, 20-F filed 2024-03-21 [only mentions it]
  > for the measurement of photoresist (PR) coatings and structuring, through silicon vias (TSVs) or trenches after etching, μ-bumps and Cu pillars, as well as for the measurement in thinning, bonding and stacking processes.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891324001028/zk2431123.htm
- NOVA LTD. (NVMI) 2 hits, 20-F filed 2026-02-17 [only mentions it]
  > Stacking memory dies in HBM and integrating them with logic through through-silicon vias (TSVs) and hybrid bonding dramatically increases process steps and tightens tolerances.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- Solstice Advanced Materials Inc. (SOLS) 2 hits, 10-K filed 2026-02-19 [unclear]
  https://www.sec.gov/Archives/edgar/data/2064953/000206495326000008/sols-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 2 hits, 20-F filed 2026-04-30 [makes it]
  Checked: TSV-middle active interposer
  > For edge AI and high-bandwidth memory applications, Our active interposer, which combines through-silicon via (TSV-middle) technology with logic processes, is currently being validated with multiple customers.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- Transphorm, Inc. (no ticker) 1 hits, 10-Q filed 2024-02-20 [unclear]
  https://www.sec.gov/Archives/edgar/data/1715768/000171576824000009/tgan-20231231.htm
- AMEC (Advanced Micro-Fabrication Equipment) (688012) [research]
  > TSV deep silicon etch (my knowledge)
- Applied Materials (AMAT) [research]
  > TSV etch, CVD liners, PVD barrier/seed, CMP for HBM (my knowledge)
- Disco Corporation (6146) [research]
  > Wafer grinders, dicing saws, laser saws, polishers for HBM DRAM thinning and dicing
- EV Group (EVG) (no ticker) [research]
  > Temporary bonding and debonding incl. IR LayerRelease laser debond for HBM and 3D DRAM; wafer bonders
- Naura Technology (002371) [research]
  > Etch and plating tools incl. TSV (my knowledge)
- Plasma-Therm (no ticker) [research]
  > Plasma dicing and deep silicon etch (my knowledge)
- SUSS MicroTec SE (SMHN) [research]
  > Temporary bonders and debonders, coaters, hybrid bonders
- Tokyo Electron (8035) [research]
  > Wafer bonders/debonders, etch, coater/developer, cleaning for HBM
- Tokyo Seimitsu (Accretech) (7729) [research]
  > Dicing saws and grinders/polishers (second source to Disco, hypothesis)

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS); ioneer Ltd (GSCCF, IONR); Bionano Genomics, Inc. (BNGO); QVC Group, Inc. (QVCGA, QVCGB, QVCGP); QVC INC (QVCG)

## EUV lithography (scanners, optics, light source, mask blanks, pellicles)

EUV (extreme ultraviolet) lithography is how the finest, most valuable layers of a leading-edge chip are printed. A scanner shines 13.5 nm light (far shorter than the 193 nm of older machines) through a patterned mirror-mask onto a silicon wafer coated with light-sensitive resist, printing wires and transistors only a few tens of nanometres wide. The light cannot pass through glass or air, so the whole machine runs in vacuum and uses only ultra-precise multilayer mirrors. The light is made by firing a high-power CO2 laser at about 50,000 tin droplets per second, which creates a plasma that radiates EUV. ASML (Netherlands) is the only company that sells production EUV scanners. Its optics come exclusively from Carl Zeiss SMT, its light source from its own Cymer unit in San Diego (with a CO2 laser from Germany's TRUMPF), and the masks start as multilayer-coated glass blanks made almost entirely by two Japanese firms, Hoya and AGC. TSMC N4/N3/N2 GPU compute dies and the 1b/1c-class HBM DRAM layers both depend on it. It is hard because each scanner has tens of thousands of parts, costs hundreds of millions of dollars, and the mirrors must be polished to sub-atomic smoothness; ASML says its output is capped by Zeiss optics capacity and that Zeiss is a sole supplier it could not replace.

- ASML HOLDING NV (ASML, ASMLF) 12 hits, also in our research, 20-F filed 2026-02-25 [makes it]
  Checked: EUV lithography scanners (TWINSCAN NXE/EXE)
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AGC Inc. (5201) [research]
  > EUV mask blanks and low-expansion glass substrates, from its Electronics division. It also makes synthetic quartz.
- Carl Zeiss SMT GmbH (Carl Zeiss AG, foundation-owned) (no ticker) [research]
  > EUV projection optics, illuminators, collectors and other critical optical components. It is ASML's sole supplier.
- HOYA Corporation (7741) [research]
  > EUV mask blanks (multilayer-coated ULE-type glass substrates), plus mask blanks for DUV. It also makes some actinic and optical blank inspection capability.
- Lasertec Corporation (6920) [research]
  > Actinic (13.5 nm) EUV mask blank and mask inspection systems, which the industry uses to qualify blanks and masks.
- Mitsui Chemicals Inc. (4183) [research]
  > EUV pellicles, including the carbon-nanotube (CNT) pellicle developed with imec.
- TRUMPF SE + Co. KG (CO2 drive laser) (no ticker) [research]
  > High-power pulsed CO2 drive laser for the EUV source (the laser that vaporises the tin droplets). Reported from general knowledge, not found in a filing.
- Veeco Instruments Inc. (VECO) [research]
  > Ion beam deposition systems that deposit the multilayer mirror coating on EUV mask blanks, and is expanding into EUV pellicle applications.

## EUV multilayer mirrors, projection optics and illuminators (Zeiss), with ULE glass and substrates

An EUV scanner prints chips with light of 13.5 nanometre wavelength. Such light is absorbed by glass and air, so lenses cannot be used. Instead the scanner uses a chain of curved mirrors, each coated with about 40 to 50 alternating ultra-thin layers of molybdenum and silicon that reflect the light by interference. The mirrors are made on ultra-low-expansion glass or glass-ceramic blanks, ground and polished to an error of tens of picometres (a fraction of an atom), then coated and measured with interferometers. Carl Zeiss SMT (Oberkochen and Wetzlar, Germany) makes all of these optics (projection optics, illuminators, collectors) for ASML, and ASML's 20-F says the number of lithography systems it can produce is limited by Zeiss SMT's production capacity. The work is slow, largely hand-guided precision finishing, tied to proprietary metrology, and has no second source. High-NA projection optics reportedly contain over 40,000 parts and weigh about 12 tonnes (trade press, hypothesis).

- ASML HOLDING NV (ASML, ASMLF) 12 hits, 20-F filed 2026-02-25 [buys it]
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CORNING INC /NY (GLW) 6 hits, also in our research, 10-K filed 2026-02-12 [supplies inputs or tools]
  Checked: ULE ultra-low expansion glass and fused silica optical materials, the substrate material for EUV mirrors and mask blanks
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Carl Zeiss SMT GmbH (Carl Zeiss AG) (no ticker) [research]
  > EUV projection optics, illuminators, collector and other optics for ASML scanners
- SCHOTT AG (no ticker) [research]
  > Zerodur zero-expansion glass-ceramic used for EUV optics substrates (from my knowledge)

## EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector

An EUV scanner prints chip patterns with light of 13.5 nm wavelength, which is absorbed by almost everything, including air, so it cannot come from an ordinary lamp or laser. The source makes it by firing tiny molten tin droplets (about 25 micrometres across) through a vacuum chamber at roughly 50,000 per second. Each droplet is hit by a small pre-pulse that flattens it, then by a very powerful infrared CO2 laser pulse that turns it into a plasma at around 200,000 degrees that emits EUV. A large curved multilayer mirror (the collector) gathers the light and passes it to the scanner. The CO2 drive laser (a multi-stage amplifier chain delivering tens of kilowatts) is built by TRUMPF; ASML's Cymer unit in San Diego builds the vessel, droplet generator, and controls and integrates the source; Zeiss is believed to make the collector. Source power in watts is the main limit on how many wafers per hour a scanner can expose, and the tin debris constantly contaminates the collector, which is why uptime and collector lifetime matter. There is effectively one supply chain: only ASML ships production EUV, and its laser has one outside supplier. Gigaphoton in Japan has developed a similar source but has not shipped scanners.

- ASML HOLDING NV (ASML, ASMLF) 4 hits, also in our research, 20-F filed 2025-03-05 [makes it]
  Checked: EUV laser-produced-plasma source inside its scanners
  > We are further increasing the EUV source power in order to accommodate our customers’ dose requirements, while improving the conversion efficiency (energy used per photon output) and creating various options to increase the robustness and durability of our wafer tables.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- TRUMPF (TRUMPF Lasersystems for Semiconductor Manufacturing) (no ticker) [research]
  > High-power pulsed CO2 drive laser and amplifier chain for EUV

## EUV mask blanks (multilayer-coated low-expansion glass) and pellicles

An EUV chip layer is printed by bouncing 13.5 nm light off a patterned mirror called a mask (reticle). The mask begins as a mask blank: a 152 mm square, 6.35 mm thick plate of ultra-low-expansion glass, coated with about 40 alternating thin layers of molybdenum and silicon that reflect EUV light, plus a ruthenium cap, an absorber film and a resist-ready back and front coating. Any single defect of a few tens of nanometres in those layers prints on every chip, so blanks must be essentially defect-free, and each one is inspected with EUV-wavelength tools. The layers are deposited by ion beam deposition machines (Veeco is the main toolmaker). A pellicle is a transparent-to-EUV film thinner than a hair, stretched over a frame in front of the finished mask, to stop falling particles from printing. Pellicles are needed more as EUV power and wafer volumes rise. Blanks are dominated by two Japanese firms, Hoya and AGC, with a small Korean player (S&S Tech); pellicles historically came from ASML, which has moved membrane assembly and production to Mitsui Chemicals (carbon-nanotube films). It is hard because of the defect density requirement, the very few qualified glass, coating and inspection suppliers, and the long qualification by mask shops and chipmakers. Everything is cross-linked to Veeco IBD, Lasertec inspection and Corning ULE glass.

- VEECO INSTRUMENTS INC (VECO) 26 hits, also in our research, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: Ion beam deposition (IBD) systems used to coat EUV mask blanks with multilayers
  > ​ We also have two Ion Beam Deposition 300 (“IBD300”) systems under evaluation at leading DRAM memory customers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- AGC Inc. (5201) [research]
  > EUV mask blanks, from synthetic glass material through multilayer coating (claims full in-house chain)
- Canatu (no ticker) [research]
  > Carbon nanotube membranes for EUV pellicles (own knowledge)
- Corning (GLW) [research]
  > ULE ultra-low-expansion glass and HPFS fused silica for EUV optics and masks
- FST (036810) [research]
  > Pellicles (DUV, EUV development)
- HOYA Corporation (7741) [research]
  > EUV and other photomask blanks (multilayer-coated glass), also mask blanks for ArF/KrF; reported leading EUV blank supplier
- Lasertec (6920) [research]
  > EUV mask blank and mask actinic inspection (ACTIS A200HiT, A300 for High-NA)
- Mitsui Chemicals (4183) [research]
  > EUV pellicles (CNT membrane; also now ASML-transferred pellicle production per search result)
- S&S Tech (101490) [research]
  > Photomask blanks including EUV blank development/supply, and pellicles
- Shin-Etsu Chemical (4063) [research]
  > Photomask blanks (ArF/KrF; EUV blank status unverified) and pellicles for DUV

## Photomasks and reticles (EUV and DUV masks) and mask writing

The masters that carry each layer's pattern. A mask is a quartz plate with the circuit pattern written by electron beam. A leading-edge chip needs 60-100 masks. Most big chipmakers write their own advanced masks (TSMC, Samsung, Intel); merchant makers include Photronics, Toppan and Dai Nippon Printing.

- Element Solutions Inc (ESI) 24 hits, 10-Q filed 2026-10-22 [supplies inputs or tools]
  Checked: photomask-related process technologies (unspecified)
  > Semiconductor Solutions As a global supplier to the semiconductor industry, we provide advanced copper interconnects, die attachment, sintered silver material, adhesives, wafer bump processes and photomask technologies to our customers for integrated circuit fabrication and semiconductor packaging.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm
- PHOTRONICS INC (PLAB) 19 hits, 10-K filed 2025-12-17 [makes it]
  Checked: photomasks
  > EUV photomasks function by selectively reflecting or blocking light, in contrast to conventional photomasks which function by selectively transmitting or blocking light Exchange Act The Securities Exchange Act of 1934 (as amended) FASB Financial Accounting Standards Board Form 10-K Annual Report on Form 10-K Form 10-Q Quarterly Report on Form 10-Q FPDs Flat-panel displays, or “displays” Generation In reference to flat panel displays, refers to the size range of the underlying substrate to which a photomask is applied. Higher generation (or “G”) numbers represent larger substrates High-end (pho...
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [buys it]
  > The availability of materials or components, such as chemicals, silicon wafers, gases, photoresists, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- UNITED MICROELECTRONICS CORP (UMC) 12 hits, 20-F filed 2026-04-30 [only mentions it]
  > 2 Table of Contents Mask or Photomask A piece of glass on which an integrated circuit circuitry design is laid out.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 8 hits, 20-F filed 2026-04-30 [buys it]
  > The typical stages in the sales cycle process, from initial contact until production, are: • technical evaluation; • wafer design to our specifications, including integration of third-party intellectual property; • photomask–- design and order third-party photomasks; • silicon prototyping; • assembly and test; • validation and qualification; and • production.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [only mentions it]
  > Wafer Fabrication Process begins with the generation of a photomask through the definition of the circuit design pattern on a photographic negative, known as a mask, by an electron beam or laser beam writer.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [only mentions it]
  > A lithography 1 system essentially projects light through or from a blueprint of a pattern (known as a ‘mask’ or ‘reticle’), shrinking and focusing it onto a photosensitive silicon wafer.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [supplies inputs or tools]
  Checked: EUV reticle pods and reticle handling carriers
  > Wafer and Reticle Transport .
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27 [makes it]
  Checked: photomasks (captive/ merchant mask manufacturing, minor revenue)
  > The rest of our net revenue was mainly derived from photomask manufacturing, sourcing services, post-fab manufacturing services and earning intellectual property license and royalty fees.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- KLA CORP (KLAC) 6 hits, 10-K filed 2026-08-06 [supplies inputs or tools]
  Checked: reticle/mask inspection and process control equipment
  > We provide advanced process control and process-enabling solutions for manufacturing wafers, reticles/masks, chemicals/materials, integrated circuits (“ICs” or “chips”), packaged ICs and printed circuit boards (“PCBs”), as well as comprehensive support and services across our installed base.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm
- BRUKER CORP (BRKR, BRKRP) 4 hits, 10-K filed 2026-02-27 [supplies inputs or tools]
  Checked: photomask repair and cleaning equipment
  > In addition, the division manufacturers and markets automated X-ray metrology, automated AFM defect-detection, and photomask repair and cleaning equipment for semiconductor process control.
  https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm
- Nano Labs Ltd (NA) 4 hits, 20-F filed 2026-04-13 [buys it]
  > We will continue to make capital expenditures to meet the expected growth of our business, including for procurement of photomask, mold and various intellectual properties.
  https://www.sec.gov/Archives/edgar/data/1872302/000121390026042816/ea0282601-20f_nanolabs.htm
- Intchains Group Ltd (ICG) 3 hits, 20-F filed 2026-04-13 [only mentions it]
  > ● “tape-out” refers to the final result of the design process for ICs when the graphic for the photomask of the IC is sent to the fabrication facility, and a successful tape-out means all the stages in the design and verification process of ICs have been completed.
  https://www.sec.gov/Archives/edgar/data/1895597/000149315226016360/form20-f.htm

Buyers (they say they purchase it): MICROCHIP TECHNOLOGY INC (MCHP, MCHPP); CHIPMOS TECHNOLOGIES INC (IMOS); Ebang International Holdings Inc. (EBON); Bionano Genomics, Inc. (BNGO); Block, Inc. (BSQKZ, XYZ); GrabAGun Digital Holdings Inc. (PEW, PEW-WT); SkyWater Technology, Inc (SKYT)

## Wafer and mask inspection and metrology for yield

Inspection tools photograph or scan every wafer and mask at nanometre scale to find defects (particles, scratches, mis-printed patterns, voids in bonded stacks). Metrology tools measure things: film thickness, line widths, how well one layer lines up with the one below, bump heights, TSV depth. A leading-edge AI GPU or HBM stack passes through hundreds of steps and one undetected excursion can scrap thousands of wafers, so fabs buy these tools in large numbers and re-measure after almost every critical step. Optical tools use deep-UV or broadband light, high-speed cameras and heavy image-processing software; electron-beam tools (ASML HMI, Hitachi High-Tech, Applied Materials) see smaller defects but slowly; actinic mask inspectors (Lasertec) check EUV masks with EUV light itself. KLA dominates overall (market-research estimates range from about 50% to 74% depending on definition), with Applied Materials, ASML (HMI), Hitachi High-Tech, Lasertec, Onto, Nova and Camtek in niches. It is hard because defects must be found at sizes of a few nanometres at wafer-per-hour throughput, the algorithms are trained on decades of customer defect libraries, and every tool must be qualified inside the fab's process flow. Demand for 2.5D packaging and HBM adds new inspection steps (3D bump/TSV metrology, void and warpage inspection) that benefit Camtek, Onto and Nova.

- KLA CORP (KLAC) 21 hits, also in our research, 10-Q filed 2026-10-29 [makes it]
  Checked: wafer and reticle inspection and metrology systems
  > klac-20260930 false 2027 Q1 0000319201 06-30 http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#Secu...
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- ASML HOLDING NV (ASML, ASMLF) 12 hits, also in our research, 20-F filed 2026-02-25 [makes it]
  Checked: optical and e-beam wafer metrology and inspection (eScan, HMI)
  > EMS Environmental management system EoL End of life EPE Edge placement error EPS Earnings per share ERM Enterprise risk management ERP Enterprise resource planning eScan ASML’s e-beam wafer inspection system family for targeted in-line defect detection.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CAMTEK LTD (CAMT) 6 hits, also in our research, 20-F filed 2026-03-19 [makes it]
  Checked: inspection and metrology systems (Eagle, Falcon, Condor, Gannet) for advanced packaging and HBM
  > Third parties, including one of our competitors in the field of semiconductor wafer inspection equipment, previously asserted claims, and may assert additional claims in the future, that we have infringed their patents or intellectual property rights.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, also in our research, 10-K filed 2026-02-24 [makes it]
  Checked: optical metrology and wafer/macro inspection tools
  > Industry Background We participate in the sale, design, manufacture, marketing and support of process control systems across all major segments of the semiconductor industry for optical critical dimension (“OCD”) metrology, thin film metrology, silicon wafer inspection, including 2D and 3D macro inspection and lithography tools for advanced packaging and advanced analytical software for semiconductor manufacturing as well as inspection systems for certain industrial applications and scientific research.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- APPLIED MATERIALS INC /DE (AMAT) 2 hits, also in our research, 10-K filed 2023-12-15 [makes it]
  Checked: e-beam review/inspection, optical inspection, CD-SEM, mask inspection (SEMVision, PROVision, Enlight, Aera)
  > SEMVision eBeam Review PROVision eBeam Metrology PrimeVision eBeam Inspection Enlight Optical Inspection UVision Optical Inspection VeritySEM CD-SEM Metrology Aera Mask Inspection 5 Table of Contents Applied Global Services The Applied Global Services® (AGS) segment provides integrated solutions to optimize equipment and fab performance and productivity, including spares, upgrades, services, remanufactured earlier generation equipment and factory automation software for semiconductor, display and other products. Customer demand for products and services is fulfilled through a global distributi...
  https://www.sec.gov/Archives/edgar/data/6951/000000695123000041/amat-20231029.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [supplies inputs or tools]
  Checked: crystals/optical components used in XPS analysis instruments for semiconductor wafer inspection
  > This technology is used in OEM and research and development (R&D) high-impact applications, including x-ray photoelectron spectroscopy (XPS) for elemental surface analysis applications in semiconductor wafer inspection, life science and micro-probe chemical analysis.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm
- PDF SOLUTIONS INC (PDFS) 2 hits, 10-K filed 2026-02-24 [makes it]
  Checked: DirectScan e-beam inspection system (voltage contrast) with design analysis
  > Our DirectScan system combines voltage contrast e-beam inspection with design layout analysis to help identify systematic failures inline before they occur.
  https://www.sec.gov/Archives/edgar/data/1120914/000143774926005366/pdfs20251231d_10k.htm
- Hitachi High-Tech Corporation (no ticker) [research]
  > CD-SEM (critical dimension scanning electron microscopes), e-beam and dark-field inspection, review SEM
- Korean and Taiwanese specialists (Nextin, Park Systems, Muetec, Hermes Epitek, Machvision, Utechzone) and Chinese domestic makers (Skyverse, RSIC) (no ticker) [research]
  > Niche optical inspection, AFM metrology, AOI and domestic inspection tools
- Lasertec Corporation (6920) [research]
  > Actinic EUV mask and mask-blank inspection (ACTIS, MATRICS); SiC wafer inspection
- Nova Ltd. (NVMI) [research]
  > Optical CD, materials and X-ray metrology, Dragonfly-class advanced-packaging metrology; software analytics
- Tokyo Electron / Bruker / Cohu / PDF Solutions / Ebara etc. (secondary) (no ticker) [research]
  > Tokyo Electron minor inspection (~5% est); Bruker optical/stylus profilometry (SEC-listed BRKR); Cohu inspection of packaged die and WLCSP (COHU); PDF Solutions yield analytics (PDFS)

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS)

## Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment)

The bulk of a chip fab's tools: machines that lay down thin films (CVD, ALD, PVD, plating), carve patterns with plasma (etch), polish flat (CMP), wash, and anneal. Applied Materials, Lam Research and Tokyo Electron make most of them; ASM International, Kokusai, Naura and AMEC cover parts. Newer chips (gate-all-around, backside power, high-layer DRAM) need more deposition and etch steps.

- ENTEGRIS INC (ENTG) 25 hits, 10-Q filed 2026-10-29 [supplies inputs or tools]
  Checked: CVD/ALD deposition materials, CMP slurries and pads, etch and clean materials
  > • The Materials Solutions segment, or MS, provides materials-based solutions, such as chemical vapor and atomic layer deposition materials, chemical mechanical planarization (“CMP”) slurries and pads, ion implantation specialty gases, formulated etch and clean materials, and other specialty materials that enable our customers to achieve better device performance and faster time to yield, while providing for lower total cost of ownership.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- VEECO INSTRUMENTS INC (VECO) 23 hits, 10-K filed 2026-02-25 [makes it]
  Checked: ion beam deposition, MOCVD, CVD, ALD, MBE and wet processing equipment
  > Our comprehensive collection of ion beam, laser annealing, metal organic chemical vapor deposition (“MOCVD”), chemical vapor deposition (“CVD”), advanced packaging lithography, single wafer wet processing, molecular beam epitaxy (“MBE”), and atomic layer deposition (“ALD”) technologies play an integral role in the fabrication of key devices that are enabling the 4th industrial revolution of all things connected.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 15 hits, 10-Q filed 2026-11-05 [buys it]
  > We design, manufacture and integrate our own analog and digital lasers using a proprietary Molecular Beam Epitaxy ("MBE"), and Metal Organic Chemical Vapor Deposition ("MOCVD") alternative processes for the fabrication of lasers.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [supplies inputs or tools]
  Checked: pBN crucibles and high-purity raw materials for MOCVD/MBE crystal and epi growth
  > One of these consolidated companies produces pyrolytic boron nitride (pBN) crucibles used in the high temperature (typically in the range 500 °C to 1,500 °C) growth process of single crystal ingots, effusion rings when growing OLED (Organic Light Emitting Diode) tools, epitaxial layer growth in MOCVD (Metal-Organic Chemical Vapor Deposition) reactors and MBE (Molecular Beam Epitaxy) reactors.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- ACM Research, Inc. (ACMR) 10 hits, 10-Q filed 2026-11-06 [makes it]
  Checked: wafer cleaning, PECVD, track, furnace and ECP plating equipment
  > By product line, we estimate an approximately $7.4 billion market opportunity is addressed by our wafer cleaning equipment, $6.2 billion by our Plasma-Enhanced Chemical Vapor Deposition, or PECVD, equipment, $3.5 billion by our Track equipment, $1.7 billion by our furnace equipment, $1.8 billion by our electro-chemical plating, or ECP, equipment, and $1.5 billion by our stress-free polishing, advanced packaging, wafer processing, and other processing equipment.
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- ICHOR HOLDINGS, LTD. (ICHR) 8 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: gas and chemical delivery subsystems and process modules for deposition and etch tools
  > Additionally, as semiconductor devices become more complex, atomic layer deposition (“ALD”), etch, and chemical vapor deposition (“CVD”), and extreme ultraviolet (“EUV”) lithography require more precise gas control, with faster response times, tighter repeatability, and cleaner, more corrosion-resistant systems.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- LAM RESEARCH CORP (LRCX) 8 hits, 10-K filed 2026-08-07 [makes it]
  Checked: deposition (ECD, CVD, ALD), etch and clean tools (SABRE, ALTUS, VECTOR, Striker)
  > Products Market Process/Application Technology Products Deposition Metal Films Electrochemical Deposition (“ECD”) (Copper & Other) SABRE ® family Chemical Vapor Deposition (“CVD”) Atomic Layer Deposition (“ALD”) (Tungsten & Molybdenum) ALTUS ® family Dielectric Films Plasma-enhanced CVD (“PECVD”) ALD VECTOR ® family Striker ® family Etch Conductor Etch Reactive Ion Etch Kiyo ® family Versys ® Metal family Akara ® family Dielectric Etch Reactive Ion Etch Flex ® family Vantex ® family Through-silicon Via (“TSV”) Etch Deep Reactive Ion Etch Syndion ® family Selective Etch Selective Etch Argos ® f...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- APPLIED MATERIALS INC /DE (AMAT) 6 hits, 10-K filed 2024-12-13 [makes it]
  Checked: CVD, PVD, etch, CMP and other semiconductor deposition systems
  > In addition to display applications, the segment’s Chemical Vapor Deposition (CVD) technology is used to manufacture solar energy cells.
  https://www.sec.gov/Archives/edgar/data/6951/000000695124000044/amat-20241027.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [makes it]
  Checked: CVD, physical vapor transport and thermal process equipment (small, materials/compound-semi focus)
  > Overview CVD has served the advanced materials markets with chemical vapor deposition, physical vapor transport and thermal process equipment for over 40 years.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26 [buys it]
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 6 hits, 20-F filed 2026-04-16 [buys it]
  > The principal pieces of equipment used by us to manufacture semiconductors are scanners, cleaners and track equipment, inspection equipment, etchers, furnaces, wet stations, strippers, implanters, sputterers, chemical vapor deposition (“CVD”) equipment, chemical mechanism polish (“CMP”) equipment, testers and probers.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [buys it]
  > Our primary market risk exposures relate to interest rate movements on borrowings and exchange rate movements on foreign currency-denominated accounts receivable, capital expenditures relating to equipment used in manufacturing processes (including lithography, etching and chemical vapor deposition) and purchased primarily from Europe, Japan and the United States.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm

Buyers (they say they purchase it): DALRADA FINANCIAL CORP (DHTI); Forge Nano Holdings, Inc. (NANO, NANOW)

## Ion implantation tools

Machines that fire charged atoms (boron, phosphorus, arsenic) into the silicon to set its electrical properties. They need high-vacuum beamlines, ultra-pure dopant gases, and parts that can survive the beam.

- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20 [makes it]
  Checked: ion implantation equipment
  > The Semiconductor Systems segment includes semiconductor capital equipment to enable materials engineering steps including etch, rapid thermal processing, deposition, chemical mechanical planarization, metrology and inspection, wafer packaging, and ion implantation.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- ENTEGRIS INC (ENTG) 15 hits, 10-Q filed 2026-10-29 [supplies inputs or tools]
  Checked: ion implantation specialty gases (dopant gases)
  > • The Materials Solutions segment, or MS, provides materials-based solutions, such as chemical vapor and atomic layer deposition materials, chemical mechanical planarization (“CMP”) slurries and pads, ion implantation specialty gases, formulated etch and clean materials, and other specialty materials that enable our customers to achieve better device performance and faster time to yield, while providing for lower total cost of ownership.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 12 hits, 10-K filed 2026-02-26 [makes it]
  Checked: ion implantation equipment
  > (“Axcelis,” the “Company,” “we,” “us,” or “our”) designs, manufactures and services ion implantation and other processing equipment used in the fabrication of semiconductor chips.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [only mentions it]
  > Ion implantation : The wafer may be bombarded with ions to tune the semiconductor’s properties.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [buys it]
  > We perform a series of processes, in which photosensitive material is deposited on the wafer and exposed to light through a mask, and hundreds of steps (moves) per wafer, including photolithography, oxidation, etching and stripping of different layers and materials, ion implantation, deposition of thin film layers, chemical mechanical polishing and thermal processing.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- HUHUTECH International Group Inc. (HUHU) 2 hits, 20-F filed 2026-04-28 [supplies inputs or tools]
  Checked: high-purity gas/chemical process systems that connect to implant, etch and deposition chambers
  > Through the high purity system, supporting equipment connects to the process chamber of oxidation/diffusion, etching, ion implantation, deposition, grinding, cleaning and other processes as a working system.
  https://www.sec.gov/Archives/edgar/data/1945415/000121390026048296/ea0287116-20f_huhutech.htm
- SkyWater Technology, Inc (SKYT) 2 hits, 10-K filed 2025-03-14 [buys it]
  > Front-end semiconductor foundry wafer manufacturing services utilize unique combinations of film process steps including photolithography, film deposition, etching and ion implantation.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997425000010/skyt-20241229.htm
- ADVANCED ENERGY INDUSTRIES INC (AEIS) 1 hits, 10-Q filed 2026-11-02 [supplies inputs or tools]
  Checked: power conversion/control products incorporated in semiconductor tools including ion implantation
  > Our semiconductor market products are incorporated into a wide range of applications, including dry etch and strip, deposition, ion implantation, inspection and metrology, rapid thermal processing, epitaxy, and back-end test and packaging.
  https://www.sec.gov/Archives/edgar/data/927003/000092700326000039/aeis-20260930x10q.htm

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); INTEL CORP (INTC); Infinera Corp (INFN)

## EUV and ArF photoresists and high-purity process chemicals

A photoresist is a light-sensitive polymer coating spun onto a silicon wafer. The scanner projects the circuit pattern onto it, and developing removes the exposed (or unexposed) parts, leaving a stencil that etch and deposition tools use. Every critical layer of a GPU, ASIC or HBM DRAM die needs a resist matched to its light source: KrF (248 nm), ArF dry and immersion (193 nm) and EUV (13.5 nm; chemically amplified, and increasingly metal-oxide resists such as JSR/Inpria's). Around the resist sit developers, rinses, anti-reflective and underlayer coatings, and ultra-pure acids, solvents, peroxide and ammonia used for cleaning and etching. Resists are made by synthesising specialty polymers and photo-acid generators, blending them with solvents and filtering to parts-per-trillion metal and particle levels. Japan dominates: JSR, Tokyo Ohka Kogyo (TOK) and Shin-Etsu hold roughly 85-90% of EUV resist volume (industry-report figures), with Sumitomo Chemical, Fujifilm and DuPont behind. It is hard because each resist is co-developed with a specific fab for years, tiny defects ruin yield, and the monomers and purification know-how are scarce. Press reports from Dec 2026 say JSR lead times reached about 4 months and the three leaders raised prices from 1 Oct 2026; these are secondary reports I could not verify.

- MICRON TECHNOLOGY INC (MU) 7 hits, 10-Q filed 2025-06-26 [buys it]
  > The availability of materials or components such as chemicals, silicon wafers, gases, photoresist, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312525000021/mu-20250529.htm
- ACM Research, Inc. (ACMR) 6 hits, 10-K filed 2026-03-02 [only mentions it]
  > We develop, manufacture and sell a wide range of advanced packaging equipment, such as coaters, developers, photoresist strippers, scrubbers, wet etchers and copper-plating equipment.
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [only mentions it]
  > Photoresist coating : The wafer is coated with a light-sensitive layer called photoresist.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26 [only mentions it]
  > Certain areas of the silicon wafer are blocked off by a polymer material known as photoresist, which acts as a “stencil” to pattern devices so that the dopants will only enter the wafer where needed.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [only mentions it]
  > for the measurement of photoresist (PR) coatings and structuring, through silicon vias (TSVs) or trenches after etching, μ-bumps and Cu pillars, as well as for the measurement in thinning, bonding and stacking processes.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- ENTEGRIS INC (ENTG) 6 hits, also in our research, 10-K filed 2026-02-11 [supplies inputs or tools]
  Checked: filtration, high-purity packaging and dispense systems for photoresists, plus resist-removal cleaning chemistries
  > The wafer is coated with a thin film of light-sensitive photoresist, exposed to light, and developed to create the pattern.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27 [buys it]
  > Our production operations require that we obtain adequate supplies of raw materials, such as silicon wafers, gases, chemicals and photoresist, on a timely basis and at commercially reasonable prices, many of which are not commodities easily replaced with substitutions.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 6 hits, 20-F filed 2026-04-16 [buys it]
  > Our production operations require that we obtain adequate supplies of raw materials, such as silicon wafers, gases, chemicals, and photoresist, on a timely basis and at commercially reasonable prices.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24 [only mentions it]
  > Substrates are aligned on the system and the mask is imaged through a projection lens onto photoresist material coated on the substrate.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- SkyWater Technology, Inc (SKYT) 3 hits, 10-K filed 2026-03-11 [buys it]
  > These raw materials include silicon wafers, high-purity compressed gases, high-purity metals for film deposition processes, high-purity acid, base, and cleaning solutions for various wet processing steps, and semiconductor grade photoresist and developer for photolithography.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm
- LAM RESEARCH CORP (LRCX) 2 hits, 10-K filed 2026-08-07 [makes it]
  Checked: dry photoresist deposition/develop technology (a dry-resist version for EUV patterning)
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- VEECO INSTRUMENTS INC (VECO) 2 hits, 10-K filed 2024-02-16 [only mentions it]
  > Additionally, our lithography systems for Advanced Packaging are used for packaging approaches such as fan out wafer level packaging and other advanced packaging applications, while our wet processing systems are used for Photoresist Strip, Solvent Cleans, and flux removal.
  https://www.sec.gov/Archives/edgar/data/103145/000155837024001289/veco-20231231x10k.htm
- VIA optronics AG (VIAOY) 2 hits, 20-F filed 2024-04-26 [buys it]
  > First, a photoresist material is applied to the copper electrode base film.
  https://www.sec.gov/Archives/edgar/data/1769116/000155837024005900/viao-20221231x20f.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09 [only mentions it]
  > We are collaborating with Mitsubishi Chemical to develop quantum algorithms that simulate the interaction of extreme-ultraviolet (“EUV”) light with photoresist materials used in advanced semiconductor lithography, aiming to improve the design and efficiency of next-generation chip fabrication processes.
  https://www.sec.gov/Archives/edgar/data/2097163/000121390026042080/ea0285152-20f_xanadu.htm
- Dongjin Semichem (005290) [research]
  > EUV resist used by Samsung on one layer (2022); ArF/KrF resists; thinners
- DuPont (Rohm and Haas Electronic Materials) (DD) [research]
  > Photoresists, anti-reflective coatings, CMP
- Fujifilm Electronic Materials (no ticker) [research]
  > ArF resists, developers, CMP slurries, high-purity solvents
- JSR Corporation (Inpria subsidiary) (no ticker) [research]
  > ArF, KrF and EUV chemically amplified resists; Inpria metal-oxide EUV resist
- Jingrui Electronic Materials (晶瑞电材) (300655) [research]
  > i-line, KrF, small-batch ArF resists; high-purity wet chemicals
- Merck KGaA / EMD Electronics (AZ Electronic Materials) (MRK) [research]
  > Photoresists, solvents, high-purity chemicals
- Nanda Optoelectronic (南大光电) (300346) [research]
  > ArF resist, about 50 t/yr design capacity, 6 products validated; 2025 ArF revenue about RMB 20 million
- Shin-Etsu Chemical (Shin-Etsu MicroSi) (4063) [research]
  > EUV, ArF, KrF resists; also silicon wafers
- Sumitomo Chemical (4005) [research]
  > ArF/KrF/EUV resists, high-purity chemicals
- Tokyo Ohka Kogyo (TOK) (4186) [research]
  > EUV, ArF, KrF resists, developers, high-purity solvents
- Tongcheng New Materials / Kempur (彤程新材) (603650) [research]
  > KrF/ArF/i-line resists, Shanghai total about 1,000 t

Buyers (they say they purchase it): INTEL CORP (INTC)

## 300 mm prime silicon wafers (and polysilicon, quartz crucibles)

Every chip, including GPU compute dies and HBM memory dies, starts as a 300 mm (12 inch) disc of ultra-pure single-crystal silicon about 0.78 mm thick, polished flatter and cleaner than any other manufactured surface. Wafer makers melt electronic-grade polysilicon (made from trichlorosilane gas by the Siemens process) in a fused-quartz crucible and slowly pull a roughly 300 kg crystal ingot (Czochralski method). They then saw it into discs, grind, etch, polish and clean them, and for leading-edge logic often grow an extra thin epitaxial layer on top. The market is a five-company oligopoly: Shin-Etsu (Japan), SUMCO (Japan), GlobalWafers (Taiwan), Siltronic (Germany) and SK Siltron (Korea) together hold roughly 90 percent. It is hard because of crystal purity, defect control at atomic scale, big capital-heavy furnace fleets, and the need for years of customer qualification. Wafers are a small share of chip cost but a zero-substitute input, and the crucible and quartz sand upstream (Spruce Pine, North Carolina is the key high-purity quartz source) is a single-region chokepoint.

- DIODES INC /DEL/ (DIOD) 6 hits, 10-K filed 2026-02-10 [buys it]
  > 10-K false FY 0000029002 DIODES INC /DEL/ One May 31, 2028 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/...
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- POET TECHNOLOGIES INC. (POET) 2 hits, 20-F filed 2025-04-01 [buys it]
  > We depend on a limited number of suppliers of epitaxial wafers and contract manufacturers for our Indium Phosphide (“InP”) laser developments and optical interposer production activities.
  https://www.sec.gov/Archives/edgar/data/1437424/000164117225002143/form20-f.htm
- Navitas Semiconductor Corp (NVTS) 1 hits, 10-K filed 2026-02-27 [buys it]
  > Our products move through a multi-stage manufacturing process from raw materials to finished goods: Epitaxial (Epi) Wafer and Substrate Sourcing : We source epitaxial wafers and silicon substrates from multiple qualified suppliers across the United States and Asia, ensuring supply redundancy and cost competitiveness.
  https://www.sec.gov/Archives/edgar/data/1821769/000182176926000007/nvts-20251231.htm
- Chinese 300 mm entrants (NSIG / National Silicon Industry Group, Zhonghuan Advanced, Gritek, Zing Semiconductor) (no ticker) [research]
  > 300 mm wafers for domestic fabs, mostly mature node
- Ferrotec Holdings (6890) [research]
  > Quartz crucibles, graphite and CVD parts, plus 300 mm wafers in China (Ferrotec subsidiaries)
- GlobalWafers Co., Ltd. (6488) [research]
  > 300 mm polished/epi wafers, SOI; plants in Taiwan, Japan, Korea, Italy, Denmark, US (Sherman TX)
- Hemlock Semiconductor (Corning) (no ticker) [research]
  > Hyper-pure polysilicon for semiconductor and solar
- Heraeus Covantics / Heraeus Quarzglas (no ticker) [research]
  > Fused quartz crucibles and quartz glass
- Momentive Technologies (no ticker) [research]
  > Fused quartz crucibles and high-purity quartz
- OCI Holdings (010060) [research]
  > Polysilicon (OCI TerraSolar Malaysia), semi-grade capable
- SK Siltron (no ticker) [research]
  > 300 mm wafers (Gumi) and SiC wafers (US)
- SUMCO Corporation (3436) [research]
  > 300 mm polished and epi wafers; captive crucibles via Japan Super Quartz
- Shin-Etsu Chemical (Shin-Etsu Handotai) (4063) [research]
  > 300 mm polished and epi wafers, SOI; also own quartz crucible supply (Shin-Etsu Quartz) and polysilicon
- Siltronic AG (WAF) [research]
  > 300 mm polished/epi wafers (Burghausen, Freiberg, Singapore)
- Tokuyama Corporation (4043) [research]
  > Electronic-grade polysilicon (Yamaguchi), Malaysia plant
- Wacker Chemie (WCH) [research]
  > Electronic-grade polysilicon (Burghausen, Nunchritz)

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU)

## Electronic-grade polysilicon (9N-11N, made by the Siemens process from trichlorosilane)

Raw silicon for crystal growth.

- DAQO NEW ENERGY CORP. (DQ) 6 hits, 20-F filed 2026-04-20 [makes it]
  Checked: polysilicon made with the modified Siemens process via trichlorosilane (mainly solar/mono-wafer grade)
  > For example, in the production of polysilicon, we use trichlorosilane, or TCS, which is a highly combustible substance if brought into contact with moisture in the air and is therefore potentially destructive and extremely dangerous if mishandled or used in uncontrolled circumstances.
  https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm
- CORETEC GROUP INC. (CRTG) 4 hits, 10-Q filed 2024-08-14 [only mentions it]
  > CHS is superior to other silicon precursor in many ways compared to materials commonly used for manufacturing silicon-based semiconductors and solar cells (monosilane or trichlorosilane), which have much lower boiling points that require more prescriptive handling that results in higher shipping and handling costs.
  https://www.sec.gov/Archives/edgar/data/1375195/000143774924026718/crtg20240630_10q.htm

## High-purity quartz sand and fused-quartz crucibles for crystal growth

Almost every 300 mm silicon wafer starts as a single crystal grown by the Czochralski method: polysilicon is melted in a bowl-shaped fused-quartz crucible at about 1,420 C and a seed is slowly pulled up through the melt. The crucible touches the molten silicon for days and dissolves slowly, so any impurity in the quartz (iron, aluminium, alkali metals, boron) can end up in the crystal and cut wafer yield. Each pull consumes a crucible, which is why this is a recurring consumable and not a one-time purchase. Crucibles are made by fusing high-purity quartz sand (typically 99.998 to 99.999+ percent SiO2) in an arc-melting mould, with an ultra-pure inner layer and a cheaper outer layer. The sand comes from very few deposits, and the best known is the Spruce Pine district of North Carolina, worked by Sibelco and The Quartz Corp (the USGS says two US producers made high-purity quartz in 2025, both near Spruce Pine). The crucibles are then made by a handful of firms: Shin-Etsu Quartz, Heraeus, Momentive, Ferrotec and others, with Chinese firms dominant in solar-grade crucibles. Semiconductor-grade crucibles for 300 mm wafers need the purest inner layer, which is the hard part. Chinese sand (Jiangsu Pacific Quartz) is reported to be starting to pass semiconductor certifications, but not yet at scale for the top tier.

- Ferroglobe PLC (GSM) 6 hits, also in our research, 20-F filed 2026-03-26 [buys it]
  > Although quartzite is relatively abundant from a geological standpoint, deposits of high-purity quartzite with the thermo-mechanical properties required for metallurgical silicon production are extremely scarce.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- Graphene & Solar Technologies Ltd (GSTX) 1 hits, 10-K filed 2026-02-25 [makes it]
  Checked: processed high-purity quartz (Ausquartz subsidiary, pilot-scale, solar focus)
  > Ausquartz specializes in the processing of high-purity quartz, a key upstream material for solar manufacturing.
  https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm
- ATSC Solartech (no ticker) [research]
  > Quartz crucibles (Vietnam plant), PV
- Ferrotec Holdings (6890) [research]
  > Large quartz crucibles (mainly PV, Yinchuan China) and quartzware
- Heraeus Covantics (Heraeus Quarzglas) (no ticker) [research]
  > Fused-quartz crucibles and quartz glass for semiconductor
- Jiangsu Pacific Quartz Co (Pacific Quartz) (603688) [research]
  > High-purity quartz sand from its own deposits, quartz tubes and quartz crucibles for PV and semiconductor
- Lianyungang Southeast Quartz (no ticker) [research]
  > Fused-silica crucibles, mainly PV
- Momentive Technologies (no ticker) [research]
  > Fused quartz and crucibles for semiconductor and PV
- Shin-Etsu Quartz (Shin-Etsu Chemical) (no ticker) [research]
  > Fused-quartz crucibles for silicon crystal growth and semiconductor quartzware
- Sibelco (Spruce Pine HPQ) (no ticker) [research]
  > High-purity quartz sand (Iota-class) from Spruce Pine NC, sold to crucible makers and quartzware makers
- The Quartz Corp (no ticker) [research]
  > High-purity quartz sand from Spruce Pine NC (and Norway)

Buyers (they say they purchase it): ICL Group Ltd. (ICL)

## Crystal pullers, wire saws, grinders, polishers and epi reactors for wafer making

Needed to add wafer capacity.

- Canadian Solar Inc. (CSIQ) 5 hits, 20-F filed 2026-04-10 [buys it]
  > Our research and development activities include: ● developing Czochralski (“CZ”) mono pulling technologies compatible with 182 mm x 182 mm, 182 mm x 210 mm and 210 mm x 210 mm ingot size with a competitive cost structure; ● developing novel diamond wire sawing technology compatible with 182 mm x 182 mm, 182 mm x 210 mm and 210 mm x 210 mm mono ingots with thickness range from 110 μm to 140 μm; ● continuously improving the conversion efficiency of existing solar cells and reducing costs through process and material improvements and innovation; ● developing new N-type based cell structures and t...
  https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/csiq-20251231x20f.htm
- JinkoSolar Holding Co., Ltd. (JKS) 3 hits, 20-F filed 2026-04-29 [buys it]
  > We optimized Outer-furnace Czochralski technology and charging technology and developed and verified N7/N8 technology, which greatly improved the quality and efficiency of silicon wafers while increasing manufacturing capacity and reducing costs.
  https://www.sec.gov/Archives/edgar/data/1481513/000110465926050737/jks-20251231x20f.htm

## Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases

Hydrogen flows protect optics from tin contamination.

- Aptiv PLC (APTV) 18 hits, 10-K filed 2026-02-06 [only mentions it]
  > Ukraine and Russia are significant global producers of raw materials used in our supply chain, including copper, aluminum, palladium and neon gases.
  https://www.sec.gov/Archives/edgar/data/1521332/000152133226000009/aptv-20251231.htm
- BHP Group Ltd (BHP, BHPLF) 12 hits, 20-F filed 2026-08-18 [only mentions it]
  > helium and carbon dioxide), geothermal fields, and water.
  https://www.sec.gov/Archives/edgar/data/811809/000119312526354647/bhp-20260630.htm
- ONTO INNOVATION INC. (ONTO) 7 hits, 10-K filed 2026-02-24 [only mentions it]
  > For example, the Ukraine–Russia geographic region is a major source of critical raw materials used for semiconductor manufacturing (such as neon and palladium), and any supply chain disruptions or shortages of such materials due to the ongoing conflict in that region could impact our customers in a manner that reduces demand for our products.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ACTELIS NETWORKS INC (ASNS) 6 hits, 10-K filed 2026-03-18 [only mentions it]
  > Our operations would be particularly vulnerable to potential interruptions in the supply of certain critical materials and metals, such as neon gas and palladium, which are used in semiconductor manufacturing.
  https://www.sec.gov/Archives/edgar/data/1141284/000121390026030942/ea0280379-10k_actelis.htm
- ASP Isotopes Inc. (ASPI) 6 hits, 10-Q filed 2026-11-16 [makes it]
  Checked: liquid helium (99.999%) via Renergen/Tetra4, South Africa
  > 10-Q 0001921865 Q3 false --12-31 http://fasb.org/srt/2026#ChiefExecutiveOfficerMember September 30, 2028 0.03 0.01 0.013 0.013 October 31 2025 October 31 2025 January 31 2026 March 31 2056 0001921865 aspi:ProvedReservesMember 2026-09-30 0001921865 aspi:PrefundedWarrantMember aspi:ENDRALifeSciencesIncMember 2026-05-27 0001921865 us-gaap:NoncontrollingInterestMember 2025-12-31 0001921865 us-gaap:USTreasurySecuritiesMember us-gaap:FairValueInputsLevel1Member 2025-12-31 0001921865 aspi:RenergenLimitedMember 2026-04-01 2026-06-30 0001921865 us-gaap:StockOptionMember 2026-09-30 0001921865 aspi:Noble...
  https://www.sec.gov/Archives/edgar/data/1921865/000119312526463698/aspi-20260930.htm
- Air Products & Chemicals, Inc. (APD) 6 hits, 10-K filed 2026-11-19 [makes it]
  Checked: helium, hydrogen and specialty gases (also supplies semiconductor industry)
  > apd-20260930 0000002969 2026 FY false http://fasb.org/us-gaap/2026#IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest http://fasb.org/us-gaap/2026#IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest http://fasb.org/us-gaap/2026#IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest P3Y P5Y0M0D P5Y0M0D 0.3333 50 50 http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#Secure...
  https://www.sec.gov/Archives/edgar/data/2969/000000296926000050/apd-20260930.htm
- CHART INDUSTRIES INC (GTLS, GTLS-PB) 6 hits, 10-K filed 2026-02-27 [supplies inputs or tools]
  Checked: helium liquefaction, storage and compression equipment
  > Our Specialty Products segment supplies products used in specialty end-market applications including engineered liquefaction, storage and compression equipment for hydrogen and helium, LNG for over-the-highway vehicles, biofuels, carbon capture, food and beverage, aerospace, nuclear, marine, metals and mining, lasers, gas by rail, energy recovery, infrastructure and water treatment end markets.
  https://www.sec.gov/Archives/edgar/data/892553/000089255326000027/gtls-20251231.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [buys it]
  > Availability of resources, such as ores, minerals, polymers, lithium, helium and processed chemicals, required in our manufacturing operations appear to be adequate.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- ESCO TECHNOLOGIES INC (ESE) 6 hits, 10-K filed 2026-11-30 [buys it]
  > USG purchases only a limited amount of raw materials, although some USG products require helium, which may at times be in short supply.
  https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [only mentions it]
  > Although the impact of the Russia/Ukraine conflict on our supply chain has not been significant, some sub-tier suppliers providing raw materials such as palladium, neon gas, and high-grade aluminum are partially dependent on supply from the regions that may be impacted by the conflict.
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm

Buyers (they say they purchase it): LINDE PLC (LIN); XBP Global Holdings, Inc. (XBP, XBPEW); First Eagle Private Credit Fund (no ticker); BOSTON BEER CO INC (SAM); Enpro Inc. (NPO); Graphene & Solar Technologies Ltd (GSTX); IMAX CORP (IMAX); INTEL CORP (INTC)

## CMP slurries, pads and post-CMP cleaners

Each RDL layer is planarised.

- ENTEGRIS INC (ENTG) 42 hits, 10-Q filed 2026-10-29 [makes it]
  Checked: CMP slurries, pads and post-CMP cleans
  > For example, we have the capabilities and core competencies to develop and co-optimize offerings solving customers’ complex manufacturing challenges across the deposition, CMP process and post-CMP modules, with solutions including advanced deposition materials, CMP slurries, pads and post-CMP cleaning chemistries (each from our MS segment), and CMP slurry filters, high-purity packaging and fluid monitoring systems (each from our APS segment).
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20 [buys it]
  > The Semiconductor Systems segment includes semiconductor capital equipment to enable materials engineering steps including etch, rapid thermal processing, deposition, chemical mechanical planarization, metrology and inspection, wafer packaging, and ion implantation.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- AMTECH SYSTEMS INC (ASYS) 6 hits, 10-K filed 2026-12-09 [makes it]
  Checked: CMP slurries (proprietary consumables)
  > Within the fabrication consumables and services market our Semiconductor Fabrication Solutions business segment provides proprietary consumables, including CMP slurries, as well as equipment and services for wafer manufacturing and precision surface processing.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- ACM Research, Inc. (ACMR) 4 hits, 10-K filed 2025-03-03 [only mentions it]
  > SAPS technology can enhance removal of random defects following planarization and deposition, which are among the most important, and most repeated, steps in the fabrication process: • Post CMP : Chemical mechanical planarization, or CMP, uses an abrasive chemical slurry following other fabrication processes, such as deposition and etching, in order to achieve a smooth wafer surface in preparation for subsequent processing steps.
  https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: chemical delivery subsystems that blend and dispense CMP slurries
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- NOVA LTD. (NVMI) 3 hits, 20-F filed 2026-02-17 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24 [only mentions it]
  > In front-end processes, OCD metrology, thin film metrology, wafer stress metrology and macro defect detection and classification technologies allow yield enhancement for critical processes such as photolithography, diffusion, etch, chemical mechanical planarization (“CMP”) and outgoing quality control.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- Qnity Electronics, Inc. (Q) 3 hits, 10-K filed 2026-02-26 [makes it]
  Checked: CMP slurries and advanced cleans
  > 6 Table of Contents Semiconductor Technologies Segment Semiconductor Technologies lines of business and applications are as follows: Line of Business Applications Advanced Cleans and CMP Slurries We are a leading provider of CMP slurries and specialty cleaning chemistries for liquid and dry film photoresist removal, post-CMP cleaning, selective etching and post-etch residue cleaning.
  https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm
- DuPont de Nemours, Inc. (DD) 2 hits, 10-K filed 2025-02-14 [makes it]
  Checked: CMP pads and slurries (FY2024 10-K, before the Qnity spin-off)
  > The segment offers a broad portfolio of semiconductor and advanced packaging materials, providing chemical mechanical planarization ("CMP") pads and slurries, photoresists and advanced coatings for lithography, removers and cleaners; dielectric and metallization solutions for advanced chip packaging; along with silicones for light emitting diode ("LED") packaging and semiconductor applications.
  https://www.sec.gov/Archives/edgar/data/1666700/000166670025000005/dd-20241231.htm
- SCHMID Group N.V. (SHMD, SHMDW) 2 hits, 20-F filed 2026-05-15 [buys it]
  > This system enables panel-level CMP (Chemical Mechanical Planarization) processes, which are critical as the final process step in the ET production chain and therefore of high strategic importance.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465926062643/shmd-20251231x20f.htm

Buyers (they say they purchase it): Firsthand Technology Value Fund, Inc. (SVVC); MICRON TECHNOLOGY INC (MU)

## Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors)

TSV and RDL wiring metals.

- ASPEN AEROGELS INC (ASPN) 6 hits, 10-K filed 2026-03-13 [buys it]
  > The core raw material in the production of our aerogel insulation products are alkyl silicate and silane precursors.
  https://www.sec.gov/Archives/edgar/data/1145986/000119312526106453/aspn-20251231.htm

Buyers (they say they purchase it): IN8BIO, INC. (INAB); CYBIN INC. (HELP); 3M CO (MMM); AIM ImmunoTech Inc. (AIM); Abivax S.A. (AAVXF, ABVX); Cronos Group Inc. (CRON); ENSIGN GROUP, INC (ENSG); Entera Bio Ltd. (ENTX)

## Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools

Used by e-beam inspection tools.

- INTEVAC INC (IVAC) 12 hits, 10-K/A filed 2025-03-19 [only mentions it]
  > Dickinson held various management and engineering roles at the Edwards Group, a leading developer and manufacturer of sophisticated vacuum products, abatement solutions and related value-added services.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525057827/d896482d10ka.htm

Buyers (they say they purchase it): TXNM ENERGY INC (TXNM); OGE ENERGY CORP. (OGE); Viking Therapeutics, Inc. (VKTX); Waste Connections, Inc. (WCN); Crexendo, Inc. (CXDO); Ventyx Biosciences, Inc. (VTYX); CarParts.com, Inc. (PRTS); Instil Bio, Inc. (TIL)

## RF power generators and matching networks, gas panels, mass flow controllers and valves

Plasma tools ignite their plasma with radio-frequency power from generators and matching boxes that tune the power in microseconds. Gas panels feed precise amounts of process gases through mass flow controllers and ultra-clean valves. These are sold as subsystems to the equipment makers.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [only mentions it]
  > ​ Compound Semiconductor ​ The Compound Semiconductor market includes Photonics, Power Electronics, RF Filters and Amplifiers, and Solar applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- Ultra Clean Holdings, Inc. (UCTT) 6 hits, 10-K filed 2026-02-23 [makes it]
  Checked: gas delivery systems (gas panels with mass flow controllers, valves) for semiconductor OEMs
  > • Gas delivery systems: A typical OEM gas delivery system consists of one or more gas lines, comprised of weldments, filters, mass flow controllers, regulators, pressure transducers and valves, component heaters, and an integrated electronic and/or pneumatic control system.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm
- GLOBALFOUNDRIES Inc. (GFS) 4 hits, 20-F filed 2026-02-27 [buys it]
  > • Aging infrastructure and power grids and risks to the supply of natural gas, electricity or fresh water could interrupt production.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [buys it]
  > During the last two years, we have initiated plans to invest an aggregate of $920 million in capital expenditures (primarily machinery and facilities), mainly to expand our silicon photonics (SiPho) and silicon germanium (SiGe) capacity and capabilities, as well as to enhance our power, next-generation and other capacity.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- UNITED MICROELECTRONICS CORP (UMC) 4 hits, 20-F filed 2025-04-24 [buys it]
  > An integrated circuit and one of the most important components for power management integration circuits.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [makes it]
  Checked: gas delivery systems (gas lines with mass flow controllers, regulators, valves) for wafer fab equipment
  > Our gas delivery systems consist of a number of gas lines, each controlled by a series of mass flow controllers, regulators, pressure transducers, valves, and an integrated electronic control system.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm

Buyers (they say they purchase it): SKYWORKS SOLUTIONS, INC. (SWKS); Venus Concept Inc. (VERO)

## Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)

Bond head and stage materials.

- ENTEGRIS INC (ENTG) 12 hits, 10-K filed 2026-02-11 [makes it]
  Checked: electrostatic chucks and plasma coatings for ion implant and other process equipment
  > Our products used during ion implant include: • Implant process gases and mixtures delivered through our Safe Delivery Source® (“SDS®”) and Vacuum Actuated Cylinders (“VAC®”) systems for safe, effective and efficient delivery; and • Electrostatic chucks and proprietary low-temperature plasma coatings for core components critical to ion implantation equipment.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- CPS TECHNOLOGIES CORP/DE/ (CPSH) 9 hits, 10-K filed 2026-03-03 [only mentions it]
  > Typically, the ceramic is silicon carbide (SiC) and the metal is aluminum (Al), resulting in an aluminum silicon carbide (AlSiC) composite.
  https://www.sec.gov/Archives/edgar/data/814676/000143774926006687/cpsh20251227_10k.htm
- VEECO INSTRUMENTS INC (VECO) 9 hits, 10-K filed 2026-02-25 [only mentions it]
  > However, demand has been rapidly growing for applications in automotive driven by adoption of electric vehicles (“EV”), energy and industrial end-markets which require compound semiconductor devices such as those made from gallium nitride and silicon carbide to address higher voltages and higher power requirements.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm

Buyers (they say they purchase it): ON SEMICONDUCTOR CORP (ON); Firsthand Technology Value Fund, Inc. (SVVC); Ideal Power Inc. (IPWR); ZOOZ Power Ltd. (ZOOZ, ZOOZW); MICRON TECHNOLOGY INC (MU); INTEL CORP (INTC); Infinera Corp (INFN)

## Ultra-low-expansion glass and synthetic fused silica for masks and optics

The substrate that defines mask flatness and thermal stability.

- CORNING INC /NY (GLW) 12 hits, 10-K filed 2026-02-12 [makes it]
  Checked: HPFS fused silica and ULE ultra-low expansion glass for semiconductor optics
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [makes it]
  Checked: custom synthetic fused silica and fused quartz glass products and optical substrates (contract fabrication)
  > We also design and fabricate application-specific crystals, lenses, prisms, mirrors, laser components, and substrates (collectively referred to as “customized optics”) and other custom and standard borosilicate, clear fused quartz, and synthetic fused silica glass products (collectively referred to as “customized glass”).
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm

Buyers (they say they purchase it): HOVNANIAN ENTERPRISES INC (HOV, HOVNP, HOVVB); PENNANTPARK INVESTMENT CORP (PNNT); PennantPark Floating Rate Capital Ltd. (PFLA, PFLT); Crescent Private Credit Income Corp (no ticker); MARIMED INC. (MRMD); Monroe Capital Enhanced Corporate Lending Fund (no ticker); Nkarta, Inc. (NKTX); Portman Ridge Finance Corp (BCIC)

## FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI

An FC-BGA substrate is a small, many-layered circuit board under an AI accelerator package that fans the chip's thousands of tiny connections out to the board. It is built layer by layer: ABF insulating film is vacuum-pressed onto a core (vacuum laminator), tiny holes (vias) are burnt through the film with lasers, holes and surfaces are cleaned and copper-plated, circuit patterns are exposed by direct imaging machines and etched, and each layer is checked by automated optical inspection (AOI). This repeats for 10-20 or more layers, so a substrate maker needs many sets of each tool. The tools come from a handful of mostly Japanese, European, US and Israeli suppliers and are low-volume, custom machines. Recent reporting says delivery times rose from about 6 to about 30 months, so substrate capex ordered now yields output in 2028 or later. The reported root cause is a shortage of Japanese precision motors, servo drives and controllers inside the machines. The maker list is mostly from general knowledge (hypothesis); the lead-time claim rests on one Korean outlet relayed by TrendForce and was not confirmed by a primary company document.

- MKS INSTRUMENTS INC (MKSI) 6 hits, also in our research, 10-K filed 2026-02-24 [makes it]
  Checked: PCB laser via drilling systems, plating chemistry and equipment
  > This increase was primarily due to higher chemistry and equipment sales in the electronics market at MSD as well as higher sales of PCB via drilling systems at PSD.
  https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm
- KLA Corporation (Orbotech) (KLAC) [research]
  > Direct imaging (laser DI) and AOI/inspection for PCBs and IC substrates through its PCB and Component Inspection segment (Orbotech).
- Meiki Co., Ltd. (no ticker) [research]
  > Vacuum laminators/presses for PCB and substrates (hypothesis).
- Mitsubishi Electric (6503) [research]
  > CO2 laser via-drilling machines for PCB and substrates (from general knowledge).
- Nova Ltd. (NVMI) [research]
  > Metrology platforms targeted at advanced packaging, TSV, PCB and IC-substrate measurement (adjacent, not core substrate line tools).
- SCHMID Group N.V. (SHMD) [research]
  > Wet-process and plating equipment for high-end PCBs and IC substrates; says embedded-trace (ET) is next-level technology for high-end PCBs and substrates. Files 20-F, small cap, new to engine.
- Screen Holdings; Camtek; C. Uyemura; Han's Laser; Utechzone (no ticker) [research]
  > Plausible makers: Screen (direct imaging), Camtek (inspection, Nasdaq CAMT), Uyemura (plating chemistry, TSE 4966), Han's Laser (China laser drills), Utechzone (Taiwan AOI). All from general knowledge, not verified.
- Ushio Inc (6925) [research]
  > Direct-imaging and exposure systems and UV light sources (hypothesis).

Buyers (they say they purchase it): Borr Drilling Ltd (BORR)

## Precision DUV/UV optics, lasers and light sources for inspection tools

Chip inspection tools (KLA, Lasertec, Onto, Nova and others) find defects a few tens of nanometres across by shining ultraviolet light on a wafer or mask and collecting the scattered or reflected light. The better the light source (short wavelength, stable, low-noise, high power) and the better the lenses (high numerical aperture, low aberration, damage-resistant in UV), the smaller the defect that can be seen. The light sources are mainly 266 nm continuous-wave or pulsed solid-state lasers (infrared laser frequency-quadrupled in nonlinear crystals), 193 nm excimer or solid-state lasers and ~199 nm sources for mask inspection, plus broadband deep-UV lamps. The optics are made from fused silica, calcium fluoride and similar UV-grade glass with ultra-smooth polished and coated surfaces. A small group of laser makers (Coherent, MKS/Spectra-Physics, Hamamatsu, Ushio and a few Japanese, German and Chinese specialists) and optics houses (Zeiss, Nikon, Jenoptik, Excelitas and others) supply it, mostly to the handful of toolmakers. It is hard because UV light degrades crystals and coatings over time, lifetime and noise specs are strict, and each part is designed into a tool and re-qualified if changed. Specific supplier names for individual toolmakers are largely not disclosed in filings.

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [buys it]
  > General Onto Innovation ® is a worldwide leader in the design, development, manufacture and support of metrology and inspection tools for the semiconductor industry, including process control tools that perform optical metrology and inspection on patterned and unpatterned wafers, including macro defect inspection of both 2D and 3D wafer features, wafer substrate and panel substrate lithography systems, and process control analytical software.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- APPLIED MATERIALS INC /DE (AMAT) 2 hits, 10-K filed 2023-12-15 [buys it]
  > Endura and Producer Systems Metrology and Inspection Metrology and inspection tools are used to locate, measure, and analyze defects and features on the wafer during various stages of the fabrication processes.
  https://www.sec.gov/Archives/edgar/data/6951/000000695123000041/amat-20231029.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2024-02-14 [only mentions it]
  > These include choices of resist and their stochastic (randomly variable) effects, reticle absorber materials and the necessary metrology and inspection tools to examine the quality of the printed features on a chip.
  https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm
- Carl Zeiss (Zeiss SMT / Semiconductor Manufacturing Technology) (no ticker) [research]
  > Precision UV optics; listed by the node as a known maker
- Coherent Corp. (COHR) [research]
  > 193 nm excimer lasers and 266 nm DPSS lasers (CW and pulsed, e.g. Azure NX) positioned for wafer and reticle inspection
- Fujian Castech Crystals (002222.SZ) [research]
  > Nonlinear crystals (BBO, LBO) used to frequency-convert lasers to 266 nm (from knowledge; known to engine in optical chain)
- Hamamatsu Photonics (6965.T) [research]
  > Deep-UV lamps and light sources, UV detectors and image sensors for inspection (from knowledge)
- MKS Instruments (Spectra-Physics / Newport) (MKSI) [research]
  > Ultrafast and UV DPSS lasers, precision optics (from my knowledge; not verified in this session)
- Ushio Inc. (6925.T) [research]
  > Deep-UV and excimer lamps, UV light sources (from knowledge)

Buyers (they say they purchase it): PEMBINA PIPELINE CORP (PBA, PBNAF, PBPRF, PMBPF, PMMBF, PPLAF, PPLOF); Boardwalk Pipeline Partners, LP (no ticker); Pheton Holdings Ltd (ITOC); Summit Midstream Corp (SMC); Equitrans Midstream Corp (EQTNP); Infinera Corp (INFN); NATIONAL GRID PLC (NEWEN, NGG, NGGTF, NMKBP, NMKCP, NMPWP); PG&E Corp (PCG, PCG-PX)

## Electron-beam columns, multibeam sources and SEM components

An electron-beam column is the tube-shaped heart of an electron microscope. A tiny emitter (a sharp tungsten tip or a lanthanum-hexaboride crystal) is heated or field-driven to release electrons. Magnetic and electric lenses, deflectors and detectors then focus them into a spot a few nanometres wide that is scanned across a wafer. In chipmaking this does two jobs. Critical-dimension SEMs (CD-SEMs) measure line widths and overlay on patterns far too small for light. E-beam inspection tools find tiny defects, such as a single broken via, that optical tools cannot see. Multibeam systems, like ASML HMI's 25-beam eScan 1100, split one source into many beams so the tool can scan fast enough for production. Columns are made by hand-assembling ultra-high-vacuum parts to sub-micron tolerances and tuning them for months, and the know-how sits inside the few toolmakers. Hitachi High-Tech dominates CD-SEM; ASML (via HMI) leads e-beam inspection. AMAT and KLA run smaller in-house e-beam lines. The ASML 20-F (2026-02-25) calls multibeam mature enough for high-volume manufacturing. For AI chips, e-beam defect finding on N3/N2 logic, EUV DRAM and hybrid-bond pads gets more important as feature sizes shrink. The components inside the columns (emitters, lens-grade magnetic alloys, ceramics, high-vacuum pumps, high-voltage supplies) are poorly documented, and I found no shortage evidence.

- ASML (HMI, Hermes Microvision, Taiwan and Veldhoven) (ASML) [research]
  > Single-beam and multibeam e-beam inspection and metrology tools (eScan, eP5, eScan 1100 with 25 beams) with in-house columns
- Applied Materials (AMAT) [research]
  > eBeam review and inspection (SEMVision, PROVision) with in-house columns, plus CD-SEM (VeritySEM) from process control
- Carl Zeiss (private foundation-owned, Germany) (no ticker) [research]
  > Electron and ion beam microscopes (Sigma, Crossbeam) and multi-SEM, with in-house columns. Also sole optics supplier to ASML.
- Denka Co., Ltd. (4061) [research]
  > Thermionic electron emitters (LaB6 and tungsten) and field-emission sources sold to microscope makers. I did not verify this from a source this session; it is from my knowledge.
- Hitachi High-Tech Corporation (6501) [research]
  > CD-SEMs (CG7300, CS5000, GT2000) and review SEMs with in-house cold-field-emission columns; also general electron microscopes (SU series)
- IMS Nanofabrication (Intel majority-owned, Bain Capital minority; Austria) (no ticker) [research]
  > Multibeam mask writer (512,000-beam class) using a different multibeam optics approach. This is adjacent technology, not wafer inspection.
- JEOL Ltd. (6951) [research]
  > Scanning and transmission electron microscopes, e-beam lithography and mask-writer tools, electron guns and columns. It sells the semiconductor SEM line to R&D, and I found no volume use for wafer fabs.
- KLA Corporation (KLAC) [research]
  > e-beam wafer inspection and review (eSL10, eDR series) with in-house columns, as a niche beside its optical lines
- NuFlare Technology (Toshiba group) (no ticker) [research]
  > Electron-beam mask writers (single and multibeam, MBM-series), a related e-beam column technology. The mask-making side is relevant to the photomasks node.
- Raith GmbH (private, Germany) (no ticker) [research]
  > E-beam lithography and nano-fabrication tools with in-house columns, plus SEM-based tools
- Tescan (private, Czech Republic) (no ticker) [research]
  > SEM, FIB-SEM and analytic microscopes with in-house columns
- Thermo Fisher Scientific (FEI) (TMO) [research]
  > SEM, FIB-SEM and TEM columns and Schottky or cold-field emitters used in fab failure analysis and process development labs. These are not inline fab metrology tools.

## Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain)

Small and mid-cap Taiwanese equipment names overlooked by US investors; the equipment order timeline gates TSMC expansion.

- AMTECH SYSTEMS INC (ASYS) 13 hits, 10-K filed 2025-12-10 [makes it]
  Checked: CMP and wafer cleaning equipment, polishing and grinding consumables for wet processing
  > The primary driver for this acquisition was to add CMP and wafer cleaning equipment to our existing substrate polishing and wet process chemical offerings.
  https://www.sec.gov/Archives/edgar/data/720500/000119312525314147/asys-20250930.htm
- VEECO INSTRUMENTS INC (VECO) 4 hits, 10-Q filed 2026-11-04 [makes it]
  Checked: single wafer wet processing tools
  > Our proven ion beam, laser annealing, lithography, MOCVD, and single wafer wet processing technologies play an integral role in the fabrication and packaging of advanced semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: chemical delivery subsystems for wet-process semiconductor tools
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- NOVA LTD. (NVMI) 3 hits, 20-F filed 2026-02-17 [only mentions it]
  > Additionally, our chemical metrology equipment requires coverage of various elements and sub-systems performing various types of chemical analysis of the process chemicals and semiconductor wet process control – including electrodeposition, wet etch and clean and CMP sectors.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- SCHMID Group N.V. (SHMD, SHMDW) 2 hits, 20-F filed 2024-05-15 [makes it]
  Checked: wet process equipment (horizontal, vertical, single panel) for PCBs and IC substrates
  > Our modular equipment kit includes equipment for processes such as automation, wet processes (horizontal, vertical and single panel) and vacuum processes.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465924062029/shmd-20231231x20f.htm

## HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards)

A single bad die scraps a stack, so each die and stack is tested.

- TRIO-TECH INTERNATIONAL (TRT) 9 hits, 10-Q filed 2026-11-12 [makes it]
  Checked: burn-in systems and burn-in boards
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [buys it]
  > However, we often design and outsource the manufacturing of test interface products such as load boards, probe cards, system level test boards, burn-in boards and required kits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [makes it]
  Checked: package and wafer-level burn-in systems, contactors, burn-in boards and modules
  > Revenue from package level burn-in systems increased by $10.9 million, while revenue from wafer-level burn-in contactors and package level burn-in boards and modules increased by a combined $10.9 million.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm

## Copper foil, plating chemistry and drill/laser consumables

Plating copper wiring in the build-up layers.

- TTM TECHNOLOGIES INC (TTMI) 10 hits, 10-K filed 2026-02-17 [buys it]
  > A core is the basic inner-layer building block material from which PCBs are constructed and consists of a flat sheet of material comprised of glass-reinforced resin with copper foil laminated on either side.
  https://www.sec.gov/Archives/edgar/data/1116942/000119312526051976/ttmi-20251229.htm
- ROGERS CORP (ROG) 6 hits, 10-K filed 2026-02-19 [buys it]
  > Manufacturing and Raw Materials The key raw materials used in our business are as follows: for our AES operating segment, copper, including copper foil, polymer, polytetrafluoroethylene, fiberglass materials, ceramic and brazing paste materials, including silver, and various fillers and flame retardants; and for our EMS operating segment, polyol, isocyanates, polytetrafluoroethylene, ultra-high molecular weight polyethylene materials and silicone materials.
  https://www.sec.gov/Archives/edgar/data/84748/000008474826000007/rog-20251231.htm
- SCHMID Group N.V. (SHMD, SHMDW) 4 hits, 20-F filed 2026-02-13 [supplies inputs or tools]
  Checked: electroplating equipment for substrate/PCB copper wiring
  > In the energy storage field, we focus on technologies related to the structuring of copper foil for current collectors, equipment for fuel cell production, and support for business partners in the vanadium redox flow battery (VRFB) segment for large-scale energy storage applications.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465926014740/shmd-20241231x20f.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 4 hits, 20-F filed 2025-04-25 [only mentions it]
  > Iridium-coated electrodes are important in a wide range of electrochemical processes; production of copper foil for use in batteries is a growth area.
  https://www.sec.gov/Archives/edgar/data/1786909/000178690925000021/sbsw-20241231.htm
- DuPont de Nemours, Inc. (DD) 2 hits, 10-K filed 2025-02-14 [buys it]
  > Key Raw Materials The major commodities, raw materials and supplies for the Electronics & Industrial segment include: p-acetoxystyrene, monomers, pigments and dyes, styrenic block copolymers, copper foil, diglycolamine, hydroxylamine, filler alumina, nickel silver, oxydianiline, palladium, photoactive compounds, polyester and other polymer films, polyethylene resins, polyurethane resins, polyvinyl chloride compounds, pyromellitic dianhydride and silicones.
  https://www.sec.gov/Archives/edgar/data/1666700/000166670025000005/dd-20241231.htm
- XINXU COPPER INDUSTRY TECHNOLOGY Ltd (XXC) 1 hits, 20-F filed 2025-11-18 [buys it]
  > The copper soft connection bars are constructed by stacking multiple layers of copper foil, each ranging from 0.05 to 0.3 mm in thickness.
  https://www.sec.gov/Archives/edgar/data/1875994/000121390025111691/ea0265744-20f_xinxu.htm

Buyers (they say they purchase it): Chilean Cobalt Corp. (COBA)

## Actinic EUV mask-blank and mask inspection tools

Without it blank defects cannot be found at 13.5 nm.

- VEECO INSTRUMENTS INC (VECO) 10 hits, 10-Q filed 2026-08-05 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm

## Ion beam deposition tools for multilayer mirror coating on blanks

Required for expanding Hoya and AGC blank capacity.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [makes it]
  Checked: Ion Beam Deposition (IBD) systems for EUV mask blank multilayer mirror deposition
  > Our proven ion beam, laser annealing, lithography, MOCVD, and single wafer wet processing technologies play an integral role in the fabrication and packaging of advanced semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2025-02-20 [only mentions it]
  > Veeco is a developer and manufacturer of MOCVD, molecular beam epitaxy, ion beam and other advanced semiconductor processes equipment.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192825000023/ipgp-20241231.htm

## High-speed TDI/CMOS image sensors and GPU compute for defect classification

Wafer-per-hour throughput needs fast sensors and image-processing hardware; note competes for GPUs with the AI chain itself.

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [only mentions it]
  > Our products are also used for process control in a number of other specialty device manufacturing markets, including light emitting diodes (“LED”), vertical-cavity surface-emitting lasers (“VCSEL”), micro-electromechanical systems (“MEMS”), CMOS image sensors (“CIS”), silicon and compound semiconductor (SiC and GaN) power devices, analog devices, RF filters, data storage, and certain industrial and scientific applications.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [only mentions it]
  > It offers up to four times higher productivity compared to existing solutions, making it a cost-effective technology to support our customers in 3D integration applications, including advanced packaging, as well as other emerging technologies, such as image sensors, displays and photonics.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26 [only mentions it]
  > These chips are used in power management, data input, such as image sensors, which are often manufactured using mature processing technologies, as well as for memory to support the storage of data, internet streaming and “cloud computing” data analytics.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [only mentions it]
  > Camtek’s systems inspect wafers for the most demanding semiconductor market segments, including Advanced Packaging, Chiplets, HBM, Compound Semiconductors, Memory, CMOS Image Sensors, Power, RF and MEMS, serving the industry’s leading global IDMs, OSATs, and foundries.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [supplies inputs or tools]
  Checked: foundry process for CMOS image sensors (55/28/22nm BSI-CSI)
  > Moreover, we offer 55/28/22nm BSI-CSI for image sensors, 110/55nm BCD for power management circuits, and RF-SOI technologies of 110/90/55/40nm nodes, covering both custom and platform for RF device applications.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30 [supplies inputs or tools]
  Checked: foundry process technology for CMOS image sensors
  > We use standard analog CMOS process technology, as well as specialized specific technologies including CMOS image sensors, non-imaging sensors, micro-electromechanical systems (MEMS), wireless antenna switch Silicon-on-Insulator (SOI), mixed-signal, radio frequency CMOS (RFCMOS), bipolar CMOS (BiCMOS), silicon-germanium BiCMOS (SiGe BiCMOS or SiGe), silicon photonics (SiPho), including silicon and advanced low-loss silicon nitride waveguides, high voltage CMOS, and power management technologies. To better serve our customers, we have developed and are continuously expanding our technology offe...
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Techpoint, Inc. (THPTF) 4 hits, 10-K filed 2025-03-05 [buys it]
  > Automotive HD-TVI Transmitters: Our automotive HD-TVI transmitters are designed to work specifically with current automotive camera processors and image sensors.
  https://www.sec.gov/Archives/edgar/data/1556898/000095017025033305/ck0001556898-20241231.htm
- Aeluma, Inc. (ALMU) 3 hits, 10-K filed 2026-09-16 [only mentions it]
  > Silicon image sensors generally offer low-cost and high-volume manufacturing but have declining sensitivity at longer NIR wavelengths and an absorption cutoff near 1,100 nanometers.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- GoPro, Inc. (GPRO) 3 hits, 10-K/A filed 2026-10-19 [buys it]
  > These solutions include GoPro’s custom designed system-on-chip, which allows our cameras to perform advanced image computation, unparalleled image quality and next-level image stabilization, new image silicon processors, image sensors and lenses, as well as the core algorithms that enable the systems to operate and provide optimal performance and features.
  https://www.sec.gov/Archives/edgar/data/1500435/000150043526000068/gpro-20251231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, 20-F filed 2026-03-27 [makes it]
  Checked: CMOS image sensors (camera-grade, via Himax Imaging)
  > In March 2007, we established Himax Imaging, Inc., which develops and markets CMOS image sensors with an initial focus on camera applications used in cell phones and notebook computers.
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07 [only mentions it]
  > In addition, our products are well-suited for related markets that rely on semiconductor processes and require production-proven manufacturing capability, such as complementary metal-oxide-semiconductor image sensors (“CIS”) and micro-electromechanical systems (“MEMS”).
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 2 hits, 10-K filed 2025-11-20 [only mentions it]
  > Typical applications include complementary metal-oxide semiconductor (“CMOS”) image sensors, surface acoustical wave (“SAW”) filters and high brightness LEDs.
  https://www.sec.gov/Archives/edgar/data/56978/000005697825000081/klic-20251004.htm

Buyers (they say they purchase it): Alarm.com Holdings, Inc. (ALRM); AMBARELLA INC (AMBA); ARM HOLDINGS PLC /UK (ARM); ON SEMICONDUCTOR CORP (ON); Sony Group Corp (SNEJF, SONY); Hesai Group (HSAI, HSIGF)

## Ultra-precise air-bearing wafer stages and vibration isolation

Nanometre positioning at speed.

- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [buys it]
  > asml-20251231 0000937966 2025 FY FALSE TRUE FALSE FALSE FALSE http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsNoncurrent ht...
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm

## Calibration wafers, defect standards and reference materials

Needed to qualify and expand inspection fleets.

No suppliers found.


Buyers (they say they purchase it): BHP Group Ltd (BHP, BHPLF); ALAMOS GOLD INC (AGI); ENDEAVOUR SILVER CORP (EXK); Equinox Gold Corp. (EQX); First Mining Gold Corp. (FFMGF); NEW PACIFIC METALS CORP (NEWP); Osisko Development Corp. (OGG, OGGWZ, OSDVF); SILVERCORP METALS INC (SVM)

## Photo-acid generators, specialty acrylate/hydroxystyrene monomers and polymer resins for resists

The active chemistry that makes a resist work at EUV/ArF; hard-to-replicate synthesis.

No suppliers found.


## Ultra-pure filtration, purification and contamination-free packaging for resists

Needed to reach ppt metal and particle specs.

No suppliers found.


## Semiconductor-grade acids, solvents (PGMEA), hydrogen peroxide, ammonia, HF, TMAH

Cleaning, etch and resist-solvent inputs.

No suppliers found.


## Coater/developer tracks and resist quality metrology

Needed to qualify and tune new resists.

No suppliers found.


## Clean-room polymerisation, blending and filling lines

Capacity expansions (Isesaki, Taiwan, Korea) depend on building these.

No suppliers found.


## Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders

Sets placement accuracy and throughput of bonders

- Tungray Technologies Inc (TRSG) 9 hits, 20-F filed 2026-04-23 [makes it]
  Checked: direct-drive linear motors and control modules
  > We also offer compatible control modules for our linear motors to maximize its performance and precision.
  https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm
- ALLIENT INC (ALNT) 2 hits, 10-K filed 2024-03-05 [makes it]
  Checked: linear motors (ironless and iron core), voice coils
  > Airex combines its patented winding technology with robotic manufacturing to produce linear motors – ironless and iron core, rotary motors, voice coils, wound electromagnetic components and sub-components.
  https://www.sec.gov/Archives/edgar/data/46129/000155837024002487/alnt-20231231x10k.htm

Buyers (they say they purchase it): Hyliion Holdings Corp. (HYLN)

## Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling

Head flatness and temperature uniformity set bond yield

No suppliers found.


## Machine vision, alignment optics and lasers/cameras

Sub-micron alignment

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [supplies inputs or tools]
  Checked: GaAs substrates used for optoelectronic devices (LEDs, sensors, lasers)
  > Semi-conducting GaAs substrates are used to create opto-electronic products, such as light emitting diodes (LEDs) that are used in a wide range of applications, including automotive lighting, horticulture, signage, display, sensors and machine vision.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- NOVANTA INC (NOVT, NOVTU) 14 hits, 10-K filed 2026-02-23 [makes it]
  Checked: camera-based machine vision products and laser light engines
  > Imaging, Identification and RFID Solutions Camera-based machine vision products and solutions used for image analysis within medical devices and advanced industrial applications, RFID technologies via High-Frequency (HF) and Ultra-High Frequency (UHF) readers, writers and antennas for applications such as surgical part tracking and counterfeit detection, and embedded and handheld data collection products for barcode identification. Advanced Motion Control Solutions High-precision, customized subsystems and components, specializing in proprietary precision motion and advanced motion control sol...
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm
- DUOS TECHNOLOGIES GROUP, INC. (DUOT) 11 hits, 10-Q filed 2026-11-16 [makes it]
  Checked: machine vision and AI railcar inspection systems
  > It designed, developed, deployed and supported machine vision and artificial intelligence technologies for the inspection of moving railcars, principally the Railcar Inspection Portal, together with related technology systems and support services, and for much of the Company’s history represented the substantial majority of the Company’s operations, revenues and workforce.
  https://www.sec.gov/Archives/edgar/data/1396536/000107997326001535/duos_10q-093026.htm
- OMNIQ Corp. (OMQS) 11 hits, 10-Q filed 2026-11-24 [makes it]
  Checked: AI machine vision image-processing solutions
  > (July 2021) We use patented and proprietary artificial intelligence (AI) technology to deliver machine vision image processing solutions including data collection, real-time surveillance and monitoring for supply chain management, homeland security, public safety, traffic & parking management, and access control applications.
  https://www.sec.gov/Archives/edgar/data/278165/000149315226053964/form10-q.htm
- Lumentum Holdings Inc. (LITE) 10 hits, 10-Q filed 2025-11-05 [only mentions it]
  > Additionally, we expect 3D-enabled machine vision solutions to expand significantly in industrial applications in the coming years.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828025049073/lite-20250927.htm
- RICHTECH ROBOTICS INC. (RR) 10 hits, 10-K/A filed 2025-03-04 [buys it]
  > Secondary sensors such as RGBD cameras that detect color and depth of images, ultrasonic proximity sensors, and standard AI machine vision that can recognize objects are used in sync to create an in-depth understanding of the robot’s environment.
  https://www.sec.gov/Archives/edgar/data/1963685/000121390025019499/ea0232237-10ka2_richtech.htm
- Tungray Technologies Inc (TRSG) 9 hits, 20-F filed 2026-04-23 [buys it]
  > Our automatic induction welding units are equipped with patented machine vision technologies (2019SR0205465 and 2019SR0208252) to recognize and track metal tubes endings, before sending welding commands to the actuators for welding tip movements and subsequent induction welding.
  https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 8 hits, 10-K filed 2026-09-11 [supplies inputs or tools]
  Checked: precision optics and infrared lenses for machine vision and sensors
  > LightPath products are incorporated into a variety of applications by customers in many industries, including defense products, border security, perimeter security, night vision systems, medical devices, laser aided industrial tools, automotive safety applications, telecommunications, machine vision and sensors, among others.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- CNH Industrial N.V. (CNH) 6 hits, 10-K filed 2026-02-26 [buys it]
  > In 2023, we acquired Augmenta Holding SAS ("Augmenta"), a machine vision company that automates and optimizes farming operations using real-time, multi-spectral sensors and agronomic insights.
  https://www.sec.gov/Archives/edgar/data/1567094/000156709426000006/cnhi-20251231.htm
- NXP Semiconductors N.V. (NXPI) 6 hits, 10-K filed 2026-02-19 [supplies inputs or tools]
  Checked: i.MX application processors aimed at machine vision
  > Our i.MX 8 family is a feature and performance scalable multi-core platform that includes single, dual and quad-core families based on the Arm Cortex architecture for advanced graphics, imaging, machine vision, audio, voice, video, and safety-critical applications.
  https://www.sec.gov/Archives/edgar/data/1413447/000141344726000008/nxpi-20251231.htm
- Optex Systems Holdings Inc (OPXS) 6 hits, 10-K filed 2025-12-17 [only mentions it]
  > There are a wide variety of products in the medical, machine vision, automotive and outdoor recreation fields that can benefit from our capabilities.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315225028071/form10-k.htm
- TELEDYNE TECHNOLOGIES INC (TDY) 6 hits, 10-K filed 2026-02-20 [makes it]
  Checked: digital cameras and visible-spectrum sensors for industrial machine vision
  > Through this segment, we provide visible spectrum sensors and digital cameras for industrial machine vision and automated quality control, as well as for medical, research and scientific applications.
  https://www.sec.gov/Archives/edgar/data/1094285/000109428526000017/tdy-20251228.htm
- ZEBRA TECHNOLOGIES CORP (ZBRA) 6 hits, 10-K filed 2026-02-12 [makes it]
  Checked: machine vision solutions
  > We also provide 4 Table of Contents machine vision and self-serve touchscreen solutions; a full range of services, including maintenance, technical support, repair, managed and professional services; as well as cloud-based software subscriptions.
  https://www.sec.gov/Archives/edgar/data/877212/000162828026007668/zbra-20251231.htm

Buyers (they say they purchase it): COGNEX CORP (CGNX); LATTICE SEMICONDUCTOR CORP (LSCC); Evolution Metals & Technologies Corp. (EMAT); MicroCloud Hologram Inc. (HOLO, HOLOW); ON SEMICONDUCTOR CORP (ON); VISTEON CORP (VC); AMBARELLA INC (AMBA); Ainos, Inc. (AIMD, AIMDW)

## Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology

Required before a hybrid bonder can work

- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [makes it]
  Checked: optical and e-beam wafer metrology and inspection systems
  > Our suite of optical and e-beam wafer metrology and inspection products measure features on the wafers to assess pattern quality which helps control the process window and maximize lithography performance.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [makes it]
  Checked: MicroProf AP wafer metrology tool for 3D packaging
  > MicroProf® AP The FRT MicroProf® AP is a fully automated wafer metrology tool for a wide range of applications at different 3D packaging process steps, e.g.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- NOVA LTD. (NVMI) 2 hits, 20-F filed 2026-02-17 [makes it]
  Checked: wafer metrology tools (including via acquired Sentronics Metrology)
  > In January 2025, we acquired Sentronics Metrology GmbH, a privately held company with headquarters in Mannheim, Germany which is a global provider of wafer metrology tools for the backend semiconductor fabrication.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm

## Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures

Needed for fluxless TCB

No suppliers found.


## Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC

Filler is 60-90% of mass; controls CTE, thermal conductivity and flow; low-alpha purity required.

No suppliers found.


## Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts

Base polymer chemistry of all underfill and mold compounds.

- OLIN Corp (OLN) 15 hits, 10-Q filed 2026-10-30 [makes it]
  Checked: liquid and solid epoxy resins and epoxy precursors
  > The Epoxy segment produces and sells a full range of epoxy materials and precursors, including aromatics (acetone and phenol), allyl chloride, epichlorohydrin, liquid epoxy resins, solid epoxy resins and formulated solutions products such as converted epoxy resins and additives.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm
- WESTLAKE CORP (WLK) 12 hits, 10-K filed 2026-02-26 [makes it]
  Checked: liquid and solid epoxy resins (industrial coatings grade)
  > We are a leading supplier of liquid and solid epoxy resins that are used in a wide variety of industrial coating applications.
  https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm
- Huntsman CORP (HUN) 6 hits, 10-K filed 2026-02-18 [makes it]
  Checked: basic and advanced epoxy resins (electronics among end markets)
  > 8 Table of Contents Raw Materials The principal raw materials we purchase for the manufacture of basic and advanced epoxy resins are epichlorohydrin, bisphenol A, MDA, phenol and aminophenols.
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- Sacks Parente Golf, Inc. (NWTG) 6 hits, 10-K filed 2026-03-31 [buys it]
  > The materials and components that we use, and that are used by our suppliers, involve raw materials, including aluminum, magnesium, stainless steel, carbon steel, synthetic rubbers, thermoplastics, and carbon fiber for the manufacturing of our golf shafts, titanium alloys, and epoxy resins and other materials for the assembly of our golf equipment, can experience significant price fluctuations or shortages.
  https://www.sec.gov/Archives/edgar/data/1934245/000149315226014164/form10-k.htm
- AdvanSix Inc. (ASIX) 3 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: acetone, a feedstock for epoxy resin precursors
  > Major end-uses for acetone are methyl methacrylate, polycarbonate, epoxy resins, ketones and solvents used widely in automotive and construction, as well as agrochemicals.
  https://www.sec.gov/Archives/edgar/data/1673985/000167398526000008/asix-20251231.htm

## Precision film coating, dispersion/milling and molding equipment for NCF and compression molding

Needed to scale film and compression-molding capacity.

- SONO TEK CORP (SOTK) 9 hits, 10-Q filed 2026-10-14 [makes it]
  Checked: ultrasonic thin-film coating systems (precision film coating equipment)
  > We are the world leader in the design and manufacture of ultrasonic coating systems for applying precise, thin film coatings to add functional properties, protect or strengthen surfaces on parts and components for the microelectronics/electronics, alternative energy, medical, industrial and emerging research & development and other markets.
  https://www.sec.gov/Archives/edgar/data/806172/000117152026000305/eps12281_sotk.htm

Buyers (they say they purchase it): EASTMAN KODAK CO (KODK); Forge Nano Holdings, Inc. (NANO, NANOW)

## Temporary bonding adhesives, release layers and glass/silicon carriers

Glue and carrier hold the 30 micron wafer during grinding and must release cleanly by laser or heat; co-qualified with the tool.

No suppliers found.


## Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF)

Consumables set thinning quality and chipping and recur with every wafer.

No suppliers found.


## TSV deep-silicon etch and copper plating/liner/CMP tools

TSV fill and RDL copper plating require specialised etch and plating tools.

- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07 [makes it]
  Checked: Syndion deep silicon etch and electroplating tools for TSV copper fill
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm

Buyers (they say they purchase it): Bionano Genomics, Inc. (BNGO)

## TSV copper electroplating chemistry and precursors

Void-free fill of high-aspect-ratio vias depends on additives.

No suppliers found.


## UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders

Laser debond and laser saws need industrial lasers; grinders need air-bearing spindles (largely in-house at Disco, hypothesis).

- Nuburu, Inc. (BURU, BURUW) 14 hits, 10-Q filed 2026-11-23 [supplies inputs or tools]
  Checked: laser sources and customized laser platforms (via Lyocon acquisition)
  > Lyocon Acquisition On January 15, 2026 (the “Lyocon Closing Date”), the Company consummated the acquisition of all of the ownership interests in Lyocon, an Italian laser-engineering and photonics company specializing in advanced laser sources, precision optical systems and customized laser platforms (the “Lyocon Acquisition”).
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- NOVANTA INC (NOVT, NOVTU) 8 hits, 10-Q filed 2026-11-09 [supplies inputs or tools]
  Checked: laser sources and bearing spindles
  > Automation Enabling Technologies The Automation Enabling Technologies segment designs, manufactures and markets laser beam steering and scanning solutions, laser sources, robotic and precision motion, robotic end-of-arm tooling, and bearing spindles to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526453802/novt-20261002.htm
- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17 [unclear]
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [supplies inputs or tools]
  Checked: ultrafast pulsed laser sources and excimer lasers
  > Our products include CW lasers for microscopy, advanced ultrafast-pulsed laser sources, and high-energy pulsed excimer gas lasers.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [supplies inputs or tools]
  Checked: fiber and solid-state laser sources, including green and UV wavelengths for micro processing
  > Systems In addition to selling laser sources, we also offer a range of integrated and custom-developed laser systems designed to meet specific customer manufacturing requirements.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm

Buyers (they say they purchase it): POET TECHNOLOGIES INC. (POET)

## i-line/KrF steppers and scanners with large-field stitching for interposer wiring

Interposers exceed one reticle field, so exposure must be stitched across fields; this needs mature-node litho tools.

No suppliers found.


## Polyimide/PBO and low-k dielectric films for RDL

Insulate fine copper RDL lines.

No suppliers found.


## Glass-melting furnaces and platinum-rhodium fibre-drawing bushings

Glass is melted and drawn through hundreds of tiny platinum-alloy nozzles to form filaments; bushing and furnace know-how limit yield and ramp speed.

- O-I Glass, Inc. /DE/ (OI) 4 hits, 10-K filed 2026-02-12 [buys it]
  > Factory machinery and equipment is depreciated over periods ranging from 5 to 25 years with the majority of such assets (principally glass-melting furnaces and forming machines) depreciated over 7 to 15 years .
  https://www.sec.gov/Archives/edgar/data/812074/000110465926014319/oi-20251231x10k.htm

## Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines

Weaving 10-30 micron cloth without defects needs specialized looms; Nittobo outsources to Nan Ya and Chien Jung because loom and skilled capacity is short.

No suppliers found.


Buyers (they say they purchase it): Light & Wonder, Inc. (LAWIL, LNWO); Jet.AI Inc. (JTAI); Babcock & Wilcox Enterprises, Inc. (BW, BW-PA)

## Silane coupling agents and sizing chemicals for glass cloth finishing

Treatment lets resin bond to glass; affects drilling and reliability.

No suppliers found.


Buyers (they say they purchase it): DOW INC. (DOW)

## Ultra-fine spherical fused silica filler (sub-micron, surface-treated)

Controls thermal expansion and surface smoothness; without sub-micron monodisperse silica the film cannot support fine copper lines.

No suppliers found.


## Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives

The polymer matrix of the film; determines dielectric loss, glass transition and adhesion.

No suppliers found.


## Precision roll-to-roll coating, drying and lamination lines for dry film

Needed to build any new film capacity; clean-coating lines are slow to build and tune.

- SCI Engineered Materials, Inc. (SCIA) 6 hits, 10-K filed 2026-02-17 [only mentions it]
  > SCI is also involved in supplying target materials to the roll-to-roll coating industry.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm

Buyers (they say they purchase it): EASTMAN KODAK CO (KODK)

## Precision servo motors, drives, linear stages and motion controllers (Japan)

Every laser drill, laminator and imaging stage needs sub-micron positioning; shortage here gates all tool output.

- REGAL REXNORD CORP (RRX) 6 hits, 10-K filed 2026-02-20 [makes it]
  Checked: servo motors, drives, controls, linear actuators
  > Revenue Recognition The Company recognizes revenue from the sale of premium-efficiency electric motors and air moving subsystems, highly engineered industrial power transmission components and subsystems, and a portfolio of discrete automation products that include controls, actuators, drives, and high-precision servo motors.
  https://www.sec.gov/Archives/edgar/data/82811/000008281126000054/rbc-20251231.htm

## CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources

Core energy source for via drilling and direct imaging.

- Nuburu, Inc. (BURU, BURUW) 14 hits, 10-Q filed 2026-11-23 [makes it]
  Checked: blue laser sources; acquired Lyocon laser sources
  > Lyocon Acquisition On January 15, 2026 (the “Lyocon Closing Date”), the Company consummated the acquisition of all of the ownership interests in Lyocon, an Italian laser-engineering and photonics company specializing in advanced laser sources, precision optical systems and customized laser platforms (the “Lyocon Acquisition”).
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- NOVANTA INC (NOVT, NOVTU) 8 hits, 10-Q filed 2026-11-09 [makes it]
  Checked: laser beam steering/galvo scanning solutions and laser sources
  > Automation Enabling Technologies The Automation Enabling Technologies segment designs, manufactures and markets laser beam steering and scanning solutions, laser sources, robotic and precision motion, robotic end-of-arm tooling, and bearing spindles to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526453802/novt-20261002.htm
- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17 [makes it]
  Checked: high-power laser sources, industrial short-pulse and fiber lasers
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- APPLIED ENERGETICS, INC. (AERG, AERGP) 5 hits, 10-Q filed 2024-11-14 [only mentions it]
  > Harrison is an experienced professional in the area of laser sources including design, manufacturing, program management and business development, with an emphasis on semiconductor and solid-state lasers.
  https://www.sec.gov/Archives/edgar/data/879911/000121390024097856/ea0219100-10q_applied.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [makes it]
  Checked: ultrafast pulsed laser sources and excimer (UV) lasers
  > Our products include CW lasers for microscopy, advanced ultrafast-pulsed laser sources, and high-energy pulsed excimer gas lasers.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [makes it]
  Checked: laser sources (fiber lasers) and laser systems
  > Systems In addition to selling laser sources, we also offer a range of integrated and custom-developed laser systems designed to meet specific customer manufacturing requirements.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Innoviz Technologies Ltd. (INVZ) 2 hits, 20-F filed 2026-03-04 [buys it]
  > While ~1550nm systems can send stronger light pulses within eye-safety limits, they generally require more expensive laser sources and indium gallium arsenide (“InGaAs”) detectors (as silicon detectors cannot efficiently detect ~1550nm light), consume more electrical power, generate more heat, and result in larger form factors.
  https://www.sec.gov/Archives/edgar/data/1835654/000117891326000724/zk2634434.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28 [buys it]
  > Our tunable laser sources allow us to write holographic gratings efficiently and with great flexibility while avoiding compromises on the optical function.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): POET TECHNOLOGIES INC. (POET)

## Plating, desmear and etch chemistry and plating-line tanks/rectifiers

Copper fill quality sets yield on microvias.

- Element Solutions Inc (ESI) 24 hits, 10-Q filed 2026-10-22 [makes it]
  Checked: plating and surface-finishing chemistry/functional coatings
  > Our high-performance functional coatings improve resistance to wear and tear, such as chrome plating of shock absorbers for cars, or provide corrosion resistance for appliance parts.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [buys it]
  > Once qualified and in production, defective packages primarily result from one or more of the following: • contaminants in the manufacturing environment; • human error; • equipment malfunction; • changing processes to address environmental requirements; • defective raw materials; or • defective plating services.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- QUAKER CHEMICAL CORP (KWR) 16 hits, 10-Q filed 2026-10-29 [makes it]
  Checked: plating solutions (via Dipsol, Japan)
  > Dipsol is headquartered in Japan and is a leading supplier of surface treatment and plating solutions and services primarily for the automotive and other industrial applications end markets.
  https://www.sec.gov/Archives/edgar/data/81362/000162828026068284/kwr-20260930.htm
- TTM TECHNOLOGIES INC (TTMI) 14 hits, 10-K filed 2026-02-17 [buys it]
  > Through plating and etching processes, we selectively add and remove conductive materials to form horizontal layers of thin circuitry, which are separated by electrical insulating material.
  https://www.sec.gov/Archives/edgar/data/1116942/000119312526051976/ttmi-20251229.htm
- DIODES INC /DEL/ (DIOD) 11 hits, 10-K filed 2026-02-10 [buys it]
  > In addition, our subsidiaries in China lease their manufacturing facilities in Shanghai from, and subcontract a portion of our manufacturing process (metal plating and environmental services) to, Keylink.
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 8 hits, 20-F filed 2026-04-24 [supplies inputs or tools]
  Checked: nickel metal sold to plating product distributors
  > The balance of the nickel product was sold to catalyst producers and plating product distributors.
  https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/sbsw-20251231.htm
- Chemours Co (CC) 7 hits, 10-Q filed 2026-11-05 [only mentions it]
  > In May 2025, the Utilities Board of the City of Foley, Alabama d/b/a Riviera Utilities (“Riviera”) sued the Company, Corteva, DuPont, EID, 3M, Daikin and Vulcan in Alabama state court alleging that the defendants permitted PFAS contaminated waste streams from metal plating and other manufacturing in the area to discharge into plaintiffs’ water supply.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [buys it]
  > The manufacturing process includes a complex interconnection system-level design process; a front-end process, which may include wire bonding, photolithography, plating and metallurgical processes, dry and electro-deposition, and pick and place assembly; and a back-end process, which includes general assembly and test.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- HAWKINS INC (HWKN) 6 hits, 10-K filed 2026-05-13 [supplies inputs or tools]
  Checked: industrial chemicals sold to plating and surface-finishing customers
  > Our Industrial Solutions Group specializes in providing industrial chemicals, products and services to industries such as industrial manufacturing, chemical processing, electronics, energy, plating, and surface finishing.
  https://www.sec.gov/Archives/edgar/data/46250/000004625026000018/hwkn-20260329.htm

Buyers (they say they purchase it): Aqua Metals, Inc. (AQMS); BAIYU Holdings, Inc. (BYU); AMERICAN BATTERY TECHNOLOGY Co (ABAT); First Watch Restaurant Group, Inc. (FWRG); QuantumScape Corp (QS); MASTERBEEF GROUP (MB); THC Therapeutics, Inc. (no ticker); CCH Holdings Ltd (CCHH, FDVS)

## Picometre-class interferometers and surface metrology

Cannot polish what cannot be measured; paces mirror throughput.

- CAMTEK LTD (CAMT) 4 hits, 20-F filed 2025-03-19 [only mentions it]
  > Developed technology acquired primarily consists of existing technology related to hybrid 3D surface metrology measurement equipment.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891325000945/zk2532834.htm
- FORMFACTOR INC (FORM) 2 hits, 10-K filed 2024-02-23 [only mentions it]
  > Until the sale of FRT in November 2023, we offered surface metrology systems for various applications including the development, production and quality control of semiconductor products.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939924000007/form-20231230.htm

## Ion beam figuring and multilayer deposition systems for mirrors

Final figure correction and Mo/Si coating of mirrors.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [unclear]
  > Our proven ion beam, laser annealing, lithography, MOCVD, and single wafer wet processing technologies play an integral role in the fabrication and packaging of advanced semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2025-02-20 [only mentions it]
  > Veeco is a developer and manufacturer of MOCVD, molecular beam epitaxy, ion beam and other advanced semiconductor processes equipment.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192825000023/ipgp-20241231.htm

## High-power pulsed CO2 drive laser and amplifier chain

Delivers the energy that turns tin droplets into EUV-emitting plasma.

No suppliers found.


## EUV collector: multilayer-coated large ellipsoidal mirror

Gathers EUV light from the plasma; its reflectivity and lifetime set usable power and uptime.

No suppliers found.


## CO2 laser optics: diamond/ZnSe windows, mirrors, lenses

Transmit and steer tens of kW of 10.6 micron laser light into the vessel.

- NOVANTA INC (NOVT, NOVTU) 5 hits, 10-Q filed 2024-11-05 [unclear]
  > NOTES TO CONSOLIDATED FINANCIAL STATEMENTS AS OF SEPTEMBER 27, 2024 (Unaudited) Precision Medicine and Manufacturing The Precision Medicine and Manufacturing segment designs, manufactures and markets photonics-based solutions, including laser scanning, laser beam delivery, CO2 laser, solid state laser, ultrafast laser, and optical light engine products to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000095017024121113/novt-20240927.htm

## Tin droplet generator and high-purity tin

Produces the fuel droplets.

- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [unclear]
  > These CO 2 lasers and beam delivery systems leverage our broad portfolio of CO 2 laser optics, CdTe modulators, and high-power damage-resistant polycrystalline CVD diamond windows to route the powerful laser beam to a tin droplet from which EUV light will emanate.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm

## Multilayer (Mo/Si) deposition and metrology tools for collector mirrors

Needed to expand collector production.

No suppliers found.


## EUV actinic mask and blank inspection tools

Qualifying defect-free blanks and masks needs EUV-wavelength inspection.

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [only mentions it]
  > General Onto Innovation ® is a worldwide leader in the design, development, manufacture and support of metrology and inspection tools for the semiconductor industry, including process control tools that perform optical metrology and inspection on patterned and unpatterned wafers, including macro defect inspection of both 2D and 3D wafer features, wafer substrate and panel substrate lithography systems, and process control analytical software.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- APPLIED MATERIALS INC /DE (AMAT) 2 hits, 10-K filed 2023-12-15 [only mentions it]
  > Endura and Producer Systems Metrology and Inspection Metrology and inspection tools are used to locate, measure, and analyze defects and features on the wafer during various stages of the fabrication processes.
  https://www.sec.gov/Archives/edgar/data/6951/000000695123000041/amat-20231029.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2024-02-14 [only mentions it]
  > These include choices of resist and their stochastic (randomly variable) effects, reticle absorber materials and the necessary metrology and inspection tools to examine the quality of the printed features on a chip.
  https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm

Buyers (they say they purchase it): PEMBINA PIPELINE CORP (PBA, PBNAF, PBPRF, PMBPF, PMMBF, PPLAF, PPLOF); Boardwalk Pipeline Partners, LP (no ticker); Pheton Holdings Ltd (ITOC); Summit Midstream Corp (SMC); Equitrans Midstream Corp (EQTNP); Infinera Corp (INFN); NATIONAL GRID PLC (NEWEN, NGG, NGGTF, NMKBP, NMKCP, NMPWP); PG&E Corp (PCG, PCG-PX)

## Carbon nanotube and polysilicon pellicle membranes and frames

Pellicle membrane is the critical element.

- CABOT CORP (CBT) 6 hits, 10-K filed 2026-11-20 [supplies inputs or tools]
  Checked: carbon nanotubes (sold as battery conductive additives); a possible CNT feedstock
  > Our conductive additives consist of conductive carbons, carbon nanotubes and carbon nano structures, and blends of these materials, each of which offers different levels of conductivity and formulation flexibility for battery manufacturers to address performance (energy density, cycle life, fast charging), cost and safety.
  https://www.sec.gov/Archives/edgar/data/16040/000119312526469897/cbt-20260930.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [supplies inputs or tools]
  Checked: CVD systems and gas delivery equipment for carbon nanotube growth
  > EV Battery Materials / Energy Storage We have experienced interest and demand for nanotechnology materials including carbon nanotubes (CNTs), graphene and silicon nanowires (Si-NWs) to support the development and manufacturing for battery materials used in electric vehicles.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Huntsman CORP (HUN) 6 hits, 10-K filed 2026-02-18 [supplies inputs or tools]
  Checked: carbon nanotube materials (aerospace CNT technologies)
  > hun20251231_10k.htm 0001307954 false --12-31 FY 2024 true true true false true true false false false false true true 8 8 281 233 0.01 0.01 1,200,000,000 1,200,000,000 263,229,465 262,751,907 172,622,337 172,144,779 90,607,128 90,607,128 0.95 1 0.8375 8 8 281 233 2,728 2,728 2,728 2,728 3 3 3 0 9 49 49 30 30 50 50 50 50 http://fasb.org/us-gaap/2025#AccountsPayableCurrent 1 1 40 40 http://www.huntsman.com/20251231#RestructuringSettlementAndImpairmentProvisionsCredits 750 744 400 398 350 346 December 31, 2028 0.85 July 31, 2027 1.45 118 59 3 316 315 0 0 2 0 1 1 2024 2025 2015 2016 2017 2018 2019...
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- Solidion Technology Inc. (STI) 2 hits, 10-K filed 2026-04-15 [only mentions it]
  > Army provided the third grant (the “Third Grant”) to develop an advanced fiber-based electronic battery system built on a coaxial carbon nanotube (“CNT”) yarn architecture.
  https://www.sec.gov/Archives/edgar/data/1881551/000121390026044126/ea0276988-10k_solidion.htm

## Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion

Crystals convert infrared to UV; their lifetime and size limit laser power and lifetime.

- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [unclear]
  > iivi-20240630 FALSE 2024 FY 0000820318 http://fasb.org/us-gaap/2024#AccountingStandardsUpdate202006Member http://fasb.org/us-gaap/2024#CostsAndExpenses http://fasb.org/us-gaap/2024#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2024#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2024#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpen...
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm

## UV-grade fused silica and calcium fluoride optical blanks

Optics must transmit DUV with low absorption and stay damage-free; links to fused-silica-ule-substrates in this chain.

- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [makes it]
  Checked: customized synthetic fused silica glass products and optics
  > We also design and fabricate application-specific crystals, lenses, prisms, mirrors, laser components, and substrates (collectively referred to as “customized optics”) and other custom and standard borosilicate, clear fused quartz, and synthetic fused silica glass products (collectively referred to as “customized glass”).
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [makes it]
  Checked: HPFS fused silica and ULE glass for semiconductor optics
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Mirion Technologies, Inc. (MIR) 4 hits, 10-K filed 2026-02-19 [buys it]
  > The key non-metal materials used in our manufacturing processes include amorphous and crystalline scintillator materials, ceramics, epoxies, silicon and fused silica, polyethylene, polyurethane and injection molded plastic parts and components such as lenses, monitors, sensors, dosimeters, electronic boards, detectors and cables.
  https://www.sec.gov/Archives/edgar/data/1809987/000162828026009869/mir-20251231.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08 [only mentions it]
  > Its services process multiple materials including silicon, silicon carbide, silicon germanium, fused silica, quartz, alumina, ceramics, MEMS, optical filers and components, gallium nitride and PZT.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [buys it]
  > Planar, prismatic, and spherical components are fabricated from glass and synthetic crystals, including fused silica, germanium, quartz, silicon, zinc selenide, zinc sulfide, and other optical glasses.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): 3M CO (MMM)

## Low-damage UV optical coatings and precision polishing services

Coating and polishing quality determine UV throughput and lifetime.

- PRECISION OPTICS CORPORATION, INC. (POCI) 24 hits, 10-Q filed 2026-11-16 [makes it]
  Checked: thin film optical coatings (in-house coating department)
  > Products often include thin film optical coatings applied using our in-house coating department.
  https://www.sec.gov/Archives/edgar/data/867840/000168316826008853/poci_i10q-093026.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [supplies inputs or tools]
  Checked: ion beam/thin-film deposition equipment used to make optical coatings
  > ​ Scientific & Other ​ Scientific & Other refers to advanced materials research and a range of manufacturing applications including optical coatings (laser mirrors, optical filters, and anti-reflective coatings).
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- SCI Engineered Materials, Inc. (SCIA) 11 hits, 10-K filed 2026-02-17 [supplies inputs or tools]
  Checked: PVD sputtering targets used to deposit optical coatings
  > We are focused on markets within the PVD industry including Aerospace, Automotive, Defense , Glass, Optical Coatings, and Solar.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [makes it]
  Checked: optical coatings and optical fabrication of components
  > 6 Table of Contents Along those lines, we continue to focus on developing, acquiring and licensing new, innovative capabilities and technologies in all of our engineering and manufacturing groups, including systems design and testing, optical fabrication of components, material production, optical coatings, and electro mechanical design and production such as the following: ● Infrared Imaging Technologies.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- Enpro Inc. (NPO) 4 hits, 10-K filed 2025-02-21 [makes it]
  Checked: optical coatings via subsidiary Alluxa
  > The optical coatings market is highly fragmented, with numerous small competitors to Alluxa.
  https://www.sec.gov/Archives/edgar/data/1164863/000116486325000009/npo-20241231.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [makes it]
  Checked: optical coatings on its optics, UV to far-infrared
  > Optical coatings also provide the desired spectral characteristics, ranging from the ultraviolet to the far-infrared.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- IDEX CORP /DE/ (IEX) 2 hits, 10-K filed 2026-02-19 [makes it]
  Checked: complex optical coatings and optical assemblies (Advanced Thin Films, CVI, Iridian)
  > The IDEX 3 Table of Contents Optical Technologies businesses of Advanced Thin Films, CVI Laser Optics, CVI Infrared Optics, Iridian Spectral Technologies and Micro-LAM (acquired in July 2025) specialize in precision substrate forming, complex optical coatings and optical assemblies.
  https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [makes it]
  Checked: precision custom optics and thin film optical coatings
  > It develops, manufactures, and delivers precision custom optics and thin film optical coatings.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm
- VIAVI SOLUTIONS INC. (VIAV) 2 hits, 10-K filed 2026-08-13 [only mentions it]
  > Competition OSP competitors include providers of anti-counterfeiting technologies such as Giesecke & Devrient and Crane NXT; special-effect pigments such as GNMI Group and FYOTEC; optical coatings companies such as Materion, Zhejiang Crystal-Optech Co Ltd.
  https://www.sec.gov/Archives/edgar/data/912093/000162828026056765/viav-20260627.htm

## Pump lasers and diodes for DPSS UV lasers

Source of the 1064/532 nm light converted to UV.

- Nuburu, Inc. (BURU, BURUW) 8 hits, 10-K/A filed 2024-11-08 [only mentions it]
  > However, the lamp pump lasers still had poor absorption in materials such as aluminum and copper given the IR wavelength of these lasers.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [makes it]
  Checked: GaAs pump lasers and InP Raman pumps (telecom pump lasers, not UV)
  > • VCSELs, EELs, pump lasers, and other components, optics and ICs for datacenter and communication applications.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Lumentum Holdings Inc. (LITE) 4 hits, 10-K filed 2026-08-17 [makes it]
  Checked: diode lasers used as pump sources and pump lasers for optical amplifiers (IR, not UV)
  > Our portfolio also includes pump lasers for optical amplifiers and passive components such as switches, attenuators, and wavelength-division multiplexing (WDM) systems.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm

## Electron emitters (Schottky ZrO/W, LaB6, cold-field tungsten tips)

The emitter is the electron source and sets beam brightness and stability, so it drives resolution and throughput. Also needed for multibeam gun arrays.

No suppliers found.


## Multi-aperture arrays, MEMS beam-splitter and blanker chips for multibeam

These make the 9 to 25+ parallel beams (HMI) or hundreds of thousands of beams (mask writers), and they are the main technology barrier to multibeam.

No suppliers found.


## Ultra-high-vacuum pumps, ion/getter pumps and kV high-voltage supplies

The column must run at 1e-7 to 1e-9 Pa, and the beam needs stable kV supplies, or the image drifts.

- AGILENT TECHNOLOGIES, INC. (A) 3 hits, 10-K filed 2025-12-22 [makes it]
  Checked: ultra-high vacuum pumps incl. ion getter pumps
  https://www.sec.gov/Archives/edgar/data/1090872/000109087225000087/a-20251031.htm

## Electron detectors, scintillators, PMTs and high-speed cameras

Detectors capture secondary electrons and set signal-to-noise and speed for inspection throughput.

No suppliers found.


## Vibration-isolated precision stages, wafer handlers and active isolation

Without nanometre-stable stages the column cannot map wafers fast.

No suppliers found.


## Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination)

Feedstock that sets crucible inner-layer purity.

No suppliers found.


## Synthetic silica (SiCl4 / sol-gel) for crucible inner layers

Potential way around the natural-sand bottleneck.

No suppliers found.


## Arc-fusion crucible moulding furnaces and graphite moulds/electrodes

Needed to expand crucible output.

No suppliers found.


## HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting)

Required to turn crude quartz into 4N8+ sand.

No suppliers found.


## Compact 13.5 nm EUV plasma light sources for metrology (e.g. Energetiq, Hamamatsu)

No suppliers found.


## Multilayer EUV mirrors and Schwarzschild-type imaging optics

- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16 [not checked yet] [weak match]
  > iivi-20240630 FALSE 2024 FY 0000820318 http://fasb.org/us-gaap/2024#AccountingStandardsUpdate202006Member http://fasb.org/us-gaap/2024#CostsAndExpenses http://fasb.org/us-gaap/2024#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2024#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2024#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpen...
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [not checked yet]
  > As original equipment manufacturers (OEM) demand waned for such crystals the Company transitioned to a vertically integrated photonics manufacturer focused in three main categories: Ultraviolet (UV) to Infrared (IR) Optical Components, X-ray Imaging Optics, and Metal Substrate Optics.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 2 hits, 10-Q filed 2024-05-09 [not checked yet]
  > Our capabilities include precision molded optics, thermal imaging optics, custom designed optics, and the design and manufacturing of optical assemblies and subsystems.
  https://www.sec.gov/Archives/edgar/data/889971/000165495424005881/lpth_10q.htm

## CMP polishing tools with integrated post-CMP clean

Duopoly-like market (Applied, Ebara) with Chinese entrants; needed to add hybrid-bond prep capacity.

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [not checked yet] [weak match]
  > Our offerings include: • CMP slurries for polishing semiconductor materials, including tungsten, dielectric materials, copper, tantalum (commonly referred to as “barrier”), molybdenum, aluminum, silicon carbide (“SiC”) and gallium nitride (“GaN”); • CMP polishing pads used with slurries across a range of polishing tools, wafers, technology nodes and applications, including tungsten, copper, and dielectrics; • Formulated cleaning chemistries that remove residues from wafer surfaces after the CMP process; 2 Table of Contents • Filtration and purification solutions that remove select particles an...
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- AMTECH SYSTEMS INC (ASYS) 3 hits, 10-K filed 2026-12-09 [not checked yet]
  > The Entrepix Entegrity Head Tester evaluates CMP polishing-head zones for leakage, cross talk, and performance.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- Qnity Electronics, Inc. (Q) 1 hits, 10-K filed 2026-02-26 [not checked yet]
  > Our advanced formulations enable effective CMP polishing, wafer cleaning, surface preparation, cleaning and selective etching.
  https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm

## Plasma activation and surface-clean modules for wafer bonding

Activation sets bond energy; mostly built into bonder platforms.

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

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); Cavitation Technologies, Inc. (CVAT); INTEL CORP (INTC); Infinera Corp (INFN)

## Broad-beam ion sources, grids and power supplies for IBD

Core of the tool; believed made in-house by Veeco (hypothesis)

- INTEVAC INC (IVAC) 2 hits, 10-K filed 2025-02-14 [not checked yet]
  > Other competitors are Kaufmann and Robinson, Inc., who are known for their technical expertise on ion sources, radio frequency (RF) discharges, and power supplies, and Techleader Tooling, Inc.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525027255/d847873d10k.htm

## High-purity Mo, Si and Ru sputtering targets

Consumed by IBD; suppliers unverified (hypothesis)

- SCI Engineered Materials, Inc. (SCIA) 6 hits, 10-K filed 2026-02-17 [not checked yet]
  > Over the years we expanded our product line by adding other High T c Powders, sintered shapes, single crystal substrates, and non-superconducting sputtering targets.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm
- Solstice Advanced Materials Inc. (SOLS) 6 hits, 10-Q filed 2026-11-04 [not checked yet]
  > ESM products include, among others, sputtering targets, lightweight high-strength fibers and high-purity life science solutions.
  https://www.sec.gov/Archives/edgar/data/2064953/000206495326000100/sols-20260930.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [not checked yet]
  > Raw Materials Our manufacturing processes use many raw materials, primarily silicon wafers, chemicals, gases and various types of precious sputtering targets.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- SkyWater Technology, Inc (SKYT) 3 hits, 10-K filed 2026-03-11 [not checked yet]
  > (metal sputtering targets) 12 • JX Metals USA, Inc.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm

## UHV pumps and cleanroom blank-handling robots

Standard tool subsystems (hypothesis)

No suppliers found.


## Bright 13.5 nm plasma light source for inspection (e.g. Lasertec URASHIMA; Energetiq/Hamamatsu class)

Source brightness sets inspection speed.

No suppliers found.


## EUV multilayer mirrors and EUV-sensitive back-thinned CCD/TDI cameras

Image quality and throughput.

- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Our IBD technology is a key enabler of 26 Table of Contents the multilayer mirrors used in EUV mask blanks, and our product roadmap is well positioned to support evolving High-NA requirements and the industry’s development of larger-format masks.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm

## Ultra-high-vacuum chambers, nanometre stages and EUV-compatible mask handling

Needed to build more tools.

No suppliers found.


## Kilowatt RF generators for CO2 gas discharge excitation

Each amplifier stage is RF excited; suppliers unverified (TRUMPF Huettinger is in-house, hypothesis).

No suppliers found.


## Precision alignment, optical coating and vacuum/gas-flow assembly equipment for high-power laser build

Needed to scale TRUMPF output; makers not identified.

- Nuburu, Inc. (BURU, BURUW) 8 hits, 10-K/A filed 2024-11-08 [not checked yet]
  > The need to maintain precision alignment typically represents a challenge for optical systems intended for use in production environments, but we have developed proprietary active and automated alignment technology that solves this challenge and streamlines laser assembly and leads to robust and reliable performance in the field.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- BENCHMARK ELECTRONICS INC (BHE) 2 hits, 10-K filed 2026-02-24 [not checked yet] [weak match]
  > 10-K true 0000863436 false FY http://fasb.org/us-gaap/2025#UsefulLifeShorterOfTermOfLeaseOrAssetUtilityMember http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2025#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent 0 http://fasb.org/srt/2025...
  https://www.sec.gov/Archives/edgar/data/863436/000119312526064849/bhe-20251231.htm
- PRECISION OPTICS CORPORATION, INC. (POCI) 2 hits, 10-K filed 2026-09-28 [not checked yet]
  > Optical Communication Terminals used in emerging satellite constellations require compact, lightweight and high-performance optical assemblies, creating a strong fit with our Microprecision™ optics, opto-mechanical design, precision alignment and scalable manufacturing capabilities.
  https://www.sec.gov/Archives/edgar/data/867840/000168316826007462/poci_i10k-063026.htm
- RxSight, Inc. (RXST) 2 hits, 10-K filed 2025-02-25 [not checked yet]
  > The optics are bonded into their mounts using epoxies, which are then oven cured, assembled into the main optical housing and optimized on a proprietary precision alignment station.
  https://www.sec.gov/Archives/edgar/data/1111485/000095017025026681/rxst-20241231.htm

## Collector substrate (large cooled mirror body, material not confirmed)

The substrate must be polished, cooled and withstand kilowatt-level heat loads; supplier unconfirmed.

- Amprius Technologies, Inc. (AMPX, AMPX-WT) 3 hits, 10-K filed 2025-03-20 [not checked yet]
  > The dominant raw materials for our silicon anode include silane gas, which is used in making the silicon anodes, and nickel foil, which is used for the anode current collector substrate.
  https://www.sec.gov/Archives/edgar/data/1899287/000189928725000012/ampx-20241231.htm

## Glass furnace refractories and furnace engineering (e.g. Saint-Gobain, AGC Ceramics)

- 5E Advanced Materials, Inc. (FEAM, FEAV) 1 hits, 10-Q filed 2026-02-17 [not checked yet]
  > During October 2025, we shipped an additional 20 tons of boric acid produced from our SSF to a potential customer for a large-scale specialty glass trial, and during December of 2025 we were notified that the boric acid had been dispatched into the glass furnace.
  https://www.sec.gov/Archives/edgar/data/1888654/000119312526054543/feam-20251231.htm
- GENESIS ENERGY LP (GEL) 1 hits, 10-K filed 2024-02-23 [not checked yet]
  > Soda ash is highly valued by manufacturers of flat and container glass because it lowers the temperature of the batch in a glass furnace.
  https://www.sec.gov/Archives/edgar/data/1022321/000102232124000018/gel-20231231.htm

## Neodymium-iron-boron permanent magnets for servo motors

Motor magnet tracks

- 5E Advanced Materials, Inc. (FEAM, FEAV) 2 hits, 10-Q filed 2026-05-12 [not checked yet]
  > Highlights for the Three Months Ended March 31, 2026 Operational Highlights Ferroboron Supply Chain Initiative We are advancing research and development to produce ferroboron, an iron-boron alloy used in specialty steel and as a boron source in neodymium-iron-boron permanent magnet manufacturing.
  https://www.sec.gov/Archives/edgar/data/1888654/000119312526219331/feam-20260331.htm
- MP Materials Corp. / DE (MP) 2 hits, 10-K filed 2026-02-26 [not checked yet]
  > SEC 2025 Technical Report Summary Update– Mountain Pass Mine Page 50 In 1989, Old Molycorp began production of dysprosium oxide and increased its output of neodymium to satisfy the demand created by the growing neodymium-iron-boron permanent magnet industry.
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mpmcexhibit961123125.htm
- USA Rare Earth, Inc. (USAR) 2 hits, 10-Q filed 2026-05-14 [not checked yet]
  > Commissioning of Phase 1a should enable us to begin fulfilling customer orders for sintered neodymium-iron-boron permanent magnets in the second quarter of 2026.
  https://www.sec.gov/Archives/edgar/data/1970622/000197062226000038/usar-20260331.htm

## High-resolution optical/magnetic encoders and resolvers

No suppliers found.


## IGBT/SiC power modules and microcontrollers for servo drives

- AMTECH SYSTEMS INC (ASYS) 9 hits, 10-K filed 2024-12-12 [not checked yet]
  > In the Semiconductor Fabrication Solutions segment, processing of SiC substrates is directly tied to the production of power modules used in electric vehicles and in other green technology applications such as wind and solar power.
  https://www.sec.gov/Archives/edgar/data/720500/000095017024135825/asys-20240930.htm
- Ballard Power Systems Inc. (BLDP) 8 hits, 40-F filed 2026-03-12 [not checked yet]
  > The Weichai-Ballard JV’s business is to manufacture Ballard’s FCgen ® -LCS fuel cell bipolar plates, stacks and power modules for bus, commercial truck and forklift applications with certain exclusive rights in China.
  https://www.sec.gov/Archives/edgar/data/1453015/000162828026017045/ballard993123125annualinfo.htm
- Eaton Corp plc (ETN) 8 hits, 10-K filed 2026-02-26 [not checked yet]
  > Acquisition of a 49 % stake in NordicEPOD AS On May 31, 2024, Eaton acquired a 49 percent stake in NordicEPOD AS, which designs and assembles standardized power modules for data centers in the Nordic region.
  https://www.sec.gov/Archives/edgar/data/1551182/000155118226000007/etn-20251231.htm
- Nikola Corp (NKLA) 7 hits, 10-K filed 2025-10-09 [not checked yet] [weak match]
  > nkla-20241231 0001731289 2024 FY false 0.03333 0.03333 0.03333 0.03333 1 1 1 http://fasb.org/us-gaap/2024#AssetImpairmentCharges 1 1 http://fasb.org/us-gaap/2024#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2024#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2024#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-ga...
  https://www.sec.gov/Archives/edgar/data/1731289/000173128925000065/nkla-20241231.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 6 hits, 10-K filed 2026-08-27 [not checked yet]
  > We also developed new technologies and products designed to penetrate into markets beyond our MOSFET computing base, including the consumer, communications and industrial markets, Insulated Gate Bipolar Transistors, or IGBTs and integrated power modules for the home appliance market, as well as power integrated circuits (“ICs”) for personal computing (“PC”), advanced computing and gaming applications.
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026059261/aosl-20260630.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- HEICO CORP (HEI, HEI-A) 6 hits, 10-K filed 2025-12-22 [not checked yet] [weak match]
  > hei-20251031 0000046619 false FY 2025 http://fasb.org/us-gaap/2025#StraightLineDepreciationMethodMember http://www.heico.com/20251031#ElectronicTechnologiesGroupMember http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense 1 year, 1 day 1 1 year, 1 day http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabil...
  https://www.sec.gov/Archives/edgar/data/46619/000004661925000082/hei-20251031.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26 [not checked yet]
  > We combine a full range of packaging options with innovative die bonding technologies, utilizing both 36 silicon and wide bandgap materials Our portfolio includes silicon MOSFETs, SiC MOSFETs, IGBTs, thyristors, rectifiers, and power modules as well as a wide range of power bipolar transistors.
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- VICOR CORP (VICR) 6 hits, 10-K filed 2026-03-02 [not checked yet]
  > We believe our Advanced Products generally compete with power modules and power ICs developed and manufactured by IDMs and other fabless vendors of power semiconductors.
  https://www.sec.gov/Archives/edgar/data/751978/000119312526085102/vicr-20251231.htm
- VISHAY INTERTECHNOLOGY INC (VSH) 6 hits, 10-K filed 2026-02-13 [not checked yet]
  > The products that comprise our Diodes business represent our broadest product line and include rectifiers, small signal diodes, protection diodes, thyristors/SCRs and power modules.
  https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm
- WOLFSPEED, INC. (WOLF) 6 hits, 10-K filed 2026-08-20 [not checked yet]
  > Power Devices Our power device products consist of silicon carbide Schottky diodes, metal oxide semiconductor field effect transistors ("MOSFETs") and power modules.
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm
- Wallbox N.V. (WBX) 6 hits, 20-F filed 2026-04-09 [not checked yet]
  > Supernova offers an internal design, with six independent power modules, makes it reliable, light and easy to install and service.
  https://www.sec.gov/Archives/edgar/data/1866501/000119312526149722/wbx-20251231.htm
- POWER INTEGRATIONS INC (POWI) 5 hits, 10-K filed 2026-02-06 [not checked yet]
  > Our motor-driver ICs compete with power modules from such companies as ON Semiconductor, Infineon, STMicroelectronics, Mitsubishi and Sanken as well as discrete designs from a wide range of other suppliers.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- Ads-Tec Energy Public Ltd Co (ADSE, ADSEW) 4 hits, 20-F filed 2025-05-12 [not checked yet]
  > Raw Materials and Suppliers ADSE sources primarily in European Union and Asia a number of key raw materials, parts and supplies for the assembly of its products including but not limited to semiconductors, power modules, battery cells, HVAC components, mechanical systems, electrical components, and electronic components, such as conductors, switches, fuses and DC-meters.
  https://www.sec.gov/Archives/edgar/data/1879248/000121390025041631/ea0239649-20f_adstec.htm
- Capstone Green Energy Holdings, Inc. (CEPL) 4 hits, 10-K filed 2025-06-27 [not checked yet]
  > By packaging the C200 microturbine power modules into single enclosures which are available in multiple sizes and are built in similar dimensions to a standard shipping container, we have created an upgradable family of microturbine offerings from 400 kW up to 1000 kW, or 1 MW, in a compact footprint engineered to function as a single source of power.
  https://www.sec.gov/Archives/edgar/data/1009759/000155837025008930/cgeh-20250331x10k.htm

Buyers (they say they purchase it): Ideal Power Inc. (IPWR); Enphase Energy, Inc. (ENPH); Venus Concept Inc. (VERO); GPODS, INC. (GPOD); ON SEMICONDUCTOR CORP (ON)

## Stator winding and magnet-assembly machinery

- Lucid Group, Inc. (LCID) 3 hits, 10-K filed 2026-02-24 [not checked yet]
  > The motor also features an innovative patented cooling system that more effectively removes heat from the stator winding, reducing losses and boosting efficiency.
  https://www.sec.gov/Archives/edgar/data/1811210/000162828026011053/lcid-20251231.htm
- CENTRAL PUERTO S.A. (CEPU) 2 hits, 20-F filed 2026-04-22 [not checked yet]
  > Cogeneration Units TG26 experienced a stator winding damage.
  https://www.sec.gov/Archives/edgar/data/1717161/000129281426002446/cepuform20f_2025.htm

## Diamond grinding wheels, back-grind tapes

Grinders consume these

No suppliers found.


## Laser sources and air-bearing stages for debond and grinding

Inputs to laser debond tools

- Nuburu, Inc. (BURU, BURUW) 14 hits, 10-Q filed 2026-11-23 [not checked yet]
  > Lyocon Acquisition On January 15, 2026 (the “Lyocon Closing Date”), the Company consummated the acquisition of all of the ownership interests in Lyocon, an Italian laser-engineering and photonics company specializing in advanced laser sources, precision optical systems and customized laser platforms (the “Lyocon Acquisition”).
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- NOVANTA INC (NOVT, NOVTU) 8 hits, 10-Q filed 2026-11-09 [not checked yet]
  > Automation Enabling Technologies The Automation Enabling Technologies segment designs, manufactures and markets laser beam steering and scanning solutions, laser sources, robotic and precision motion, robotic end-of-arm tooling, and bearing spindles to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526453802/novt-20261002.htm
- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17 [not checked yet]
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- APPLIED ENERGETICS, INC. (AERG, AERGP) 5 hits, 10-Q filed 2024-11-14 [not checked yet]
  > Harrison is an experienced professional in the area of laser sources including design, manufacturing, program management and business development, with an emphasis on semiconductor and solid-state lasers.
  https://www.sec.gov/Archives/edgar/data/879911/000121390024097856/ea0219100-10q_applied.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14 [not checked yet]
  > Our products include CW lasers for microscopy, advanced ultrafast-pulsed laser sources, and high-energy pulsed excimer gas lasers.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [not checked yet]
  > Systems In addition to selling laser sources, we also offer a range of integrated and custom-developed laser systems designed to meet specific customer manufacturing requirements.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Innoviz Technologies Ltd. (INVZ) 2 hits, 20-F filed 2026-03-04 [not checked yet]
  > While ~1550nm systems can send stronger light pulses within eye-safety limits, they generally require more expensive laser sources and indium gallium arsenide (“InGaAs”) detectors (as silicon detectors cannot efficiently detect ~1550nm light), consume more electrical power, generate more heat, and result in larger form factors.
  https://www.sec.gov/Archives/edgar/data/1835654/000117891326000724/zk2634434.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28 [not checked yet]
  > Our tunable laser sources allow us to write holographic gratings efficiently and with great flexibility while avoiding compromises on the optical function.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): POET TECHNOLOGIES INC. (POET)

## High-purity aluminium nitride powder

Powder purity sets thermal conductivity of the heater.

- Sintx Technologies, Inc. (SINT) 6 hits, 10-K filed 2026-03-20 [not checked yet]
  > ● Silicon Nitride Powder.
  https://www.sec.gov/Archives/edgar/data/1269026/000149315226011924/form10-k.htm

## Hot-press/sintering furnaces and precision lapping/grinding machines

Needed to sinter AlN and finish faces flat (hypothesis on makers).

No suppliers found.


## Optical and magnetic linear encoders and glass scales

Position feedback

- PRECISION OPTICS CORPORATION, INC. (POCI) 25 hits, 10-Q filed 2026-11-16 [not checked yet] [weak match]
  > PRECISION OPTICS CORPORATION, INC. 10-Q false 2027 Q1 --06-30 0000867840 1 0000867840 2026-07-01 2026-09-30 0000867840 2026-11-12 0000867840 2026-09-30 0000867840 2026-06-30 0000867840 2025-07-01 2025-09-30 0000867840 us-gaap:CommonStockMember 2026-06-30 0000867840 us-gaap:AdditionalPaidInCapitalMember 2026-06-30 0000867840 us-gaap:RetainedEarningsMember 2026-06-30 0000867840 us-gaap:CommonStockMember 2025-06-30 0000867840 us-gaap:AdditionalPaidInCapitalMember 2025-06-30 0000867840 us-gaap:RetainedEarningsMember 2025-06-30 0000867840 2025-06-30 0000867840 us-gaap:CommonStockMember 2026-07-01 2...
  https://www.sec.gov/Archives/edgar/data/867840/000168316826008853/poci_i10q-093026.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 22 hits, 10-Q filed 2026-11-10 [not checked yet]
  > Revenue Product Revenue We are a manufacturer of infrared imaging cameras, optical assemblies, optical components and infrared materials.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926036178/lpth20260922_10q.htm
- Optex Systems Holdings Inc (OPXS) 20 hits, 10-Q filed 2026-08-11 [not checked yet]
  > (together with its subsidiaries, the “Company,” “Optex Systems Holdings,” “we,” “us,” and “our”) manufactures optical sighting systems and assemblies for the United States (“U.S.”) Department of Defense, foreign military applications and commercial markets.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315226037119/form10-q.htm
- PFIZER INC (PFE) 20 hits, 10-Q filed 2026-11-03 [not checked yet]
  > In addition, between 1967 and 1982, Warner-Lambert owned American Optical Corporation (American Optical), which manufactured and sold respiratory protective devices and asbestos safety clothing.
  https://www.sec.gov/Archives/edgar/data/78003/000007800326000127/pfe-20260927.htm
- OPTICAL CABLE CORP (OCC) 18 hits, 10-Q filed 2026-09-09 [not checked yet] [weak match]
  > occ20260731_10q.htm Q3 2026 --10-31 false 0001000230 1 1 1 1 1 http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#AccountsPayabl...
  https://www.sec.gov/Archives/edgar/data/1000230/000143774926029950/occ20260731_10q.htm
- AMTECH SYSTEMS INC (ASYS) 17 hits, 10-K filed 2026-12-09 [not checked yet]
  > Long-Term Growth Drivers We believe the following long-term trends support demand across our served markets: • Artificial Intelligence and Advanced Computing - Investment in Artificial Intelligence (AI) infrastructure, high-performance computing, advanced packaging, and emerging optical interconnect technologies is increasing packaging complexity and manufacturing requirements.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > ​ Scientific & Other ​ Scientific & Other refers to advanced materials research and a range of manufacturing applications including optical coatings (laser mirrors, optical filters, and anti-reflective coatings).
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ALLIENT INC (ALNT) 15 hits, 10-Q filed 2026-11-04 [not checked yet]
  > The Company’s products include brushed and brushless DC motors, brushless servo and torque motors, coreless DC motors, integrated brushless motor-drives, gearmotors, gearing, modular digital servo drives, motion controllers, incremental and absolute optical encoders, active and passive filters for power quality and harmonic issues, transformers, and other controlled motion-related products.
  https://www.sec.gov/Archives/edgar/data/46129/000110465926122681/alnt-20260930x10q.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > The Company designs and manufactures a wide range of optical communications products at varying levels of integration, from components, subassemblies and modules to complete turn-key equipment.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Data centers use InP devices for high-speed optical data transmission.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Cytek Biosciences, Inc. (CTKB) 15 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Key components in our products that are supplied by sole or single source suppliers include certain lasers and semiconductors that are used in our optical, electrical and fluidic subassemblies.
  https://www.sec.gov/Archives/edgar/data/1831915/000162828026070259/ctkb-20260930.htm
- GEOSPACE TECHNOLOGIES CORP (GEOS) 15 hits, 10-K filed 2026-11-20 [not checked yet]
  > The product, known as Insight by OptoSeis offers a passive, all-optical downhole sensor network - no electronics downhole - resulting in years long operational lifetime at 150°C.
  https://www.sec.gov/Archives/edgar/data/1001115/000143774926037884/geos20260930_10k.htm
- IPG PHOTONICS CORP (IPGP) 15 hits, 10-Q filed 2026-11-03 [not checked yet]
  > SEGMENT REPORTING The Company operates in one segment which involves the design, development, production and distribution of fiber lasers, laser and non-laser systems, fiber amplifiers, and related optical components.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm
- RAND CAPITAL CORP (RAND) 15 hits, 10-Q filed 2026-05-06 [not checked yet]
  > 12/31/21 12 % 1,720,830 1,720,830 3.4 % imaged optical components and calibration Warrant for 1,167 shares.
  https://www.sec.gov/Archives/edgar/data/81955/000119312526207688/rand-20260331.htm
- Lumentum Holdings Inc. (LITE) 14 hits, 10-K filed 2026-08-17 [not checked yet]
  > (“we,” “us,” “our”, “Lumentum” or the “Company”) is a global leader in optical and photonic technologies and an industry-leading provider of optical and photonic products based on revenue and market share.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm

Buyers (they say they purchase it): 908 Devices Inc. (MASS); CALIX, INC (CALX); IMAGING DIAGNOSTIC SYSTEMS INC /FL/ (no ticker); L3HARRIS TECHNOLOGIES, INC. /DE/ (LHX); NCR Atleos Corp (NATL); SYNOPSYS INC (SNPS); 3M CO (MMM); Energous Corp (WATT)

## Precision grinding and lapping machines and metrology for stage parts

Needed to expand stage output

- 3M CO (MMM) 2 hits, 10-Q filed 2026-10-20 [not checked yet]
  > Divestitures: In the second quarter of 2026, 3M completed the sale of its precision grinding and finishing business, formerly within the Safety and Industrial business.
  https://www.sec.gov/Archives/edgar/data/66740/000006674026000311/mmm-20260930.htm
- AVIENT CORP (AVNT) 2 hits, 10-K filed 2026-02-17 [not checked yet] [weak match]
  > Business Director, from March 2017 to May 2018; Regional Business Leader, Precision Grinding & Finishing, from January 2016 to March 2017; Global Business Leader, from February 2014 to December 2015; Global Business manager, from September 2012 to February 2014; Global Market Development Manager, from February 2011 to August 2012; Global Marketing Manager, from July 2010 to January 2011; Marketing Supervisor, from December 2008 to June 2010; and other positions beginning in November 2002 including Lean Six Sigma Black Belt. 15 AVIENT CORPORATION Woon Keat Moh : Senior Vice President and Presid...
  https://www.sec.gov/Archives/edgar/data/1122976/000112297626000039/avnt-20251231.htm
- Semilux International Ltd. (SELX) 2 hits, 20-F filed 2025-11-10 [not checked yet]
  > Grinding: This initial phase of the manufacturing process involves precision grinding of raw materials.
  https://www.sec.gov/Archives/edgar/data/1990950/000121390025108334/ea0262667-20f_semilux.htm
- USA Rare Earth, Inc. (USAR) 1 hits, 10-K filed 2026-03-30 [not checked yet]
  > Our finishing capabilities include precision grinding, slicing, wire electrical discharge machining (“EDM”), and surface treatment including nickel, zinc, and epoxy coating lines.
  https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm

## Large-field projection lenses and optics for i-line/KrF

Core of the stepper; sets field size and resolution.

- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW) 3 hits, 10-K filed 2026-03-31 [not checked yet]
  > Our customers primarily utilize our products for defense and security, optical diagnosis and imaging and projection lenses and heads-up displays.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226014180/form10-k.htm

## Nanometre wafer stages, encoders and alignment systems

Sets overlay accuracy for stitching.

- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25 [not checked yet] [weak match]
  > asml-20251231 0000937966 2025 FY FALSE TRUE FALSE FALSE FALSE http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsNoncurrent ht...
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm

## i-line mercury lamps and KrF excimer lasers

Light source of the tool.

- SemiLEDs Corp (LEDS) 3 hits, 10-K filed 2026-11-27 [not checked yet] [weak match]
  > Additional factors that may limit the adoption of UVLEDs for mercury lamps include, among others: • a significant reduction in or discontinuation of government regulations and economic incentives to promote the development of the UVLED industry or government regulations that discourage the use of mercury; • changes in economic and market conditions that affect the use of mercury, for example declining environmental awareness of the damage caused by mercury; and • capital expenditures for new and replacement systems by end-users of UVLED products, which may decline during economic downturns. Ou...
  https://www.sec.gov/Archives/edgar/data/1333822/000119312526479479/leds-20260831.htm

## Epichlorohydrin, bisphenol and phenol feedstocks

Co-reactant for all glycidyl epoxy resins

- OLIN Corp (OLN) 15 hits, 10-Q filed 2026-10-30 [not checked yet]
  > The Epoxy segment produces and sells a full range of epoxy materials and precursors, including aromatics (acetone and phenol), allyl chloride, epichlorohydrin, liquid epoxy resins, solid epoxy resins and formulated solutions products such as converted epoxy resins and additives.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm
- WESTLAKE CORP (WLK) 12 hits, 10-K filed 2026-02-26 [not checked yet]
  > Closure of Pernis Facilities In the second and third quarter of 2025, due to the sustained deterioration of Westlake Epoxy sales volumes and prices in recent years, we permanently ceased operations of the allyl chloride (AC), epichlorohydrin (ECH), bisphenol A (BPA), liquid epoxy resin (LER) and solid epoxy resin (SER) units at our site in Pernis, the Netherlands.
  https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm
- Huntsman CORP (HUN) 6 hits, 10-K filed 2026-02-18 [not checked yet] [weak match]
  > ABB, BMW, Bodo Moeller, Boeing, Bosch, GMZ, Isola, Motic (Xiamen), Schneider, Siemens, Speed Fair and TTM BLR, epichlorohydrin, amines, polyols, isocyanates, acrylic materials, hardeners, fillers, butadiene and acrylonitrile 3M, Henkel, Westlake and Xiongrun High performance thermoset resins, curing and toughening agents and carbon nanotubes additives High performance chemical building blocks sold to formulators who develop formulations for aerospace, automotive, oil and gas, coatings, construction, electronics and electrical insulation applications. 3M, Azelis, Azko, Henkel, Hexcel, Hilti, Om...
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm

## Aromatic diphenols and aryl acid chlorides for active-ester synthesis

Feedstock for active ester hardeners.

No suppliers found.


## Glass-lined reactors and thin-film distillation for chloride purification

Needed to add high-purity resin capacity.

No suppliers found.


## Flame/VMC spheroidizing furnaces, classifiers and jet mills

Needed to expand filler capacity

- TANTECH HOLDINGS LTD (TANH) 6 hits, 20-F filed 2026-05-14 [not checked yet]
  > Such equipment includes furnaces, boilers, mixers, kilns/ovens, jet mills, pulverizers, chemical analytic equipment, generators, briquette hydraulic powder molding machines, carbon activation and pickling tanks, belt dryers, air compressors, bamboo vinegar refining equipment, container production lines, hot acid/water washing equipment and automatic packing machines.
  https://www.sec.gov/Archives/edgar/data/1588084/000147793226003132/tanh_20f.htm

## Microwave-plasma CVD diamond reactors and high-purity methane/hydrogen

Needed to grow large optical-grade polycrystalline diamond.

No suppliers found.


## Ion-beam/ion-assisted coating and precision polishing for 10.6 micron optics

Coating and low-absorption polishing set damage threshold and heating.

No suppliers found.


## Single-crystal tungsten <100> wire and rod

Core of Schottky and cold-field tips

- Arlo Technologies, Inc. (ARLO) 6 hits, 10-K filed 2026-02-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1736946/000173694626000031/arlo-20251231.htm
- GRUPO SIMEC, S.A.B. de C.V. (SIM) 6 hits, 20-F filed 2026-07-31 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/887153/000121390026083889/ea0299895-20f_grupo.htm
- Ternium S.A. (TX) 6 hits, 20-F filed 2026-03-31 [not checked yet] [weak match]
  > tx-20251231 0001342874 2025 FY FALSE xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure tx:group tx:member tx:vicePresident iso4217:BRL xbrli:shares tx:officer utr:D tx:installment tx:plan tx:method tx:segment tx:employee utr:MW utr:T utr:km iso4217:EUR iso4217:MXN iso4217:GTQ tx:justice iso4217:BRL tx:decision tx:claim utr:m3 utr:MMBTU tx:letter_of_credit tx:distributor tx:vote 0001342874 2025-01-01 2025-12-31 0001342874 dei:BusinessContactMember 2025-01-01 2025-12-31 0001342874 tx:AmericanDepositorySharesMember 2025-01-01 2025-12-31 0001342874 ifrs-full:OrdinarySharesMember 2025-01...
  https://www.sec.gov/Archives/edgar/data/1342874/000134287426000020/tx-20251231.htm

## Electropolishing, UHV test and welding equipment for emitter tips

Needed to scale emitter output

- JE Cleantech Holdings Ltd (JCSE) 3 hits, 20-F filed 2026-05-08 [not checked yet]
  > Certain modules and components will also undergo electropolishing prior to assembly to provide additional protection to their stainless steel surface.
  https://www.sec.gov/Archives/edgar/data/1905511/000149315226021923/form20-f.htm

Buyers (they say they purchase it): RELIANCE, INC. (RS)

## MEMS and post-CMOS processing for aperture plates (silicon deep etch, thin membranes)

Plates and chips are etched silicon MEMS.

- KLA CORP (KLAC) 21 hits, 10-Q filed 2026-10-29 [not checked yet]
  > Specialty Semiconductor Process The Specialty Semiconductor Process segment develops and sells advanced vacuum deposition and etching process tools, which are used by a broad range of specialty semiconductor customers, including manufacturers of microelectromechanical systems (“MEMS”), radio frequency (“RF”) communication chips and power semiconductors for automotive and industrial applications.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- Knowles Corp (KN) 15 hits, 10-Q filed 2026-10-27 [not checked yet] [weak match]
  > kn-20260930 0001587523 12/31 2026 Q3 false http://fasb.org/us-gaap/2026#OtherAffiliatesMember http://fasb.org/us-gaap/2026#OtherAffiliatesMember http://fasb.org/us-gaap/2026#OtherAffiliatesMember http://fasb.org/us-gaap/2026#OtherAffiliatesMember http://fasb.org/us-gaap/2026#OtherAffiliatesMember http://fasb.org/us-gaap/2026#OtherAffiliatesMember http://www.knowles.com/20260930#CostofGoodsSoldRestructuringCharges http://www.knowles.com/20260930#CostofGoodsSoldRestructuringCharges http://www.knowles.com/20260930#OperatingExpensesRestructuring http://www.knowles.com/20260930#OperatingExpensesRes...
  https://www.sec.gov/Archives/edgar/data/1587523/000158752326000035/kn-20260930.htm
- SITIME Corp (SITM) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > In addition, the Company has a multi-year agreement to purchase minimum quantities of micro-electro-mechanical systems ("MEMS") wafers and is responsible for research and development, tooling, and samples cost under the agreement.
  https://www.sec.gov/Archives/edgar/data/1451809/000145180926000077/sitm-20260930.htm
- MICROVISION, INC. (MVIS) 12 hits, 10-K filed 2026-03-04 [not checked yet]
  > is a pioneer in laser beam scanning, or LBS technology, which is based on our patented technology in micro-electromechanical systems, or MEMS, laser diodes, opto-mechanics, electronics, algorithms and software and how those elements are packaged into a small form factor.
  https://www.sec.gov/Archives/edgar/data/65770/000149315226008898/form10-k.htm
- COHU INC (COHU) 10 hits, 10-K filed 2026-02-17 [not checked yet]
  > EQT provides test interface products including high performance thermal, MEMS, Infrared, Coaxial and Kelvin Contactors that expands our interface products in mid- to high-power contactors.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our products are also used for process control in a number of other specialty device manufacturing markets, including light emitting diodes (“LED”), vertical-cavity surface-emitting lasers (“VCSEL”), micro-electromechanical systems (“MEMS”), CMOS image sensors (“CIS”), silicon and compound semiconductor (SiC and GaN) power devices, analog devices, RF filters, data storage, and certain industrial and scientific applications.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- Qorvo, Inc. (QRVO) 8 hits, 10-K filed 2026-05-08 [not checked yet] [weak match]
  > rfmd-20260328 Qorvo, Inc. 0001604778 10-K false 2026 FY 7,873,633,809 88,013,673 FY 301 309 0.0001 0.0001 5,000 5,000 — — — — 0.0001 0.0001 405,000 405,000 87,741 92,920 87,741 92,920 P1Y http://fasb.org/us-gaap/2026#GoodwillAndIntangibleAssetImpairment http://fasb.org/us-gaap/2026#GoodwillAndIntangibleAssetImpairment P10Y http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb...
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- TELEDYNE TECHNOLOGIES INC (TDY) 8 hits, 10-K filed 2026-02-20 [not checked yet]
  > We also produce and provide manufacturing services for micro electromechanical systems (“MEMS”) and high-performance, high-reliability semiconductors, including analog-to-digital and digital-to-analog converters, as well as unmanned aerial and ground systems.
  https://www.sec.gov/Archives/edgar/data/1094285/000109428526000017/tdy-20251228.htm
- Akoustis Technologies, Inc. (AKTS) 7 hits, 10-Q filed 2024-11-14 [not checked yet]
  > To construct the resonator devices that are the building blocks for its RF filters, the Company has developed a family of novel, high purity acoustic piezoelectric materials as well as a unique microelectromechanical system (“MEMS”) wafer semiconductor process, collectively referred to as XBAW® technology.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024097800/ea0218907-10q_akoustis.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > Mainstream Products Our Mainstream Products use wirebond interconnect technology to connect a die to a leadframe or substrate package carrier and include leadframe packages, substrate-based wirebond packages and micro-electro-mechanical systems (“MEMS”) packages.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ANALOG DEVICES INC (ADI) 6 hits, 10-K filed 2026-11-24 [not checked yet]
  > • Sensors & Actuators —Our analog technology portfolio is comprised of sensor and actuator products, including products based on micro-electro-mechanical systems (MEMS) technology.
  https://www.sec.gov/Archives/edgar/data/6281/000000628126000089/adi-20261031.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > High-frequency integrated circuits such as wireless communications products, computers servers, personal computer peripherals, and MEMS sensors.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [not checked yet]
  > Camtek’s systems inspect wafers for the most demanding semiconductor market segments, including Advanced Packaging, Chiplets, HBM, Compound Semiconductors, Memory, CMOS Image Sensors, Power, RF and MEMS, serving the industry’s leading global IDMs, OSATs, and foundries.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > Our probe cards utilize a variety of technologies and product architectures, including micro-electromechanical systems (MEMS) technologies.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- Ferrari N.V. (RACE) 6 hits, 20-F filed 2026-02-19 [not checked yet]
  > Before joining Ferrari, he was President of STMicroelectronics’, Analog, MEMS and Sensors Group, since January 2016 and also a member of ST’s Executive Committee from May 31, 2018.
  https://www.sec.gov/Archives/edgar/data/1648416/000164841626000024/race-20251231.htm

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS); M-tron Industries, Inc. (MPTI); OOMA INC (OOMA); GB SCIENCES INC (GBLX); ioneer Ltd (GSCCF, IONR); NIOCORP DEVELOPMENTS LTD (NB, NIOBW)

## Deep reactive ion etch and lithography equipment for MEMS aperture fabrication

Etching micron-scale hole arrays.

- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07 [not checked yet] [weak match]
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm

## High-purity silicon tetrachloride and titanium tetrachloride glass precursors

- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26 [not checked yet] [weak match]
  > Ferroglobe PLC_December 31, 2025 0001639877 2025 FY false true true true true true true false 1 1.000 P4Y P10Y P2Y 0.03 0.02 0.023 4691000 26727000 P14Y7M6D P14Y1M6D P11Y10M6D P12Y4M13D P10Y 5785000 P8Y6M P1Y P3Y 0.1 8038000 5165000 0.1 22706000 P3Y 0001639877 ifrs-full:DefinedBenefitPlansOtherThanMultiemployerPlansStatePlansAndPlansThatShareRisksBetweenEntitiesUnderCommonControlMember ifrs-full:WhollyUnfundedDefinedBenefitPlansMember country:FR 2025-01-01 2025-12-31 0001639877 ifrs-full:DefinedBenefitPlansOtherThanMultiemployerPlansStatePlansAndPlansThatShareRisksBetweenEntitiesUnderCommonCon...
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- VISHAY INTERTECHNOLOGY INC (VSH) 6 hits, 10-K filed 2026-02-13 [not checked yet]
  > Silicon wafers are manufactured from high-purity silicon, a metalloid.
  https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm
- Canadian Solar Inc. (CSIQ) 5 hits, 20-F filed 2026-04-10 [not checked yet] [weak match]
  > CANADIAN SOLAR INC._December 31, 2025 0001375877 2025 FY false http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/srt/2025#AffiliatedEntityMember http://fasb.org/srt/2025#AffiliatedEntityMember http://fasb.org/us-gaap/2025#RevenueFromContractWithCustomerIncludingAssessedTax http://fasb.org/us-gaap/2025#RevenueFromContractWithCustomerIncludingAssessedTax http://fasb.org/us-gaap/2025#RevenueFromContractWithCustomerIncludingAssessedTax Unlimited Unlimited P5Y http://...
  https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/csiq-20251231x20f.htm
- DAQO NEW ENERGY CORP. (DQ) 2 hits, 20-F filed 2025-04-29 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1477641/000141057825000968/dq-20241231x20f.htm
- DMC Global Inc. (BOOM) 1 hits, 10-K filed 2026-02-23 [not checked yet]
  > Processes for manufacturing high-purity silicon utilize a broad range of highly corrosion-resistant clad alloys.
  https://www.sec.gov/Archives/edgar/data/34067/000003406726000009/boom-20251231.htm

## Ultra-flat polishing and interferometry equipment for glass blanks

- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09 [not checked yet]
  > The availability of materials or components, such as chemicals, silicon wafers, gases, photoresists, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm

## Warping and sizing machines for glass yarn

Prepares warp beams before weaving; Karl Mayer was named in a textile trade piece on AI-boom textile technology.

- TREX CO INC (TREX) 4 hits, 10-K filed 2026-02-25 [not checked yet]
  > Trex products offer a number of significant aesthetic advantages over wood while eliminating many of wood’s major functional disadvantages, which include warping, splitting, and other damage from moisture.
  https://www.sec.gov/Archives/edgar/data/1069878/000119312526068732/trex-20251231.htm
- URANIUM ENERGY CORP (UEC) 3 hits, 10-K filed 2026-09-29 [not checked yet]
  > Subsequent erosion of the Granite Mountain highlands coupled with the down-warping of adjacent basins, such as the Wind River and Powder River Basins, combined to accumulate thousands of feet of sedimentary deposits.
  https://www.sec.gov/Archives/edgar/data/1334933/000143774926031414/uec20260731_10k.htm
- ARMSTRONG WORLD INDUSTRIES INC (AWI) 2 hits, 10-K filed 2025-02-25 [not checked yet]
  > We provide limited warranties for defects in materials or factory workmanship, sagging and warping, and certain other manufacturing defects.
  https://www.sec.gov/Archives/edgar/data/7431/000095017025026060/awi-20241231.htm
- AZEK Co Inc. (AZEK) 1 hits, 10-K filed 2024-11-20 [not checked yet]
  > These products are primarily manufactured using capped wood composites and PVC technology that are aesthetically similar, yet functionally superior, to finished wood, as they require less maintenance, do not rot, are resistant to water, warping, insects, stains, moisture, mold, mildew, scuffs and scratching, and generally do not require painting or staining for protection.
  https://www.sec.gov/Archives/edgar/data/1782754/000162828024048629/azek-20240930.htm
- Himax Technologies, Inc. (HIMX) 1 hits, 20-F filed 2026-03-27 [not checked yet]
  > For automotive TCONs, Himax has a dominant market share and offers a comprehensive product offerings featuring local dimming functionality, image enhancement, HDR, OSD, de-warping, to meet customers’ various needs of automotive displays We also provide gaming TCON for the new FHD 1000Hz, QHD 480Hz and UHD 240Hz gaming monitor and notebook.
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- James Hardie Industries plc (JHIUF, JHX) 1 hits, 10-K filed 2026-05-19 [not checked yet]
  > Compared with traditional materials such as wood, our railing products are designed to reduce ongoing maintenance requirements by minimizing issues such as warping, corrosion and deterioration over time.
  https://www.sec.gov/Archives/edgar/data/1159152/000115915226000045/jhx-20260331.htm
- Namliong SkyCosmos, Inc. (NLSC) 1 hits, 10-K filed 2024-04-29 [not checked yet]
  > It has higher weather resistance and solves problems such as cracking and warping of plastic wood.
  https://www.sec.gov/Archives/edgar/data/1342219/000168316824002763/namliong_i10k-123123.htm
- UNITED STATES LIME & MINERALS INC (USLM) 1 hits, 10-K filed 2024-02-29 [not checked yet]
  > At the same time, there was a structural down warping to the south, which tilted the existing lower rocks to the south.
  https://www.sec.gov/Archives/edgar/data/82020/000155837024002201/uslm-20231231xex96d4.htm

Buyers (they say they purchase it): AMBARELLA INC (AMBA); WORTHINGTON ENTERPRISES, INC. (WOR)

## Heat-cleaning furnaces and silane finishing lines for glass cloth

Burns off sizing and applies coupling agent; needed with every added weaving line.

- CORE MOLDING TECHNOLOGIES INC (CMT) 6 hits, 10-K filed 2026-03-10 [not checked yet]
  > Hand Lay-Up is a process that utilizes a shell mold, typically the cavity, where glass cloth, either chopped strand or continuous strand glass mat, is introduced into the cavity.
  https://www.sec.gov/Archives/edgar/data/1026655/000102665526000009/cmt-20251231.htm
- TTM TECHNOLOGIES INC (TTMI) 6 hits, 10-Q filed 2024-08-06 [not checked yet]
  > Copper clad laminates (CCLs), a key raw material for the manufacture of PCBs, are made from epoxy resin, glass cloth, and copper foil.
  https://www.sec.gov/Archives/edgar/data/1116942/000095017024091772/ttmi-20240701.htm

## Precision reeds, heddles, shedding and servo electronics for looms

Fine-pitch reeds and shedding units set achievable cloth density.

No suppliers found.


## UV LED chips and spatial light modulators (DMD) for direct imaging

Light engines in direct imagers use UV LEDs and micromirror chips

- SemiLEDs Corp (LEDS) 3 hits, 10-K filed 2026-11-27 [not checked yet]
  > After the subsequent addition of a copper alloy layer and finally the removal of the sapphire substrate, we further process this multiple‑layered material to create individual vertical LED chips.
  https://www.sec.gov/Archives/edgar/data/1333822/000119312526479479/leds-20260831.htm

## Laser gain crystals, nonlinear crystals and IR/UV optics (ZnSe, Ge, fused silica)

Needed to build CO2 and UV lasers and f-theta lenses

- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [not checked yet]
  > We also design and fabricate application-specific crystals, lenses, prisms, mirrors, laser components, and substrates (collectively referred to as “customized optics”) and other custom and standard borosilicate, clear fused quartz, and synthetic fused silica glass products (collectively referred to as “customized glass”).
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [not checked yet]
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Mirion Technologies, Inc. (MIR) 4 hits, 10-K filed 2026-02-19 [not checked yet]
  > The key non-metal materials used in our manufacturing processes include amorphous and crystalline scintillator materials, ceramics, epoxies, silicon and fused silica, polyethylene, polyurethane and injection molded plastic parts and components such as lenses, monitors, sensors, dosimeters, electronic boards, detectors and cables.
  https://www.sec.gov/Archives/edgar/data/1809987/000162828026009869/mir-20251231.htm
- Pacira BioSciences, Inc. (PCRX) 3 hits, 10-K filed 2026-02-26 [not checked yet]
  > For example, several of our earliest filed patents cover the structural aspects of a handheld cryogenic device with single needle and needle arrays, tissue-penetrating needle probes that may be detachable, fused silica tubing fluid delivery paths, methods of applying cryotherapy using the cryogenic device and methods for using replaceable needle probes.
  https://www.sec.gov/Archives/edgar/data/1396814/000162828026012297/pcrx-20251231.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08 [not checked yet]
  > Its services process multiple materials including silicon, silicon carbide, silicon germanium, fused silica, quartz, alumina, ceramics, MEMS, optical filers and components, gallium nitride and PZT.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [not checked yet]
  > Planar, prismatic, and spherical components are fabricated from glass and synthetic crystals, including fused silica, germanium, quartz, silicon, zinc selenide, zinc sulfide, and other optical glasses.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): 3M CO (MMM)

## Precision servo motors and encoders (Japanese) for scanners and tools

Galvo scanners and the host machines depend on them

- REGAL REXNORD CORP (RRX) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > Revenue Recognition The Company recognizes revenue from the sale of premium-efficiency electric motors and air moving subsystems, highly engineered industrial power transmission components and subsystems, and a portfolio of discrete automation products that include controls, actuators, drives, and high-precision servo motors.
  https://www.sec.gov/Archives/edgar/data/82811/000008281126000054/rbc-20251231.htm

## Metallurgical-grade silicon metal (98.5-99.5%) and high-purity quartz

Feed to the chlorination step; makers Ferroglobe (NASDAQ:GSM), Elkem (OSE:ELK), Hoshine (SZSE:603260), Wacker (in-house)

- DAQO NEW ENERGY CORP. (DQ) 3 hits, 20-F filed 2026-04-20 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm

Buyers (they say they purchase it): Comstock Inc. (LODE)

## Siemens CVD reactors (bell jars), hydrogenation converters, distillation columns and high-purity graphite chucks/electrodes

Needed for capacity expansion; makers include Tokai Carbon, Toyo Tanso, SGL for graphite; reactors from specialists like GT Advanced (private) and Chinese suppliers

No suppliers found.


## Specialty organic intermediates (adamantane derivatives, fluorinated sulfonic acids, triarylsulfonium precursors)

Starting materials for PAG anions and ArF monomers

- UNIVERSAL DISPLAY CORP \PA\ (OLED) 15 hits, 10-Q filed 2026-10-28 [not checked yet]
  > These services range from intermediates for structure-activity relationship studies, reference agents and building blocks for combinatorial synthesis, re-synthesis of key intermediates, specialty organic chemistry needs, and selective toll manufacturing.
  https://www.sec.gov/Archives/edgar/data/1005284/000119312526436148/oled-20260930.htm
- ECOLAB INC. (ECL) 6 hits, 10-K filed 2026-02-23 [not checked yet]
  > Specialty organic sales increased 5% in 2025 driven by new business wins and continued value pricing, which more than offset the impact from non-strategic, low margin business exits.
  https://www.sec.gov/Archives/edgar/data/31462/000110465926018357/ecl-20251231x10k.htm
- EASTMAN CHEMICAL CO (EMN) 1 hits, 10-K filed 2024-02-14 [not checked yet]
  > Key raw materials include propane, propylene, paraxylene, methanol, cellulosic biopolymers, fatty alcohol, polyvinyl alcohol, and a wide variety of precursors for specialty organic chemicals.
  https://www.sec.gov/Archives/edgar/data/915389/000091538924000016/emn-20231231.htm

## Flame, plasma and metal-combustion (VMC) spheroidization furnaces and fine classifiers

Equipment needed to expand output; not researched.

- MSC INCOME FUND, INC. (MSIF) 26 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > msif-20260930 0001535778 12-31 2026 Q3 false 1 P3Y P5Y P3Y P5Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure msif:company msif:segment msif:decimal msif:entity msif:investmentManager msif:lender msif:extensionOption msif:component 0001535778 2026-01-01 2026-09-30 0001535778 2026-11-05 0001535778 us-gaap:InvestmentAffiliatedIssuerControlledMember 2026-09-30 0001535778 us-gaap:InvestmentAffiliatedIssuerControlledMember 2025-12-31 0001535778 us-gaap:InvestmentAffiliatedIssuerNoncontrolledMember 2026-09-30 0001535778 us-gaap:InvestmentAffiliatedIssuerNoncontrolledMember 2025-12-31 0...
  https://www.sec.gov/Archives/edgar/data/1535778/000153577826000109/msif-20260930.htm
- Main Street Capital CORP (MAIN) 24 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > main-20260930 0001396440 12-31 2026 Q3 false one one P5Y P3Y P3Y P5Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure main:company main:investment main:segment main:entity main:investmentManager main:lender main:plan 0001396440 2026-01-01 2026-09-30 0001396440 2026-11-05 0001396440 us-gaap:InvestmentAffiliatedIssuerControlledMember 2026-09-30 0001396440 us-gaap:InvestmentAffiliatedIssuerControlledMember 2025-12-31 0001396440 us-gaap:InvestmentAffiliatedIssuerNoncontrolledMember 2026-09-30 0001396440 us-gaap:InvestmentAffiliatedIssuerNoncontrolledMember 2025-12-31 0001396440 us-gaap...
  https://www.sec.gov/Archives/edgar/data/1396440/000139644026000159/main-20260930.htm
- GULF RESOURCES, INC. (GURE) 19 hits, 10-Q/A filed 2026-11-19 [not checked yet]
  > Bromine is commonly used in brominated flame retardants, fumigants, water purification compounds, dyes, medicines and disinfectants.
  https://www.sec.gov/Archives/edgar/data/885462/000149315226053288/form10-qa.htm
- Enovix Corp (ENVX, ENVXW) 14 hits, 10-Q filed 2026-11-13 [not checked yet]
  > 48 Table of Contents Lithium-ion battery modules in the marketplace have been observed to catch fire or vent smoke and flame, and such events have raised concerns over the use of such batteries.
  https://www.sec.gov/Archives/edgar/data/1828318/000182831826000072/envx-20261004.htm
- Lucid Group, Inc. (LCID) 12 hits, 10-Q filed 2026-11-09 [not checked yet]
  > Our vehicles make use of lithium-ion battery cells, which, if not appropriately managed and controlled, have been observed to catch fire or vent smoke and flame.
  https://www.sec.gov/Archives/edgar/data/1811210/000162828026072216/lcid-20260930.htm
- Xos, Inc. (XOS) 12 hits, 10-Q filed 2026-11-12 [not checked yet]
  > • Our battery packs use lithium-ion battery cells, a class of batteries which have been observed to catch fire or vent smoke and flame.
  https://www.sec.gov/Archives/edgar/data/1819493/000181949326000061/xos-20260930.htm
- UNIFIRST CORP (UNF) 9 hits, 10-K filed 2026-10-28 [not checked yet]
  > Our uniform products include shirts, pants, jackets, coveralls, lab coats, smocks, aprons and specialized protective wear, such as flame resistant and high visibility garments.
  https://www.sec.gov/Archives/edgar/data/717954/000162828026067689/unf-20260829.htm
- Compass Diversified Holdings (CODI, CODI-PA, CODI-PB, CODI-PC) 8 hits, 10-K filed 2026-02-27 [not checked yet]
  > Rimports also sells flameless candles, lanterns, and outdoor lighting.
  https://www.sec.gov/Archives/edgar/data/1345126/000134512626000026/codi-20251231.htm
- Expion360 Inc. (XPON) 8 hits, 10-Q filed 2026-11-17 [not checked yet]
  > 37 Lithium-ion battery cells have been observed to catch fire or release smoke and flame, and safety incidents or quality problems involving our battery products could harm our reputation and result in significant liabilities.
  https://www.sec.gov/Archives/edgar/data/1894954/000190359626000436/xpon_10q.htm
- Solidion Technology Inc. (STI) 8 hits, 10-K filed 2026-04-15 [not checked yet]
  > 2 ● Electrolytes (flame-retardant polymer or hybrid electrolytes for solid-state batteries) Solidion has developed a range of fire-retardant, quasi-solid, and hybrid solid electrolytes designed for scalability and compatibility with existing lithium-ion battery manufacturing processes and facilities.
  https://www.sec.gov/Archives/edgar/data/1881551/000121390026044126/ea0276988-10k_solidion.htm
- Trinseo PLC (TSEOQ) 8 hits, 10-K filed 2026-03-13 [not checked yet]
  > Materials such as acrylonitrile, ethylbenzene, styrene, butadiene, bisphenol-A (“BPA”), MMA, UV-stabilizers, and halogenated flame retardant and others are used in the manufacturing of our products and have come under scrutiny due 29 Table of Contents to potentially significant or perceived health and safety concerns.
  https://www.sec.gov/Archives/edgar/data/1519061/000110465926027518/tse-20251231x10k.htm
- Tungray Technologies Inc (TRSG) 8 hits, 20-F filed 2026-04-23 [not checked yet]
  > The company initially focused on the R&D of automatic flame-type welding equipment but has recently started to also offer automatic induction welding equipment.
  https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm
- HECLA MINING CO/DE/ (HL, HL-PB) 7 hits, 10-Q filed 2026-11-04 [not checked yet] [weak match]
  > These challenges include: Flame and Moth infrastructure (power availability); workforce availability and retention in a remote location; execution of infrastructure projects; limited camp capacity; and incremental demands on site infrastructure and resources associated with the ramp‑up of our subsidiary’s environmental remediation services activities at the Keno Hill site. In addition, deliveries of certain equipment, including haul trucks, a bolter, a scissor deck, and a generator, were delayed during the first quarter. These delays affected capital development activities and, in the future,...
  https://www.sec.gov/Archives/edgar/data/719413/000119312526445748/hl-20260930.htm
- Intrepid Potash, Inc. (IPI) 7 hits, 10-K filed 2026-03-05 [not checked yet]
  > The site laboratory has the capability to conduct X‐ray Diffraction ("XRD"), Total Organic Carbon, and flame photometry laboratory techniques.
  https://www.sec.gov/Archives/edgar/data/1421461/000142146126000008/ipi-20251231.htm
- SunCoke Energy, Inc. (SXC) 7 hits, 10-Q filed 2026-10-27 [not checked yet] [weak match]
  > sxc-20260930 0001514705 false 2026 Q3 December 31 2.25 3 xbrli:shares iso4217:USD iso4217:USD xbrli:shares sxc:segment xbrli:pure utr:T 0001514705 2026-01-01 2026-09-30 0001514705 2026-10-23 0001514705 2026-07-01 2026-09-30 0001514705 2025-07-01 2025-09-30 0001514705 2025-01-01 2025-09-30 0001514705 2026-09-30 0001514705 2025-12-31 0001514705 2024-12-31 0001514705 2025-09-30 0001514705 us-gaap:CommonStockMember 2026-06-30 0001514705 us-gaap:TreasuryStockCommonMember 2026-06-30 0001514705 us-gaap:AdditionalPaidInCapitalMember 2026-06-30 0001514705 us-gaap:AccumulatedOtherComprehensiveIncomeMemb...
  https://www.sec.gov/Archives/edgar/data/1514705/000151470526000049/sxc-20260930.htm

Buyers (they say they purchase it): Vestis Corp (VSTS); CINTAS CORP (CTAS); New Horizon Aircraft Ltd. (HOVR, HOVRW); Avalo Therapeutics, Inc. (AVTX); BT Brands, Inc. (BTBD); Boot Barn Holdings, Inc. (BOOT); FERRELLGAS PARTNERS L P (FGPR); SRIVARU Holding Ltd (SVMH, SVMHW)

## Low-CTE glass wafer carriers

Transparent rigid support

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [not checked yet] [weak match]
  > entg-20251231 false 2025 FY 0001101302 --12-31 337 http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense htt...
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- AMTECH SYSTEMS INC (ASYS) 5 hits, 10-K filed 2026-12-09 [not checked yet]
  > Our CMP wafer carriers face price competition from foreign manufacturers.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm

## RF power, vacuum pumps, ceramics and valves for etch/plating tools

Shared fab-equipment subsystem supply chain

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

## High-purity SiCl4 or silane feed for synthetic fused silica

- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03 [not checked yet]
  > We also design and fabricate application-specific crystals, lenses, prisms, mirrors, laser components, and substrates (collectively referred to as “customized optics”) and other custom and standard borosilicate, clear fused quartz, and synthetic fused silica glass products (collectively referred to as “customized glass”).
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12 [not checked yet]
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Mirion Technologies, Inc. (MIR) 4 hits, 10-K filed 2026-02-19 [not checked yet]
  > The key non-metal materials used in our manufacturing processes include amorphous and crystalline scintillator materials, ceramics, epoxies, silicon and fused silica, polyethylene, polyurethane and injection molded plastic parts and components such as lenses, monitors, sensors, dosimeters, electronic boards, detectors and cables.
  https://www.sec.gov/Archives/edgar/data/1809987/000162828026009869/mir-20251231.htm
- Pacira BioSciences, Inc. (PCRX) 3 hits, 10-K filed 2026-02-26 [not checked yet]
  > For example, several of our earliest filed patents cover the structural aspects of a handheld cryogenic device with single needle and needle arrays, tissue-penetrating needle probes that may be detachable, fused silica tubing fluid delivery paths, methods of applying cryotherapy using the cryogenic device and methods for using replaceable needle probes.
  https://www.sec.gov/Archives/edgar/data/1396814/000162828026012297/pcrx-20251231.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08 [not checked yet]
  > Its services process multiple materials including silicon, silicon carbide, silicon germanium, fused silica, quartz, alumina, ceramics, MEMS, optical filers and components, gallium nitride and PZT.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [not checked yet]
  > Planar, prismatic, and spherical components are fabricated from glass and synthetic crystals, including fused silica, germanium, quartz, silicon, zinc selenide, zinc sulfide, and other optical glasses.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): 3M CO (MMM)

## Vacuum Bridgman-Stockbarger crystal growth furnaces and precision annealing ovens

- Stevanato Group S.p.A. (STVN) 6 hits, 20-F filed 2026-03-04 [not checked yet]
  > To cover all steps of production, we also manufacture glass tube loaders, after forming lines and annealing ovens.
  https://www.sec.gov/Archives/edgar/data/1849853/000119312526091540/stvn-20251231.htm

## Precision polishing and interferometric metrology for blanks

No suppliers found.


## Flux-growth furnaces and polishing/coating equipment for borate crystals

No suppliers found.


## Silicon tetrachloride (SiCl4) electronic grade

Feed for flame-hydrolysis synthetic silica.

- RAND CAPITAL CORP (RAND) 26 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Stocking distributor of controlled expansion alloys, electronic grade nickels, refractory grade metals and alloys, and soft magnetic alloys.
  https://www.sec.gov/Archives/edgar/data/81955/000119312526446291/rand-20260930.htm
- PHOTRONICS INC (PLAB) 6 hits, 10-K filed 2025-12-17 [not checked yet]
  > Resources Raw materials used by Photronics generally include: high precision quartz substrates (including large area substrates for FPD), which are used as photomask starting blanks and are primarily obtained from Japanese and South Korean suppliers; pellicles and electronic grade chemicals, which are used in the manufacturing process; and compacts, which are durable plastic containers in which photomasks are shipped.
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- SmartKem, Inc. (SMTK) 6 hits, 10-K filed 2026-04-08 [not checked yet]
  > Our TRUFLEX® inks typically comprise from 1.2% up to 25% by weight of solids, with the remainder being made up of electronic grade solvents.
  https://www.sec.gov/Archives/edgar/data/1817760/000110465926040562/smtk-20251231x10k.htm

Buyers (they say they purchase it): EASTMAN CHEMICAL CO (EMN)

## Silicon alkoxides (TEOS/TMOS) for sol-gel

Feed for sol-gel route.

No suppliers found.


## SoC automatic test equipment (testers)

Core tester used for final test

- INTEST CORP (INTT) 26 hits, 10-Q filed 2026-11-06 [not checked yet]
  > The Semi market, which includes both the broader semiconductor market, as well as the more specialized automated test equipment (“ ATE ”) and wafer production sectors within the broader semiconductor market, has historically been the largest single market in which we operate.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [not checked yet]
  > Our spending was primarily focused on investments in advanced packaging and test equipment and the Arizona Facility.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- BUTLER NATIONAL CORP (BUKS) 15 hits, 10-Q filed 2026-09-11 [not checked yet]
  > These products include: • Cabling • Electronic control systems • Gun Control Units for Apache and Blackhawk helicopters • HangFire Override Modules • Test equipment • Gun Control Units for land and sea based military vehicles Professional Services.
  https://www.sec.gov/Archives/edgar/data/15847/000001584726000042/buks-20260731.htm
- CareView Communications Inc (CRVW) 15 hits, 10-Q filed 2026-11-12 [not checked yet] [weak match]
  > AND SUBSIDIARIES NOTES TO UNAUDITED CONDENSED CONSOLIDATED FINANCIAL STATEMENTS NOTE 6 – PROPERTY AND EQUIPMENT Property and equipment consist of the following: September 30, December 31, 2026 2025 Network equipment $ 8,205,511 $ 8,460,494 Office equipment 137,146 167,594 Vehicles 121,942 133,616 Test equipment 134,660 136,100 Furniture 92,097 92,097 Warehouse equipment 17,409 17,409 Leasehold improvements 16,280 5,121 8,725,045 9,012,431 Less: accumulated depreciation ( 8,633,722 ) ( 8,910,419 ) TOTAL PROPERTY AND EQUIPMENT, NET $ 91,323 $ 102,012 Depreciation expense for the three and nine m...
  https://www.sec.gov/Archives/edgar/data/1377149/000143774926036611/crvw20260930_10q.htm
- VICOR CORP (VICR) 15 hits, 10-Q filed 2026-10-26 [not checked yet]
  > We also serve applications in aerospace and aviation, defense electronics, satellites, factory automation, instrumentation, test equipment, transportation, telecommunications and networking infrastructure, and vehicles (notably in the autonomous driving, electric vehicle, and hybrid vehicle niches of the vehicle segment).
  https://www.sec.gov/Archives/edgar/data/751978/000119312526431231/vicr-20260930.htm
- AEHR TEST SYSTEMS (AEHR) 12 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > aehr_10q.htm 0001040470 false --12-31 Q1 2027 0.01 0.01 10000000 10000000 0 0 0 0 0 0 0.01 0.01 75000000 75000000 32663000 32491000 32480000 0 false false false false 200000 200000 400000 300000 400000 400000 0001040470 2026-06-27 2026-09-25 0001040470 country:US 2026-05-29 0001040470 aehr:InternationalMember 2026-05-29 0001040470 aehr:InternationalMember 2026-06-26 0001040470 aehr:InternationalMember 2026-09-25 0001040470 country:US 2026-06-26 0001040470 country:US 2026-09-25 0001040470 aehr:NonvestedRSUActivtyMember 2026-09-25 0001040470 aehr:NonvestedRSUActivtyMember 2026-06-27 2026-09-25 0...
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- MCGRATH RENTCORP (MGRC) 12 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > 10-Q Q3 false 0000752714 --12-31 http://fasb.org/srt/2026#ChiefExecutiveOfficerMember 18 0000752714 mgrc:NonLeaseRentalRelatedServicesMember 2025-07-01 2025-09-30 0000752714 us-gaap:ProductAndServiceOtherMember us-gaap:OperatingSegmentsMember 2025-01-01 2025-09-30 0000752714 us-gaap:TransferredAtPointInTimeMember 2026-07-01 2026-09-30 0000752714 us-gaap:RetainedEarningsMember 2025-12-31 0000752714 mgrc:MobileModularMember 2025-07-01 2025-09-30 0000752714 us-gaap:CustomerRelationshipsMember 2025-12-31 0000752714 mgrc:PortableStorageMember mgrc:LeasingMember 2025-01-01 2025-09-30 0000752714 us-g...
  https://www.sec.gov/Archives/edgar/data/752714/000119312526436106/mgrc-20260930.htm
- Pure Storage, Inc. (P) 12 hits, 10-Q filed 2026-09-04 [not checked yet]
  > We also lease certain engineering test equipment under financing agreements.
  https://www.sec.gov/Archives/edgar/data/1474432/000147443226000088/pstg-20260802.htm
- TEL INSTRUMENT ELECTRONICS CORP (TIKK) 12 hits, 10-K filed 2026-06-30 [not checked yet]
  > The Company has become a major manufacturer and supplier of Identification Friend or Foe (“IFF”) flight line test equipment over the last two decades.
  https://www.sec.gov/Archives/edgar/data/96885/000118518526002742/tikk10k033125.htm
- TRIO-TECH INTERNATIONAL (TRT) 12 hits, 10-Q filed 2026-11-12 [not checked yet]
  > The Company has traditionally been a provider of reliability test equipment and services to the semiconductor and other industries.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- Ultra Clean Holdings, Inc. (UCTT) 12 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > uctt-20260925 FALSE 2026 Q3 0001275014 01/01 0.0118 P30D xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure iso4217:EUR uctt:day uctt:segment 0001275014 2025-12-27 2026-09-25 0001275014 2026-10-21 0001275014 2026-09-25 0001275014 2025-12-26 0001275014 us-gaap:ProductMember 2026-06-27 2026-09-25 0001275014 us-gaap:ProductMember 2025-06-28 2025-09-26 0001275014 us-gaap:ProductMember 2025-12-27 2026-09-25 0001275014 us-gaap:ProductMember 2024-12-28 2025-09-26 0001275014 us-gaap:ServiceMember 2026-06-27 2026-09-25 0001275014 us-gaap:ServiceMember 2025-06-28 2025-09-26 0001275014 us-gaap:...
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026067880/uctt-20260925.htm
- INTEVAC INC (IVAC) 10 hits, 10-K filed 2025-02-14 [not checked yet]
  > Capital expenditures for fiscal 2025 are projected to be approximately $1.4 million related to network infrastructure and security, and laboratory and test equipment to support our R&D programs.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525027255/d847873d10k.htm
- ONE STOP SYSTEMS, INC. (OSS) 9 hits, 10-K filed 2026-03-18 [not checked yet]
  > This change is attributable to a decrease in the number of short-term investments redeemed in the current year as compared to the prior year and to cash expenditures related to patent filing costs, partially offset by lower capital expenditures for demonstration assets and test equipment.
  https://www.sec.gov/Archives/edgar/data/1394056/000119312526114051/oss-20251231.htm
- PHINIA INC. (PHIN) 9 hits, 10-K filed 2026-02-12 [not checked yet]
  > Its product portfolio includes a wide range of products as well as maintenance, test equipment and vehicle diagnostics solutions.
  https://www.sec.gov/Archives/edgar/data/1968915/000196891526000023/phin-20251231.htm
- COHU INC (COHU) 8 hits, 10-K filed 2026-02-17 [not checked yet]
  > Our Products and Services Cohu is a leading supplier of semiconductor test automation and interface solutions, and a growing provider of semiconductor test equipment, inspection and metrology solutions, and software analytics to optimize semiconductor manufacturing yield and productivity.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm

Buyers (they say they purchase it): CALIX, INC (CALX); Ballard Power Systems Inc. (BLDP); Distribution Solutions Group, Inc. (DSGR); CCO HOLDINGS LLC (no ticker); CHARTER COMMUNICATIONS, INC. /MO/ (CHTR, CHTRP); CHIPMOS TECHNOLOGIES INC (IMOS); COGNEX CORP (CGNX); MKS INSTRUMENTS INC (MKSI)

## Probe cards and wafer probers

Wafer sort contact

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

## Test handlers, burn-in systems and SLT cells

Needed for package-level test capacity

- COHU INC (COHU) 9 hits, 10-K filed 2026-02-17 [not checked yet]
  > Previously, he was Vice President and General Manager for Digital Test Handlers from January 2017 until October 2018 and served as Vice President Sales and Service, Americas from May 2016 to January 2017.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm

## Dry vacuum pumps and gate valves

Process chambers need dry pumps.

- CLEAN HARBORS INC (CLH) 6 hits, 10-K filed 2026-02-18 [not checked yet]
  > These services include liquid and dry vacuum services, hydro-blasting, dewatering and materials processing, leak detection and repair, tank cleaning, specialty mechanical services, vapor control, water and chemical hauling, foam cleaning, steam cleaning, ultrasonic cleaning technology and temporary housing services.
  https://www.sec.gov/Archives/edgar/data/822818/000082281826000009/clh-20251231.htm
- Viomi Technology Co., Ltd (VIOT) 2 hits, 20-F filed 2024-04-25 [not checked yet]
  > We also expanded our cleanliness product category by introducing the Cyber series of our smart wet/dry vacuum cleaner and mop in the second half of 2021.
  https://www.sec.gov/Archives/edgar/data/1742770/000110465924051949/viot-20231231x20f.htm

## Ceramic and quartz chamber parts (electrostatic chucks, SiC rings, quartz tubes, showerheads)

Consumable high-purity parts inside every etch and CVD chamber.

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

## Precision machined modules, weldments and frame assemblies outsourced by tool makers

Large share of tool cost is outsourced subsystems.

- ARES CAPITAL CORP (ARCC) 24 hits, 10-Q filed 2026-10-27 [not checked yet] [weak match]
  > (4)(13) Manufacturer of precision machined components for defense and high-tech industrial platforms First lien senior secured loan 10.60 % PIK SOFR (S) 6.75 % 07/2025 07/2030 16.5 16.4 16.5 (2)(9) Class A-2 Units 07/2025 6,310 — 0.6 (2) 16.4 17.1 Allclear Commercial Inc., Allclear Military Inc., Allclear Space Inc., and Allclear Group LLC (13) Provider of military aircraft aftermarket parts and distribution, repair and logistics services First lien senior secured loan 10.01 % SOFR (S) 5.50 % 05/2025 05/2030 2.8 2.1 2.8 (2)(9) First lien senior secured loan 11.01 % ( 2.00 % PIK) SOFR (S) 6.50...
  https://www.sec.gov/Archives/edgar/data/1287750/000162828026067383/arcc-20260930.htm
- SANMINA CORP (SANM) 13 hits, 10-K filed 2026-11-17 [not checked yet]
  > Components include advanced PCBs, backplanes and backplane assemblies, cable assemblies, fabricated metal parts, precision machined parts, and plastic injected molded parts.
  https://www.sec.gov/Archives/edgar/data/897723/000089772326000048/sanm-20261003.htm
- BROADWIND, INC. (BWEN) 12 hits, 10-Q filed 2026-11-12 [not checked yet]
  > The Company’s segments and their product and service offerings are summarized below: Gearing The Company provides gearing, gearboxes and precision machined components to a broad set of customers in diverse markets including: power generation, onshore and offshore oil and gas fracking and drilling, material handling, wind energy, surface and underground mining, steel, infrastructure, marine, defense, and other industrial markets.
  https://www.sec.gov/Archives/edgar/data/1120370/000143774926036491/bwen20260930_10q.htm
- Sidus Space Inc. (SIDU) 11 hits, 10-Q filed 2026-08-13 [not checked yet]
  > We have manufactured various products including fluid, hydraulic and pneumatic systems, electrical control systems, cable harnesses, hardware lifting frames, umbilical plates, purge and hazardous gas disconnects, frangible bolts, reef cutters, wave guides, customized platforms, and other precision machined and electrical component parts for all types of launch vehicles, ground, flight and satellite systems.
  https://www.sec.gov/Archives/edgar/data/1879726/000149315226037731/form10-q.htm
- HELIOS TECHNOLOGIES, INC. (HLIO) 6 hits, 10-K filed 2026-03-03 [not checked yet]
  > Schultes is a highly trusted specialist in manufacturing precision machined components and assemblies for customers requiring very tight tolerances, superior quality, and exceptional value-added manufacturing processes.
  https://www.sec.gov/Archives/edgar/data/1024795/000119312526087747/hlio-20260103.htm
- INTERLINK ELECTRONICS INC (LINK) 6 hits, 10-K filed 2026-03-26 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/828146/000110465926035244/link-20251231x10k.htm
- NUCOR CORP (NUE) 6 hits, 10-K filed 2026-02-25 [not checked yet]
  > These facilities produce cold-drawn, turned, ground and polished steel bars that are used extensively for shafting and other precision machined applications.
  https://www.sec.gov/Archives/edgar/data/73309/000119312526071575/nue-20251231.htm
- BARNES GROUP INC (B) 5 hits, 10-Q filed 2024-10-29 [not checked yet]
  > Aerospace is a global manufacturer of complex fabricated and precision machined components and assemblies for turbine engines, nacelles and structures for both commercial and defense-related aircraft.
  https://www.sec.gov/Archives/edgar/data/9984/000000998424000136/b-20240930.htm
- Palladyne AI Corp. (PDYN) 5 hits, 10-Q filed 2026-11-10 [not checked yet]
  > Product revenue also includes the sale of current and legacy hardware products, including the BRAIN family of guidance and navigation computer chips, and the sale of precision machined and fabricated components, subassemblies and structures and integrated assembly services for both defense and commercial customers in a variety of industries.
  https://www.sec.gov/Archives/edgar/data/1826681/000119312526454426/pdyn-20260930.htm
- CELESTICA INC (CLS) 4 hits, 10-K filed 2025-03-03 [not checked yet]
  > 10 Complex Mechanical Assembly We provide systems integration and precision machined components to our Capital Equipment customers.
  https://www.sec.gov/Archives/edgar/data/1030894/000103089425000014/cls-20241231.htm
- INTEVAC INC (IVAC) 4 hits, 10-K filed 2025-02-14 [not checked yet]
  > Valencia was Western Regional Sales Manager at Maine Machine, a manufacturer of high tolerance precision machined components and assemblies.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525027255/d847873d10k.htm
- AUTOLIV INC (ALV) 3 hits, 10-Q filed 2026-04-17 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1034670/000119312526160472/alv-ex4_7.htm
- HEXCEL CORP /DE/ (HXL) 3 hits, 10-K filed 2026-02-11 [not checked yet]
  > Engineered Products The Engineered Products segment manufactures and markets composite structures and precision machined honeycomb parts primarily for use in the aerospace industry.
  https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [not checked yet]
  > Our precision machined products can be used in both wet and dry applications and include both small- and large‑format machining applications.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- PRO DEX INC (PDEX) 3 hits, 10-Q filed 2026-10-29 [not checked yet]
  > Beginning in fiscal 2026, we began selling precision machined parts and assemblies for the aerospace and defense industries through our newly acquired subsidiary, Advanced Precision Machining, LLC (“APM”).
  https://www.sec.gov/Archives/edgar/data/788920/000107997326001410/pdex_10q-093026.htm

Buyers (they say they purchase it): PHINIA INC. (PHIN)

## High-purity tungsten metal powder for WF6

WF6 is made by fluorinating tungsten metal; China controls most tungsten

No suppliers found.


## Gas purification, high-purity cylinders, valves and fluorine electrolysis cells

Needed to expand NF3/WF6 plants and delivery

- ENTEGRIS INC (ENTG) 9 hits, 10-K filed 2026-02-11 [not checked yet]
  > Our GateKeeper® gas purifiers and large, facility-wide gas purification systems provide continuous purified gas supply to customer fabs from the point of creation on the gas pads to the point-of-use at the wafer by chemically reacting and absorbing contaminants, effectively removing gaseous contaminants down to part-per-trillion levels.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- Arq, Inc. (ARQ) 6 hits, 10-K filed 2026-03-10 [not checked yet]
  > Key markets for AC products include treatment of drinking and waste waters, industrial and renewable gas purification and odor removal, automotive gasoline emission control, soil and ground water remediation, food and beverage process and product purification and removal of pollutants from emissions produced by coal-fired electrical generation and other industrial processes.
  https://www.sec.gov/Archives/edgar/data/1515156/000151515626000021/arq-20251231.htm
- LIQTECH INTERNATIONAL INC (LIQT) 4 hits, 10-K filed 2026-02-27 [not checked yet]
  > Diesel Particulate Filters (DPFs) for Gas Purification We offer diesel particulate filters for exhaust emission control solutions to the verified retrofit and original equipment manufacturer (OEM) markets through our direct sales force and distributors specializing in sales to end users.
  https://www.sec.gov/Archives/edgar/data/1307579/000143774926005983/liqt20251231_10k.htm

Buyers (they say they purchase it): DONALDSON Co INC (DCI)

## Neon, xenon and helium recovery and recycling systems

Reduces fab dependence on new supply

- Aptiv PLC (APTV) 18 hits, 10-K filed 2026-02-06 [not checked yet]
  > Ukraine and Russia are significant global producers of raw materials used in our supply chain, including copper, aluminum, palladium and neon gases.
  https://www.sec.gov/Archives/edgar/data/1521332/000152133226000009/aptv-20251231.htm
- ONTO INNOVATION INC. (ONTO) 7 hits, 10-K filed 2026-02-24 [not checked yet]
  > For example, the Ukraine–Russia geographic region is a major source of critical raw materials used for semiconductor manufacturing (such as neon and palladium), and any supply chain disruptions or shortages of such materials due to the ongoing conflict in that region could impact our customers in a manner that reduces demand for our products.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ACTELIS NETWORKS INC (ASNS) 6 hits, 10-K filed 2026-03-18 [not checked yet]
  > Our operations would be particularly vulnerable to potential interruptions in the supply of certain critical materials and metals, such as neon gas and palladium, which are used in semiconductor manufacturing.
  https://www.sec.gov/Archives/edgar/data/1141284/000121390026030942/ea0280379-10k_actelis.htm
- Corsair Gaming, Inc. (CRSR) 6 hits, 10-K filed 2026-02-25 [not checked yet] [weak match]
  > 10-K false FY 0001743759 P2Y http://fasb.org/us-gaap/2025#AccountingStandardsUpdate202309Member P2M http://fasb.org/us-gaap/2025#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2025#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2025#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025...
  https://www.sec.gov/Archives/edgar/data/1743759/000119312526067833/crsr-20251231.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23 [not checked yet]
  > Although the impact of the Russia/Ukraine conflict on our supply chain has not been significant, some sub-tier suppliers providing raw materials such as palladium, neon gas, and high-grade aluminum are partially dependent on supply from the regions that may be impacted by the conflict.
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm
- Kornit Digital Ltd. (KRNT) 6 hits, 20-F filed 2026-03-26 [not checked yet]
  > This platform is also equipped with Neon applications and a proprietary consumable called ProGuard, which acts as a barrier between the fabric and print and promotes the inhibition of dye migration.
  https://www.sec.gov/Archives/edgar/data/1625791/000121390026034707/ea0282980-20f_kornit.htm
- Perfect Moment Ltd. (PMNT) 6 hits, 10-K filed 2026-06-29 [not checked yet]
  > He is CEO of GORE Technologies AG and COO of Neon Equity AG.
  https://www.sec.gov/Archives/edgar/data/1849221/000149315226030418/form10-k.htm
- UNITED BREWERIES CO INC (CCU) 6 hits, 20-F filed 2026-04-29 [not checked yet]
  > 2.26 Other expenses by function Other expenses by function mainly include advertising and promotion expenses, depreciation of assets sold, selling expenses, marketing costs (sets, signs, and neon signs at customer facilities) and marketing and sales staff remuneration and compensation.
  https://www.sec.gov/Archives/edgar/data/888746/000129281426002680/ccuform20f_2025.htm
- VEECO INSTRUMENTS INC (VECO) 6 hits, 10-K filed 2026-02-25 [not checked yet] [weak match]
  > VEECO INSTRUMENTS INC_December 31, 2025 http://xbrl.sec.gov/country/2025#US http://xbrl.sec.gov/country/2025#US http://xbrl.sec.gov/country/2025#US P0D P1Y P1Y P10D P7Y 1 P1Y http://www.veeco.com/20251231#AccruedAndOtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OperatingLeaseLiabilityNoncurrent http://www.veeco.com/20251231#AccruedAndOtherLiabilitiesCurrent http://www.veeco.com/20251231#AccruedAndOtherLiabilitiesCurrent http://www.veeco.com/20251231#AccruedAndOtherLiabilitiesCurrent 0000103145 2025 FY false http://fasb.org/us-gaap/2025#FairValueInputsLevel2Member http://fasb.org/us-gaap/...
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- MICROCHIP TECHNOLOGY INC (MCHP, MCHPP) 5 hits, 10-K filed 2026-05-21 [not checked yet]
  > Although we do not purchase significant amounts of materials, components or equipment from Russia, Belarus, or Ukraine, the broader semiconductor industry relies on raw materials sourced from these regions - such as neon, palladium, cesium, rubidium, and nickel.
  https://www.sec.gov/Archives/edgar/data/827054/000082705426000016/mchp-20260331.htm
- Captivision Inc. (CAPT, CAPTW) 4 hits, 20-F/A filed 2024-05-24 [not checked yet]
  > In the 1940s, second generation architectural lighting began in the form of neon lighting that could start to tell crude stories using pictograms.
  https://www.sec.gov/Archives/edgar/data/1967478/000095017024064670/capt-20231231.htm
- Interactive Strength, Inc. (TRNR) 4 hits, 10-K filed 2026-03-31 [not checked yet]
  > For example, as Russia and Ukraine produce a significant portion of certain key raw materials used in semiconductor manufacturing such as neon and palladium, Russia’s invasion of Ukraine could exacerbate the ongoing semiconductor supply chain issues.
  https://www.sec.gov/Archives/edgar/data/1785056/000119312526134836/trnr-20251231.htm
- NWTN, Inc. (AIIO, AIIOW) 4 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 20-F ☐ REGISTRATION STATEMENT PURSUANT TO SECTION 12(b) OR (g) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☒ ANNUAL REPORT PURSUANT TO SECTION 13 or 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the Fiscal Year Ended December 31 , 2025 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the transition period from _________ to __________ OR ☐ SHELL COMPANY REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 Date of event requiring this shell compa...
  https://www.sec.gov/Archives/edgar/data/1932737/000121390026050409/ea0287799-20f_roboaiinc.htm
- Polyrizon Ltd. (PLRZ) 4 hits, 20-F filed 2026-03-25 [not checked yet]
  > Ltd., Troikaa Pharmaceuticals Ltd., and Neon Laboratories Limited.
  https://www.sec.gov/Archives/edgar/data/1893645/000121390026034198/ea0282602-20f_polyrizon.htm
- SatixFy Communications Ltd. (SATX, STXYF) 4 hits, 20-F filed 2025-04-01 [not checked yet]
  > Additionally, the Russia-Ukraine conflict has an adverse impact on the supply of certain commodities used in the fabrication of silicon chips (such as neon gas), of which Ukraine and Russia were significant producers.
  https://www.sec.gov/Archives/edgar/data/1915403/000117891325001156/zk2532913.htm

Buyers (they say they purchase it): XBP Global Holdings, Inc. (XBP, XBPEW); First Eagle Private Credit Fund (no ticker); BOSTON BEER CO INC (SAM); IMAX CORP (IMAX); LINDE PLC (LIN); Texas Roadhouse, Inc. (TXRH); dLocal Ltd (DLO); ALPINE IMMUNE SCIENCES, INC. (no ticker)

## High-purity alumina, AlN, SiC and yttria powders

Raw powder purity and particle size set plasma resistance and particle shedding.

- SASOL LTD (SASOF, SSL) 4 hits, 20-F filed 2026-09-01 [not checked yet]
  > Advanced Materials Advanced Materials specialises in developing high-purity alumina, a critical material with the ability to be engineered to meet precise physical and chemical requirements.
  https://www.sec.gov/Archives/edgar/data/314590/000110465926104048/ssl-20260630x20f.htm
- Energy Recovery, Inc. (ERII) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > Alumina ceramic components for our PX products are manufactured in-house from high-purity alumina to the final product.
  https://www.sec.gov/Archives/edgar/data/1421517/000142151726000022/erii-20251231.htm
- SCANDIUM INTERNATIONAL MINING CORP. (SCYYF) 3 hits, 10-K filed 2024-04-01 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1408146/000143774924010242/scy20231231_10k.htm
- RIO TINTO PLC (RIO, RTPPF) 2 hits, 20-F filed 2025-02-20 [not checked yet]
  > Providing the materials and minerals essential to the energy transition – In Australia, we advocated for the inclusion of copper, aluminium, alumina and bauxite into Australia’s revised Critical Minerals List as they are central to the clean energy transition (high-purity alumina was already on the list).
  https://www.sec.gov/Archives/edgar/data/863064/000162828025006642/rio-20241231.htm

Buyers (they say they purchase it): Welsbach Technology Metals Acquisition Corp. (EMAT)

## Yttria and yttrium-oxyfluoride coating materials

Plasma-resistant surface layer for chamber parts.

- IPERIONX Ltd (IPX) 1 hits, 20-F filed 2026-09-29 [not checked yet]
  > Zircon is also a vital domestic feedstock for zircon-based supply chains linked to nuclear and ultra-high-temperature alloys and emphasizing the Project’s ability to pair zircon production with yttrium supply for yttria-stabilized zirconia (YSZ) applications.
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm

Buyers (they say they purchase it): Scage Future (SCAG, SCAGW)

## Hot presses, sintering furnaces and precision grinding/lapping machines

Needed to add ESC and ceramic capacity (hypothesis).

- SCI Engineered Materials, Inc. (SCIA) 14 hits, 10-Q filed 2026-07-30 [not checked yet]
  > New initiatives are being pursued that utilize our vacuum hot presses, cold isostatic press, and kilns for increased production and development projects, including specialty diffusion bonding processes.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926088472/scia-20260630x10q.htm

## Deposition, etch, and capacitor-high-aspect-ratio process tools for DRAM

DRAM capacitors need high-aspect-ratio etch and ALD high-k dielectric; Lam, Applied Materials, Tokyo Electron, Hitachi High-Tech, ASM International, Wonik IPS, Jusung supply.

- KLA CORP (KLAC) 21 hits, 10-Q filed 2026-10-29 [not checked yet]
  > Specialty Semiconductor Process The Specialty Semiconductor Process segment develops and sells advanced vacuum deposition and etching process tools, which are used by a broad range of specialty semiconductor customers, including manufacturers of microelectromechanical systems (“MEMS”), radio frequency (“RF”) communication chips and power semiconductors for automotive and industrial applications.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- ENTEGRIS INC (ENTG) 18 hits, 10-Q filed 2026-10-29 [not checked yet]
  > • The Materials Solutions segment, or MS, provides materials-based solutions, such as chemical vapor and atomic layer deposition materials, chemical mechanical planarization (“CMP”) slurries and pads, ion implantation specialty gases, formulated etch and clean materials, and other specialty materials that enable our customers to achieve better device performance and faster time to yield, while providing for lower total cost of ownership.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- SCI Engineered Materials, Inc. (SCIA) 17 hits, 10-Q filed 2026-10-29 [not checked yet]
  > The Company operates in one segment as a global supplier and manufacturer of advanced materials for Physical Vapor Deposition (“PVD”) thin film applications.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926119901/scia-20260930x10q.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04 [not checked yet]
  > There are many different process steps in forming patterned wafers, such as deposition, etching, masking, and doping, where the microchips are created but remain on the silicon wafer.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20 [not checked yet]
  > The Semiconductor Systems segment includes semiconductor capital equipment to enable materials engineering steps including etch, rapid thermal processing, deposition, chemical mechanical planarization, metrology and inspection, wafer packaging, and ion implantation.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 15 hits, 10-Q filed 2026-11-05 [not checked yet]
  > We design, manufacture and integrate our own analog and digital lasers using a proprietary Molecular Beam Epitaxy ("MBE"), and Metal Organic Chemical Vapor Deposition ("MOCVD") alternative processes for the fabrication of lasers.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- ASHLAND INC. (ASH) 15 hits, 10-K filed 2026-11-20 [not checked yet]
  > Products help improve desired functional outcomes through rheology modification and control, water retention, workability, adhesive strength, binding power, film formation, deposition and suspension and emulsification.
  https://www.sec.gov/Archives/edgar/data/1674862/000119312526469716/ash-20260930.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet] [weak match]
  > axti20261101_10q.htm 0001051627 AXT INC false --12-31 Q3 2026 232 164 0.001 0.001 2,000 2,000 883 883 883 883 8,361 8,229 0.001 0.001 120,000 70,000 65,574 65,574 55,237 55,237 3 0 0 0 0 0 0 0 0 85.5 85.5 85.5 75.0 58.5 39 25 40 32,417 0 0 0 0 0 0 0 0 0 0 4 3 12 1 0 0 0 0 0 4 0 100 100 883,000 883,000 883,000 0.001 1 1 1 2 5 5 0 5 5 1 1 12 0 1 0.25 1 1 1 5 3 5 false false false false Certificates of deposit with original maturities of more than three months. As of September 30, 2026, Tongmei’s noncontrolling interests and redeemable noncontrolling interests totaled approximately 14.5%. AXT rem...
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Clene Inc. (CLNN) 15 hits, 10-Q filed 2026-11-04 [not checked yet]
  > Many traditional methods of nanoparticle synthesis involve the unavoidable deposition of potentially toxic organic residues and stabilizing surfactants on the particle surfaces.
  https://www.sec.gov/Archives/edgar/data/1822791/000143774926034776/clnn20260930_10q.htm
- Dragonfly Energy Holdings Corp. (DFLI, DFLIW) 15 hits, 10-Q filed 2026-11-13 [not checked yet]
  > Our patented dry deposition process is chemistry agnostic - meaning it can produce battery cells across a variety of chemistries - and is less capital intensive, uses less energy, and can produce cells in a smaller manufacturing footprint, leading to a lower total cost of manufacturing.
  https://www.sec.gov/Archives/edgar/data/1847986/000149315226051865/form10-q.htm
- ADVANCED ENERGY INDUSTRIES INC (AEIS) 12 hits, 10-Q filed 2026-11-02 [not checked yet]
  > Our plasma power products enable innovation in complex semiconductor and thin film plasma processes such as dry etch and deposition.
  https://www.sec.gov/Archives/edgar/data/927003/000092700326000039/aeis-20260930x10q.htm
- Amplify Energy Corp. (AMPY) 12 hits, 10-Q filed 2026-11-09 [not checked yet]
  > When used to support proved reserves, analogous reservoir refers to a reservoir that shares all of the following characteristics with the reservoir of interest: (i) the same geological formation (but not necessarily in pressure communication with the reservoir of interest); (ii) the same environment of deposition; (iii) similar geologic structure; and (iv) the same drive mechanism.
  https://www.sec.gov/Archives/edgar/data/1533924/000110465926124496/ampy-20260930x10q.htm
- Amprius Technologies, Inc. (AMPX, AMPX-WT) 12 hits, 10-Q filed 2025-11-06 [not checked yet]
  > Some of the processes in the manufacturing of our silicon anodes require chemical vapor deposition, for which equipment is more costly than those involved in standard anode production techniques.
  https://www.sec.gov/Archives/edgar/data/1899287/000162828025050308/ampx-20250930.htm
- Element Solutions Inc (ESI) 12 hits, 10-K filed 2026-02-18 [not checked yet]
  > ViaForm Distribution Rights The rights to sell the Company's ViaForm® electrochemical deposition products directly to customers.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000018/esi-20251231.htm
- LAM RESEARCH CORP (LRCX) 12 hits, 10-Q filed 2026-10-22 [not checked yet] [weak match]
  > lrcx-20260927 false 2027 Q1 0000707549 June 27 P1Y P2Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares lrcx:region lrcx:primary_market xbrli:pure lrcx:financial_institution lrcx:segment 0000707549 2026-06-29 2026-09-27 0000707549 2026-10-20 0000707549 2025-06-30 2025-09-28 0000707549 2026-09-27 0000707549 2026-06-28 0000707549 2025-06-29 0000707549 2025-09-28 0000707549 us-gaap:CommonStockMember 2026-06-28 0000707549 us-gaap:AdditionalPaidInCapitalMember 2026-06-28 0000707549 us-gaap:TreasuryStockCommonMember 2026-06-28 0000707549 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2026-06-28...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000054/lrcx-20260927.htm

Buyers (they say they purchase it): Dalrada Technology Group, Inc. (DHTI); EASTMAN KODAK CO (KODK); Xometry, Inc. (XMTR); PLIANT THERAPEUTICS, INC. (PLRX); Sports Entertainment Gaming Global Corp (SEGG); aTYR PHARMA INC (ATYR); AMARC RESOURCES LTD (AXREF); Entera Bio Ltd. (ENTX)

## MEMS probe pins, ceramic and space-transformer substrates for probe cards

Needle and ceramic substrate quality sets probe card performance.

- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > The high capital investment and other costs associated with the development of MEMS probe cards and the time and high cost of the customer evaluation process represent significant barriers to entry for this type of technology.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm

## Memory ATE test systems and wafer probers

Testers are needed to expand test capacity.

- ASTRONICS CORP (ATRO, ATROB) 16 hits, 10-K filed 2026-02-26 [not checked yet]
  > Our products and services include advanced, high-performance electrical power generation, distribution and motion systems, lighting and safety systems, avionics products, systems certification, aircraft structures and automated test systems.
  https://www.sec.gov/Archives/edgar/data/8063/000000806326000021/atro-20251231.htm
- AEHR TEST SYSTEMS (AEHR) 12 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > aehr_10q.htm 0001040470 false --12-31 Q1 2027 0.01 0.01 10000000 10000000 0 0 0 0 0 0 0.01 0.01 75000000 75000000 32663000 32491000 32480000 0 false false false false 200000 200000 400000 300000 400000 400000 0001040470 2026-06-27 2026-09-25 0001040470 country:US 2026-05-29 0001040470 aehr:InternationalMember 2026-05-29 0001040470 aehr:InternationalMember 2026-06-26 0001040470 aehr:InternationalMember 2026-09-25 0001040470 country:US 2026-06-26 0001040470 country:US 2026-09-25 0001040470 aehr:NonvestedRSUActivtyMember 2026-09-25 0001040470 aehr:NonvestedRSUActivtyMember 2026-06-27 2026-09-25 0...
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- ATS Corp /ATS (ATS) 12 hits, 40-F filed 2026-05-28 [not checked yet]
  > On April 1, 2003, ATS was further amalgamated with Canadian Induction Processing Ltd., ATS Test Systems Inc., ATS Omex Inc.
  https://www.sec.gov/Archives/edgar/data/1394832/000139483226000015/ats-annualinformationformx.htm
- ZenaTech, Inc. (ZENA) 12 hits, 20-F/A filed 2026-05-04 [not checked yet]
  > The Company’s drone test systems also have the potential to cause injury, death or property damage in the event that they are misused, malfunction or fail to operate properly due to unknown defects or errors.
  https://www.sec.gov/Archives/edgar/data/1997403/000137647426000330/zena-20251231_20fz.htm
- IMPINJ INC (PI) 10 hits, 10-Q filed 2026-04-29 [not checked yet]
  > For example, in April 2023 we acquired Voyantic Oy, a global provider of RFID (primarily RAIN and NFC) inlay and label design, manufacturing and test systems.
  https://www.sec.gov/Archives/edgar/data/1114995/000119312526191810/pi-20260331.htm
- Kimball Electronics, Inc. (KE) 9 hits, 10-K filed 2026-08-19 [not checked yet]
  > 49 Note 3 Sale of GES Following approval by our Board of Directors, on July 31, 2024, we entered into a definitive agreement and closed on the sale of 100% of the equity interests in GES to Averna Test Systems, Inc., resulting in cash proceeds after costs to sell of $ 18.5 million at the time of closing.
  https://www.sec.gov/Archives/edgar/data/1606757/000160675726000032/ke-20260630.htm
- DUCOMMUN INC /DE/ (DCO) 8 hits, 10-K/A filed 2026-05-08 [not checked yet]
  > In response to customer needs and utilizing our in-depth engineering expertise, Electronic Systems is also considered a leading supplier of engineered products, including illuminated pushbutton switches and panels for aviation and test systems, microwave and millimeter switches and filters for radio frequency systems and test instrumentation, motors and resolvers for motion control, and lightning diversion systems.
  https://www.sec.gov/Archives/edgar/data/30305/000162828026032536/dco-20251231.htm
- LINCOLN ELECTRIC HOLDINGS INC (LECO) 8 hits, 10-K filed 2026-02-25 [not checked yet]
  > RedViking specializes in the development and integration of state-of-the-art autonomous guided vehicles and mobile robots, custom assembly and dynamic test systems, and proprietary manufacturing execution system software.
  https://www.sec.gov/Archives/edgar/data/59527/000005952726000006/leco-20251231x10k.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > ​ To test systems revenue recognition, we reconciled revenue recognized to the Company’s general ledger to test completeness and performed substantive test of details over significant transactions deemed to be key items and a representative sample of the remaining transactions.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- BIO-RAD LABORATORIES, INC. (BIO, BIO-B) 6 hits, 10-K filed 2026-02-13 [not checked yet]
  > Clinical Diagnostics Segment Our Clinical Diagnostics segment designs, manufactures, markets, and supports diagnostic test systems, informatics solutions, test kits, and specialized quality controls for clinical laboratories in the global diagnostics market.
  https://www.sec.gov/Archives/edgar/data/12208/000001220826000010/bio-20251231.htm
- BIODESIX INC (BDSX) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > Several of the components for certain of the Company's sample collection kits, test reagents, and test systems are obtained from single-source suppliers.
  https://www.sec.gov/Archives/edgar/data/1439725/000119312526076547/bdsx-20251231.htm
- CHARLES RIVER LABORATORIES INTERNATIONAL, INC. (CRL) 6 hits, 10-K filed 2026-02-18 [not checked yet]
  > We have expertise in the design and execution of development programs in support of a broad diversity of therapeutic modalities in numerous laboratory species and test systems.
  https://www.sec.gov/Archives/edgar/data/1100682/000110068226000022/crl-20251227.htm
- COHU INC (COHU) 6 hits, 10-K filed 2026-02-17 [not checked yet]
  > For example, we depend upon Jabil to manufacture most of our semiconductor test systems from its facility located in Malaysia.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > Our thermal subsystems include thermal chucks and other test systems used in probe stations and other applications where precise temperature management is required.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- HAWKINS INC (HWKN) 6 hits, 10-K filed 2026-05-13 [not checked yet] [weak match]
  > Oldenkamp was with MTS Systems Corporation, a supplier of high-performance test systems and sensors, where he served as Chief Financial Officer from 2015 to May 2017 and as Vice President of Finance for the MTS Test business from 2014 to 2015, and with Nilfisk-Advance, Inc., a global manufacturer of professional cleaning equipment, where he served as Americas Operations Chief Financial Officer and Vice President from 2012 to 2014. 3 Drew M. Grahek has been our Vice President - Operations since September 2018. Prior to joining Hawkins, Mr. Grahek was Adjunct Faculty at the University of Minneso...
  https://www.sec.gov/Archives/edgar/data/46250/000004625026000018/hwkn-20260329.htm

Buyers (they say they purchase it): AT&T INC. (T, T-PA, T-PC, TBB); HEALTHEQUITY, INC. (HQY); Sleep Number Corp (SNBR); QUEST DIAGNOSTICS INC (DGX); Roblox Corp (RBLX); IMMUNIC, INC. (IMUX); NuCana plc (NCNA)

## Burn-in boards and sockets

Hold parts in ovens during burn-in.

- TRIO-TECH INTERNATIONAL (TRT) 9 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01 [not checked yet]
  > However, we often design and outsource the manufacturing of test interface products such as load boards, probe cards, system level test boards, burn-in boards and required kits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06 [not checked yet]
  > Revenue from package level burn-in systems increased by $10.9 million, while revenue from wafer-level burn-in contactors and package level burn-in boards and modules increased by a combined $10.9 million.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm

## E-beam mask writers (multi-beam and VSB)

NuFlare, IMS Nanofabrication, Mycronic (laser); few makers

No suppliers found.


## Linear and planar motors with rare-earth magnets

Drive force without contact.

- Graham Holdings Co (GHC) 24 hits, 10-Q filed 2026-10-29 [not checked yet] [weak match]
  > ghc-20260930 false 2026 Q3 0000104889 12/31 51 xbrli:shares iso4217:USD iso4217:USD xbrli:shares ghc:televisionStation ghc:automotiveDealership ghc:schools ghc:country ghc:business xbrli:pure iso4217:GBP ghc:numberOfRetireesAndBeneficiaries ghc:company ghc:investment ghc:claim ghc:segment 0000104889 2026-01-01 2026-09-30 0000104889 us-gaap:CommonClassAMember 2026-10-23 0000104889 us-gaap:CommonClassBMember 2026-10-23 0000104889 us-gaap:ServiceMember 2026-07-01 2026-09-30 0000104889 us-gaap:ServiceMember 2025-07-01 2025-09-30 0000104889 us-gaap:ServiceMember 2026-01-01 2026-09-30 0000104889 us-...
  https://www.sec.gov/Archives/edgar/data/104889/000162828026068026/ghc-20260930.htm
- Varex Imaging Corp (VREX) 24 hits, 10-K filed 2026-11-23 [not checked yet]
  > Business Overview Varex Imaging Corporation is a leading innovator, designer and manufacturer of X-ray imaging components including X-ray tubes, flat panel and photon counting detectors and accessories, linear accelerators, image software processing solutions, and stand-alone X-ray based systems for Industrial applications.
  https://www.sec.gov/Archives/edgar/data/1681622/000168162226000086/var-20261002.htm
- Domtar CORP (no ticker) 21 hits, 10-Q filed 2026-10-28 [not checked yet] [weak match]
  > 10-Q Q3 false --12-31 0001381531 true http://fasb.org/us-gaap/2026#RelatedPartyMember http://fasb.org/us-gaap/2026#RelatedPartyMember 0001381531 us-gaap:RetainedEarningsMember 2026-09-30 0001381531 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2025-06-30 0001381531 us-gaap:OtherComprehensiveIncomeLossNetOfTax 2025-01-01 2025-12-31 0001381531 ck0001381531:AntiDumpingDutiesMember 2022-08-09 2023-07-31 0001381531 ck0001381531:PaperAndPackagingMember 2025-12-31 0001381531 us-gaap:OperatingSegmentsMember ck0001381531:MarketPulpProductMember 2025-07-01 2025-09-30 0001381531 us-gaap:FairValueInpu...
  https://www.sec.gov/Archives/edgar/data/1381531/000119312526435946/ck0001381531-20260930.htm
- INTEST CORP (INTT) 18 hits, 10-Q filed 2026-11-06 [not checked yet]
  > To estimate the fair value of the contingent consideration at the acquisition date, an option-based income approach using a Monte Carlo simulation model was utilized due to the non-linear payout structure.
  https://www.sec.gov/Archives/edgar/data/1036262/000103626226000067/intt-20260930.htm
- KADANT INC (KAI) 18 hits, 10-Q filed 2026-11-10 [not checked yet]
  > Actual adjusted EBITDA between 100 % and 115 % of the target adjusted EBITDA results in an adjustment using a straight-line linear scale between 100 % and 150 % of the target RSU amount.
  https://www.sec.gov/Archives/edgar/data/886346/000088634626000064/kai-20261003.htm
- QUANTUM CORP /DE/ (QMCO) 16 hits, 10-Q filed 2026-11-09 [not checked yet]
  > Royalty Revenue We receive royalties from third parties that license our linear-tape open media patents through our membership in the linear-tape open consortium.
  https://www.sec.gov/Archives/edgar/data/709283/000162828026072228/qtm-20260930.htm
- VALMONT INDUSTRIES INC (VMI) 15 hits, 10-Q filed 2026-10-27 [not checked yet]
  > Agriculture : This segment consists of the manufacture of center pivot and linear irrigation equipment components for agricultural markets, including aftermarket parts and tubular products, and advanced technology solutions for precision agriculture.
  https://www.sec.gov/Archives/edgar/data/102729/000010272926000050/vmi-20260926x10q.htm
- ACCURAY INC (ARAY) 14 hits, 10-Q filed 2026-11-06 [not checked yet]
  > The Section 301 tariffs affect component parts including the linear accelerator for our CyberKnife platforms, which we manufacture in China and import into the U.S., as well as other components that we import into the U.S.
  https://www.sec.gov/Archives/edgar/data/1138723/000143774926035560/aray20260930_10q.htm
- Actinium Pharmaceuticals, Inc. (ATNM) 14 hits, 10-Q filed 2026-11-16 [not checked yet]
  > The DOE is also producing Ac-225 from a recently developed alternative route for Ac-225 production via a linear accelerator that is currently being evaluated by us.
  https://www.sec.gov/Archives/edgar/data/1388320/000121390026120788/ea0308770-10q_actinium.htm
- COMSCORE, INC. (SCOR) 12 hits, 10-Q filed 2026-11-16 [not checked yet] [weak match]
  > scor-20260930 false 2026 Q3 0001158172 12/31 P3M P1Y P1Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure scor:segment scor:director 0001158172 2026-01-01 2026-09-30 0001158172 2026-11-05 0001158172 2026-09-30 0001158172 2025-12-31 0001158172 us-gaap:RelatedPartyMember 2026-09-30 0001158172 us-gaap:RelatedPartyMember 2025-12-31 0001158172 us-gaap:NonrelatedPartyMember 2026-09-30 0001158172 us-gaap:NonrelatedPartyMember 2025-12-31 0001158172 scor:SeriesCRedeemableConvertiblePreferredStockMember 2025-12-31 0001158172 scor:SeriesCRedeemableConvertiblePreferredStockMember 2026-09-30 00...
  https://www.sec.gov/Archives/edgar/data/1158172/000115817226000083/scor-20260930.htm
- Xerox Holdings Corp (XRX, XRXDW) 12 hits, 10-K filed 2026-03-17 [not checked yet]
  > EX-10.(I)(5) 8 xrx-123125xex10i5xpsueltip.htm EX-10.(I)(5) Document PSU ELTIP 3 Year (0226) EXHIBIT 10(i)(5) ELTIP PERFORMANCE SHARE UNIT AWARD AGREEMENT PURSUANT TO XEROX HOLDINGS CORPORATION 2024 EQUITY AND PERFORMANCE INCENTIVE PLAN AGREEMENT, by Xerox Holdings Corporation, a New York corporation (the “Company”), dated ###GRANT_DATE###, (the “Grant Date”) in favor of ###PARTICIPANT_NAME### (“Employee”), who is an employee of the Company or of a subsidiary or affiliate thereof (collectively, the “Employer”). In accordance with the provisions of the Xerox Holdings Corporation 2024 Equity and...
  https://www.sec.gov/Archives/edgar/data/1770450/000177045026000009/xrx-123125xex10i5xpsueltip.htm
- DIODES INC /DEL/ (DIOD) 11 hits, 10-K filed 2026-02-10 [not checked yet] [weak match]
  > 10-K false FY 0000029002 DIODES INC /DEL/ One May 31, 2028 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/...
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- ELECTRONIC ARTS INC. (EA) 11 hits, 10-Q filed 2026-08-03 [not checked yet]
  > Growth in live services net revenue, including extra content may not be linear due to the competitive landscape, consumer buying patterns, and other factors.
  https://www.sec.gov/Archives/edgar/data/712515/000162828026051829/ea-20260630.htm
- Mediaco Holding Inc. (MDIA) 11 hits, 10-Q filed 2026-11-16 [not checked yet]
  > Our portfolio includes the Estrella brands including the EstrellaTV network, its linear and digital video content business, and its digital channels, including eight free ad-supported television (“FAST”) channels: EstrellaTV, Estrella News, Cine EstrellaTV, Estrella Games, EstrellaTV Mexico, Curiosity Explora, Curiosity Motores, and Curiosity Animales.
  https://www.sec.gov/Archives/edgar/data/1784254/000178425426000053/mdia-20260930.htm
- TIMKEN CO (TKR) 11 hits, 10-Q filed 2026-11-04 [not checked yet]
  > • Timken’s Industrial Motion segment includes a diverse and growing portfolio of engineered products, including industrial drives, precision drives, automatic lubrication systems, linear motion products and systems, chains, couplings, filtration systems, seals, and industrial clutches and brakes that keep systems running efficiently.
  https://www.sec.gov/Archives/edgar/data/98362/000009836226000059/tkr-20260930.htm

Buyers (they say they purchase it): BICYCLE THERAPEUTICS plc (BCYC); ChargePoint Holdings, Inc. (CHPT); Entrada Therapeutics, Inc. (TRDA); Nuvation Bio Inc. (NUVB); Regulus Therapeutics Inc. (RGLS); Altice USA, Inc. (OPTU); GH Research PLC (GHRS); Linear Minerals Corp (LINMF)

## Optical encoders and laser interferometers

Nanometre position feedback.

- ALLIENT INC (ALNT) 15 hits, 10-Q filed 2026-11-04 [not checked yet]
  > The Company’s products include brushed and brushless DC motors, brushless servo and torque motors, coreless DC motors, integrated brushless motor-drives, gearmotors, gearing, modular digital servo drives, motion controllers, incremental and absolute optical encoders, active and passive filters for power quality and harmonic issues, transformers, and other controlled motion-related products.
  https://www.sec.gov/Archives/edgar/data/46129/000110465926122681/alnt-20260930x10q.htm
- VISHAY INTERTECHNOLOGY INC (VSH) 6 hits, 10-K filed 2026-02-13 [not checked yet]
  > Our optical sensors products include ambient light sensors, optical encoders, integrated photodiode and I/V amplifiers, proximity sensors, color sensors, and UV sensors.
  https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm
- NOVANTA INC (NOVT, NOVTU) 2 hits, 10-K filed 2024-02-28 [not checked yet]
  > The Robotics and Automation segment is comprised of the following seven product lines: Product Lines Key End Markets Brand Names Description Optical Encoders Advanced Industrial and Medical Celera Motion Optical encoders for precision motion control and sensing in semiconductor and electronics manufacturing, industrial and medical robotics, metrology, satellite communications, medical devices, and laboratory and diagnostics equipment.
  https://www.sec.gov/Archives/edgar/data/1076930/000095017024021689/novt-20231231.htm

## SiC, alumina ceramic and granite stage structures

Stiff, thermally stable stage bodies.

- WOLFSPEED, INC. (WOLF) 19 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  > wolf-20260927 0000895419 6/27 2027 Q1 FALSE 0.0496623 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure wolf:segment wolf:productLine wolf:lawsuit wolf:patent wolf:tranche 0000895419 2026-06-29 2026-09-27 0000895419 2026-10-30 0000895419 2026-09-27 0000895419 2026-06-28 0000895419 2025-06-30 2025-09-28 0000895419 us-gaap:CommonStockMember 2026-06-28 0000895419 us-gaap:AdditionalPaidInCapitalMember 2026-06-28 0000895419 us-gaap:RetainedEarningsMember 2026-06-28 0000895419 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2026-06-28 0000895419 us-gaap:RetainedEarningsMember 2026-06-29...
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000081/wolf-20260927.htm
- AMTECH SYSTEMS INC (ASYS) 17 hits, 10-K filed 2026-12-09 [not checked yet]
  > ROU Right-of-use RSU Restricted stock unit SEC Securities and Exchange Commission Securities Act Securities Act of 1933, as amended SG&A Selling, general and administrative expenses Si Silicon SiC Silicon carbide SSP Standalone selling price Subsidiaries Subsidiaries of Amtech Systems, Inc.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 15 hits, 10-Q filed 2026-11-06 [not checked yet] [weak match]
  > aosl-20260930 0001387467 6/30 2026 Q1 false 500 501 xbrli:shares iso4217:USD iso4217:USD xbrli:shares iso4217:CNY xbrli:pure iso4217:EUR aosl:segment 0001387467 2026-07-01 2026-09-30 0001387467 2026-10-30 0001387467 2026-09-30 0001387467 2026-06-30 0001387467 us-gaap:NonrelatedPartyMember 2026-09-30 0001387467 us-gaap:NonrelatedPartyMember 2026-06-30 0001387467 us-gaap:RelatedPartyMember 2026-09-30 0001387467 us-gaap:RelatedPartyMember 2026-06-30 0001387467 2025-07-01 2025-09-30 0001387467 us-gaap:CommonStockMember 2025-06-30 0001387467 us-gaap:TreasuryStockCommonMember 2025-06-30 0001387467 u...
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026071659/aosl-20260930.htm
- Navitas Semiconductor Corp (NVTS) 14 hits, 10-K/A filed 2026-04-30 [not checked yet] [weak match]
  > Moxam holds graduate diplomas in Physics and Business Administration from Laurentian University in Canada and has participated in corporate executive programs with INSEAD, an international business school in France.
  https://www.sec.gov/Archives/edgar/data/1821769/000110465926052971/nvts-20251231x10ka.htm
- CPS TECHNOLOGIES CORP/DE/ (CPSH) 12 hits, 10-Q filed 2026-11-10 [not checked yet] [weak match]
  > cpsh20260926_10q.htm Q3 2026 --12-26 false 0000814676 false false false false 1 1 0 0 0 0 5 2 0000814676 2025-12-28 2026-09-26 thunderdome:item 0000814676 2026-06-28 2026-09-26 iso4217:USD 0000814676 cpsh:RothCapitalPartnersMember 2026-05-27 2026-05-29 iso4217:USD xbrli:shares 0000814676 cpsh:RothCapitalPartnersMember 2026-05-29 xbrli:shares 0000814676 2026-05-27 0000814676 2026-05-26 0000814676 2025-06-29 2025-09-27 0000814676 2024-12-29 2025-09-27 0000814676 cpsh:SingleReportableSegmentMember 2024-12-29 2025-09-27 0000814676 cpsh:SingleReportableSegmentMember 2025-12-28 2026-09-26 0000814676...
  https://www.sec.gov/Archives/edgar/data/814676/000143774926036016/cpsh20260926_10q.htm
- Qorvo, Inc. (QRVO) 12 hits, 10-K filed 2026-05-08 [not checked yet] [weak match]
  > rfmd-20260328 Qorvo, Inc. 0001604778 10-K false 2026 FY 7,873,633,809 88,013,673 FY 301 309 0.0001 0.0001 5,000 5,000 — — — — 0.0001 0.0001 405,000 405,000 87,741 92,920 87,741 92,920 P1Y http://fasb.org/us-gaap/2026#GoodwillAndIntangibleAssetImpairment http://fasb.org/us-gaap/2026#GoodwillAndIntangibleAssetImpairment P10Y http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb...
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- DIODES INC /DEL/ (DIOD) 11 hits, 10-K filed 2026-02-10 [not checked yet] [weak match]
  > OUR PRODUCTS Our market focus is on high-growth, end-user applications in the following areas: Discrete semiconductor products, including: MOSFETs, and SiC MOSFETs; protection devices: data line protection, power line protection, thyristers, USB Type-C protection, and transient voltage suppressors; diodes; Schottky diodes, small signal switching diodes, Zener diodes, and SiC diodes; rectifiers: bridges, super barrier rectifiers, Schottky rectifiers, Schottky bridge rectifiers, and fast/ultra-fast rectifiers; and bipolar transistors: Avalanche transistors, gate driver transistors, and pre-bias...
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- POWER INTEGRATIONS INC (POWI) 11 hits, 10-K filed 2026-02-06 [not checked yet]
  > We also offer high-voltage gate drivers—either standalone ICs or circuit boards containing ICs, electrical isolation components and other circuitry—used to operate high-voltage switches such as insulated-gate bipolar transistors (“IGBTs”) and silicon-carbide (“SiC”) MOSFETs.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- VEECO INSTRUMENTS INC (VECO) 9 hits, 10-K filed 2026-02-25 [not checked yet]
  > ​ ● Gallium Nitride (“GaN”) MOCVD ​ ● Arsenides/ Phosphides (“As/P”) MOCVD ​ ● Wet Processing ​ ● MBE ​ ● ALD ​ ● IBE ​ ● SiC Chemical Vapor Deposition (“CVD”) ​ ​ Data Storage ​ Data Storage refers to the Hard Disk Drives (“HDD”) market which provides significant value for mass storage and is an important part of large capacity storage applications such as Data Centers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our products are also used for process control in a number of other specialty device manufacturing markets, including light emitting diodes (“LED”), vertical-cavity surface-emitting lasers (“VCSEL”), micro-electromechanical systems (“MEMS”), CMOS image sensors (“CIS”), silicon and compound semiconductor (SiC and GaN) power devices, analog devices, RF filters, data storage, and certain industrial and scientific applications.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- VISHAY INTERTECHNOLOGY INC (VSH) 8 hits, 10-K filed 2026-02-13 [not checked yet] [weak match]
  > Resistors are basic components used in all forms of electronic circuitry to adjust and regulate levels of voltage and current.
  https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm
- CHARLES & COLVARD LTD (no ticker) 7 hits, 10-Q filed 2025-08-04 [not checked yet] [weak match]
  > false 06-30 2025 Q1 0001015155 0.1 0001015155 2024-07-01 2024-09-30 0001015155 2025-07-30 0001015155 2024-09-30 0001015155 2024-06-30 0001015155 2023-07-01 2023-09-30 0001015155 us-gaap:RetainedEarningsMember 2024-06-30 0001015155 us-gaap:TreasuryStockCommonMember 2023-06-30 0001015155 us-gaap:AdditionalPaidInCapitalMember 2024-06-30 0001015155 2023-06-30 0001015155 us-gaap:AdditionalPaidInCapitalMember 2023-06-30 0001015155 us-gaap:CommonStockMember 2024-06-30 0001015155 us-gaap:TreasuryStockCommonMember 2024-06-30 0001015155 us-gaap:CommonStockMember 2023-06-30 0001015155 us-gaap:RetainedEar...
  https://www.sec.gov/Archives/edgar/data/1015155/000114036125028619/ef20047787_10q.htm
- ECOPETROL S.A. (EC) 7 hits, 20-F filed 2026-04-30 [not checked yet] [weak match]
  > That the Distributor carries out the activity of commercialization and [generation] of electricity under the terms of Law 143 of 1994 and is registered as a marketer of electricity before the Administrator of the Commercial Exchange System (“ASIC”).
  https://www.sec.gov/Archives/edgar/data/1444406/000110465926053172/ec-20251231xex4d40.htm
- ALLEGRO MICROSYSTEMS, INC. (ALGM) 6 hits, 10-K filed 2026-05-21 [not checked yet]
  > We continue to advance this technology to support high-voltage gallium nitride (“GaN”) and silicon carbide (“SiC”) solutions used in xEV power conversion systems.
  https://www.sec.gov/Archives/edgar/data/866291/000119312526233537/algm-20260327.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm

Buyers (they say they purchase it): ON SEMICONDUCTOR CORP (ON); Lottery.com Inc. (SEGG); Abivax S.A. (AAVXF, ABVX); Asana, Inc. (ASAN); BBB FOODS INC (TBBB); CHIPMOS TECHNOLOGIES INC (IMOS); CSG SYSTEMS INTERNATIONAL INC (CSGS); Controladora Vuela Compania de Aviacion, S.A.B. de C.V. (CTTRF, VLRS)

## Ultra-precision lapping, grinding and interferometric flatness metrology equipment

Needed to finish air-bearing surfaces to micron flatness.

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our process control/metrology equipment is generally installed prior to the installation of the actual process equipment for that reason.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- KOPIN CORP (KOPN) 7 hits, 10-K filed 2026-04-13 [not checked yet]
  > Industrial applications revenues represent customers who purchase our display products for use in headsets used for manufacturing, distribution, public safety, 3D metrology equipment and other industrial applications.
  https://www.sec.gov/Archives/edgar/data/771266/000149315226016338/form10-k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [not checked yet]
  > Our Business Camtek is a developer and manufacturer of high-end inspection and metrology equipment for the semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [not checked yet]
  > The Orlando and Zhenjiang Facilities include new product development laboratories and space that includes development and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- NOVA LTD. (NVMI) 3 hits, 20-F filed 2026-02-17 [not checked yet]
  > While certain export regulations issued in some jurisdictions currently do not have a direct major effect on us, these may have an adverse effect on our supply chain, as well as the semiconductor manufacturing sector in China by reducing the demand for metrology equipment from this sector and therefore indirectly affect our sales.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW) 3 hits, 10-K filed 2026-03-31 [not checked yet]
  > ● Semiconductor processing (+7%), driven by demand for optical processing and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226014180/form10-k.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2024-02-14 [not checked yet]
  > Metrology equipment and wafer processing equipment were installed and logistical wafer flow was tested.
  https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm
- COHU INC (COHU) 2 hits, 10-K filed 2026-02-17 [not checked yet]
  > These cycles have consistently influenced the timing and magnitude of customer investments in semiconductor test, automation, inspection and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [not checked yet]
  > These customers included three OEM manufacturers of process control and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): Quantinuum Inc. (QNT)

## RF plasma sources, vacuum chambers, mass-flow controllers

Core hardware of plasma option

- Ultra Clean Holdings, Inc. (UCTT) 6 hits, 10-K filed 2026-02-23 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm

## Formic acid exhaust abatement and gas safety systems

Needed for safe operation of formic modules

- N2OFF, Inc. (NXTS) 2 hits, 10-K filed 2025-03-31 [not checked yet] [weak match]
  > false FY 0001789192 P5Y http://fasb.org/us-gaap/2024#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesCurrent P5Y 0001789192 2024-01-01 2024-12-31 0001789192 2024-06-30 0001789192 2025-03-31 0001789192 2024-12-31 0001789192 2023-12-31 0001789192 2023-01-01 2023-12-31 0001789192 us-gaap:CommonStockMember 2022-12-31 0001789192 us-gaap:AdditionalPaidInCapitalMember 2022-12-31 0001789192 NITO:ForeignCurrencyTranslationAdjustmentsMember 2022-12-31 0001789192 us-gaap:RetainedEarningsMember 2022-12-31 0001789192 us-gaap:ParentMember 2022-12-31 0001789192 us-gaap:NoncontrollingInte...
  https://www.sec.gov/Archives/edgar/data/1789192/000164117225001513/form10-k.htm
- AMTECH SYSTEMS INC (ASYS) 1 hits, 10-K filed 2026-12-09 [not checked yet]
  > The process is designed to enable fluxless soldering by using targeted formic acid zones to remove oxides where needed, and is intended to address customer requirements for finer interconnects, thinner substrates and higher reliability.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 1 hits, 10-K filed 2026-11-19 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm
- UNITED STATES LIME & MINERALS INC (USLM) 1 hits, 10-K filed 2024-02-29 [not checked yet]
  > Dolomite content by visual assessment of formic acid reaction.
  https://www.sec.gov/Archives/edgar/data/82020/000155837024002201/uslm-20231231xex96d4.htm

Buyers (they say they purchase it): Planet Green Holdings Corp. (PLAG)

## CMOS and InGaAs SWIR image sensors for vision cameras

- EVERSPIN TECHNOLOGIES INC. (MRAM) 25 hits, 10-Q filed 2026-11-13 [not checked yet]
  > We purchase industry-standard complementary metal-oxide semiconductor (CMOS) wafers from semiconductor foundries and perform back end of line (BEOL) processing that includes our magnetic-bit technology at our leased 200mm fabrication facility in Chandler, Arizona.
  https://www.sec.gov/Archives/edgar/data/1438423/000162828026073823/mram-20260930.htm
- ALNYLAM PHARMACEUTICALS, INC. (ALNY) 24 hits, 10-Q filed 2026-10-29 [not checked yet]
  > At the present time, we only have the capacity to manufacture limited quantities of clinical trial drug substance ourselves, and otherwise we continue to rely on third party contract manufacturing organizations, or CMOs, to manufacture additional drug substance, and we rely on third party CMOs for all of our drug product requirements for clinical and commercial use.
  https://www.sec.gov/Archives/edgar/data/1178670/000117867026000076/alny-20260930.htm
- ImmunityBio, Inc. (IBRX) 23 hits, 10-Q filed 2026-11-09 [not checked yet]
  > In addition, we are also a party to various contracts with CROs and CMOs that generally provide for termination on notice, with the exact amounts in the event of termination to be based on the timing of the termination and the terms of the agreement.
  https://www.sec.gov/Archives/edgar/data/1326110/000132611026000099/ibrx-20260930.htm
- Coherus BioSciences, Inc. (CHRS) 16 hits, 10-Q filed 2026-08-05 [not checked yet]
  > Prepaid manufacturing of $ 3.2 million as of June 30, 2026 included prepayments to contract manufacturing organizations (“CMOs”) for research and development.
  https://www.sec.gov/Archives/edgar/data/1512762/000110465926091262/chrs-20260630x10q.htm
- Akebia Therapeutics, Inc. (AKBA) 15 hits, 10-Q filed 2026-05-07 [not checked yet]
  > Cost of Product and Other Revenue Cost of product and other revenue includes costs closely correlated or directly related to the costs to manufacture commercial drug substance and drug product, including at our contract manufacturing organizations, or CMOs , as well as indirect costs.
  https://www.sec.gov/Archives/edgar/data/1517022/000151702226000039/akba-20260331.htm
- C4 Therapeutics, Inc. (CCCC) 15 hits, 10-Q filed 2026-11-05 [not checked yet] [weak match]
  > cccc-20260930 0001662579 12-31 2026 Q3 FALSE http://fasb.org/us-gaap/2026#CollaborativeArrangementMember http://fasb.org/us-gaap/2026#CollaborativeArrangementMember http://fasb.org/us-gaap/2026#CollaborativeArrangementMember http://fasb.org/us-gaap/2026#CollaborativeArrangementMember P2D 413 xbrli:shares iso4217:USD iso4217:USD xbrli:shares cccc:target cccc:performanceObligation xbrli:pure cccc:protein cccc:tradingDay cccc:segment 0001662579 2026-01-01 2026-09-30 0001662579 2026-10-30 0001662579 2026-09-30 0001662579 2025-12-31 0001662579 2025-01-01 2025-09-30 0001662579 2025-07-01 2025-09-30...
  https://www.sec.gov/Archives/edgar/data/1662579/000162828026070575/cccc-20260930.htm
- Kyverna Therapeutics, Inc. (KYTX) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Contractual Obligations and Commitments The Company enters into contracts in the normal course of business with clinical research organizations (“CROs”) for clinical trials, with contract manufacturing organizations (“CMOs”) for clinical and commercial manufacturing and with other vendors for preclinical studies, supplies and other products and services for operating purposes.
  https://www.sec.gov/Archives/edgar/data/1994702/000119312526457043/kytx-20260930.htm
- RHYTHM PHARMACEUTICALS, INC. (RYTM) 15 hits, 10-Q filed 2026-11-03 [not checked yet]
  > The Company also has various contracts with CROs and CMOs that generally provide for termination on notice, with the exact amounts in the event of termination to be based on the timing of the termination and the terms of the agreement.
  https://www.sec.gov/Archives/edgar/data/1649904/000162828026069485/rytm-20260930.htm
- Lyra Therapeutics, Inc. (LYRA) 14 hits, 10-Q filed 2025-11-12 [not checked yet]
  > In the future, we may engage third party contract manufacturers (“CMOs”) to manufacture our products.
  https://www.sec.gov/Archives/edgar/data/1327273/000119312525277564/lyra-20250930.htm
- PRECISION OPTICS CORPORATION, INC. (POCI) 14 hits, 10-Q filed 2026-11-16 [not checked yet]
  > Within our proprietary optical and imaging technology, our unique custom designs, expert manufacturing capabilities, and advanced engineering and development capabilities have generated traditional endoscopes and endocouplers, digital imaging endoscopes using CMOS sensor technology, some designed and manufactured for single-use, as well as other, more advanced, custom imaging and illumination products for our customers’ use in minimally invasive surgical procedures.
  https://www.sec.gov/Archives/edgar/data/867840/000168316826008853/poci_i10q-093026.htm
- GILEAD SCIENCES, INC. (GILD) 13 hits, 10-Q filed 2026-10-30 [not checked yet]
  > Our products, which are manufactured and tested at our own facilities or by third-party contract manufacturing organizations (“CMOs”), third-party contract testing laboratories (“CTLs”) and corporate partners, are the result of complex, highly regulated manufacturing processes.
  https://www.sec.gov/Archives/edgar/data/882095/000088209526000039/gild-20260930.htm
- Korro Bio, Inc. (KRRO) 13 hits, 10-Q filed 2026-11-05 [not checked yet]
  > As a result, we or our CMOs may need to develop new or modified processes and analytical methods to manufacture and characterize our REOs and to identify and control impurities, and certain raw materials may be available only from a limited number of suppliers or may need to be custom synthesized.
  https://www.sec.gov/Archives/edgar/data/1703647/000119312526448550/krro-20260930.htm
- Liquidia Corp (LQDA) 13 hits, 10-Q filed 2026-11-10 [not checked yet] [weak match]
  > LIQUIDIA CORPORATION_September 30, 2026 0001819576 --12-31 2026 Q3 false http://fasb.org/us-gaap/2025#MeasurementInputDiscountRateMember http://fasb.org/us-gaap/2025#MeasurementInputDiscountRateMember P30D 72700000 P30D http://fasb.org/us-gaap/2025#OperatingLeaseLeaseNotYetCommencedMember P30D 72700000 P30D 1 1 0001819576 lqda:EmployeeStockPurchasePlan2020Member 2025-01-01 2025-09-30 0001819576 us-gaap:RetainedEarningsMember 2026-09-30 0001819576 us-gaap:AdditionalPaidInCapitalMember 2026-09-30 0001819576 us-gaap:RetainedEarningsMember 2026-06-30 0001819576 us-gaap:AdditionalPaidInCapitalMembe...
  https://www.sec.gov/Archives/edgar/data/1819576/000110465926124752/lqda-20260930x10q.htm
- Atea Pharmaceuticals, Inc. (AVIR) 12 hits, 10-Q filed 2026-11-09 [not checked yet]
  > 20 We plan to continue to use third-party service providers, including clinical research organizations (“CROs”) to carry out our preclinical and clinical development, and contract manufacturing organizations (“CMOs”) to manufacture and supply the materials used during the development of our product candidates.
  https://www.sec.gov/Archives/edgar/data/1593899/000119312526453807/avir-20260930.htm
- BioAtla, Inc. (BCAB) 12 hits, 10-Q filed 2026-11-16 [not checked yet]
  > • External expenses consist of: • Fees paid to third parties such as contractors, clinical research organizations (CROs) and consultants, and other costs related to preclinical and clinical trials; • Fees paid to third parties such as contract manufacturing organizations (CMOs) and other vendors for manufacturing research and clinical trial materials; and 22 • Expenses related to laboratory supplies and services.
  https://www.sec.gov/Archives/edgar/data/1826892/000119312526462306/bcab-20260930.htm

Buyers (they say they purchase it): Zentalis Pharmaceuticals, Inc. (ZNTL); Forte Biosciences, Inc. (FBRX); ALUMIS INC. (ALMS); Nuvectis Pharma, Inc. (NVCT); Nurix Therapeutics, Inc. (NRIX); Stoke Therapeutics, Inc. (STOK); Ventyx Biosciences, Inc. (VTYX); ACHIEVE LIFE SCIENCES, INC. (QUIT)

## Aerosol particle deposition and certification systems

Needed to deposit and count spheres on wafers.

- MERCER INTERNATIONAL INC. (MERCQ) 5 hits, 10-K filed 2026-02-12 [not checked yet]
  > However, there is competition among private certification systems along with efforts by supporters to further these systems by having customers of forest products require products to be certified to their preferred system.
  https://www.sec.gov/Archives/edgar/data/1333274/000119312526048855/merc-20251231.htm
- ESGL Holdings Ltd (OIO, OIOWW) 3 hits, 20-F filed 2026-04-30 [not checked yet]
  > More recently, ESA’s business operations involved in the conversion of waste plastics into oil have complied with the requirements of the certification systems of ISCC Plus (International Sustainability and Carbon Certification).
  https://www.sec.gov/Archives/edgar/data/1957538/000149315226020594/form20-f.htm
- Sylvamo Corp (SLVM) 3 hits, 10-K filed 2026-02-20 [not checked yet]
  > Sylvamo follows these credible certification systems: Forest Stewardship Council® (FSC®); the Sustainable Forestry Initiative® (SFI®); and the Programme for the Endorsement of Forest Certification (PEFC).
  https://www.sec.gov/Archives/edgar/data/1856485/000185648526000008/syl-20251231.htm
- DIRTT ENVIRONMENTAL SOLUTIONS LTD (DRTTF) 2 hits, 10-K filed 2025-02-26 [not checked yet]
  > Most DIRTT assemblies are certified through Science Certification Systems (SCS) Indoor Advantage Gold, recognizing their low-emitting properties.
  https://www.sec.gov/Archives/edgar/data/1340476/000095017025027896/drttf-20241231.htm
- ENERGY CO OF PARANA (ELPC) 1 hits, 20-F filed 2024-04-11 [not checked yet]
  > This included ensuring a legal framework for the representation of customers with a load of less than 500 kW through retail agents and reinforcing the possibility of the Chamber's involvement in energy certification systems.
  https://www.sec.gov/Archives/edgar/data/1041792/000129281424001329/elpform20f_2023.htm
- RIO TINTO PLC (RIO, RTPPF) 1 hits, 20-F filed 2024-02-23 [not checked yet]
  > – Participation in responsible mining certification systems.
  https://www.sec.gov/Archives/edgar/data/863064/000162828024006512/rio-20231231.htm

Buyers (they say they purchase it): Haleon plc (HLN, HLNCF); PERUSAHAAN PERSEROAN PERSERO PT TELEKOMUNIKASI INDONESIA TBK (TLK); TOYOTA MOTOR CORP/ (TM, TOYOF)

## Ceria and colloidal/fumed silica abrasive particles

Core slurry ingredient

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [not checked yet]
  > However, certain raw materials and components—such as certain filtration membranes and polymer resins in our APS segment and certain engineered abrasive particles, specialty and commodity chemicals and petroleum coke in our MS segment—are obtained from a single source, a limited group of suppliers or from suppliers in a single country.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- ChampionX Corp (CHX) 4 hits, 10-K filed 2025-02-05 [not checked yet]
  > These bearings have a high thermal conductivity to reduce localized temperature extremes that lead to bearing degradation, and they are very resistant to wear from abrasive particles in lubricants or process fluids.
  https://www.sec.gov/Archives/edgar/data/1723089/000172308925000025/championx-20241231.htm

Buyers (they say they purchase it): APEX Global Solutions Ltd (APEX)

## Polyurethane pad resins and pad conditioner diamond discs

Pads are cast polyurethane

No suppliers found.


## CMP polishers (Applied Materials, Ebara)

Consumables scale with polisher installs

No suppliers found.


## High-purity ruthenium, cobalt, tantalum, tungsten, hafnium metal

Feed for targets and precursors

No suppliers found.


## PVD sputtering and ALD/CVD tools

Consumers of the product

No suppliers found.


## Specialty diamines and dianhydrides (PMDA, ODA, BPDA, PBO monomers)

Building blocks of polyimide/PBO polymers; made by a few Japanese and Korean chemical firms

No suppliers found.


## Photoactive compounds (diazonaphthoquinone, photoinitiators)

Make the resin photo-patternable

- DuPont de Nemours, Inc. (DD) 2 hits, 10-K filed 2025-02-14 [not checked yet]
  > Key Raw Materials The major commodities, raw materials and supplies for the Electronics & Industrial segment include: p-acetoxystyrene, monomers, pigments and dyes, styrenic block copolymers, copper foil, diglycolamine, hydroxylamine, filler alumina, nickel silver, oxydianiline, palladium, photoactive compounds, polyester and other polymer films, polyethylene resins, polyurethane resins, polyvinyl chloride compounds, pyromellitic dianhydride and silicones.
  https://www.sec.gov/Archives/edgar/data/1666700/000166670025000005/dd-20241231.htm

## Coater/developer tracks and aligners/steppers for RDL polymer patterning

Used by packaging houses (not resin makers) to apply and pattern; resin makers need polymer reactors, ultra-fine filtration and cleanroom filling lines

No suppliers found.


## Foil plating drums and electrodeposition lines

Titanium drum and treater lines needed for expansion; makers not researched

No suppliers found.


## Slot-die and comma-coater heads, precision rolls and tension-control systems

Core of the line; no evidence found of a bottleneck

- SmartKem, Inc. (SMTK) 6 hits, 10-K filed 2026-04-08 [not checked yet]
  > ​ Development of Robust Commercial Manufacturing Processes ​ Our base layer, self-assembled monolayer, organic semiconductor, organic gate insulator, sputter resistant layer and PassiVation layer inks can be deposited using standard coating techniques such as spin-coating or slot-die coating which are widely used for the lithography processes used in TFT manufacturing.
  https://www.sec.gov/Archives/edgar/data/1817760/000110465926040562/smtk-20251231x10k.htm

## Multi-zone clean drying ovens and solvent handling

Drying without curing is a core process step

- Dragonfly Energy Holdings Corp. (DFLI, DFLIW) 9 hits, 10-K filed 2026-03-30 [not checked yet]
  > Since our inception, we have built a comprehensive patent portfolio around our proprietary dry-electrode battery manufacturing process, which eliminates the use of harmful solvents and energy-intensive drying ovens compared to traditional methods.
  https://www.sec.gov/Archives/edgar/data/1847986/000149315226013635/form10-k.htm
- HIGHWAY HOLDINGS LTD (HIHO) 4 hits, 20-F filed 2026-07-14 [not checked yet]
  > After being painted, the parts are baked at high temperatures in drying ovens before final inspection and packaging.
  https://www.sec.gov/Archives/edgar/data/1026785/000121390026077959/ea0297190-20f_highway.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 1 hits, 20-F filed 2026-04-24 [not checked yet]
  > The samples are then emptied into a drying pan and dried to a constant mass in drying ovens at 105°C.
  https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/ssw_rustenburgxoperation.htm

Buyers (they say they purchase it): Americas Gold & Silver Corp (USAS); VISTA GOLD CORP (VGZ)

## Carbon nanotube (CNT) aerogel films (EUV-transparent, floating-catalyst CVD)

The membrane itself; 80%+ EUV transmission target.

- CABOT CORP (CBT) 6 hits, 10-K filed 2026-11-20 [not checked yet]
  > Our conductive additives consist of conductive carbons, carbon nanotubes and carbon nano structures, and blends of these materials, each of which offers different levels of conductivity and formulation flexibility for battery manufacturers to address performance (energy density, cycle life, fast charging), cost and safety.
  https://www.sec.gov/Archives/edgar/data/16040/000119312526469897/cbt-20260930.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30 [not checked yet]
  > EV Battery Materials / Energy Storage We have experienced interest and demand for nanotechnology materials including carbon nanotubes (CNTs), graphene and silicon nanowires (Si-NWs) to support the development and manufacturing for battery materials used in electric vehicles.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Huntsman CORP (HUN) 6 hits, 10-K filed 2026-02-18 [not checked yet] [weak match]
  > hun20251231_10k.htm 0001307954 false --12-31 FY 2024 true true true false true true false false false false true true 8 8 281 233 0.01 0.01 1,200,000,000 1,200,000,000 263,229,465 262,751,907 172,622,337 172,144,779 90,607,128 90,607,128 0.95 1 0.8375 8 8 281 233 2,728 2,728 2,728 2,728 3 3 3 0 9 49 49 30 30 50 50 50 50 http://fasb.org/us-gaap/2025#AccountsPayableCurrent 1 1 40 40 http://www.huntsman.com/20251231#RestructuringSettlementAndImpairmentProvisionsCredits 750 744 400 398 350 346 December 31, 2028 0.85 July 31, 2027 1.45 118 59 3 316 315 0 0 2 0 1 1 2024 2025 2015 2016 2017 2018 2019...
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- Solidion Technology Inc. (STI) 2 hits, 10-K filed 2026-04-15 [not checked yet]
  > Army provided the third grant (the “Third Grant”) to develop an advanced fiber-based electronic battery system built on a coaxial carbon nanotube (“CNT”) yarn architecture.
  https://www.sec.gov/Archives/edgar/data/1881551/000121390026044126/ea0276988-10k_solidion.htm
- Sunrise New Energy Co., Ltd. (EPOW) 1 hits, 20-F filed 2024-05-16 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 20-F ☐ REGISTRATION STATEMENT PURSUANT TO SECTION 12(b) OR (g) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended December 31 , 2023 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☐ SHELL COMPANY REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 Date of event requiring this shell company report: For the transition period from _________ to...
  https://www.sec.gov/Archives/edgar/data/1780731/000121390024043843/ea0204158-20f_sunrisenew.htm

## CNT membrane CVD reactors (e.g. Canatu CNT100 SEMI)

Needed to scale membrane output.

No suppliers found.


## Polysilicon/SiN thin-film membrane wafers and etch release processing

Polysilicon route used by ASML for lower-power EUV.

- Pacira BioSciences, Inc. (PCRX) 1 hits, 10-K filed 2024-02-29 [not checked yet]
  > ICS will provide accounts receivable management services in conformance with ICS’s standard operating procedures and the Company’s collection policies as they apply to: 2.1 Invoicing (prepare and send/mail Customer invoices) 2.2 Cash application 2.3 Reconciliation of daily lock box deposits 2.4 Credit hold/release processing 2.5 Change to Customer credit limits per the Company’s approval Credit reports: 2.5.1.
  https://www.sec.gov/Archives/edgar/data/1396814/000139681424000030/exhibit1023-ics.htm

## Pellicle frames (low-outgassing alloy/Si frames) and mounting equipment

Frame carries the membrane onto the mask.

- Ferrari N.V. (RACE) 6 hits, 20-F filed 2026-02-19 [not checked yet]
  > Equipment may require substantial investment with the introduction of new models or to maintain state-of-the-art technology, particularly in the case of shell tools for the foundry, tools for machining, feature tools for body welding and special mounting equipment for the assembly.
  https://www.sec.gov/Archives/edgar/data/1648416/000164841626000024/race-20251231.htm

## EUV pellicle transmission, durability and EUV-exposure test tools

Qualification gating step.

- Fortive Corp (FTV) 10 hits, 10-Q filed 2025-07-30 [not checked yet]
  > Our offerings include instrument sterilization solutions, instrument tracking, biomedical test tools, radiation detection and safety monitoring, and end-to-end clinical productivity software and solutions.
  https://www.sec.gov/Archives/edgar/data/1659166/000165916625000120/ftv-20250627.htm
- TELEDYNE TECHNOLOGIES INC (TDY) 6 hits, 10-K filed 2026-02-20 [not checked yet]
  > We also produce protocol validation and test tools for high-performance solid-state storage devices used in both enterprise-grade data centers and in consumer computing applications.
  https://www.sec.gov/Archives/edgar/data/1094285/000109428526000017/tdy-20251228.htm

## High-purity graphite hot zones

Heater and insulation parts inside pullers; existing node in chain.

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

Buyers (they say they purchase it): ATLAS CRITICAL MINERALS Corp (ATCX); Graphene & Solar Technologies Ltd (GSTX)

## Fused-quartz crucibles for crystal growth

Consumable in every pull; existing quartz node in map (id may differ).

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

## Superconducting/magnetic-field coils for MCZ pullers

Needed for 300 mm low-oxygen crystals (hypothesis).

No suppliers found.


## Diamond wire and slurry for wafer slicing

Consumable for wire saws.

- Canadian Solar Inc. (CSIQ) 5 hits, 20-F filed 2026-04-10 [not checked yet] [weak match]
  > Our research and development activities include: ● developing Czochralski (“CZ”) mono pulling technologies compatible with 182 mm x 182 mm, 182 mm x 210 mm and 210 mm x 210 mm ingot size with a competitive cost structure; ● developing novel diamond wire sawing technology compatible with 182 mm x 182 mm, 182 mm x 210 mm and 210 mm x 210 mm mono ingots with thickness range from 110 μm to 140 μm; ● continuously improving the conversion efficiency of existing solar cells and reducing costs through process and material improvements and innovation; ● developing new N-type based cell structures and t...
  https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/csiq-20251231x20f.htm
- JinkoSolar Holding Co., Ltd. (JKS) 2 hits, 20-F filed 2025-04-29 [not checked yet]
  > Silicon Wafer Cutting We cut silicon ingots into silicon wafers with high-precision diamond wire saws carrying slurry to cut silicon wafers from the silicon ingot blocks.
  https://www.sec.gov/Archives/edgar/data/1481513/000141057825000970/jks-20241231x20f.htm
- ATLAS CRITICAL MINERALS Corp (ATCX) 1 hits, 20-F filed 2026-02-20 [not checked yet]
  > The processing was done by cutting the blocks with diamond wire.
  https://www.sec.gov/Archives/edgar/data/1684688/000149315226007592/form20-f.htm

## YAG:Ce / YAP:Ce single-crystal scintillators and P47 phosphor

The light-emitting element of the detector.

No suppliers found.


## Photomultiplier tubes and silicon photomultipliers

Converts scintillator light into an electrical signal.

- Cytek Biosciences, Inc. (CTKB) 6 hits, 10-K filed 2026-02-26 [not checked yet]
  > The DxP Athena system incorporates technology with efficient photomultiplier tubes to enable high sensitivity and high resolution and our proprietary QbSure software to ensure optimal daily instrument performance.
  https://www.sec.gov/Archives/edgar/data/1831915/000162828026012352/ctkb-20251231.htm

## Czochralski crystal growth furnaces and vacuum aluminium coating equipment

Needed to grow YAG/YAP boules and coat scintillators.

- Dragonfly Energy Holdings Corp. (DFLI, DFLIW) 10 hits, 10-Q filed 2026-11-13 [not checked yet]
  > We have since produced sample cells using PFAS-free binders and automotive-grade electrode loadings and C-rates, and are now working on the design and deployment of scaled-up coating equipment that can be applied to a GWh-scale factory, reflecting the shift in industry priorities from cell performance to cost-effective scalability.
  https://www.sec.gov/Archives/edgar/data/1847986/000149315226051865/form10-q.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [not checked yet]
  > The Orlando and Zhenjiang Facilities have anti-reflective and infrared coating equipment to coat our lenses in-house.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- MATTHEWS INTERNATIONAL CORP (MATW) 6 hits, 10-K filed 2026-11-30 [not checked yet]
  > The energy storage solutions business produces engineered calendering, laminating, and coating equipment used in the manufacturing of lithium-ion batteries and components of fuel cells.
  https://www.sec.gov/Archives/edgar/data/63296/000006329626000154/matw-20260930.htm
- Zentek Ltd. (ZTEKF) 4 hits, 40-F/A filed 2026-06-26 [not checked yet]
  > The Company has also purchased coating equipment so the process of applying the ZenGUARD™ coating formulation to spunbond polypropylene for use in surgical masks, HVAC filter materials, other PPE equipment, and potentially other uses, can be completed by the Company on-site.
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-3.htm
- Enovix Corp (ENVX, ENVXW) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > In South Korea, we integrated facilities and assets acquired during the second quarter of 2025, which expanded available floor space and increased coating equipment capacity.
  https://www.sec.gov/Archives/edgar/data/1828318/000182831826000006/envx-20251228.htm
- SONO TEK CORP (SOTK) 3 hits, 10-K filed 2026-05-28 [not checked yet]
  > We provide our customers a broad offering of ultrasonic spray coating equipment solutions custom suited for their requirements and we continually expand our offerings to address new applications.
  https://www.sec.gov/Archives/edgar/data/806172/000117152026000113/eps12623_sotk.htm
- INTEVAC INC (IVAC) 2 hits, 10-K filed 2024-02-15 [not checked yet]
  > TRIO leverages Intevac’s materials science and coating equipment technology to deposit SP and AR coatings with enhanced durability for all types of mobile consumer devices, as well as auto display glass.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312524037524/d727242d10k.htm
- SURMODICS INC (SRDX) 2 hits, 10-K filed 2024-11-20 [not checked yet]
  > Additionally, we develop coating processes and coating equipment to meet the device quality, manufacturing throughput, and cost requirements of our customers.
  https://www.sec.gov/Archives/edgar/data/924717/000095017024129020/srdx-20240930.htm
- Nouveau Monde Graphite Inc. (NMG) 1 hits, 40-F filed 2026-03-26 [not checked yet]
  > d) The decrease of $1,754 for the year ended December 31, 2025, is mainly due to the end of the useful life of production equipment depreciation at the Purification Demonstration Plant, as well as a depreciation adjustment of $1,013 related to a grant receivable recorded against the coating equipment.
  https://www.sec.gov/Archives/edgar/data/1649752/000110465926034697/nmg-20251231xex99d3.htm

Buyers (they say they purchase it): Forge Nano Holdings, Inc. (NANO, NANOW)

## Linear motors, encoders and laser interferometers

Position drive and feedback for the stage

- Tungray Technologies Inc (TRSG) 9 hits, 20-F filed 2026-04-23 [not checked yet]
  > We also offer compatible control modules for our linear motors to maximize its performance and precision.
  https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm
- ALLIENT INC (ALNT) 2 hits, 10-K filed 2024-03-05 [not checked yet]
  > Airex combines its patented winding technology with robotic manufacturing to produce linear motors – ironless and iron core, rotary motors, voice coils, wound electromagnetic components and sub-components.
  https://www.sec.gov/Archives/edgar/data/46129/000155837024002487/alnt-20231231x10k.htm

Buyers (they say they purchase it): Hyliion Holdings Corp. (HYLN)

## High-voltage regulated power supplies (kV) for e-beam tools

Powers the electron gun and lenses

- PDF SOLUTIONS INC (PDFS) 3 hits, 10-K filed 2026-02-24 [not checked yet]
  > 7 Table of Contents ● eProbe Non-Contact E-Beam Tool – Our eProbe e-beam tools are designed for contactless measurement of product layout.
  https://www.sec.gov/Archives/edgar/data/1120914/000143774926005366/pdfs20251231d_10k.htm

## Helium leak detectors, bakeout and clean-assembly equipment for UHV pumps

Needed to build and test pumps

- TRIO-TECH INTERNATIONAL (TRT) 12 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Our IE segment’s product offerings include environmental chambers, leak detectors, autoclaves, centrifuges, dynamic testers, HAST testers, temperature-controlled chucks, and more.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- Latch, Inc. (LTCH) 4 hits, 10-K filed 2026-03-31 [not checked yet] [weak match]
  > lat-20251231 0001826000 2025 FY FALSE P3Y P1Y P1Y P2Y P5Y P10Y 1 http://fasb.org/us-gaap/2025#ImpairmentOfIntangibleAssetsExcludingGoodwill http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent P3Y P3Y P3Y P3Y P4Y P4Y P4Y P1Y iso4217:USD xbrli:shares iso4217:USD xbrli:shares lat:segment xbrli:pure lat:reporting_unit lat:period 0001826000 2025-01-01 2025-12-31 0001826000 us-gaap:CommonStockMember 2025-01-01 2025-12-31 0001826000 us-gaap:WarrantMember 2025-01-01 2025-12-31 0001826000 2025-06...
  https://www.sec.gov/Archives/edgar/data/1826000/000182600026000030/lat-20251231.htm
- Quarta-Rad, Inc. (QURT) 4 hits, 10-K filed 2026-03-31 [not checked yet]
  > Quarta-Rad Russia is part of the International Scientific and Technical Park of Moscow Engineering and Physical Institute (“MIFI”) and which is a developer and manufacturer of radiometric, acoustical and pyrometric devices, radiation detecting indicators, Radon detecting indicators and acoustical leak detectors that are used by fuel-energy enterprises of Moscow and other cities of the Russian Federation.
  https://www.sec.gov/Archives/edgar/data/1549631/000149315226014020/form10-k.htm
- ARKO Corp. (ARKO) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > • Payments for upgrading and installing corrosion protection for tank systems and installation of leak detectors and overfill/spill devices are capitalized and depreciated over the expected remaining useful life of the relevant equipment, UST or the lease period of the relevant site in which the UST is installed, whichever is shorter.
  https://www.sec.gov/Archives/edgar/data/1823794/000119312526071464/arko-20251231.htm
- ARKO Petroleum Corp. (APC) 2 hits, 10-K filed 2026-03-30 [not checked yet]
  > • Payments for upgrading and installing corrosion protection for tank systems and installation of leak detectors and overfill/spill devices are capitalized and depreciated over the expected remaining useful life of the relevant equipment, UST or the lease period of the relevant site in which the UST is installed, whichever is shorter.
  https://www.sec.gov/Archives/edgar/data/2080921/000119312526131747/apc_10k_12312025.htm
- UNIVERSAL ELECTRONICS INC (UEIC) 1 hits, 10-K filed 2026-03-12 [not checked yet]
  > By integrating interoperability with smart devices such as door locks and water leak detectors, Tide Touch offers a turnkey solution, delivering energy efficiency, convenience and remote management capabilities while reducing the risk of costly failures.
  https://www.sec.gov/Archives/edgar/data/101984/000010198426000039/ueic-20251231.htm
- VEEA INC. (VEEA, VEEAW) 1 hits, 10-K filed 2026-04-15 [not checked yet] [weak match]
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON D.C. 20549 FORM 10-K ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the Fiscal Year Ended December 31 , 2025 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the transition period from _______ to ________. Commission file number: 001-40218 VEEA INC. (Exact name of Registrant as specified in its charter) Delaware 98-1577353 (State or other jurisdiction of (I.R.S. Employer incorporation or organization) Identification No.) 164 E. 83rd Street New...
  https://www.sec.gov/Archives/edgar/data/1840317/000121390026043667/ea0284771-10k_veeainc.htm

## Glass-lined reactors, wiped-film distillation and flaking lines for high-purity resin

Needed to add capacity; makers not researched

No suppliers found.


## Frequency-stabilised HeNe and single-frequency lasers

Wavelength reference for all interferometers

- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23 [not checked yet]
  > In addition, we offer high-energy pulsed lasers, multi-wavelength lasers, tunable lasers, single-polarization and single-frequency lasers, as well as other versions of our products.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm

## Reference flats and spheres (fused silica, ULE) and computer-generated holograms

Reference optic sets absolute accuracy

No suppliers found.


## Vibration isolation and thermally stabilised metrology enclosures

Needed to reach picometre repeatability

- ITT INC. (ITT) 6 hits, 10-K filed 2026-02-09 [not checked yet]
  > Control products for the aerospace and defense markets include actuators, valves, pumps and switches for flow control applications, rate controls, seat recline locks and elastomer isolators for aircraft interiors, elastomeric bearings for rotorcraft vibration isolation, heaters, hoses, and composite ducting for environmental control systems.
  https://www.sec.gov/Archives/edgar/data/216228/000021622826000012/itt-20251231.htm
- MKS INSTRUMENTS INC (MKSI) 6 hits, 10-K filed 2026-02-24 [not checked yet]
  > • Photonics Products, which include precision motion control, optical tables and vibration isolation systems, photonic instruments, high-performance optics and optical assemblies, opto-mechanical components, laser and LED measurement products, including laser power and energy meters and laser beam profilers and complex optical and photonic subsystems.
  https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm
- Forza X1, Inc. (FRZA) 1 hits, 10-K filed 2024-03-27 [not checked yet]
  > These packs must be mounted with careful engineering for vibration isolation, cooling systems and ease of access in order to have the proper working and successful service procedures.
  https://www.sec.gov/Archives/edgar/data/1901305/000173112224000498/e5513_10k.htm

## Ion-beam figuring and magnetorheological polishing tools

Consume metrology maps to correct mirrors

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [not checked yet] [weak match]
  > Our offerings include: • CMP slurries for polishing semiconductor materials, including tungsten, dielectric materials, copper, tantalum (commonly referred to as “barrier”), molybdenum, aluminum, silicon carbide (“SiC”) and gallium nitride (“GaN”); • CMP polishing pads used with slurries across a range of polishing tools, wafers, technology nodes and applications, including tungsten, copper, and dielectrics; • Formulated cleaning chemistries that remove residues from wafer surfaces after the CMP process; 2 Table of Contents • Filtration and purification solutions that remove select particles an...
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- AMTECH SYSTEMS INC (ASYS) 3 hits, 10-K filed 2024-12-12 [not checked yet]
  > As of September 30, 2023, we identified a triggering event in our Semiconductor Fabrication Solutions segment primarily related to the prolonged downturn and general economic conditions in the semiconductor market, in addition to delays in the adoption of next-gen polishing tools, which reduced our cash flow projections.
  https://www.sec.gov/Archives/edgar/data/720500/000095017024135825/asys-20240930.htm

## Vacuum distillation and zone refining equipment for tin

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

Buyers (they say they purchase it): ADURO CLEAN TECHNOLOGIES INC. (ADUR); Delixy Holdings Ltd (DLXY)

## Droplet nozzle capillaries and piezo actuators

No suppliers found.


## Vacuum chambers, precision platens, servo presses and heating systems for molding presses

Hypothesis, no evidence found

- MATRIX SERVICE CO (MTRX) 10 hits, 10-Q filed 2026-05-07 [not checked yet]
  > The decrease is primarily attributable to lower revenue volumes for thermal vacuum chambers, refinery work, and industrial facilities.
  https://www.sec.gov/Archives/edgar/data/866273/000086627326000029/mtrx-20260331.htm
- Sow Good Inc. (SOWG) 4 hits, 10-K filed 2025-03-27 [not checked yet]
  > Freeze drying removes up to 99% of moisture from a product in its frozen state by applying a small amount of heat in an extremely low air pressure, near outer space-like environment, through the use of massive vacuum chambers, resulting in moisture being removed from the product at the speed of sound.
  https://www.sec.gov/Archives/edgar/data/1490161/000095017025045749/sowg-20241231.htm
- IonQ, Inc. (IONQ) 3 hits, 10-K filed 2026-02-25 [not checked yet]
  > The basic protocol for this photonic interconnect between ion traps in two different vacuum chambers was first realized in 2007.
  https://www.sec.gov/Archives/edgar/data/1824920/000119312526071562/ionq-20251231.htm

## Precision slot-die coating heads and metering pumps

Hypothesis

No suppliers found.


Buyers (they say they purchase it): ROPER TECHNOLOGIES INC (ROP); ioneer Ltd (GSCCF, IONR); VISTA GOLD CORP (VGZ)

## Broad-beam ion sources, grids and RF/vacuum components

Core of both figuring and deposition tools

- INTEVAC INC (IVAC) 2 hits, 10-K filed 2025-02-14 [not checked yet]
  > Other competitors are Kaufmann and Robinson, Inc., who are known for their technical expertise on ion sources, radio frequency (RF) discharges, and power supplies, and Techleader Tooling, Inc.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525027255/d847873d10k.htm

## Organic plating additives (suppressors, accelerators, levelers)

Proprietary additives control via fill.

No suppliers found.


## Plating lines: tanks, rectifiers, conveyors

Needed per substrate expansion; makers include MKS/Atotech, Uyemura, Schmid (Nasdaq:SHMD).

- ELTEK LTD (ELTK) 2 hits, 20-F filed 2025-04-08 [not checked yet] [weak match]
  > ELTEK LTD - 1024672 - 2025 Other segment items comprised of other cost items included with cost of sales, research and development, selling, general and administrative, tax expenses and finance income. false FY 0001024672 0001024672 2024-12-31 0001024672 2023-12-31 0001024672 2024-01-01 2024-12-31 0001024672 2023-01-01 2023-12-31 0001024672 2022-01-01 2022-12-31 0001024672 country:IL 2024-01-01 2024-12-31 0001024672 country:IL 2023-01-01 2023-12-31 0001024672 country:IL 2022-01-01 2022-12-31 0001024672 eltk:ForeignJurisdictionsMember 2024-01-01 2024-12-31 0001024672 eltk:ForeignJurisdictionsMe...
  https://www.sec.gov/Archives/edgar/data/1024672/000117891325001230/zk2532968.htm

## Fluoropolymer-lined/high-purity reactors, tanks and clean-room fit-out

No suppliers found.


## ASML scanner-track interface and inline metrology (KLA, Onto, Hitachi High-Tech)

- KLA CORP (KLAC) 2 hits, 10-K filed 2026-08-06 [not checked yet]
  > In each of our product markets, we have many competitors, including companies such as Applied Materials, Inc., ASML Holding N.V., Hitachi High-Tech Corporation, Lasertec, Inc.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm

## Specialty filter membrane polymers and media (nylon, UPE, PTFE/PFA)

Membranes cast from these polymers are the filter element.

No suppliers found.


## Cleanroom membrane casting and cartridge assembly lines

Needed to expand filter output.

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [not checked yet] [weak match]
  > entg-20251231 false 2025 FY 0001101302 --12-31 337 http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense htt...
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm

## MFC sensors, micro-valves, ceramics and UHP valves/fittings

Core inputs to gas panels.

No suppliers found.


## RF power transistors, capacitors and ceramic/vacuum variable capacitors

Needed for generators and matching networks.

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

## Orbital welding and UHP assembly cleanroom equipment

Used to expand gas panel capacity.

- IPG PHOTONICS CORP (IPGP) 1 hits, 10-K filed 2024-02-21 [not checked yet]
  > IPG also develops and sells specialized fiber laser systems for unique material processing applications as requested by customers desiring a complete laser-based solution, including orbital welding, pipe welding and remote welding.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192824000019/ipgp-20231231.htm

## Sub-boiling distillation, ultra-clean tanks and fluoropolymer packaging

No suppliers found.


## High-purity copper sulfate / methanesulfonic acid electrolyte

Base electrolyte of the plating bath

- SCANDIUM INTERNATIONAL MINING CORP. (SCYYF) 3 hits, 10-K filed 2024-04-01 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1408146/000143774924010242/scy20231231_10k.htm
- Critical Metals Corp. (CRML, CRMLW, CRTMF) 2 hits, 20-F filed 2026-09-25 [not checked yet]
  > INVENTORY, NET 30 June 2026 $ 30 June 2025 $ Copper 15,800,000 - 15,800,000 - On 21 November 2025, the Company entered into an Asset Sale Agreement (the ASA) with Swiss Commodity Re Limited and purchased 40kg of ultra-high-purity copper powder from the seller.
  https://www.sec.gov/Archives/edgar/data/1951089/000121390026103607/ea0302128-20f_critical.htm
- Ivanhoe Electric Inc. (IE) 1 hits, 10-K filed 2025-02-27 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/1879016/000187901625000003/ie-20241231.htm
- McEwen Inc. (MUX) 1 hits, 10-K filed 2026-03-17 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/314203/000110465926028705/mux-20251231x10k.htm

## Proprietary plating organic additives (accelerator, suppressor, leveler)

Drives void-free fill; the real know-how

No suppliers found.


Buyers (they say they purchase it): JBS S.A. (JBSAY)

## Ion-beam sputtering and coating deposition chambers

Needed to add coating capacity

- VEECO INSTRUMENTS INC (VECO) 6 hits, 10-K filed 2026-02-25 [not checked yet] [weak match]
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm

## Ultra-precision polishing and surface metrology equipment

Required for angstrom roughness

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24 [not checked yet]
  > Our process control/metrology equipment is generally installed prior to the installation of the actual process equipment for that reason.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- KOPIN CORP (KOPN) 7 hits, 10-K filed 2026-04-13 [not checked yet]
  > Industrial applications revenues represent customers who purchase our display products for use in headsets used for manufacturing, distribution, public safety, 3D metrology equipment and other industrial applications.
  https://www.sec.gov/Archives/edgar/data/771266/000149315226016338/form10-k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19 [not checked yet]
  > Our Business Camtek is a developer and manufacturer of high-end inspection and metrology equipment for the semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11 [not checked yet]
  > The Orlando and Zhenjiang Facilities include new product development laboratories and space that includes development and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- NOVA LTD. (NVMI) 3 hits, 20-F filed 2026-02-17 [not checked yet]
  > While certain export regulations issued in some jurisdictions currently do not have a direct major effect on us, these may have an adverse effect on our supply chain, as well as the semiconductor manufacturing sector in China by reducing the demand for metrology equipment from this sector and therefore indirectly affect our sales.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW) 3 hits, 10-K filed 2026-03-31 [not checked yet]
  > ● Semiconductor processing (+7%), driven by demand for optical processing and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226014180/form10-k.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2024-02-14 [not checked yet]
  > Metrology equipment and wafer processing equipment were installed and logistical wafer flow was tested.
  https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm
- COHU INC (COHU) 2 hits, 10-K filed 2026-02-17 [not checked yet]
  > These cycles have consistently influenced the timing and magnitude of customer investments in semiconductor test, automation, inspection and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/21535/000143774926004339/cohu20251227_10k.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28 [not checked yet]
  > These customers included three OEM manufacturers of process control and metrology equipment.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): Quantinuum Inc. (QNT)

## GaAs substrates and epitaxial wafers for laser diodes

Diode chips are grown on GaAs wafers

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12 [not checked yet]
  > Semi-insulating GaAs substrates are used to create various high-speed microwave components, including power amplifier chips used in cell phones, satellite communications and broadcast television applications.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm

## MOCVD epitaxy reactors

Veeco's 10-K cites laser diodes among its end markets

- VEECO INSTRUMENTS INC (VECO) 1 hits, 10-Q filed 2026-08-05 [not checked yet]
  > ​ First, the MOCVD epitaxy steps play a crucial role and we are continuing to penetrate the market with our Lumina MOCVD InP Platform as leading photonics customers expand capacity.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm

## Precision cast and machined pump rotors and housings

Core mechanical parts of dry pumps; suppliers not identified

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

Abatement units depend on these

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

## Precision rotor grinding and machining centers

Needed to add pump capacity; makers not identified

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

## High-purity isostatic graphite blocks (for moulds)

Moulds and electrodes are machined from it; existing node in gas-turbines chain

- Zentek Ltd. (ZTEKF) 2 hits, 40-F/A filed 2026-06-26 [not checked yet] [weak match]
  > EX-99.1 2 exhibit99-1.htm EXHIBIT 99.1 Zentek Ltd.: Exhibit 99.1 - Filed by newsfilecorp.com Annual Information Form ZENTEK LTD. For the year ended March 31, 2026 Dated as of June 25, 2026 TABLE OF CONTENTS PRELIMINARY NOTES 1 FORWARD-LOOKING INFORMATION 1 CORPORATE STRUCTURE 2 Name, Address, and Incorporation 2 Inter-corporate Relationships 2 GENERAL DEVELOPMENT OF THE BUSINESS 3 Three Year History 3 Subsequent Events 18 Significant Acquisitions 20 DESCRIPTION OF THE BUSINESS 20 General 20 Other 22 RISK FACTORS 23 Negative Operating Cash Flow 23 Uncertainties Relating to the Company's Busines...
  https://www.sec.gov/Archives/edgar/data/1904501/000106299326003371/exhibit99-1.htm

## Graphitisation furnaces and cold isostatic presses

Needed to expand graphite supply; existing node

No suppliers found.


## Optical sorters, magnetic separators, flotation cells

Standard minerals equipment

- REPUBLIC SERVICES, INC. (RSG) 3 hits, 10-K filed 2026-02-18 [not checked yet]
  > For example, robotics and advanced sorting equipment, such as disk screens, magnets and optical sorters, identify and separate different kinds of paper, metals, plastics and other materials to increase efficiency and maximize our recycling efforts.
  https://www.sec.gov/Archives/edgar/data/1060391/000106039126000094/rsg-20251231.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 2 hits, 10-K filed 2025-02-26 [not checked yet]
  > The optical sorters will reject roughly 132,000 tpy of waste material.
  https://www.sec.gov/Archives/edgar/data/1728205/000172820525000047/ex963s-k1300nalproject.htm
- GFL Environmental Inc. (GFL) 1 hits, 40-F filed 2024-02-23 [not checked yet]
  > Our Toronto recycling facility, located on a 27 acre site housing two MRFs and a commercial baling operation, includes 23 optical sorters, eight balers and three fully automated sorting robots.
  https://www.sec.gov/Archives/edgar/data/1780232/000110465924027091/gfl-20231231xex99d1.htm

## Dopant source gases (BF3, PH3, AsH3, GeF4)

No suppliers found.


## Vacuum pumps, high-voltage power supplies, magnets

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

## Companies ranked by number of parts supplied, then size

| Company | Ticker | Parts | Confirmed parts | Hits | Revenue | Market cap | New to engine |
|---|---|---|---|---|---|---|---|
| VEECO INSTRUMENTS INC | VECO | 23 | 8 | 263 | $664.3M | n/a | no |
| ASML HOLDING NV | ASML, ASMLF | 20 | 5 | 106 | n/a | n/a | no |
| ENTEGRIS INC | ENTG | 15 | 7 | 175 | $3.2B | n/a | no |
| ONTO INNOVATION INC. | ONTO | 13 | 2 | 87 | $1.0B | n/a | no |
| APPLIED MATERIALS INC /DE | AMAT | 12 | 4 | 80 | $28.4B | n/a | no |
| ASE Technology Holding Co., Ltd. | ASX | 12 | 4 | 100 | $20.6B | n/a | no |
| COHERENT CORP. | COHR | 12 | 4 | 40 | $7.1B | n/a | no |
| AMKOR TECHNOLOGY, INC. | AMKR | 12 | 2 | 89 | $6.7B | n/a | no |
| CAMTEK LTD | CAMT | 12 | 3 | 66 | $496.1M | n/a | no |
| UMC (United Microelectronics) | UMC | 11 | 3 | 56 | $7.1B | n/a | no |
| AMTECH SYSTEMS INC | ASYS | 11 | 3 | 86 | $85.7M | n/a | no |
| FORMFACTOR INC | FORM | 10 | 2 | 63 | $785.0M | n/a | no |
| KLA CORP | KLAC | 9 | 3 | 107 | $13.6B | n/a | no |
| IPG PHOTONICS CORP | IPGP | 9 | 2 | 44 | $1.0B | n/a | no |
| LAM RESEARCH CORP | LRCX | 8 | 5 | 43 | $23.2B | n/a | no |
| NOVA LTD. | NVMI | 8 | 1 | 16 | $880.6M | n/a | no |
| LIGHTPATH TECHNOLOGIES INC | LPTH | 8 | 2 | 58 | $71.7M | n/a | yes |
| Inrad Optics, Inc. | - | 8 | 2 | 16 | $12.9M | n/a | yes |
| CORNING INC /NY | GLW | 7 | 3 | 42 | $15.6B | n/a | no |
| TOWER SEMICONDUCTOR LTD | TSEM | 7 | 1 | 32 | $1.6B | n/a | no |
| COHU INC | COHU | 7 | 0 | 39 | $453.0M | n/a | no |
| Akoustis Technologies, Inc. | AKTS | 7 | 1 | 21 | $27.4M | n/a | yes |
| MICRON TECHNOLOGY INC | MU | 6 | 2 | 69 | $133.2B | n/a | no |
| GlobalFoundries | GFS | 6 | 1 | 24 | $6.8B | n/a | no |
| Lumentum Holdings Inc. | LITE | 6 | 2 | 46 | $3.0B | n/a | no |
| TTM TECHNOLOGIES INC | TTMI | 6 | 0 | 40 | $2.9B | n/a | no |
| NOVANTA INC | NOVT, NOVTU | 6 | 3 | 45 | $980.6M | n/a | no |
| ICHOR HOLDINGS, LTD. | ICHR | 6 | 4 | 23 | $947.7M | n/a | no |
| AXT INC | AXTI | 6 | 2 | 90 | $88.3M | [withheld] | yes |
| INTEVAC INC | IVAC | 6 | 0 | 32 | $64.0M | n/a | yes |
| AEHR TEST SYSTEMS | AEHR | 6 | 2 | 55 | $50.0M | n/a | no |
| SCI Engineered Materials, Inc. | SCIA | 6 | 1 | 63 | $19.6M | n/a | no |
| TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD | TSM, TSMWF | 5 | 2 | 24 | $88.3B | n/a | no |
| Fabrinet | FN | 5 | 2 | 51 | $4.6B | n/a | no |
| ACM Research, Inc. | ACMR | 5 | 3 | 39 | $901.3M | n/a | no |
| AXCELIS TECHNOLOGIES INC | ACLS | 5 | 1 | 36 | $839.0M | n/a | no |
| SkyWater Technology, Inc | SKYT | 5 | 0 | 13 | $442.1M | n/a | no |
| TRIO-TECH INTERNATIONAL | TRT | 5 | 2 | 54 | $62.6M | n/a | yes |
| Nuburu, Inc. | BURU, BURUW | 5 | 2 | 58 | $0 | n/a | yes |
| SCHMID Group N.V. | SHMD, SHMDW | 5 | 3 | 16 | n/a | n/a | no |
| DuPont (Rohm and Haas Electronic Materials) | DD | 4 | 1 | 6 | $6.8B | n/a | no |
| Huntsman CORP | HUN | 4 | 2 | 24 | $5.7B | n/a | no |
| Canadian Solar Inc. | CSIQ | 4 | 0 | 20 | $5.6B | n/a | yes |
| VISHAY INTERTECHNOLOGY INC | VSH | 4 | 0 | 26 | $3.1B | n/a | no |
| Ultra Clean Holdings, Inc. | UCTT | 4 | 1 | 42 | $2.1B | n/a | no |
| DIODES INC /DEL/ | DIOD | 4 | 0 | 39 | $1.5B | n/a | yes |
| KULICKE & SOFFA INDUSTRIES INC | KLIC | 4 | 2 | 13 | $1.2B | n/a | no |
| WOLFSPEED, INC. | WOLF | 4 | 0 | 41 | $757.6M | n/a | no |
| ALLIENT INC | ALNT | 4 | 1 | 34 | $554.5M | n/a | no |
| PRECISION OPTICS CORPORATION, INC. | POCI | 4 | 1 | 65 | $31.5M | n/a | yes |
| CVD EQUIPMENT CORP | CVV | 4 | 2 | 24 | $25.8M | n/a | no |
| Tungray Technologies Inc | TRSG | 4 | 1 | 35 | $15.6M | n/a | no |
| Sibanye Stillwater Ltd | SBSW, SBYSF | 4 | 1 | 14 | n/a | n/a | yes |
| INTEL CORP | INTC | 3 | 1 | 8 | $52.9B | n/a | no |
| NXP Semiconductors N.V. | NXPI | 3 | 1 | 18 | $12.3B | n/a | no |
| STMicroelectronics N.V. | STM, STMEF | 3 | 0 | 18 | $11.8B | n/a | yes |
| TELEDYNE TECHNOLOGIES INC | TDY | 3 | 1 | 20 | $6.1B | n/a | no |
| MKS INSTRUMENTS INC | MKSI | 3 | 1 | 12 | $3.9B | n/a | no |
| Element Solutions Inc | ESI | 3 | 2 | 60 | $2.6B | n/a | no |
| Mirion Technologies, Inc. | MIR | 3 | 0 | 12 | $925.4M | n/a | no |
| Pacira BioSciences, Inc. | PCRX | 3 | 0 | 7 | $726.4M | n/a | yes |
| ALPHA & OMEGA SEMICONDUCTOR Ltd | AOSL | 3 | 0 | 24 | $678.9M | [withheld] | yes |
| DAQO NEW ENERGY CORP. | DQ | 3 | 1 | 11 | $665.4M | n/a | no |
| APPLIED OPTOELECTRONICS, INC. | AAOI | 3 | 0 | 45 | $455.7M | n/a | no |
| VICOR CORP | VICR | 3 | 0 | 27 | $452.7M | n/a | no |
| INTEST CORP | INTT | 3 | 0 | 50 | $113.8M | n/a | no |
| Dragonfly Energy Holdings Corp. | DFLI, DFLIW | 3 | 0 | 34 | $58.6M | n/a | yes |
| SEQUANS COMMUNICATIONS | SQNS | 3 | 0 | 12 | $48.3M | n/a | yes |
| CPS TECHNOLOGIES CORP/DE/ | CPSH | 3 | 0 | 33 | $32.6M | n/a | yes |
| SYNTEC OPTICS HOLDINGS, INC. | OPTX, OPTXW | 3 | 0 | 9 | $28.1M | n/a | yes |
| META MATERIALS INC. | MMATQ | 3 | 0 | 3 | $8.0M | n/a | yes |
| Solidion Technology Inc. | STI | 3 | 0 | 12 | $13,350 | n/a | yes |
| 5E Advanced Materials, Inc. | FEAM, FEAV | 3 | 0 | 4 | n/a | n/a | yes |
| Lasertec Corporation | 6920 | 3 | 0 | 0 | n/a | n/a | no |
| Samsung Electronics | 005930 | 3 | 0 | 0 | n/a | n/a | no |
| Zentek Ltd. | ZTEKF | 3 | 0 | 10 | n/a | n/a | yes |
| MEXICAN PETROLEUM | - | 2 | 0 | 10 | $82.5B | n/a | yes |
| RIO TINTO PLC | RIO, RTPPF | 2 | 0 | 3 | $57.6B | n/a | yes |
| JABIL INC | JBL | 2 | 0 | 12 | $36.0B | n/a | no |
| Aptiv PLC | APTV | 2 | 0 | 36 | $20.4B | n/a | yes |
| YPF SOCIEDAD ANONIMA | YPF | 2 | 0 | 12 | $18.4B | n/a | yes |
| CELESTICA INC | CLS | 2 | 0 | 10 | $12.4B | n/a | no |
| WESTLAKE CORP | WLK | 2 | 1 | 24 | $11.2B | n/a | no |
| JinkoSolar Holding Co., Ltd. | JKS | 2 | 0 | 5 | $9.4B | n/a | yes |
| AGILENT TECHNOLOGIES, INC. | A | 2 | 1 | 15 | $6.9B | n/a | no |
| OLIN Corp | OLN | 2 | 1 | 30 | $6.8B | n/a | no |
| REGAL REXNORD CORP | RRX | 2 | 1 | 12 | $5.9B | n/a | no |
| Graham Holdings Co | GHC | 2 | 0 | 30 | $4.9B | n/a | yes |
| Qnity Electronics, Inc. | Q | 2 | 1 | 4 | $4.8B | n/a | no |
| Solstice Advanced Materials Inc. | SOLS | 2 | 0 | 8 | $3.9B | n/a | no |
| CABOT CORP | CBT | 2 | 1 | 12 | $3.7B | n/a | yes |
| Qorvo, Inc. | QRVO | 2 | 0 | 20 | $3.7B | n/a | yes |
| IDEX CORP /DE/ | IEX | 2 | 1 | 8 | $3.5B | n/a | no |
| Compass Diversified Holdings | CODI, CODI-PA, CODI-PB, CODI-PC | 2 | 0 | 20 | $1.9B | n/a | yes |
| ASHLAND INC. | ASH | 2 | 0 | 30 | $1.9B | n/a | yes |
| ADVANCED ENERGY INDUSTRIES INC | AEIS | 2 | 1 | 13 | $1.8B | n/a | no |
| Ferroglobe PLC | GSM | 2 | 0 | 12 | $1.7B | n/a | no |
| Corsair Gaming, Inc. | CRSR | 2 | 0 | 19 | $1.5B | n/a | yes |
| Lucid Group, Inc. | LCID | 2 | 0 | 15 | $1.4B | n/a | yes |
| MACOM Technology Solutions Holdings, Inc. | MTSI | 2 | 0 | 6 | $1.3B | n/a | yes |
| HAWKINS INC | HWKN | 2 | 1 | 12 | $1.1B | n/a | yes |
| PHOTRONICS INC | PLAB | 2 | 1 | 25 | $849.3M | n/a | no |
| ROGERS CORP | ROG | 2 | 0 | 16 | $810.8M | n/a | yes |
| Himax Technologies, Inc. | HIMX | 2 | 1 | 4 | $685.2M | n/a | yes |
| Knowles Corp | KN | 2 | 0 | 27 | $593.2M | n/a | yes |
| GILAT SATELLITE NETWORKS LTD | GILT | 2 | 0 | 8 | $451.7M | n/a | yes |
| POWER INTEGRATIONS INC | POWI | 2 | 0 | 16 | $443.5M | n/a | yes |
| UNITED STATES LIME & MINERALS INC | USLM | 2 | 0 | 2 | $372.7M | n/a | yes |
| SITIME Corp | SITM | 2 | 0 | 30 | $326.7M | n/a | yes |
| GRAHAM CORP | GHM | 2 | 0 | 13 | $245.3M | n/a | yes |
| PDF SOLUTIONS INC | PDFS | 2 | 1 | 5 | $219.0M | n/a | yes |
| Cytek Biosciences, Inc. | CTKB | 2 | 0 | 21 | $201.5M | n/a | yes |
| ULTRALIFE CORP | ULBI | 2 | 0 | 20 | $191.2M | n/a | yes |
| Piedmont Lithium Inc. | PLL, PLLTL | 2 | 0 | 4 | $99.9M | n/a | yes |
| Amprius Technologies, Inc. | AMPX, AMPX-WT | 2 | 0 | 15 | $73.0M | n/a | yes |
| Innoviz Technologies Ltd. | INVZ | 2 | 0 | 4 | $55.1M | n/a | yes |
| Navitas Semiconductor Corp | NVTS | 2 | 0 | 15 | $45.9M | n/a | yes |
| Optex Systems Holdings Inc | OPXS | 2 | 0 | 26 | $41.3M | n/a | yes |
| TANTECH HOLDINGS LTD | TANH | 2 | 0 | 10 | $38.4M | n/a | yes |
| Enovix Corp | ENVX, ENVXW | 2 | 0 | 17 | $31.8M | n/a | yes |
| CHARLES & COLVARD LTD | - | 2 | 0 | 9 | $22.0M | n/a | yes |
| SONO TEK CORP | SOTK | 2 | 1 | 12 | $20.9M | n/a | yes |
| SemiLEDs Corp | LEDS | 2 | 0 | 6 | $19.1M | n/a | yes |
| Nano Labs Ltd | NA | 2 | 0 | 8 | $3.8M | n/a | yes |
| ACTELIS NETWORKS INC | ASNS | 2 | 0 | 12 | $3.7M | n/a | yes |
| USA Rare Earth, Inc. | USAR | 2 | 0 | 3 | $1.6M | n/a | yes |
| ELECTRONIC SYSTEMS TECHNOLOGY INC | ELST | 2 | 0 | 2 | $1.5M | n/a | yes |
| KOPIN CORP | KOPN | 2 | 0 | 14 | $1.5M | n/a | yes |
| Sintx Technologies, Inc. | SINT | 2 | 0 | 21 | $1.0M | n/a | yes |
| SmartKem, Inc. | SMTK | 2 | 0 | 12 | $697,000 | n/a | yes |
| APPLIED ENERGETICS, INC. | AERG, AERGP | 2 | 0 | 10 | $461,727 | n/a | yes |
| Clene Inc. | CLNN | 2 | 0 | 19 | $200,000 | n/a | yes |
| AGC Inc. | 5201 | 2 | 0 | 0 | n/a | n/a | no |
| Carl Zeiss (Zeiss SMT / Semiconductor Manufacturing Technology) | - | 2 | 0 | 0 | n/a | n/a | no |
| Carl Zeiss SMT GmbH (Carl Zeiss AG, foundation-owned) | - | 2 | 0 | 0 | n/a | n/a | no |
| Ferrari N.V. | RACE | 2 | 0 | 12 | n/a | n/a | yes |
| Ferrotec Holdings | 6890 | 2 | 0 | 0 | n/a | n/a | no |
| GRUPO SIMEC, S.A.B. de C.V. | SIM | 2 | 0 | 12 | n/a | n/a | yes |
| HOYA Corporation | 7741 | 2 | 0 | 0 | n/a | n/a | no |
| Hitachi High-Tech Corporation | - | 2 | 0 | 0 | n/a | n/a | no |
| IPERIONX Ltd | IPX | 2 | 0 | 5 | n/a | n/a | yes |
| Mitsui Chemicals Inc. | 4183 | 2 | 0 | 0 | n/a | n/a | no |
| Momentive Technologies | - | 2 | 0 | 0 | n/a | n/a | no |
| Nouveau Monde Graphite Inc. | NMG | 2 | 0 | 2 | n/a | n/a | yes |
| RAND CAPITAL CORP | RAND | 2 | 0 | 41 | n/a | n/a | yes |
| Resonac Holdings Corporation | 4004 | 2 | 0 | 0 | n/a | n/a | no |
| SCANDIUM INTERNATIONAL MINING CORP. | SCYYF | 2 | 0 | 6 | n/a | n/a | yes |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | 4063 | 2 | 0 | 0 | n/a | n/a | no |
| Ushio Inc | 6925 | 2 | 0 | 0 | n/a | n/a | no |
| NVIDIA CORP | NVDA | 1 | 0 | 6 | $215.9B | n/a | no |
| Marathon Petroleum Corp | MPC | 1 | 0 | 6 | $132.7B | n/a | yes |
| Phillips 66 | PSX | 1 | 0 | 3 | $132.4B | n/a | yes |
| CISCO SYSTEMS, INC. | CSCO | 1 | 0 | 6 | $63.3B | n/a | no |
| PFIZER INC | PFE | 1 | 0 | 20 | $62.6B | n/a | yes |
| BHP Group Ltd | BHP, BHPLF | 1 | 0 | 12 | $51.3B | n/a | yes |
| Thermo Fisher Scientific (FEI) | TMO | 1 | 0 | 0 | $44.6B | n/a | no |
| ADVANCED MICRO DEVICES INC | AMD | 1 | 0 | 5 | $34.6B | n/a | no |
| NUCOR CORP | NUE | 1 | 0 | 6 | $32.5B | n/a | no |
| GILEAD SCIENCES, INC. | GILD | 1 | 0 | 13 | $29.4B | n/a | yes |
| PBF Energy Inc. | PBF | 1 | 0 | 3 | $29.3B | n/a | yes |
| PBF Holding Co LLC | - | 1 | 0 | 3 | $29.3B | n/a | yes |
| Eaton Corp plc | ETN | 1 | 0 | 8 | $27.4B | n/a | no |
| HF Sinclair Corp | DINO | 1 | 0 | 8 | $26.9B | n/a | yes |
| BERKSHIRE HATHAWAY ENERGY CO | - | 1 | 0 | 5 | $26.2B | n/a | yes |
| 3M CO | MMM | 1 | 0 | 2 | $24.9B | n/a | no |
| REPUBLIC SERVICES, INC. | RSG | 1 | 0 | 3 | $19.0B | n/a | yes |
| CNH Industrial N.V. | CNH | 1 | 0 | 6 | $18.1B | n/a | yes |
| ECOLAB INC. | ECL | 1 | 0 | 6 | $16.1B | n/a | yes |
| UNITED STATES STEEL CORP | X | 1 | 0 | 4 | $15.6B | n/a | yes |
| Ternium S.A. | TX | 1 | 0 | 6 | $15.6B | n/a | yes |
| ANALOG DEVICES INC | ADI | 1 | 0 | 6 | $15.2B | n/a | no |
| SANMINA CORP | SANM | 1 | 0 | 13 | $14.5B | n/a | no |
| Air Products & Chemicals, Inc. | APD | 1 | 1 | 6 | $13.0B | n/a | no |
| MOSAIC CO | MOS | 1 | 0 | 1 | $12.1B | n/a | yes |
| TENARIS SA | TNRSF, TS | 1 | 0 | 6 | $12.0B | n/a | yes |
| WESTINGHOUSE AIR BRAKE TECHNOLOGIES CORP | WAB | 1 | 0 | 4 | $11.2B | n/a | yes |
| AUTOLIV INC | ALV | 1 | 0 | 3 | $10.8B | n/a | yes |
| MOHAWK INDUSTRIES INC | MHK | 1 | 0 | 15 | $10.8B | n/a | yes |
| Delek US Holdings, Inc. | DK | 1 | 0 | 6 | $10.7B | n/a | yes |
| EASTMAN CHEMICAL CO | EMN | 1 | 0 | 1 | $8.8B | n/a | yes |
| Marvell Technology, Inc. | MRVL | 1 | 0 | 6 | $8.2B | n/a | no |
| Ingersoll Rand Inc. | IR | 1 | 0 | 10 | $7.7B | n/a | yes |
| ARKO Corp. | ARKO | 1 | 0 | 3 | $7.6B | n/a | yes |
| ELECTRONIC ARTS INC. | EA | 1 | 0 | 11 | $7.5B | n/a | yes |
| PAR PACIFIC HOLDINGS, INC. | PARR | 1 | 0 | 3 | $7.5B | n/a | yes |
| Xerox Holdings Corp | XRX, XRXDW | 1 | 0 | 12 | $7.0B | n/a | yes |
| Domtar CORP | - | 1 | 0 | 21 | $6.9B | n/a | yes |
| O-I Glass, Inc. /DE/ | OI | 1 | 0 | 4 | $6.4B | n/a | yes |
| CLEAN HARBORS INC | CLH | 1 | 0 | 6 | $6.0B | n/a | yes |
| Chemours Co | CC | 1 | 0 | 7 | $5.8B | n/a | no |
| ZEBRA TECHNOLOGIES CORP | ZBRA | 1 | 1 | 6 | $5.4B | n/a | yes |
| CADENCE DESIGN SYSTEMS INC | CDNS | 1 | 0 | 4 | $5.3B | n/a | yes |
| James Hardie Industries plc | JHIUF, JHX | 1 | 0 | 1 | $4.8B | n/a | yes |
| MICROCHIP TECHNOLOGY INC | MCHP, MCHPP | 1 | 0 | 5 | $4.7B | n/a | yes |
| TIMKEN CO | TKR | 1 | 0 | 11 | $4.6B | n/a | yes |
| HEICO CORP | HEI, HEI-A | 1 | 0 | 6 | $4.5B | n/a | no |
| CHART INDUSTRIES INC | GTLS, GTLS-PB | 1 | 1 | 6 | $4.3B | n/a | yes |
| LINCOLN ELECTRIC HOLDINGS INC | LECO | 1 | 0 | 8 | $4.2B | n/a | yes |
| Calumet Specialty Products Partners, L.P. | - | 1 | 0 | 2 | $4.2B | n/a | yes |
| Fortive Corp | FTV | 1 | 0 | 10 | $4.2B | n/a | yes |
| Calumet, Inc. /DE | CLMT | 1 | 0 | 4 | $4.1B | n/a | yes |
| VALMONT INDUSTRIES INC | VMI | 1 | 0 | 15 | $4.1B | n/a | yes |
| CHARLES RIVER LABORATORIES INTERNATIONAL, INC. | CRL | 1 | 0 | 6 | $4.0B | n/a | yes |
| PATRICK INDUSTRIES INC | PATK | 1 | 0 | 9 | $4.0B | n/a | yes |
| ITT INC. | ITT | 1 | 0 | 6 | $3.9B | n/a | yes |
| SMITH A O CORP | AOS | 1 | 0 | 4 | $3.8B | n/a | yes |
| ALNYLAM PHARMACEUTICALS, INC. | ALNY | 1 | 0 | 24 | $3.7B | n/a | yes |
| Pure Storage, Inc. | P | 1 | 0 | 12 | $3.7B | n/a | yes |
| ChampionX Corp | CHX | 1 | 0 | 4 | $3.6B | n/a | yes |
| PHINIA INC. | PHIN | 1 | 0 | 9 | $3.5B | n/a | yes |
| BRUKER CORP | BRKR, BRKRP | 1 | 1 | 4 | $3.4B | n/a | no |
| Sylvamo Corp | SLVM | 1 | 0 | 3 | $3.4B | n/a | yes |
| AVIENT CORP | AVNT | 1 | 0 | 2 | $3.3B | n/a | yes |
| TERADYNE, INC | TER | 1 | 0 | 4 | $3.2B | n/a | no |
| Vertex Energy Inc. | VTNR | 1 | 0 | 4 | $3.2B | n/a | yes |
| Trinseo PLC | TSEOQ | 1 | 0 | 8 | $3.0B | n/a | yes |
| BENCHMARK ELECTRONICS INC | BHE | 1 | 0 | 2 | $2.7B | n/a | yes |
| BIO-RAD LABORATORIES, INC. | BIO, BIO-B | 1 | 0 | 6 | $2.6B | n/a | yes |
| UNIFIRST CORP | UNF | 1 | 0 | 9 | $2.5B | n/a | yes |
| KENNAMETAL INC | KMT | 1 | 0 | 12 | $2.4B | n/a | yes |
| EAGLE MATERIALS INC | EXP | 1 | 0 | 5 | $2.3B | n/a | yes |
| HEXCEL CORP /DE/ | HXL | 1 | 0 | 3 | $1.9B | n/a | yes |
| QUAKER CHEMICAL CORP | KWR | 1 | 1 | 16 | $1.9B | n/a | yes |
| MERCER INTERNATIONAL INC. | MERCQ | 1 | 0 | 5 | $1.9B | n/a | yes |
| SunCoke Energy, Inc. | SXC | 1 | 0 | 7 | $1.8B | n/a | yes |
| GENESIS ENERGY LP | GEL | 1 | 0 | 1 | $1.6B | n/a | yes |
| ARMSTRONG WORLD INDUSTRIES INC | AWI | 1 | 0 | 2 | $1.6B | n/a | yes |
| AdvanSix Inc. | ASIX | 1 | 1 | 3 | $1.5B | n/a | yes |
| VIAVI SOLUTIONS INC. | VIAV | 1 | 0 | 2 | $1.5B | n/a | yes |
| BARNES GROUP INC | B | 1 | 0 | 5 | $1.5B | n/a | yes |
| AZEK Co Inc. | AZEK | 1 | 0 | 1 | $1.4B | n/a | yes |
| Kimball Electronics, Inc. | KE | 1 | 0 | 9 | $1.4B | n/a | yes |
| HECLA MINING CO/DE/ | HL, HL-PB | 1 | 0 | 7 | $1.4B | n/a | yes |
| ASTEC INDUSTRIES INC | ASTE | 1 | 0 | 12 | $1.4B | n/a | yes |
| ESCO TECHNOLOGIES INC | ESE | 1 | 0 | 6 | $1.3B | n/a | yes |
| TREX CO INC | TREX | 1 | 0 | 4 | $1.2B | n/a | yes |
| Enpro Inc. | NPO | 1 | 1 | 4 | $1.1B | n/a | no |
| KADANT INC | KAI | 1 | 0 | 18 | $1.1B | n/a | yes |
| MATTHEWS INTERNATIONAL CORP | MATW | 1 | 0 | 6 | $1.0B | n/a | yes |
| MCGRATH RENTCORP | MGRC | 1 | 0 | 12 | $944.2M | n/a | yes |
| ALLEGRO MICROSYSTEMS, INC. | ALGM | 1 | 0 | 6 | $890.1M | n/a | yes |
| Silicon Motion Technology CORP | SIMO | 1 | 0 | 1 | $885.6M | n/a | yes |
| MATRIX SERVICE CO | MTRX | 1 | 0 | 10 | $873.6M | n/a | yes |
| ASTRONICS CORP | ATRO, ATROB | 1 | 0 | 16 | $862.1M | n/a | yes |
| Varex Imaging Corp | VREX | 1 | 0 | 24 | $856.1M | n/a | yes |
| HELIOS TECHNOLOGIES, INC. | HLIO | 1 | 0 | 6 | $839.0M | n/a | yes |
| DUCOMMUN INC /DE/ | DCO | 1 | 0 | 8 | $824.7M | n/a | yes |
| GoPro, Inc. | GPRO | 1 | 0 | 3 | $651.5M | n/a | yes |
| UNIVERSAL DISPLAY CORP \PA\ | OLED | 1 | 0 | 15 | $650.6M | n/a | yes |
| DMC Global Inc. | BOOM | 1 | 0 | 1 | $609.8M | n/a | yes |
| Arlo Technologies, Inc. | ARLO | 1 | 0 | 6 | $529.3M | n/a | yes |
| XPEL, Inc. | XPEL | 1 | 0 | 9 | $476.2M | n/a | yes |
| Adeia Inc. | ADEA | 1 | 0 | 3 | $443.4M | n/a | yes |
| ACCURAY INC | ARAY | 1 | 0 | 14 | $401.9M | n/a | yes |
| Arcutis Biotherapeutics, Inc. | ARQT | 1 | 0 | 6 | $376.1M | n/a | yes |
| UNIVERSAL ELECTRONICS INC | UEIC | 1 | 0 | 1 | $368.3M | n/a | yes |
| IMPINJ INC | PI | 1 | 0 | 10 | $361.1M | n/a | yes |
| COMSCORE, INC. | SCOR | 1 | 0 | 12 | $357.5M | n/a | yes |
| Atea Pharmaceuticals, Inc. | AVIR | 1 | 0 | 12 | $351.4M | n/a | yes |
| Viomi Technology Co., Ltd | VIOT | 1 | 0 | 2 | $347.2M | n/a | yes |
| Intrepid Potash, Inc. | IPI | 1 | 0 | 7 | $298.3M | n/a | yes |
| QUANTUM CORP /DE/ | QMCO | 1 | 0 | 16 | $279.6M | n/a | yes |
| CORE MOLDING TECHNOLOGIES INC | CMT | 1 | 0 | 6 | $273.8M | n/a | yes |
| ASPEN AEROGELS INC | ASPN | 1 | 0 | 6 | $271.1M | n/a | yes |
| Amplify Energy Corp. | AMPY | 1 | 0 | 12 | $263.4M | n/a | yes |
| Akebia Therapeutics, Inc. | AKBA | 1 | 0 | 15 | $236.2M | n/a | yes |
| MP Materials Corp. / DE | MP | 1 | 0 | 2 | $224.4M | n/a | no |
| Kornit Digital Ltd. | KRNT | 1 | 0 | 6 | $208.2M | n/a | yes |
| McEwen Inc. | MUX | 1 | 0 | 1 | $197.6M | n/a | yes |
| RHYTHM PHARMACEUTICALS, INC. | RYTM | 1 | 0 | 15 | $189.8M | n/a | yes |
| NETLIST INC | NLST | 1 | 0 | 7 | $188.6M | n/a | yes |
| Glass House Brands Inc. | GLAS | 1 | 0 | 3 | $182.0M | n/a | yes |
| HURCO COMPANIES INC | HURC | 1 | 0 | 12 | $178.6M | n/a | yes |
| DIRTT ENVIRONMENTAL SOLUTIONS LTD | DRTTF | 1 | 0 | 2 | $168.9M | n/a | yes |
| Liquidia Corp | LQDA | 1 | 0 | 13 | $158.3M | n/a | yes |
| BROADWIND, INC. | BWEN | 1 | 0 | 12 | $158.1M | [withheld] | yes |
| Energy Recovery, Inc. | ERII | 1 | 0 | 3 | $135.0M | n/a | yes |
| RxSight, Inc. | RXST | 1 | 0 | 2 | $134.5M | n/a | yes |
| Mediaco Holding Inc. | MDIA | 1 | 0 | 11 | $133.3M | n/a | yes |
| FGI Industries Ltd. | FGI, FGIWW | 1 | 0 | 15 | $130.5M | n/a | yes |
| IonQ, Inc. | IONQ | 1 | 0 | 3 | $130.0M | n/a | yes |
| SURMODICS INC | SRDX | 1 | 0 | 2 | $126.1M | n/a | yes |
| Ballard Power Systems Inc. | BLDP | 1 | 0 | 8 | $121.3M | n/a | yes |
| Arq, Inc. | ARQ | 1 | 0 | 6 | $120.3M | n/a | yes |
| XINXU COPPER INDUSTRY TECHNOLOGY Ltd | XXC | 1 | 0 | 1 | $113.3M | n/a | yes |
| ImmunityBio, Inc. | IBRX | 1 | 0 | 23 | $113.3M | n/a | yes |
| Capstone Green Energy Holdings, Inc. | CEPL | 1 | 0 | 4 | $106.0M | n/a | yes |
| BUTLER NATIONAL CORP | BUKS | 1 | 0 | 15 | $98.0M | n/a | yes |
| Butterfly Network, Inc. | BFLY | 1 | 0 | 3 | $97.6M | n/a | yes |
| BIODESIX INC | BDSX | 1 | 0 | 6 | $88.5M | n/a | yes |
| GEOSPACE TECHNOLOGIES CORP | GEOS | 1 | 0 | 15 | $80.7M | n/a | yes |
| PRO DEX INC | PDEX | 1 | 0 | 3 | $77.5M | n/a | yes |
| OPTICAL CABLE CORP | OCC | 1 | 0 | 18 | $73.0M | n/a | yes |
| Ambiq Micro, Inc. | AMBQ | 1 | 0 | 9 | $72.5M | n/a | yes |
| Techpoint, Inc. | THPTF | 1 | 0 | 4 | $70.6M | n/a | yes |
| Latch, Inc. | LTCH | 1 | 0 | 4 | $70.1M | n/a | yes |
| ENERGY FUELS INC | UUUU | 1 | 0 | 11 | $65.9M | n/a | yes |
| PROFIRE ENERGY INC | PFIE | 1 | 0 | 4 | $58.2M | n/a | yes |
| EVERSPIN TECHNOLOGIES INC. | MRAM | 1 | 0 | 25 | $55.2M | n/a | yes |
| ELTEK LTD | ELTK | 1 | 0 | 2 | $51.8M | n/a | yes |
| Nikola Corp | NKLA | 1 | 0 | 7 | $50.8M | n/a | yes |
| Sunrise New Energy Co., Ltd. | EPOW | 1 | 0 | 1 | $46.4M | n/a | yes |
| Xos, Inc. | XOS | 1 | 0 | 12 | $46.0M | n/a | yes |
| Coherus BioSciences, Inc. | CHRS | 1 | 0 | 16 | $42.2M | n/a | yes |
| UTAH MEDICAL PRODUCTS INC | UTMD | 1 | 0 | 6 | $38.5M | n/a | yes |
| URANIUM ENERGY CORP | UEC | 1 | 0 | 3 | $37.2M | n/a | yes |
| C4 Therapeutics, Inc. | CCCC | 1 | 0 | 15 | $35.9M | n/a | yes |
| OMNIQ Corp. | OMQS | 1 | 1 | 11 | $32.7M | n/a | yes |
| ONE STOP SYSTEMS, INC. | OSS | 1 | 0 | 9 | $32.2M | n/a | yes |
| TECHPRECISION CORP | TPCS | 1 | 0 | 7 | $31.6M | n/a | yes |
| Intchains Group Ltd | ICG | 1 | 0 | 3 | $31.6M | n/a | yes |
| DUOS TECHNOLOGIES GROUP, INC. | DUOT | 1 | 1 | 11 | $27.0M | n/a | yes |
| GULF RESOURCES, INC. | GURE | 1 | 0 | 19 | $25.4M | n/a | yes |
| GSI TECHNOLOGY INC | GSIT | 1 | 0 | 6 | $25.1M | n/a | yes |
| ASP Isotopes Inc. | ASPI | 1 | 1 | 6 | $23.8M | n/a | yes |
| Perfect Moment Ltd. | PMNT | 1 | 0 | 6 | $23.6M | n/a | yes |
| HUHUTECH International Group Inc. | HUHU | 1 | 1 | 2 | $21.4M | n/a | yes |
| SatixFy Communications Ltd. | SATX, STXYF | 1 | 0 | 4 | $20.6M | n/a | yes |
| SuperX AI Technology Ltd | SUPX | 1 | 0 | 4 | $20.3M | n/a | yes |
| Wisekey International Holding S.A. | WQEY, WSKEF | 1 | 0 | 2 | $19.3M | n/a | yes |
| SEALSQ Corp | LAES | 1 | 0 | 2 | $18.3M | n/a | yes |
| Transphorm, Inc. | - | 1 | 0 | 1 | $16.5M | n/a | yes |
| LIQTECH INTERNATIONAL INC | LIQT | 1 | 0 | 4 | $16.5M | n/a | yes |
| JE Cleantech Holdings Ltd | JCSE | 1 | 0 | 3 | $15.8M | n/a | yes |
| Captivision Inc. | CAPT, CAPTW | 1 | 0 | 4 | $14.6M | n/a | yes |
| INTERLINK ELECTRONICS INC | LINK | 1 | 0 | 6 | $11.9M | n/a | yes |
| Mingteng International Corp Inc. | MTEN | 1 | 0 | 6 | $11.7M | n/a | yes |
| Interactive Strength, Inc. | TRNR | 1 | 0 | 4 | $11.5M | n/a | yes |
| Expion360 Inc. | XPON | 1 | 0 | 8 | $9.7M | n/a | yes |
| TEL INSTRUMENT ELECTRONICS CORP | TIKK | 1 | 0 | 12 | $9.3M | n/a | yes |
| CareView Communications Inc | CRVW | 1 | 0 | 15 | $9.0M | n/a | yes |
| Sacks Parente Golf, Inc. | NWTG | 1 | 0 | 6 | $8.1M | n/a | yes |
| Li Bang International Corp Inc. | LBGJ | 1 | 0 | 4 | $7.7M | n/a | yes |
| Huachen AI Parking Management Technology Holding Co., Ltd | HCAI | 1 | 0 | 1 | $6.6M | n/a | yes |
| Korro Bio, Inc. | KRRO | 1 | 0 | 13 | $6.4M | n/a | yes |
| ESGL Holdings Ltd | OIO, OIOWW | 1 | 0 | 3 | $6.1M | n/a | yes |
| Palladyne AI Corp. | PDYN | 1 | 0 | 5 | $5.2M | n/a | yes |
| ClearSign Technologies Corp | CLIR | 1 | 0 | 5 | $5.2M | n/a | yes |
| RICHTECH ROBOTICS INC. | RR | 1 | 0 | 10 | $5.0M | n/a | yes |
| HIGHWAY HOLDINGS LTD | HIHO | 1 | 0 | 4 | $4.8M | n/a | yes |
| Aeluma, Inc. | ALMU | 1 | 0 | 3 | $4.5M | n/a | yes |
| Semilux International Ltd. | SELX | 1 | 0 | 2 | $3.7M | n/a | yes |
| Sidus Space Inc. | SIDU | 1 | 0 | 11 | $3.4M | n/a | yes |
| Ivanhoe Electric Inc. | IE | 1 | 0 | 1 | $3.2M | n/a | yes |
| MICROVISION, INC. | MVIS | 1 | 0 | 12 | $1.2M | n/a | yes |
| POET TECHNOLOGIES INC. | POET | 1 | 0 | 2 | $1.1M | n/a | yes |
| Adamas One Corp. | JEWL | 1 | 0 | 1 | $1.0M | n/a | yes |
| NWTN, Inc. | AIIO, AIIOW | 1 | 0 | 4 | $950,000 | n/a | yes |
| LIQUIDMETAL TECHNOLOGIES INC | LQMT | 1 | 0 | 2 | $784,000 | n/a | yes |
| Quantum Computing Inc. | QUBT | 1 | 0 | 2 | $682,000 | n/a | yes |
| Lyra Therapeutics, Inc. | LYRA | 1 | 0 | 14 | $398,000 | n/a | yes |
| BioAtla, Inc. | BCAB | 1 | 0 | 12 | $300,000 | n/a | yes |
| Quarta-Rad, Inc. | QURT | 1 | 0 | 4 | $244,955 | n/a | yes |
| VEEA INC. | VEEA, VEEAW | 1 | 0 | 1 | $222,018 | n/a | yes |
| N2OFF, Inc. | NXTS | 1 | 0 | 2 | $210,000 | n/a | yes |
| ATLAS CRITICAL MINERALS Corp | ATCX | 1 | 0 | 1 | $92,491 | n/a | yes |
| Actinium Pharmaceuticals, Inc. | ATNM | 1 | 0 | 14 | $90,000 | n/a | yes |
| Forza X1, Inc. | FRZA | 1 | 0 | 1 | $37,118 | n/a | yes |
| AMEC (Advanced Micro-Fabrication Equipment) | 688012 | 1 | 0 | 0 | n/a | n/a | no |
| ARES CAPITAL CORP | ARCC | 1 | 0 | 24 | n/a | n/a | yes |
| ARKO Petroleum Corp. | APC | 1 | 0 | 2 | n/a | n/a | yes |
| ASMPT | 0522 | 1 | 0 | 0 | n/a | n/a | no |
| AT&S Austria Technologie & Systemtechnik AG | ATS | 1 | 0 | 0 | n/a | n/a | no |
| ATS Corp /ATS | ATS | 1 | 0 | 12 | n/a | n/a | no |
| ATSC Solartech | - | 1 | 0 | 0 | n/a | n/a | no |
| Ads-Tec Energy Public Ltd Co | ADSE, ADSEW | 1 | 0 | 4 | n/a | n/a | yes |
| AirJoule Technologies Corp. | AIRJ, AIRJW | 1 | 0 | 2 | n/a | n/a | yes |
| Ajinomoto Co., Inc. (Ajinomoto Fine-Techno makes the film) | 2802 | 1 | 0 | 0 | n/a | n/a | no |
| Asahi Kasei (Asahi-Schwebel) | 3407 | 1 | 0 | 0 | n/a | n/a | no |
| BE Semiconductor Industries (Besi) | BESI | 1 | 0 | 0 | n/a | n/a | no |
| CAMECO CORP | CCJ | 1 | 0 | 4 | n/a | n/a | no |
| CENTRAL PUERTO S.A. | CEPU | 1 | 0 | 2 | n/a | n/a | yes |
| CORETEC GROUP INC. | CRTG | 1 | 0 | 4 | $0 | n/a | yes |
| Canatu | - | 1 | 0 | 0 | n/a | n/a | no |
| ChangXin Memory Technologies (CXMT) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chien Jung / Jian Rong (建榮, Baotek) | 5340 | 1 | 0 | 0 | n/a | n/a | no |
| Chinese 300 mm entrants (NSIG / National Silicon Industry Group, Zhonghuan Advanced, Gritek, Zing Semiconductor) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese and Korean entrants (e.g. Taiwan/China resin-film developers; Doosan, Kukdo-type epoxy houses) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese weavers (e.g. Honghe/Grace Fabric, China Jushi, Sinoma Science & Technology/Taishan Fiberglass) | - | 1 | 0 | 0 | n/a | n/a | no |
| Critical Metals Corp. | CRML, CRMLW, CRTMF | 1 | 0 | 2 | n/a | n/a | yes |
| DPC Holdings PLC | DPC | 1 | 0 | 2 | n/a | n/a | yes |
| Daeduck Electronics, Shennan Circuits, Zhen Ding, Simmtech, Korea Circuit, Victory Giant (not researched) | - | 1 | 0 | 0 | n/a | n/a | no |
| Denka Co., Ltd. | 4061 | 1 | 0 | 0 | n/a | n/a | no |
| Disco Corporation | 6146 | 1 | 0 | 0 | n/a | n/a | no |
| Dongjin Semichem | 005290 | 1 | 0 | 0 | n/a | n/a | no |
| ECOPETROL S.A. | EC | 1 | 0 | 7 | n/a | n/a | yes |
| ENERGY CO OF PARANA | ELPC | 1 | 0 | 1 | n/a | n/a | yes |
| EV Group (EVG) | - | 1 | 0 | 0 | n/a | n/a | no |
| EV Group, SUSS MicroTec, Toray Engineering, SET (France), Finetech, LG Electronics | - | 1 | 0 | 0 | n/a | n/a | no |
| FST | 036810 | 1 | 0 | 0 | n/a | n/a | no |
| Fujian Castech Crystals | 002222.SZ | 1 | 0 | 0 | n/a | n/a | no |
| Fujifilm Electronic Materials | - | 1 | 0 | 0 | n/a | n/a | no |
| Fulltech Fiber Glass (富喬 / Fu Chiao) | 1815 | 1 | 0 | 0 | n/a | n/a | no |
| Fulong Glass Fiber (福隆玻纖), Chiayi, Taiwan | - | 1 | 0 | 0 | n/a | n/a | no |
| GFL Environmental Inc. | GFL | 1 | 0 | 1 | n/a | n/a | yes |
| GlobalWafers Co., Ltd. | 6488 | 1 | 0 | 0 | n/a | n/a | no |
| Graphene & Solar Technologies Ltd | GSTX | 1 | 1 | 1 | $0 | n/a | no |
| Hamamatsu Photonics | 6965.T | 1 | 0 | 0 | n/a | n/a | no |
| Hanmi Semiconductor | 042700 | 1 | 0 | 0 | n/a | n/a | no |
| Hanwha Semitech | - | 1 | 0 | 0 | n/a | n/a | no |
| Hemlock Semiconductor (Corning) | - | 1 | 0 | 0 | n/a | n/a | no |
| Henkel (Loctite) | HEN3 | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Covantics (Heraeus Quarzglas) | - | 1 | 0 | 0 | n/a | n/a | no |
| Heraeus Covantics / Heraeus Quarzglas | - | 1 | 0 | 0 | n/a | n/a | no |
| IMS Nanofabrication (Intel majority-owned, Bain Capital minority; Austria) | - | 1 | 0 | 0 | n/a | n/a | no |
| Ibiden Co., Ltd. | 4062 | 1 | 0 | 0 | n/a | n/a | no |
| JEOL Ltd. | 6951 | 1 | 0 | 0 | n/a | n/a | no |
| JSR Corporation (Inpria subsidiary) | - | 1 | 0 | 0 | n/a | n/a | no |
| Jiangsu Pacific Quartz Co (Pacific Quartz) | 603688 | 1 | 0 | 0 | n/a | n/a | no |
| Jingrui Electronic Materials (晶瑞电材) | 300655 | 1 | 0 | 0 | n/a | n/a | no |
| Kinsus Interconnect Technology Corp. | 3189 | 1 | 0 | 0 | n/a | n/a | no |
| Korean and Taiwanese specialists (Nextin, Park Systems, Muetec, Hermes Epitek, Machvision, Utechzone) and Chinese domestic makers (Skyverse, RSIC) | - | 1 | 0 | 0 | n/a | n/a | no |
| Kyverna Therapeutics, Inc. | KYTX | 1 | 0 | 15 | n/a | n/a | yes |
| LG Innotek | 011070 | 1 | 0 | 0 | n/a | n/a | no |
| Lianyungang Southeast Quartz | - | 1 | 0 | 0 | n/a | n/a | no |
| MSC INCOME FUND, INC. | MSIF | 1 | 0 | 26 | n/a | n/a | yes |
| Main Street Capital CORP | MAIN | 1 | 0 | 24 | n/a | n/a | yes |
| Meiki Co., Ltd. | - | 1 | 0 | 0 | n/a | n/a | no |
| Merck KGaA / EMD Electronics (AZ Electronic Materials) | MRK | 1 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Electric | 6503 | 1 | 0 | 0 | n/a | n/a | no |
| Namics Corporation | 4971 | 1 | 0 | 0 | n/a | n/a | no |
| Namliong SkyCosmos, Inc. | NLSC | 1 | 0 | 1 | $0 | n/a | yes |
| Nan Ya Plastics | 1303 | 1 | 0 | 0 | n/a | n/a | no |
| Nan Ya Printed Circuit Board Corp. | 8046 | 1 | 0 | 0 | n/a | n/a | no |
| Nanda Optoelectronic (南大光电) | 300346 | 1 | 0 | 0 | n/a | n/a | no |
| Naura Technology | 002371 | 1 | 0 | 0 | n/a | n/a | no |
| Nhanced Semiconductors (being acquired by Quantum Computing Inc.) | - | 1 | 0 | 0 | n/a | n/a | no |
| Nitto Boseki Co., Ltd. (Nittobo) | 3110 | 1 | 0 | 0 | n/a | n/a | no |
| NuFlare Technology (Toshiba group) | - | 1 | 0 | 0 | n/a | n/a | no |
| OCI Holdings | 010060 | 1 | 0 | 0 | n/a | n/a | no |
| Plasma-Therm | - | 1 | 0 | 0 | n/a | n/a | no |
| Polyrizon Ltd. | PLRZ | 1 | 0 | 4 | n/a | n/a | yes |
| Raith GmbH (private, Germany) | - | 1 | 0 | 0 | n/a | n/a | no |
| S&S Tech | 101490 | 1 | 0 | 0 | n/a | n/a | no |
| SASOL LTD | SASOF, SSL | 1 | 0 | 4 | n/a | n/a | yes |
| SCHOTT AG | - | 1 | 0 | 0 | n/a | n/a | no |
| SEMES | - | 1 | 0 | 0 | n/a | n/a | no |
| SK Siltron | - | 1 | 0 | 0 | n/a | n/a | no |
| SK hynix | 000660 | 1 | 0 | 0 | n/a | n/a | no |
| SUMCO Corporation | 3436 | 1 | 0 | 0 | n/a | n/a | no |
| SUSS MicroTec SE | SMHN | 1 | 0 | 0 | n/a | n/a | no |
| Samsung Electro-Mechanics | 009150 | 1 | 0 | 0 | n/a | n/a | no |
| Samsung SDI / Hanwha / Dongjin / Korean EMC makers | - | 1 | 0 | 0 | n/a | n/a | no |
| Screen Holdings; Camtek; C. Uyemura; Han's Laser; Utechzone | - | 1 | 0 | 0 | n/a | n/a | no |
| Sekisui Chemical Co., Ltd. | 4204 | 1 | 0 | 0 | n/a | n/a | no |
| Shin-Etsu Chemical | 4063 | 1 | 0 | 0 | n/a | n/a | no |
| Shin-Etsu Quartz (Shin-Etsu Chemical) | - | 1 | 0 | 0 | n/a | n/a | no |
| Shinko Electric Industries (Fujitsu group; taken private by JIC in 2025, hypothesis) | - | 1 | 0 | 0 | n/a | n/a | no |
| Sibelco (Spruce Pine HPQ) | - | 1 | 0 | 0 | n/a | n/a | no |
| Silicon Box | - | 1 | 0 | 0 | n/a | n/a | no |
| Siliconware Precision Industries (SPIL) | - | 1 | 0 | 0 | n/a | n/a | no |
| Siltronic AG | WAF | 1 | 0 | 0 | n/a | n/a | no |
| SkyWater Technology | SKYT | 1 | 0 | 0 | n/a | n/a | no |
| Sow Good Inc. | SOWG | 1 | 0 | 4 | $0 | n/a | yes |
| Stevanato Group S.p.A. | STVN | 1 | 0 | 6 | n/a | n/a | yes |
| Sumitomo Bakelite | 4203 | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo Chemical | 4005 | 1 | 0 | 0 | n/a | n/a | no |
| TRUMPF (TRUMPF Lasersystems for Semiconductor Manufacturing) | - | 1 | 0 | 0 | n/a | n/a | no |
| TRUMPF SE + Co. KG (CO2 drive laser) | - | 1 | 0 | 0 | n/a | n/a | no |
| Taiwan Glass Industry Corp. | 1802 | 1 | 0 | 0 | n/a | n/a | no |
| Tescan (private, Czech Republic) | - | 1 | 0 | 0 | n/a | n/a | no |
| The Quartz Corp | - | 1 | 0 | 0 | n/a | n/a | no |
| Tokuyama Corporation | 4043 | 1 | 0 | 0 | n/a | n/a | no |
| Tokyo Electron | 8035 | 1 | 0 | 0 | n/a | n/a | no |
| Tokyo Electron / Bruker / Cohu / PDF Solutions / Ebara etc. (secondary) | - | 1 | 0 | 0 | n/a | n/a | no |
| Tokyo Ohka Kogyo (TOK) | 4186 | 1 | 0 | 0 | n/a | n/a | no |
| Tokyo Seimitsu (Accretech) | 7729 | 1 | 0 | 0 | n/a | n/a | no |
| Tongcheng New Materials / Kempur (彤程新材) | 603650 | 1 | 0 | 0 | n/a | n/a | no |
| UNITED BREWERIES CO INC | CCU | 1 | 0 | 6 | n/a | n/a | yes |
| Unimicron Technology Corp. | 3037 | 1 | 0 | 0 | n/a | n/a | no |
| Unitika | 3103 | 1 | 0 | 0 | n/a | n/a | no |
| VIA optronics AG | VIAOY | 1 | 0 | 2 | n/a | n/a | yes |
| Vanguard International Semiconductor (VIS) | 5347 | 1 | 0 | 0 | n/a | n/a | no |
| WESTWATER RESOURCES, INC. | WWR | 1 | 0 | 1 | $0 | n/a | yes |
| Wacker Chemie | WCH | 1 | 0 | 0 | n/a | n/a | no |
| Wallbox N.V. | WBX | 1 | 0 | 6 | n/a | n/a | yes |
| Xanadu Quantum Technologies Ltd | XNDU | 1 | 0 | 2 | n/a | n/a | yes |
| ZenaTech, Inc. | ZENA | 1 | 0 | 12 | n/a | n/a | yes |

## Judged unrelated

236 filings used the part's words with another meaning and are left out above:

- INTEL CORP, 2.5D advanced packaging (CoWoS-class: silicon interposers, chip-on-wafer bonding): The hit is XBRL cover-page boilerplate; Intel's own 2.5D tech is EMIB/Foveros, not CoWoS, and no CoWoS text was found in the filing.
- Arbutus Biopharma Corp, Accelerator wafer sort, final test, burn-in and system-level test: Biopharma; no semiconductor test content, hit is incidental text.
- SOLAREDGE TECHNOLOGIES, INC., Accelerator wafer sort, final test, burn-in and system-level test: Burn-in here is a reliability stress test for solar inverter components.
- ASPEN AEROGELS INC, Accelerator wafer sort, final test, burn-in and system-level test: Burn-in refers to curing of insulation products at high temperature.
- LG Display Co., Ltd., Accelerator wafer sort, final test, burn-in and system-level test: Display panel outgoing quality control.
- Ostin Technology Group Co., Ltd., Accelerator wafer sort, final test, burn-in and system-level test: Display module quality control.
- Pure Storage, Inc., HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die: Hit is XBRL/cover boilerplate; at most a buyer of DRAM in storage systems.
- STMicroelectronics N.V., ABF build-up package substrates (ABF film, low-CTE glass cloth, high-layer-count substrates): Hit is XBRL boilerplate; no ABF or flip chip BGA text found in the filing.
- STRYKER CORP, ABF insulating film and its epoxy, silica filler and resin inputs: ABF II is a hip implant litigation name.
- ULTRAPAR HOLDINGS INC, ABF insulating film and its epoxy, silica filler and resin inputs: ABF is the Brazilian franchising association.
- GAS TRANSPORTER OF THE SOUTH INC, ABF insulating film and its epoxy, silica filler and resin inputs: XBRL cover-page boilerplate.
- HERTZ GLOBAL HOLDINGS, INC, ABF insulating film and its epoxy, silica filler and resin inputs: ABF Rental Car Holdings is a financing vehicle.
- LITHIA MOTORS INC, ABF insulating film and its epoxy, silica filler and resin inputs: abf.operations is a bank asset-backed finance email address.
- Mynaric AG, ABF insulating film and its epoxy, silica filler and resin inputs: Waste-disposal regulation text, no film.
- VIA optronics AG, ABF insulating film and its epoxy, silica filler and resin inputs: Waste-disposal regulation text, no film.
- Altus Power, Inc., ABF insulating film and its epoxy, silica filler and resin inputs: Credit agreement with Blackstone asset based finance advisors.
- Blue Owl Capital Corp, ABF insulating film and its epoxy, silica filler and resin inputs: XBRL boilerplate; ABF means asset-based finance.
- Blue Owl Capital Corp II, ABF insulating film and its epoxy, silica filler and resin inputs: XBRL boilerplate; ABF means asset-based finance.
- Blue Owl Credit Income Corp., ABF insulating film and its epoxy, silica filler and resin inputs: XBRL boilerplate; ABF means asset-based finance.
- Blue Owl Technology Finance Corp., ABF insulating film and its epoxy, silica filler and resin inputs: ABF means asset-based finance.
- Blue Owl Technology Income Corp., ABF insulating film and its epoxy, silica filler and resin inputs: Software-lending BDC boilerplate; ABF means asset-based finance.
- BENCHMARK ELECTRONICS INC, Underfill, non-conductive film (NCF/NCP), molded underfill and epoxy mold compound for HBM and 2.5D: Hit is XBRL boilerplate; no underfill product text found.
- VinFast Auto Ltd., Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer: TCB is Vietnam Technological and Commercial Bank.
- Callaway Golf Co, Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer: Apex TCB is a golf club model name.
- SURF AIR MOBILITY INC., Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer: TCB means FAA type certification board.
- LIVE VENTURES Inc, Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer: TCB is a revolver lender, not bonding.
- MASONITE INTERNATIONAL CORP, Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer: TCB LLC is an audit consulting firm.
- Quest Resource Holding Corp, Thermo-compression bonders (TCB) and hybrid bonders for HBM stacking and chip-on-wafer: TCB means Texas Capital Bank.
- RIO TINTO PLC, Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM: TSV is a transhipment vessel.
- ZimVie Inc., Wafer thinning, grinding, temporary bonding/debonding, dicing and TSV etch/fill for HBM: TSV is the Tapered Screw-Vent dental implant.
- TENARIS SA, EUV mask blanks (multilayer-coated low-expansion glass) and pellicles: The multilayer coating is a steel line-pipe coating facility, nothing to do with EUV mask blanks.
- STMicroelectronics N.V., Photomasks and reticles (EUV and DUV masks) and mask writing: Match is XBRL boilerplate; the only real mention is a minority investment in DNP Photomask Europe. STM is a chip maker and mask buyer.
- Canaan Inc., Photomasks and reticles (EUV and DUV masks) and mask writing: Hit is XBRL cover boilerplate; Canaan is a fabless bitcoin-miner chip designer.
- IPG PHOTONICS CORP, Wafer and mask inspection and metrology for yield: Hit is XBRL boilerplate; IPG makes fiber lasers, no wafer inspection product found.
- Fabrinet, Wafer and mask inspection and metrology for yield: Hit is XBRL boilerplate; Fabrinet is an optical/electronics contract manufacturer, no inspection product found.
- Amprius Technologies, Inc., Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment): Battery maker that uses CVD for silicon anodes.
- Solidion Technology Inc., Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment): Battery anode developer that avoids CVD.
- LIGHTPATH TECHNOLOGIES INC, Deposition, etch, CMP, clean and thermal tools (the main wafer fab equipment): Optical coatings for lenses, not semiconductor deposition tools.
- ELTEK LTD, EUV and ArF photoresists and high-purity process chemicals: Printed-circuit-board maker using dry film photoresist for PCB imaging, not semiconductor-grade resist for chip fabs.
- SemiLEDs Corp, 300 mm prime silicon wafers (and polysilicon, quartz crucibles): Quote is XBRL cover-page boilerplate; SemiLEDs makes LED chips, not 300 mm silicon wafers.
- WOLFSPEED, INC., 300 mm prime silicon wafers (and polysilicon, quartz crucibles): Makes silicon carbide and GaN-on-SiC wafers, a different material from the 300 mm silicon wafers used for AI chips.
- COHERENT CORP., 300 mm prime silicon wafers (and polysilicon, quartz crucibles): SiC epitaxial wafers for power devices, not 300 mm silicon wafers.
- UFP INDUSTRIES INC, High-purity quartz sand and fused-quartz crucibles for crystal growth: Quote is XBRL boilerplate; a wood products company.
- WEST FRASER TIMBER CO., LTD, High-purity quartz sand and fused-quartz crucibles for crystal growth: Lumber and wood products; the match is likely spruce (tree), not Spruce Pine quartz.
- Domtar CORP, High-purity quartz sand and fused-quartz crucibles for crystal growth: Paper and pulp company; spruce as a wood fibre, nothing to do with quartz.
- MERCER INTERNATIONAL INC., High-purity quartz sand and fused-quartz crucibles for crystal growth: Pulp and timber company; spruce wood, not quartz.
- STAR EQUITY HOLDINGS, INC., High-purity quartz sand and fused-quartz crucibles for crystal growth: Diversified holding company (healthcare, construction); no quartz business, the match is incidental.
- BRP Inc., High-purity quartz sand and fused-quartz crucibles for crystal growth: Spruce Pine is just the location of a BRP engine-component plant (Rotax).
- Star Equity Holdings, Inc., High-purity quartz sand and fused-quartz crucibles for crystal growth: Same diversified holding company as the other Star Equity row; no quartz business.
- Apyx Medical Corp, Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases: Helium plasma surgical devices; medical helium use, not electronic gases.
- WORTHINGTON ENTERPRISES, INC., Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases: Sells consumer portable helium (balloon) cylinders, not semiconductor-grade gas.
- YUNHONG GREEN CTI LTD., Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases: Helium here is just what party balloons are filled with.
- Corsair Gaming, Inc., Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases: Quote is XBRL cover-page boilerplate; PC peripherals maker.
- GE HealthCare Technologies Inc., Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases: Helium is for MRI magnets (medical), not electronic-grade gas supply.
- Niagen Bioscience, Inc., Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): NAD+ precursors are a dietary supplement ingredient.
- CF Industries Holdings, Inc., Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Quote is XBRL boilerplate; nitrogen fertilizer producer.
- OLIN Corp, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Epoxy precursors are chemical intermediates, not semiconductor deposition materials.
- Bon Natural Life Ltd, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Biosynthesis precursors in plant extracts.
- Phillips 66, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Regulatory 'precursors' to legislation.
- Clean Vision Corp, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Plastic-waste conversion; precursors for new plastics.
- Longeveron Inc., Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Biological MSC precursors from bone marrow.
- ASHLAND INC., Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Quote is XBRL boilerplate; specialty chemicals with no sign of deposition precursors.
- BAXTER INTERNATIONAL INC, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): 'Incident precursors' in workplace safety.
- BRASKEM SA, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Ozone precursors in air regulation.
- BioXcel Therapeutics, Inc., Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Drug-development text; radiopharma precursors.
- CBAK Energy Technology, Inc., Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Battery cathode precursors, not semiconductor deposition.
- CEMEX SAB DE CV, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): EU CBAM 'precursors' of carbon-intensive goods.
- CHEMICAL & MINING CO OF CHILE INC, Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors): Explosives precursor regulation.
- HERTZ GLOBAL HOLDINGS, INC, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Lease rent abatement clause.
- Vulcan Materials CO, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Noise abatement in aggregates regulation, not fab abatement.
- Main Street Capital CORP, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Portfolio company listing (noise abatement service provider).
- Optex Systems Holdings Inc, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Rent abatement in a lease.
- ESTABLISHMENT LABS HOLDINGS INC., Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Rent abatement in lease accounting.
- CF Industries Holdings, Inc., Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Ammonia producer; emissions abatement is a market use, not fab exhaust abatement.
- Chemours Co, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Legal 'abatement' as a remedy in litigation.
- RICHTECH ROBOTICS INC., Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Floor scrubber cleaning robot.
- EQUINOR ASA, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Carbon abatement cost commentary in energy.
- MANNKIND CORP, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Rent abatement in a lease.
- Vaxcyte, Inc., Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Rent abatement in a lease.
- Amprius Technologies, Inc., Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Tax abatement incentive.
- FIRSTENERGY CORP, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Utility wet scrubbers for power plant effluent rules.
- Marathon Petroleum Corp, Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools: Legal 'abatement' as a litigation remedy.
- ULTRALIFE CORP, RF power generators and matching networks, gas panels, mass flow controllers and valves: Battery and power maker; 'power' phrase noise.
- WOLFSPEED, INC., RF power generators and matching networks, gas panels, mass flow controllers and valves: Match is XBRL boilerplate; Wolfspeed makes SiC devices and RF GaN chips, not fab RF generators.
- NXP Semiconductors N.V., RF power generators and matching networks, gas panels, mass flow controllers and valves: Chip designer describing RF chips, not tool RF power.
- COHERENT CORP., RF power generators and matching networks, gas panels, mass flow controllers and valves: Match is risk-factor boilerplate ('bargaining power').
- GILAT SATELLITE NETWORKS LTD, RF power generators and matching networks, gas panels, mass flow controllers and valves: Satellite ground equipment, not fab tool parts.
- TTM TECHNOLOGIES INC, RF power generators and matching networks, gas panels, mass flow controllers and valves: PCB maker offering RF passive components, not plasma RF power.
- MACOM Technology Solutions Holdings, Inc., RF power generators and matching networks, gas panels, mass flow controllers and valves: Match is XBRL boilerplate; MACOM sells RF/analog chips.
- SEQUANS COMMUNICATIONS, RF power generators and matching networks, gas panels, mass flow controllers and valves: Cellular IoT chip company; risk-factor wording on purchasing power.
- Akoustis Technologies, Inc., RF power generators and matching networks, gas panels, mass flow controllers and valves: Cover-page boilerplate; Akoustis makes RF filters.
- AMTECH SYSTEMS INC, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Match is glossary/XBRL text; Amtech sells SiC furnaces, not ceramic parts.
- WOLFSPEED, INC., Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Makes SiC wafers and power devices, not structural ceramic or ESC parts.
- Navitas Semiconductor Corp, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Executive bio mentioning SiC power devices.
- LITTELFUSE INC /DE, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): XBRL boilerplate; SiC power devices.
- AEHR TEST SYSTEMS, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Burn-in tester that tests SiC devices; not a ceramic part.
- Qorvo, Inc., Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Buys GaN-on-SiC wafers for RF chips; not a ceramic part.
- ALPHA & OMEGA SEMICONDUCTOR Ltd, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): SiC power devices.
- POWER INTEGRATIONS INC, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Power IC maker; SiC device mention, no usable quote.
- Sintx Technologies, Inc., Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Silicon nitride and SiC/boron carbide armor ceramics for biomedical and defense, no sign of semiconductor equipment parts.
- COHERENT CORP., Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): Silicon Carbide LLC subsidiary equity sale; SiC substrates and devices, not equipment ceramics.
- VISHAY INTERTECHNOLOGY INC, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): SiC MOSFET products.
- CHARLES & COLVARD LTD, Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz): SiC crystals for moissanite jewelry.
- SYNAPTICS Inc, Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate match; chip company.
- Global Crossing Airlines Group Inc., Ultra-low-expansion glass and synthetic fused silica for masks and optics: Aircraft lease exhibit; 'ULE' as a substring.
- Fortitude Gold Corp, Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate in a gold miner's filing.
- INNOVATIVE DESIGNS INC, Ultra-low-expansion glass and synthetic fused silica for masks and optics: Cover-page boilerplate ('Rule 405').
- BARNES GROUP INC, Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate.
- CERAGON NETWORKS LTD, Ultra-low-expansion glass and synthetic fused silica for masks and optics: Cover-page 'Rule 405' text.
- GERON CORP, Ultra-low-expansion glass and synthetic fused silica for masks and optics: Cover-page boilerplate in a biotech filing.
- Great Elm Capital Corp., Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate.
- ICON PLC, Ultra-low-expansion glass and synthetic fused silica for masks and optics: Cover-page 'Rule 405' text.
- MP Materials Corp. / DE, Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate.
- UNILEVER PLC, Ultra-low-expansion glass and synthetic fused silica for masks and optics: Cover-page 'Rule 405' text.
- DallasNews Corp, Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate.
- ENI SPA, Ultra-low-expansion glass and synthetic fused silica for masks and optics: XBRL boilerplate.
- Norris Industries, Inc., FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI: Oil and gas company; 'via drilling' means drilling wells.
- ELDORADO GOLD CORP /FI, FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI: Gold miner; 'via drilling' means exploration drilling.
- ENTERPRISE PRODUCTS PARTNERS L.P., Precision DUV/UV optics, lasers and light sources for inspection tools: Pipeline inspection tools, not semiconductor inspection.
- Mistras Group, Inc., Precision DUV/UV optics, lasers and light sources for inspection tools: Industrial asset inspection services, not wafer inspection optics.
- TPI COMPOSITES, INC, Precision DUV/UV optics, lasers and light sources for inspection tools: Wind blade maker; quality inspection tools are unrelated.
- AgEagle Aerial Systems Inc., Precision DUV/UV optics, lasers and light sources for inspection tools: Drones as inspection tools for construction and energy.
- Atomera Inc, Precision DUV/UV optics, lasers and light sources for inspection tools: Licenses transistor material tech; mentions leased tool cleanroom inspection tools only.
- Energy Transfer LP, Precision DUV/UV optics, lasers and light sources for inspection tools: Pipeline in-line inspection regulation.
- GENESIS ENERGY LP, Precision DUV/UV optics, lasers and light sources for inspection tools: Pipeline in-line inspection regulation.
- PDF SOLUTIONS INC, Precision DUV/UV optics, lasers and light sources for inspection tools: Sells yield software and test chips; mentions third-party inspection tools only as compatible.
- Roivant Sciences Ltd., Precision DUV/UV optics, lasers and light sources for inspection tools: FDA inspection program, biotech.
- Sable Offshore Corp., Precision DUV/UV optics, lasers and light sources for inspection tools: Pipeline in-line inspection regulation.
- Amplify Energy Corp., Precision DUV/UV optics, lasers and light sources for inspection tools: Pipeline in-line inspection regulation.
- Chord Energy Corp, Precision DUV/UV optics, lasers and light sources for inspection tools: Pipeline in-line inspection regulation.
- Atlas Energy Solutions Inc., Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Frac sand mining wet process plant.
- CEMEX SAB DE CV, Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Cement clinker wet process.
- ENTEGRIS INC, Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Hit is only XBRL cover-page boilerplate, not a statement about wet process tools.
- Vale S.A., Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Iron ore wet processing.
- MAMMOTH ENERGY SERVICES, INC., Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Sand mining wet process water reuse.
- Atlas Lithium Corp, Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Lithium ore processing plant.
- IPERIONX Ltd, Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Titanium mining project table of contents.
- VIA optronics AG, Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Display bonding adhesive process, a competitor technology description.
- ICL Group Ltd., Wet process, thinning/grinding, dispensing, laser and thermal tools for CoWoS (Taiwan supply chain): Mining technical report exhibit; no matching phrase about semiconductor tools.
- Himax Technologies, Inc., Copper foil, plating chemistry and drill/laser consumables: Hit is XBRL cover-page boilerplate.
- J-Star Holding Co., Ltd., Copper foil, plating chemistry and drill/laser consumables: Copper foil appears only in an executive's prior-employer biography.
- Micware Co., Ltd., Copper foil, plating chemistry and drill/laser consumables: Hit is XBRL cover-page boilerplate.
- AXCELIS TECHNOLOGIES INC, Ion beam deposition tools for multilayer mirror coating on blanks: Makes ion implanters; the ion beam there is for doping, not multilayer deposition.
- CapsoVision, Inc, High-speed TDI/CMOS image sensors and GPU compute for defect classification: Hit is XBRL cover-page boilerplate.
- FORMFACTOR INC, High-speed TDI/CMOS image sensors and GPU compute for defect classification: Hit is XBRL boilerplate.
- ASE Technology Holding Co., Ltd., High-speed TDI/CMOS image sensors and GPU compute for defect classification: Image Sensors appears only in an executive's biography.
- Sibanye Stillwater Ltd, Calibration wafers, defect standards and reference materials: Mining assay QA/QC certified reference materials, not semiconductor wafers.
- ArcelorMittal, Calibration wafers, defect standards and reference materials: Mining sampling QA/QC reference materials, not wafer standards.
- Ferroglobe PLC, Calibration wafers, defect standards and reference materials: Security-awareness training reference materials.
- INTERLINK ELECTRONICS INC, Calibration wafers, defect standards and reference materials: Engineering reference documents given to customers, not calibration standards.
- NATIONAL STEEL CO, Calibration wafers, defect standards and reference materials: Mining lab QA/QC certified reference materials.
- TAKEDA PHARMACEUTICAL CO LTD, Calibration wafers, defect standards and reference materials: Shareholder-meeting reference materials.
- RIO TINTO PLC, Calibration wafers, defect standards and reference materials: Geological logging reference materials.
- Aura Minerals Inc., Calibration wafers, defect standards and reference materials: Mining QA/QC certified reference materials.
- BUENAVENTURA MINING CO INC, Calibration wafers, defect standards and reference materials: Mining control samples/standards, not wafer standards.
- NOKIA CORP, Calibration wafers, defect standards and reference materials: Audit-fee footnote mentioning reference materials and services.
- Piedmont Lithium Inc., Calibration wafers, defect standards and reference materials: Mineral exploration report table of contents on certified reference materials.
- Snow Lake Resources Ltd., Calibration wafers, defect standards and reference materials: Mining assay certified reference materials.
- WATERS CORP /DE/, Calibration wafers, defect standards and reference materials: Sells chemical certified reference materials for environmental/food testing, not wafers or semiconductor defect standards.
- ChromaDex Corp., Calibration wafers, defect standards and reference materials: Buys phytochemical reference materials as ingredients; nutraceutical context.
- Coeur Mining, Inc., Calibration wafers, defect standards and reference materials: XBRL header boilerplate; mining company.
- Stevanato Group S.p.A., Clean-room polymerisation, blending and filling lines: Quote is XBRL boilerplate; pharma packaging/drug delivery company, not photoresist plants.
- Amphastar Pharmaceuticals, Inc., Clean-room polymerisation, blending and filling lines: Pharmaceutical aseptic filling lines, not semiconductor resist.
- MANNKIND CORP, Clean-room polymerisation, blending and filling lines: Pharma filling lines for inhaled drug.
- Cizzle Brands Corp, Clean-room polymerisation, blending and filling lines: Beverage filling lines.
- GSK plc, Clean-room polymerisation, blending and filling lines: Pharma filling lines.
- LIFECORE BIOMEDICAL, INC. \DE\, Clean-room polymerisation, blending and filling lines: Pharma aseptic filling lines.
- LakeShore Biopharma Co., Ltd., Clean-room polymerisation, blending and filling lines: Vaccine plant equipment including filling lines.
- CureVac N.V., Clean-room polymerisation, blending and filling lines: Biography of an executive who set up pharma isolator filling lines.
- Eastside Distilling, Inc., Clean-room polymerisation, blending and filling lines: Beverage co-packing filling lines.
- MAGNA INTERNATIONAL INC, Machine vision, alignment optics and lasers/cameras: Automotive supplier; hit is in a press-release exhibit with no sign of a machine-vision product for bonders.
- Orthofix Medical Inc., Machine vision, alignment optics and lasers/cameras: Surgical navigation tools based on machine vision; medical context.
- TOMI Environmental Solutions, Inc., Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures: Decontamination systems for pharma isolators; cleanroom enclosures here are pharmaceutical, not semiconductor bonder modules.
- RPM INTERNATIONAL INC/DE/, Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts: Hit is XBRL cover-page boilerplate, no epoxy sentence.
- LIGHTPATH TECHNOLOGIES INC, Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Optical thin-film coatings on lenses, not film coating equipment for NCF.
- SYNTEC OPTICS HOLDINGS, INC., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Optical lens thin-film coating lab; not coating equipment for NCF/molding.
- Ultra Clean Holdings, Inc., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Match is an executive biography about past employment at Applied Films.
- COHERENT CORP., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Optical thin-film coating of its own optoelectronic devices, not equipment for this part.
- Inrad Optics, Inc., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Optical thin-film coatings on optics, not equipment.
- SCI Engineered Materials, Inc., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Makes sputtering target materials for thin-film applications; no film coating or molding equipment.
- Semilux International Ltd., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Match is a consultant biography about optical lens coating.
- BGM Group Ltd., Precision film coating, dispersion/milling and molding equipment for NCF and compression molding: Traditional Chinese medicine product using a 'thin-film coating' process; unrelated meaning.
- AVIENT CORP, Temporary bonding adhesives, release layers and glass/silicon carriers: Match is an executive biography mentioning a previous employer making bonding adhesives for aerospace composites.
- APPLIED ENERGETICS, INC., UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders: Match is an executive biography.
- Innoviz Technologies Ltd., UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders: Lidar maker discussing laser sources it buys for automotive lidar.
- META MATERIALS INC., UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders: Tunable lasers used to write holographic gratings in its own production; not a laser source supplier.
- Novelis Inc., Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Matched quote is XBRL cover-page boilerplate; Novelis is an aluminium rolling company, not a loom maker.
- TENARIS SA, Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Steel pipe 'finishing lines' (API products); nothing to do with glass-cloth looms.
- Ternium S.A., Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Steel mill 'finishing lines' (pickling, galvanizing); unrelated to looms.
- ArcelorMittal, Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Matched quote is XBRL boilerplate; ArcelorMittal is a steelmaker, not a loom maker.
- UNITED STATES STEEL CORP, Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Steel 'finishing lines' risk-factor wording; unrelated to looms.
- STEEL DYNAMICS INC, Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Steel 'finishing lines' (annealing, coating); unrelated to looms.
- USA Rare Earth, Inc., Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines: Matched quote is XBRL cover-page boilerplate; rare earth magnet company, not looms.
- RPM INTERNATIONAL INC/DE/, Specialty epoxy resins, active-ester and cyanate hardeners, and flow additives: Hit is XBRL boilerplate; RPM makes construction/industrial epoxy coatings and sealants, and the filing shows no electronic-grade specialty resins or hardeners for ABF.
- Main Street Capital CORP, Plating, desmear and etch chemistry and plating-line tanks/rectifiers: XBRL cover-page boilerplate from a BDC; nothing about plating.
- ACM Research, Inc., Plating, desmear and etch chemistry and plating-line tanks/rectifiers: Quote is XBRL cover boilerplate; follow-up searches found no plating text to support a role.
- VIRCO MFG CORPORATION, Plating, desmear and etch chemistry and plating-line tanks/rectifiers: Credit agreement amendment exhibit; plating is incidental (furniture maker).
- NN INC, Plating, desmear and etch chemistry and plating-line tanks/rectifiers: Quote is XBRL boilerplate with no plating text.
- BHP Group Ltd, Plating, desmear and etch chemistry and plating-line tanks/rectifiers: Glossary definition of electrowinning; a mining process, not plating chemistry.
- CCSC Technology International Holdings Ltd, Plating, desmear and etch chemistry and plating-line tanks/rectifiers: Quote is 20-F cover page boilerplate.
- AXCELIS TECHNOLOGIES INC, Ion beam figuring and multilayer deposition systems for mirrors: Ion implanters; 'ion beam' is the implant beam, not mirror figuring or coating.
- IPG PHOTONICS CORP, High-power pulsed CO2 drive laser and amplifier chain: IPG makes fiber lasers; no CO2 drive laser or EUV text found in the filing and the hit rests on the generic phrase 'pulsed'.
- RICHARDSON ELECTRONICS, LTD., CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: CO2 laser cutting is just an application of its power tubes; no optics.
- Apyx Medical Corp, CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: Medical plasma devices compared to CO2 laser products.
- Mayville Engineering Company, Inc., CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: Contract metal fabricator using CO2 laser cutting machines.
- Edible Garden AG Inc, CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: Uses CO2 laser perforation on herb packaging.
- Vivos Therapeutics, Inc., CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: Dental clinics offering CO2 laser treatments.
- Alps Group Inc, CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: Cosmetic fractional CO2 laser procedure.
- CUTERA INC, CO2 laser optics: diamond/ZnSe windows, mirrors, lenses: Hit is XBRL boilerplate; Cutera is an aesthetic laser device maker.
- ENTERPRISE PRODUCTS PARTNERS L.P., EUV actinic mask and blank inspection tools: Pipeline integrity inspection tools, not semiconductor.
- Mistras Group, Inc., EUV actinic mask and blank inspection tools: Industrial asset inspection services, not mask inspection.
- TPI COMPOSITES, INC, EUV actinic mask and blank inspection tools: Wind blade quality inspection tools.
- AgEagle Aerial Systems Inc., EUV actinic mask and blank inspection tools: Drones described as inspection tools.
- Atomera Inc, EUV actinic mask and blank inspection tools: Leases tools with cleanroom inspection tools; no mask inspection product.
- Energy Transfer LP, EUV actinic mask and blank inspection tools: Pipeline in-line inspection regulation.
- GENESIS ENERGY LP, EUV actinic mask and blank inspection tools: Pipeline in-line inspection regulation.
- PDF SOLUTIONS INC, EUV actinic mask and blank inspection tools: Test chips used with third-party failure analysis tools; no mask inspection.
- Roivant Sciences Ltd., EUV actinic mask and blank inspection tools: FDA facility inspections.
- Sable Offshore Corp., EUV actinic mask and blank inspection tools: Pipeline in-line inspection regulation.
- Amplify Energy Corp., EUV actinic mask and blank inspection tools: Pipeline in-line inspection regulation.
- Chord Energy Corp, EUV actinic mask and blank inspection tools: Pipeline in-line inspection regulation.
- Sunrise New Energy Co., Ltd., Carbon nanotube and polysilicon pellicle membranes and frames: Matched only cover-page boilerplate; no pellicle or CNT product found.
- Pacira BioSciences, Inc., UV-grade fused silica and calcium fluoride optical blanks: Fused silica tubing in a cryotherapy device patent.
- IPG PHOTONICS CORP, Low-damage UV optical coatings and precision polishing services: Hit is XBRL boilerplate; the only coating mention is laser cleaning removing coatings, and IPG makes fiber lasers.
- Strong Global Entertainment, Inc., Low-damage UV optical coatings and precision polishing services: Cinema/immersive screen coatings, not UV optics.
- META MATERIALS INC., Low-damage UV optical coatings and precision polishing services: Mentions protective optical coatings only as one application of its PLASMAfusion process; no UV optics coating product shown.
- TruGolf Holdings, Inc., Electron detectors, scintillators, PMTs and high-speed cameras: High-speed cameras are in golf simulators; no relation to electron detectors.
- UFP INDUSTRIES INC, Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Matched only on XBRL boilerplate; UFP is a lumber/wood products company, and 'spruce pine' there would mean a tree species.
- WEST FRASER TIMBER CO., LTD, Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Lumber producer; 'Spruce Pine' is the wood species (spruce-pine-fir), no quartz.
- Domtar CORP, Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Paper and pulp maker; the phrase is a tree or wood reference, not quartz.
- MERCER INTERNATIONAL INC., Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Pulp and lumber producer; the phrase refers to wood species, not Spruce Pine quartz.
- STAR EQUITY HOLDINGS, INC., Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Diversified holding company (healthcare, construction); no quartz, and the phrase search found no Spruce Pine text in the document.
- BRP Inc., Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Its Spruce Pine, North Carolina plant makes Rotax engine components, not quartz.
- Star Equity Holdings, Inc., Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination): Diversified holding company (healthcare, construction); no quartz, and the phrase search found no Spruce Pine text in the document.
- Oil-Dri Corp of America, Synthetic silica (SiCl4 / sol-gel) for crucible inner layers: Sells cat litter made from synthetic silica-gel granules, a consumer product and not crucible-grade synthetic silica.
- PureCycle Technologies, Inc., HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting): The 'purification lines' are polypropylene recycling lines, not quartz purification equipment.
