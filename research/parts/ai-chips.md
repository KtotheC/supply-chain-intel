# AI accelerator chips (GPUs and custom ASICs with HBM memory) from the packaged accelerator down to wafers, lithography, process materials, gases and their equipment: who supplies each part (from SEC filings)

Built 2026-12-11 from SEC EDGAR filings made 2023-12-12 to 2026-12-11. A filer is listed when its reports use the part's name near wording such as "we manufacture" or "we supply". "Hits" counts matching filings: more hits means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed separately as buyers.

94 parts searched, 75 with at least one SEC filer, 395 companies, 343 with a ticker.

## Leading-edge logic wafer fabrication (the GPU and ASIC compute die, TSMC N4/N3 class, N2 coming)

The compute chip itself: billions of transistors printed in layers on a silicon wafer. Nvidia and AMD GPUs and Broadcom/Marvell custom ASICs for Google, Meta and others are made almost entirely by TSMC; Samsung and Intel are small alternatives. A single wafer takes about three months and several hundred process steps, repeated lithography, deposition, etch, implant and cleaning cycles.

- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11
  > We intend to continue investing in the following priorities: • Manufacturing equipment and facilities with leading-edge process technology, including advanced cleanroom and cleaning procedures; • Automated manufacturing, statistical process controls and quality and supply chain management systems; and • A skilled, agile organization capable of rapid design, prototyping and high volume manufacturing ramp while promptly responding to customer requirements.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- INTEL CORP (INTC) 6 hits, 10-K filed 2026-01-23
  > Our leading-edge process technology, which we use to manufacture our CCG and DCAI product offerings and also offer to external customers, is an important tenet of our strategy.
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- ADVANCED MICRO DEVICES INC (AMD) 5 hits, 10-Q filed 2026-11-04
  https://www.sec.gov/Archives/edgar/data/2488/000000248826000191/amd-20260926.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 2 hits, 20-F filed 2026-04-16
  > In 2026 , we anticipate our capital expenditures to focus primarily on the following: • installing and expanding capacity, mainly for 2-nanometer and 3-nanometer nodes, including building/facility expansion for Fab 20, Fab 21 and Fab 22; • expanding capacity for specialty technologies and advanced packaging, including building/facility expansion for Fab 24; and • investing in research and development projects for new process technologies.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm

## HBM DRAM stacking (TSVs, thermo-compression and hybrid bonding, underfill)

High-bandwidth memory (HBM) is the fast memory sitting right next to an AI accelerator die. Instead of one flat DRAM chip, 8 to 16 thin DRAM dies are stacked vertically on a logic 'base die', and thousands of tiny copper-filled holes (through-silicon vias, TSVs) pass signals and power straight up through the stack. To make a stack, each DRAM wafer is etched with TSVs, thinned to a few tens of microns, tipped with micro-bumps, cut into dies, and the dies are bonded one on top of the other with heat and pressure (thermo-compression bonding, TCB), then sealed with an epoxy underfill (a film placed between dies, NCF, or a liquid molded underfill, MUF). The next step, hybrid bonding, joins bare copper pads directly without bumps and is expected from roughly HBM4E/HBM5 generations to fit more layers in the same height. Only three companies stack HBM at scale: SK hynix, Samsung and Micron (China's CXMT is early). The difficulty is yield: one bad die or void in a 12-16 layer stack scraps all the dies in it, and the bonders, thinning and inspection tools are made by very few firms. The finished stack is then handed to the 2.5D packager (CoWoS-class) next to the GPU die.

- Ultra Clean Holdings, Inc. (UCTT) 18 hits, 10-Q filed 2026-10-28
  > high bandwidth memory) necessary for cloud, artificial intelligence (“AI”) and machine learning (“ML”) applications.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026067880/uctt-20260925.htm
- MICRON TECHNOLOGY INC (MU) 17 hits, also in our research, 10-K filed 2026-10-09
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- KLA CORP (KLAC) 15 hits, 10-Q filed 2026-10-29
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- APPLIED MATERIALS INC /DE (AMAT) 8 hits, 10-K filed 2025-12-12
  https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm
- NETLIST INC (NLST) 7 hits, 10-K filed 2026-03-19
  > ​ Further, other volatile memory solutions are being developed to accommodate the industry’s increasing need for bandwidth, such as the development of technologies pioneered by Netlist, like DDR5 Dual Inline Memory Module (“DIMM”) intelligent on-module power management, and high-capacity High Bandwidth Memory (“HBM”).
  https://www.sec.gov/Archives/edgar/data/1282631/000110465926032152/nlst-20251227x10k.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20
  > Some FCBGA products incorporate 2.5D technology, which utilizes high density silicon interposers to enable the integration of high-performance chips, such as high bandwidth memory and graphics processors, into a single package.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19
  > A good example is High Bandwidth Memory (HBM) of DRAM dice stacked on top of each other enabling higher bandwidth at less power consumption.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- CADENCE DESIGN SYSTEMS INC (CDNS) 4 hits, 10-K filed 2026-02-19
  > The portfolio spans PCI Express, Universal Accelerator Link, Compute Express Link, multiple memory interfaces such as High Bandwidth Memory and Graphics Double Data Rate, and other industry standards.
  https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 4 hits, 10-K filed 2026-11-19
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm
- Nano Labs Ltd (NA) 4 hits, 20-F filed 2026-04-13
  > Our Cuckoo 1.0, Cuckoo 2.0 and Cuckoo 3.0 strategically target the ASIC-resistant mining algorithms of cryptocurrencies such as Ethereum Classic and Grin, which requires high speed, high bandwidth memory in exchange for mining efficiency.
  https://www.sec.gov/Archives/edgar/data/1872302/000121390026042816/ea0282601-20f_nanolabs.htm
- SuperX AI Technology Ltd (SUPX) 4 hits, 20-F filed 2026-10-29
  > supx-20260630 Unlimited U.S. GAAP 1 http://fasb.org/us-gaap/2026#IncomeLossFromDiscontinuedOperationsNetOfTax http://fasb.org/us-gaap/2026#UsefulLifeShorterOfTermOfLeaseOrAssetUtilityMember http://fasb.org/srt/2026#ChiefOperatingOfficerMember Unlimited 0001897087 false FY 0001897087 us-gaap:SubsequentEventMember supx:CalibreOpto-SemiPte.LtdMember 2026-09-28 0001897087 us-gaap:SubsequentEventMember supx:SuperXOpticalCommunicationsPte.LtdMember 2026-09-28 0001897087 srt:ScenarioForecastMember 2026-09-01 2026-09-01 0001897087 us-gaap:SubsequentEventMember supx:SuperXJapanMember 2026-08-14 2026-08...
  https://www.sec.gov/Archives/edgar/data/1897087/000121390026113814/ea0308507-20f_superx.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 3 hits, 10-Q filed 2026-11-06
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

- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 10 hits, also in our research, 20-F filed 2026-04-16
  > tsm-20251231 false FY 0001046179 2025 xbrli:shares iso4217:TWD iso4217:USD iso4217:TWD xbrli:shares iso4217:USD xbrli:shares xbrli:pure iso4217:JPY tsm:vote tsm:patent tsm:segment 0001046179 2025-01-01 2025-12-31 0001046179 dei:BusinessContactMember 2025-01-01 2025-12-31 0001046179 2025-12-31 0001046179 2024-12-31 0001046179 2023-01-01 2023-12-31 0001046179 2024-01-01 2024-12-31 0001046179 tsm:AmericanDepositarySharesMember 2023-01-01 2023-12-31 0001046179 tsm:AmericanDepositarySharesMember 2024-01-01 2024-12-31 0001046179 tsm:AmericanDepositarySharesMember 2025-01-01 2025-12-31 0001046179 ifr...
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- SCHMID Group N.V. (SHMD, SHMDW) 8 hits, 20-F filed 2026-05-15
  > While concepts such as chiplet-based architectures and advanced packaging (e.g., CoWoS) continue to evolve, SCHMID primarily benefits from upstream PCB and substrate manufacturing technologies required to support these architectures.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465926062643/shmd-20251231x20f.htm
- Marvell Technology, Inc. (MRVL) 6 hits, 10-K filed 2026-03-11
  > Advanced packaging techniques like Chip on Wafer on Substrate (“CoWoS”), Integrated fanout (“InFo”), Embedded Interconnect Bridge (“EMIB”) along with advanced substrates, thermal solutions enable large 2.5D/3D/3.5D interposers for complex accelerated compute ASICs.
  https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm
- NVIDIA CORP (NVDA) 6 hits, 10-K filed 2026-02-25
  > We utilize CoWoS technology for semiconductor packaging.
  https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
- ASE Technology Holding Co., Ltd. (ASX) 4 hits, also in our research, 20-F filed 2026-04-01
  > Our expertise in packaging technology has enabled us to develop sophisticated solutions such as 2.5D/FO-MCM/FO-EB/ CoWoS/CoPoS/CoWoP/CPO/3D IC, flip chip packaging, bump chip carrier packaging, stacked die packaging, leading-edge advanced packaging and fine-pitch wire bonding.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- INTEL CORP (INTC) 2 hits, also in our research, 10-K filed 2026-01-23
  > intc-20251227 0000050863 12-27 December 27, 2025 2025 FY false 0.001 0.001 50 50 — — 0.001 0.001 10,000 10,000 4,994 4,330 4,994 4,330 http://fasb.org/us-gaap/2025#AccountingStandardsUpdate202308Member three http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseA...
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- AMTECH SYSTEMS INC (ASYS) 1 hits, 10-K filed 2026-12-09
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

- AEHR TEST SYSTEMS (AEHR) 18 hits, 10-Q filed 2026-11-06
  > ORGANIZATION AND SIGNIFICANT ACCOUNTING POLICIES Organization Aehr Test Systems (the “Company”) was incorporated in California in May 1977 and develops and manufactures test and burn-in equipment used in the semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 18 hits, 20-F filed 2026-04-01
  > We provide multi-die-module and SiP testing through integrated bench solutions or via automatic test equipment.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- TRIO-TECH INTERNATIONAL (TRT) 12 hits, 10-Q filed 2026-11-12
  > The Company provides comprehensive electrical, environmental, and burn-in testing services to semiconductor manufacturers in Asia.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 9 hits, 10-Q filed 2026-10-27
  > We provide turnkey solutions that include package design, wafer bump, wafer probe, wafer back-grind, packaging, burn-in, system level and final test and drop shipment services.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- Arbutus Biopharma Corp (ABUS) 8 hits, 10-Q filed 2026-11-10
  https://www.sec.gov/Archives/edgar/data/1447028/000144702826000064/abus-20260930.htm
- SOLAREDGE TECHNOLOGIES, INC. (SEDG) 8 hits, 10-K/A filed 2026-03-23
  > As part of our reliability efforts, we subject components to industry standard conditions and tests including in accelerated life chambers that simulate burn-in, thermal cycling, damp-heat, and other stresses at large sample size groups.
  https://www.sec.gov/Archives/edgar/data/1419612/000117891326001595/zk2634863.htm
- ASPEN AEROGELS INC (ASPN) 6 hits, 10-K filed 2026-03-13
  > Like most insulation products, our Pyrogel XT and XTE products will normally go through a controlled burn-in process immediately after exposure to high temperatures.
  https://www.sec.gov/Archives/edgar/data/1145986/000119312526106453/aspn-20251231.htm
- CELESTICA INC (CLS) 6 hits, 10-K filed 2026-02-27
  > The technologies we use include high-speed functional testing, optical, burn-in, vibration, radio frequency, and in-circuit and in-situ dynamic thermal cycling stress testing.
  https://www.sec.gov/Archives/edgar/data/1030894/000103089426000011/cls-20251231.htm
- CISCO SYSTEMS, INC. (CSCO) 6 hits, 10-K filed 2026-09-02
  > The manufacturing process also uses automated testing equipment and burn-in procedures, as well as comprehensive inspection, testing, and statistical process controls, which are designed to help ensure the quality and reliability of our products.
  https://www.sec.gov/Archives/edgar/data/858877/000085887726000132/csco-20260725.htm
- GSI TECHNOLOGY INC (GSIT) 6 hits, 10-K filed 2026-06-05
  > Our products serve a broad range of applications, including networking and telecommunications equipment, such as routers, gateways, Ethernet switches and wireless base stations, military/defense and aerospace systems such as radar, guidance systems and satellites, test and measurement instruments such as burn-in chambers and high-speed testers, high-performance computing applications such as high-volume trading, and medical devices such as ultrasound and CAT scan equipment .
  https://www.sec.gov/Archives/edgar/data/1126741/000110465926070962/gsit-20260331x10k.htm
- LG Display Co., Ltd. (LPL) 6 hits, 20-F filed 2026-04-28
  > We perform outgoing quality control based on burn-in testing and final visual inspection of our products and accelerated life testing of samples.
  https://www.sec.gov/Archives/edgar/data/1290109/000119312526183413/lpl-20251231.htm
- Ostin Technology Group Co., Ltd. (OST) 6 hits, 20-F filed 2026-01-26
  > We perform outgoing quality control based on burn-in testing and final visual inspection of our products and accelerated life testing of samples.
  https://www.sec.gov/Archives/edgar/data/1803407/000121390026007702/ea0272584-20f_ostintech.htm
- SEQUANS COMMUNICATIONS (SQNS) 6 hits, 20-F filed 2026-05-11
  > In addition, we provide our customers with design support, in the form of reference designs that specify recommended methods for interconnecting our chips to surrounding devices, such as host processors, memory and RF front-end components as well as tools to integrate with products from major automatic test equipment vendors.
  https://www.sec.gov/Archives/edgar/data/1383395/000138339526000082/sqns-20251231.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26
  > The manufacturing tools that we use in the back-end process include bonders, burn-in ovens, testers and other specialized equipment.
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- VICOR CORP (VICR) 6 hits, 10-K filed 2026-03-02
  > Our quality assurance practices include rigorous testing and, as necessary, burn-in and temperature cycling (i.e., extended operation of a product to confirm performance) of our products using automated equipment.
  https://www.sec.gov/Archives/edgar/data/751978/000119312526085102/vicr-20251231.htm

Buyers (they say they purchase it): LFTD PARTNERS INC. (LIFD); Nuvectis Pharma, Inc. (NVCT); CHIPMOS TECHNOLOGIES INC (IMOS); TD SYNNEX CORP (SNX); NEXTNRG, INC. (NXXT); Vroom, Inc. (VRM, VRMWW); 3 E Network Technology Group Ltd (MASK); Bionano Genomics, Inc. (BNGO)

## HBM-grade DRAM wafer fabrication (1b/1c-class DRAM, EUV layers) and HBM base die

The DRAM dies and the HBM4 logic base die come from advanced fabs.

- KLA CORP (KLAC) 21 hits, 10-Q filed 2026-10-29
  > klac-20260930 false 2027 Q1 0000319201 06-30 http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#Secu...
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- MICRON TECHNOLOGY INC (MU) 18 hits, 10-K filed 2026-10-09
  > mu-20260903 0000723125 --09-03 2026 FY False P1Y http://fasb.org/us-gaap/2026#DebtCurrent http://fasb.org/us-gaap/2026#DebtCurrent http://fasb.org/us-gaap/2026#LongTermDebtAndCapitalLeaseObligations http://fasb.org/us-gaap/2026#LongTermDebtAndCapitalLeaseObligations http://fasb.org/us-gaap/2026#SecuredOvernightFinancingRateSofrOvernightIndexSwapRateMember one P3Y P6M http://fasb.org/us-gaap/2026#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2026#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2026#ResearchAndDevelo...
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04
  > ​ In the memory market, we continue to expand our presence as there is significant long-term opportunity as AI-driven computing architecture accelerates demand for Dynamic Random Access Memory (“DRAM”) and NAND technologies.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ACM Research, Inc. (ACMR) 15 hits, 10-Q filed 2026-11-06
  > We have designed these tools for use in fabricating foundry, logic and memory chips, including dynamic random-access memory, or DRAM, and 3D NAND-flash memory chips.
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20
  > amat-20260726 APPLIED MATERIALS INC /DE 0000006951 --10-26 2026 Q3 false http://fasb.org/us-gaap/2026#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#DeferredIncomeTaxesAndOtherAssetsNoncurrent xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure amat:segment 0000006951 2025-10-27 2026-07-26 0000006951 2026-07-26 0000006951 2026-04-27 2026-07-26 0000006951 2025-04-28 2025-07-27 0000006951 2024-10-28 2025-07-27 0000006951 2025-10-26 0000006951 us-gaap:CommonStockMember 2026-04-26 0000006951 us-gaap:AdditionalPaidInCapitalMember 2...
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- Corsair Gaming, Inc. (CRSR) 13 hits, 10-Q filed 2026-11-05
  > Includes our high-performance power supply units, cooling solutions, computer cases, DRAM modules, as well as high-end prebuilt and custom-built gaming PCs and laptops, and AI workstations , among others.
  https://www.sec.gov/Archives/edgar/data/1743759/000119312526449777/crsr-20260930.htm
- Pure Storage, Inc. (P) 12 hits, 10-Q filed 2026-09-04
  > pstg-20260802 false 2027 Q2 0001474432 01/31 58 P3Y P2Y P3Y P3Y P3Y P3Y P3Y P3Y 1 1 177 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure pstg:stock_class pstg:purchasePeriod pstg:segment 0001474432 2026-02-02 2026-08-02 0001474432 2026-08-31 0001474432 2026-02-01 0001474432 2026-08-02 0001474432 us-gaap:CommonClassBMember 2026-08-02 0001474432 us-gaap:CommonClassAMember 2026-02-01 0001474432 us-gaap:CommonClassAMember 2026-08-02 0001474432 us-gaap:CommonClassBMember 2026-02-01 0001474432 us-gaap:ProductMember 2025-05-05 2025-08-03 0001474432 us-gaap:ProductMember 2026-05-04 2026-08...
  https://www.sec.gov/Archives/edgar/data/1474432/000147443226000088/pstg-20260802.htm
- FORMFACTOR INC (FORM) 9 hits, 10-K filed 2026-02-20
  > form-20251227 0001039399 FALSE 2025 FY 91 http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet 1 1 http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2...
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- LAM RESEARCH CORP (LRCX) 9 hits, 10-K filed 2026-08-07
  > Our customer base includes leading semiconductor memory, foundry, and integrated device manufacturers (“IDMs”) that make products such as non-volatile memory (“NVM”), dynamic random-access memory (“DRAM”), and logic devices.
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24
  > This includes ICs to enable information processing and management (logic ICs), memory storage (NAND, 3D-NAND, and DRAM), analog devices (e.g., Wi-Fi and 5G radio ICs, power devices), MEMS sensor devices (accelerometers, pressure sensors, microphones), CMOS image sensors, and other specialty end markets including components for hard disk drives, LEDs, and power management devices.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20
  > Memory Products: Memory packages consist of either standalone packaging and testing or a combination of NAND Flash, DRAM or a memory controller IC using a variety of packaging technologies, including FC, SCSP, SiP and other advanced packaging technologies.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01
  > 34 Table of Contents Package Types Number of Leads Description End-Use Applications Small Outline Plastic Package (SOP)/Thin Small Outline Plastic Package (TSOP) 8-56 Designed for memory devices including static random access memory, or SRAM, dynamic random access memory, or DRAM, fast static RAM, also called FSRAM, and flash memory devices.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > We have seen strong execution of our technology roadmap across the business, most particularly in EUV with our TWINSCAN NXE:3800E system w hich conti nues to be adopted by advanced Logic and DRAM customers due to its higher productivity and cost of technology benefits .
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26
  > Types of semiconductor chips include dynamic random-access memory 2 Table of Contents (“DRAM”) and “Not AND” (“NAND”) Flash memory; logic devices to process information; and “system on chip” devices (which have both logic and memory features).
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19
  > The global demand for electronic components has experienced a sharp increase, with a growing number of industries dramatically increasing their demand and consumption.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm

Buyers (they say they purchase it): Texas Roadhouse, Inc. (TXRH); Alarm.com Holdings, Inc. (ALRM); Gogo Inc. (GOGO); VISTEON CORP (VC); ARK RESTAURANTS CORP (ARKR); Aramark (ARMK); Bloomin' Brands, Inc. (BLMN); CHIPMOS TECHNOLOGIES INC (IMOS)

## Silicon interposers (passive silicon wafers with fine wiring and TSVs) and redistribution layers

A silicon interposer is a thin, blank slice of silicon, sized like a large postage stamp or bigger, that sits underneath an AI processor die and its HBM memory stacks. It has no transistors (or only simple capacitors). Instead it carries several layers of microscopic copper wiring on its top side, plus copper-filled vertical holes (through-silicon vias, TSVs) that connect down to the package substrate. The wiring is far finer than any circuit board can make, which lets the GPU and the memory talk over thousands of short, fast connections. It is made on ordinary 300 mm silicon wafers with mature-node chip-fab steps: lithography, copper plating and polishing, TSV etch and fill, then thinning of the wafer. Because each interposer must be as big as several reticle fields (now roughly 2 to 3.5 times the largest single exposure), the wiring has to be exposed in stitched pieces and few interposers fit on a wafer, so one defect costs a lot. Today most are made by TSMC itself. TSMC has outsourced part of the work to Vanguard (VIS) and UMC, and in October 2026 signed a $2 billion deal for GlobalFoundries to make them in New York. The difficulty is size, stitching accuracy, TSV reliability and fragile thin wafers, not leading-edge transistor technology. The wider bottleneck is the chip-on-wafer assembly step that follows, not the interposer wafer itself.

- ASE Technology Holding Co., Ltd. (ASX) 6 hits, also in our research, 20-F filed 2026-04-01
  > Meanwhile, we are developing cost-effective solutions to 3D packages, such as FOCoS (Fan-out Chip-on-Substrate) and 2.5D (silicon interposer), to fulfill current low-cost and high-performance requirements in parallel with 3D IC with TSV (Through Silicon Via) technology.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, also in our research, 20-F filed 2026-04-30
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

- ASE Technology Holding Co., Ltd. (ASX) 18 hits, 20-F filed 2026-04-01
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- STMicroelectronics N.V. (STM, STMEF) 4 hits, 20-F filed 2026-02-26
  > stm-20251231 False FY 2025 0000932787 http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherOperatingIncomeExpenseNet http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/20...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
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

- Silicon Motion Technology CORP (SIMO) 1 hits, 20-F filed 2026-04-30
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

- ASE Technology Holding Co., Ltd. (ASX) 12 hits, 20-F filed 2026-04-01
  > Specifically, the Ajinomoto Build-up Film (ABF) substrate, a crucial component for manufacturing high-performance chips, may face a higher risk of supply shortages or extended lead times due to potential strong demand for AI, elevated manufacturing difficulty, and heavy capital requirements for capacity expansion.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- STRYKER CORP (SYK) 3 hits, 10-K filed 2026-02-11
  > and the counsel listed on the signature pages thereto, dated as of November 3, 2014 (Rejuvenate and ABF II Hip Implant Products Liability Litigation) — Incorporated by reference to Exhibit 10xxiii (xxxi)* Letter Agreement, dated January 27, 2025, between Stryker Corporation and Preston Wells — Incorporated by reference to Exhibit 10.2 to the Company’s Form 8-K dated January 28, 2025 (Commission File No.
  https://www.sec.gov/Archives/edgar/data/310764/000031076426000010/syk-20251231.htm
- ULTRAPAR HOLDINGS INC (UGP) 3 hits, 20-F filed 2026-04-29
  > Information on the Company—History and development of the Company—Corporate events.” The 2020 Shareholders’ Agreement is incorporated by reference to Exhibit 2.9; “ABD” are to Associação Brasileira de Downstream, the Brazilian downstream association; “ABF” are to Associação Brasileira de Franchising , the Brazilian franchising association; “ABTL” are to Associação Brasileira de Terminais de Líquidos , the Brazilian association of liquid bulk terminal operators; “ADSs” are to our American Depositary Shares, each representing one common share; “Ageo” are to Ageo Terminais e Armazéns Gerais S.A....
  https://www.sec.gov/Archives/edgar/data/1094972/000155485526000796/ugp-20251231.htm
- GAS TRANSPORTER OF THE SOUTH INC (TGS) 2 hits, 20-F filed 2024-04-24
  > false 12-31 2023 FY 001-13396 0000931427 true P5Y P5Y P5Y P5Y P6M 1449 1349 0000931427 2023-01-01 2023-12-31 0000931427 dei:BusinessContactMember 2023-01-01 2023-12-31 0000931427 tgs:OrdinarySharesClassAMember 2023-01-01 2023-12-31 0000931427 tgs:OrdinarySharesClassBMember 2023-01-01 2023-12-31 0000931427 tgs:OrdinarySharesClassAMember 2023-12-31 0000931427 tgs:OrdinarySharesClassBMember 2023-12-31 0000931427 2023-12-31 0000931427 tgs:PistrelliHenryMartinYAsociadosSRLMember 2023-01-01 2023-12-31 0000931427 2021-01-01 2021-12-31 0000931427 2022-01-01 2022-12-31 0000931427 2022-12-31 0000931427...
  https://www.sec.gov/Archives/edgar/data/931427/000114036124021683/ef20015365_20f.htm
- HERTZ GLOBAL HOLDINGS, INC (HTZ, HTZWW) 2 hits, 10-Q filed 2026-11-05
  > 3 to Third Amended and Restated Series 2021-A Supplement ABF RENTAL CAR HOLDINGS 2025-1, LLC, as a Class B Committed Note Purchaser By: Oaktree Fund GP IIA, LLC, its Manager By: Oaktree Funding GP II, L.P., its Managing Member By: /s/ Brendan Beer Name: Brendan Beer Title: Authorized Signatory By: /s/ Christopher Gray Name: Christopher Gray Title: Authorized Signatory Signature Page to Amendment No. 3 to Third Amended and Restated Series 2021-A Supplement DEUTSCHE BANK AG, NEW YORK BRANCH, as the Program Agent By: /s/ Katherine Bologna Name: Katherine Bologna Title: MD By: /s/ Pit Kauffmann Na...
  https://www.sec.gov/Archives/edgar/data/1657853/000165785326000086/ex-102hvfiii2021xaclassb.htm
- LITHIA MOTORS INC (LAD) 2 hits, 10-Q filed 2024-10-25
  > Chase Tower, 7th Floor 10 South Dearborn Street Mail Code IL1-0079 Chicago, Illinois 60603 Attention: Asset-Backed Securities Conduit Group Facsimile No.: (312) 244-3146 Telephone: (312) 732-4087 e-mail: [email removed] [email removed] [email removed] [Loan Agreement] CONDUIT LENDER: CHARIOT FUNDING LLC By: JPMORGAN CHASE BANK, N.A., as its attorney-in-fact By: Name: Title: Address for Notices: Chariot Funding LLC c/o JPMorgan Chase Bank, N.A.
  https://www.sec.gov/Archives/edgar/data/1023128/000102312824000119/jpm-lithiawarehouse_amen.htm
- Mynaric AG (MOYFF, MYNA) 2 hits, 20-F filed 2024-05-17
  > Under the Waste Management Act, generators, owners, collectors, and transporters of waste have to demonstrate to the competent authority and to other parties that they have properly disposed of hazardous waste ( gefährliche Abfälle ) by waste disposal ( Entsorgungsnachweis ).
  https://www.sec.gov/Archives/edgar/data/1850453/000095017024061880/myna-20231231.htm
- VIA optronics AG (VIAOY) 2 hits, 20-F filed 2024-04-26
  > Section 50 of the KrWG requires producers, possessors, collectors and transporters of waste and disposal firms to verify to the competent authority the proper disposal of hazardous waste ( gefährliche Abfälle ).
  https://www.sec.gov/Archives/edgar/data/1769116/000155837024005900/viao-20221231x20f.htm
- Altus Power, Inc. (AMPS) 1 hits, 10-Q filed 2024-11-12
  > EX-10.1 2 altusiv-termloancreditagre.htm EX-10.1 Document Exhibit 10.1 CREDIT AGREEMENT Dated as of March 26, 2024 among APA FINANCE IV, LLC, as the Borrower, APA FINANCE IV HOLDINGS, LLC, as the Equity Holder, BLACKSTONE ASSET BASED FINANCE ADVISORS LP, as Blackstone Representative, U.S. BANK TRUST COMPANY, NATIONAL ASSOCIATION, as Administrative Agent and Collateral Agent, U.S. BANK NATIONAL ASSOCIATION, as Document Custodian, and THE LENDERS PARTY HERETO FROM TIME TO TIME TABLE OF CONTENTS Page ARTICLE I DEFINITIONS AND ACCOUNTING TERMS 2 Section 1.01 Defined Terms 2 Section 1.02 Other Inte...
  https://www.sec.gov/Archives/edgar/data/1828723/000182872324000119/altusiv-termloancreditagre.htm
- Blue Owl Capital Corp (OBDC) 1 hits, 10-K filed 2026-02-18
  > obdc-20251231 2025 FY False 0001655888 http://fasb.org/us-gaap/2025#DerivativeGainLossOnDerivativeNet http://fasb.org/us-gaap/2025#DerivativeGainLossOnDerivativeNet 1 1 http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#DebtAndEquitySecuritiesUnrealizedGainLoss iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iso4217:GBP iso4217:EUR iso4217:AUD obdc:investment_platform obdc:segment obdc:component obdc:saleAgreement obdc:portfolio_company obdc:industry 0001655888 2025-01-01 2025-12-31 0001655888 2025-06-30 0001655888 2026-02-11 0001655888...
  https://www.sec.gov/Archives/edgar/data/1655888/000165588826000010/obdc-20251231.htm
- Blue Owl Capital Corp II (no ticker) 1 hits, 10-K filed 2026-03-05
  > obdc-20251231 0001655887 2025 FY FALSE P3Y P3Y 1 1 http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iso4217:GBP iso4217:EUR iso4217:AUD obdc:segment obdc:component obdc:sale_agreement obdc:portfolio_company obdc:industry 0001655887 2025-01-01 2025-12-31 0001655887 2025-06-30 0001655887 2026-02-26 0001655887 obdc:EconomicRiskMember 2025-01-01 2025-12-31 0001655887 obdc:BusinessAndOperationsRiskMember 20...
  https://www.sec.gov/Archives/edgar/data/1655887/000165588726000010/obdc-20251231.htm
- Blue Owl Credit Income Corp. (no ticker) 1 hits, 10-K filed 2026-03-03
  > orcic-20251231 FALSE 2025 FY 0001812554 P3Y http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments http://fasb.org/us-gaap/2025#UnrealizedGainLossOnInvestments iso4217:USD xbrli:shares xbrli:pure iso4217:USD xbrli:shares iso4217:EUR iso4217:GBP iso4217:CAD iso4217:AUD orcic:division 0001812554 2025-01-01 2025-12-31 0001812554 orcic:CommonClassSMember 2025-01-01 2025-12-31 0001812554 orcic:CommonClassDMember 2025-01-01 2025-12-31 0001812554 orcic:CommonClassIMember 2025-01-01 2025-12-31 0001812554 2025-06-30 0001812554 orcic:CommonClassSMember 2026-02-24 0001812554 orcic:CommonClassDMembe...
  https://www.sec.gov/Archives/edgar/data/1812554/000181255426000011/orcic-20251231.htm
- Blue Owl Technology Finance Corp. (OTF) 1 hits, 10-K filed 2026-02-18
  > • Blue Owl Cross-Strategy Opportunities LLC (“BOCSO”), a portfolio company formed to hold alternative credit assets, including asset-based finance (“ABF”).
  https://www.sec.gov/Archives/edgar/data/1747777/000174777726000012/ortf-20251231.htm
- Blue Owl Technology Income Corp. (no ticker) 1 hits, 10-K filed 2026-03-03
  > ortic-20251231 0001869453 12/31 2025 FY FALSE Our Investment Framework We are a Maryland corporation organized primarily to originate and make debt and equity investments in, technology-related companies based primarily in the United States, with an emphasis on enterprise software investments. We originate and invest in senior secured or unsecured loans, subordinated loans or mezzanine loans, broadly syndicated loans and equity-related securities including common equity, warrants, preferred stock and similar forms of senior equity, which may or may not be convertible into a portfolio company’s...
  https://www.sec.gov/Archives/edgar/data/1869453/000186945326000017/ortic-20251231.htm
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

- BENCHMARK ELECTRONICS INC (BHE) 3 hits, 10-K filed 2026-02-24
  > 10-K true 0000863436 false FY http://fasb.org/us-gaap/2025#UsefulLifeShorterOfTermOfLeaseOrAssetUtilityMember http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2025#LongTermDebtAndCapitalLeaseObligationsCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent 0 http://fasb.org/srt/2025...
  https://www.sec.gov/Archives/edgar/data/863436/000119312526064849/bhe-20251231.htm
- TTM TECHNOLOGIES INC (TTMI) 2 hits, 10-K filed 2025-02-21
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

- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19
  > The bumps and hybrid bonding are becoming the main interface instead of the conventional wire bonding.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 6 hits, also in our research, 10-K filed 2026-11-19
  > ASTERION™ TW uses a solid-state bonding process and is intended for high-reliability power applications, including renewable energy, transportation and data center applications Our advanced packaging portfolio including the APTURA™ fluxless thermo-compression bonding technology, supports high-density heterogeneous integration and emerging applications such as high-performance computing, high-bandwidth memory and co-packaged optics.
  https://www.sec.gov/Archives/edgar/data/56978/000005697826000040/klic-20261003.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30
  > We have launched a wafer-level 3D wafer-to-wafer (W2W) hybrid bonding solution that offers advantages in both bandwidth and form factor reduction, addressing the growing trend of edge computing and the miniaturization requirements of mobile devices.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- VinFast Auto Ltd. (VFS, VFSWW) 6 hits, 20-F filed 2026-04-30
  > Obligations in respect of the facility are guaranteed by Vietnam Technological and Commercial Joint Stock Bank (“TCB”) and secured by an interest service reserve account.
  https://www.sec.gov/Archives/edgar/data/1913510/000110465926052266/vfs-20251231x20f.htm
- Callaway Golf Co (CALY) 5 hits, 10-K filed 2026-02-27
  > All the Time., Alpha Convoy, Alpha Venture, Anamatic, Apex, Apex 21, Apex Ai150, Apex Ai200, Apex Ai300, Apex CB, Apex DCB, Apex MB, Apex Pro, Apex Smoke, Apex TCB, Apex Ti Fusion, Apex Ti Fusion 250, Apex Tour, Apex UT, Apex UW, APW, Arm Lock, B21, Backstryke, Beachside Stealth, Big Bertha, Big Bertha Alpha, Big Bertha B21, Big Bertha Diablo, Big Bertha Diablo & Horned Shield Design, Big Bertha REVA, Biggest Big Bertha, Bigshots Golf, Bigshots Golf Stylized, Big T, Bird of Prey, Black Series, Black Series I, Bogey Free, Broomstick, Callaway, Callaway #1 Irons in Golf, Callaway Aura, Callaway...
  https://www.sec.gov/Archives/edgar/data/837465/000083746526000010/modg-20251231.htm
- SURF AIR MOBILITY INC. (SRFM) 5 hits, 10-K filed 2026-03-12
  > There are a number of steps involved in obtaining an STC, including FAA application, preliminary type certification board (“TCB”) meetings, development of certification program plans, establishment of certification basis by the FAA, data submission, FAA design evaluation, interim type certification meetings, FAA conformity inspections, pre-flight TCB meeting, ground inspections, ground tests, flight tests, FAA review of in-flight test results, issuance of Type Inspection Authorization, FAA conformity inspections, witnessing of tests and performance of official certification flight tests, fligh...
  https://www.sec.gov/Archives/edgar/data/1936224/000119312526104468/srfm-20251231.htm
- FORMFACTOR INC (FORM) 4 hits, 10-K filed 2026-02-20
  > We believe that this high-frequency capability also enables us to compete favorably in HBM testing, which is a stack of eight, twelve, or even sixteen individual DRAM die assembled with advanced packaging processes like through-silicon-vias and thermo-compression bonding.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- Adeia Inc. (ADEA) 3 hits, 10-K filed 2026-02-26
  > Our semiconductor portfolio generally covers fundamental technology areas, hybrid bonding (or Direct Bond Interconnect (DBI ® )), advanced processing nodes, and advanced packaging solutions.
  https://www.sec.gov/Archives/edgar/data/1803696/000119312526076549/adea-20251231.htm
- LIVE VENTURES Inc (LIVE) 3 hits, 10-K filed 2024-12-19
  > live-20240930 0001045742 2024 FY false P3Y P5Y P3Y P3Y P3Y P3Y P3Y P7Y http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization P5Y iso4217:USD xbrli:shares iso4217:USD xbrli:shares live:segment xbrli:pure live:option live:Location live:installment live:property live:agreement live:executive live:loan utr:sqft live:lease live:defendant 0001045742 2023-10-01 2024-09-30 0001045742 2024-03-31 00010457...
  https://www.sec.gov/Archives/edgar/data/1045742/000162828024052099/live-20240930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 2 hits, 10-K filed 2026-02-20
  > 10 Table of Contents • Copper hybrid bonding: Developing an emerging 3D integration technique that directly joins copper interconnects between stacked chips or wafers, enabling extremely dense, ultra fine pitch interconnects to provide performance and power advantages over traditional microbump interconnects.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- INTEL CORP (INTC) 2 hits, 10-K filed 2026-01-23
  https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm
- MASONITE INTERNATIONAL CORP (no ticker) 2 hits, 10-K filed 2024-02-29
  > Shellabarger served as managing director and founder of TCB LLC, an internal audit and risk management consulting firm.
  https://www.sec.gov/Archives/edgar/data/893691/000089369124000011/door-20231231.htm
- Quantum Computing Inc. (QUBT) 2 hits, 10-Q filed 2026-11-09
  > based packaging foundry with expertise in hybrid bonding, chiplet architectures, silicon interposers, photonic device integration, advanced semiconductor packaging and manufacturing.
  https://www.sec.gov/Archives/edgar/data/1758009/000162828026072119/qubt-20260930.htm
- Quest Resource Holding Corp (QRHC) 2 hits, 10-K filed 2026-03-13
  > On March 12, 2026, we and certain of our domestic subsidiaries entered into a Loan and Security Agreement with Texas Capital Bank (the “TCB Loan Agreement”).
  https://www.sec.gov/Archives/edgar/data/1442236/000119312526104675/qrhc-20251231.htm
- SkyWater Technology, Inc (SKYT) 2 hits, 10-K filed 2025-03-14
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

- AMKOR TECHNOLOGY, INC. (AMKR) 12 hits, also in our research, 10-K filed 2026-02-20
  > Our advanced packages may incorporate Through Silicon Via (TSV) interconnects and silicon interposers, enabling the integration of high-bandwidth memory and graphics processors into a single package.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01
  > Meanwhile, we are developing cost-effective solutions to 3D packages, such as FOCoS (Fan-out Chip-on-Substrate) and 2.5D (silicon interposer), to fulfill current low-cost and high-performance requirements in parallel with 3D IC with TSV (Through Silicon Via) technology.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20
  > These contact elements are designed to provide a specific range of forces on and across a chip’s bond pad, solder bump, micro-bump, through-silicon-via (TSV), or copper pillar, during the test process, and maintain their shape and position over a range of compression levels.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- VEECO INSTRUMENTS INC (VECO) 6 hits, also in our research, 10-K filed 2026-02-25
  > In addition, we have developed a state-of-the-art solution with the WaferEtch ® platform to address the requirements of wafer thinning.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- ACM Research, Inc. (ACMR) 4 hits, also in our research, 10-K filed 2025-03-03
  > Product extensions include the Ultra SFP ap tool for advanced packaging solutions, the Ultra C VI 18-chamber single wafer cleaning tool for advanced memory devices, and the Ultra ECP 3d platform for through-silicon-via, or tsv, application.
  https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm
- Akoustis Technologies, Inc. (AKTS) 4 hits, 10-K filed 2024-10-08
  > The services offer tight tolerances for TTV and final thickness accuracy, 3DICs/TSV with via reveal or grinding into interposer, DBG for ultra-thin die or increased die strength.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- RIO TINTO PLC (RIO, RTPPF) 4 hits, 20-F filed 2026-02-19
  > WCS will construct the project's ~536 kilometre shared dual track main line, a 16 kilometre spur connecting its mine to the mainline as well as the WCS barge port, while SimFer will construct the ~70 kilometre spur line, connecting its mining concession to the main rail line, and the transhipment vessel (TSV) port.
  https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm
- ZimVie Inc. (ZIMV) 4 hits, 10-K filed 2025-02-26
  > The key products in our dental implant systems portfolio consist of the following: • TSX Implant System • Tapered Screw-Vent ® (TSV ® ) Implant System • T3 ® Pro Implant System • T3 ® Implant System • OSSEOTITE ® Implant System • Trabecular Metal ® Implant System • BellaTek Patient Specific Products • GenTek™ Restorative Portfolio • Encode Healing Abutment / Impression System Biomaterial solutions.
  https://www.sec.gov/Archives/edgar/data/1876588/000095017025027757/zimv-20241231.htm
- LAM RESEARCH CORP (LRCX) 3 hits, also in our research, 10-K filed 2026-08-07
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- MICRON TECHNOLOGY INC (MU) 3 hits, 10-Q filed 2026-06-25
  > DRAM products include High-Bandwidth Memory (“HBM”), which is a 3D stacked DRAM architecture that utilizes through-silicon via (“TSV”) connections for more efficient communication giving it the ability to achieve a higher bandwidth while consuming less power compared to other memory types.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm
- CAMTEK LTD (CAMT) 2 hits, 20-F filed 2024-03-21
  > for the measurement of photoresist (PR) coatings and structuring, through silicon vias (TSVs) or trenches after etching, μ-bumps and Cu pillars, as well as for the measurement in thinning, bonding and stacking processes.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891324001028/zk2431123.htm
- NOVA LTD. (NVMI) 2 hits, 20-F filed 2026-02-17
  > Stacking memory dies in HBM and integrating them with logic through through-silicon vias (TSVs) and hybrid bonding dramatically increases process steps and tightens tolerances.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- Solstice Advanced Materials Inc. (SOLS) 2 hits, 10-K filed 2026-02-19
  https://www.sec.gov/Archives/edgar/data/2064953/000206495326000008/sols-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 2 hits, 20-F filed 2026-04-30
  > For edge AI and high-bandwidth memory applications, Our active interposer, which combines through-silicon via (TSV-middle) technology with logic processes, is currently being validated with multiple customers.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- Transphorm, Inc. (no ticker) 1 hits, 10-Q filed 2024-02-20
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

- ASML HOLDING NV (ASML, ASMLF) 12 hits, also in our research, 20-F filed 2026-02-25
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

- ASML HOLDING NV (ASML, ASMLF) 12 hits, 20-F filed 2026-02-25
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CORNING INC /NY (GLW) 6 hits, also in our research, 10-K filed 2026-02-12
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Carl Zeiss SMT GmbH (Carl Zeiss AG) (no ticker) [research]
  > EUV projection optics, illuminators, collector and other optics for ASML scanners
- SCHOTT AG (no ticker) [research]
  > Zerodur zero-expansion glass-ceramic used for EUV optics substrates (from my knowledge)

## EUV light source: tin-droplet laser-produced plasma source, CO2 drive laser, collector

An EUV scanner prints chip patterns with light of 13.5 nm wavelength, which is absorbed by almost everything, including air, so it cannot come from an ordinary lamp or laser. The source makes it by firing tiny molten tin droplets (about 25 micrometres across) through a vacuum chamber at roughly 50,000 per second. Each droplet is hit by a small pre-pulse that flattens it, then by a very powerful infrared CO2 laser pulse that turns it into a plasma at around 200,000 degrees that emits EUV. A large curved multilayer mirror (the collector) gathers the light and passes it to the scanner. The CO2 drive laser (a multi-stage amplifier chain delivering tens of kilowatts) is built by TRUMPF; ASML's Cymer unit in San Diego builds the vessel, droplet generator, and controls and integrates the source; Zeiss is believed to make the collector. Source power in watts is the main limit on how many wafers per hour a scanner can expose, and the tin debris constantly contaminates the collector, which is why uptime and collector lifetime matter. There is effectively one supply chain: only ASML ships production EUV, and its laser has one outside supplier. Gigaphoton in Japan has developed a similar source but has not shipped scanners.

- ASML HOLDING NV (ASML, ASMLF) 4 hits, also in our research, 20-F filed 2025-03-05
  > We are further increasing the EUV source power in order to accommodate our customers’ dose requirements, while improving the conversion efficiency (energy used per photon output) and creating various options to increase the robustness and durability of our wafer tables.
  https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm
- TRUMPF (TRUMPF Lasersystems for Semiconductor Manufacturing) (no ticker) [research]
  > High-power pulsed CO2 drive laser and amplifier chain for EUV

## EUV mask blanks (multilayer-coated low-expansion glass) and pellicles

An EUV chip layer is printed by bouncing 13.5 nm light off a patterned mirror called a mask (reticle). The mask begins as a mask blank: a 152 mm square, 6.35 mm thick plate of ultra-low-expansion glass, coated with about 40 alternating thin layers of molybdenum and silicon that reflect EUV light, plus a ruthenium cap, an absorber film and a resist-ready back and front coating. Any single defect of a few tens of nanometres in those layers prints on every chip, so blanks must be essentially defect-free, and each one is inspected with EUV-wavelength tools. The layers are deposited by ion beam deposition machines (Veeco is the main toolmaker). A pellicle is a transparent-to-EUV film thinner than a hair, stretched over a frame in front of the finished mask, to stop falling particles from printing. Pellicles are needed more as EUV power and wafer volumes rise. Blanks are dominated by two Japanese firms, Hoya and AGC, with a small Korean player (S&S Tech); pellicles historically came from ASML, which has moved membrane assembly and production to Mitsui Chemicals (carbon-nanotube films). It is hard because of the defect density requirement, the very few qualified glass, coating and inspection suppliers, and the long qualification by mask shops and chipmakers. Everything is cross-linked to Veeco IBD, Lasertec inspection and Corning ULE glass.

- VEECO INSTRUMENTS INC (VECO) 26 hits, also in our research, 10-Q filed 2026-11-04
  > ​ We also have two Ion Beam Deposition 300 (“IBD300”) systems under evaluation at leading DRAM memory customers.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- TENARIS SA (TNRSF, TS) 6 hits, 20-F filed 2026-03-31
  > A 2 to 24 inches diameter multilayer coating facility complements our line pipe production facilities.
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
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

- Element Solutions Inc (ESI) 24 hits, 10-Q filed 2026-10-22
  > Semiconductor Solutions As a global supplier to the semiconductor industry, we provide advanced copper interconnects, die attachment, sintered silver material, adhesives, wafer bump processes and photomask technologies to our customers for integrated circuit fabrication and semiconductor packaging.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm
- PHOTRONICS INC (PLAB) 19 hits, 10-K filed 2025-12-17
  > EUV photomasks function by selectively reflecting or blocking light, in contrast to conventional photomasks which function by selectively transmitting or blocking light Exchange Act The Securities Exchange Act of 1934 (as amended) FASB Financial Accounting Standards Board Form 10-K Annual Report on Form 10-K Form 10-Q Quarterly Report on Form 10-Q FPDs Flat-panel displays, or “displays” Generation In reference to flat panel displays, refers to the size range of the underlying substrate to which a photomask is applied. Higher generation (or “G”) numbers represent larger substrates High-end (pho...
  https://www.sec.gov/Archives/edgar/data/810136/000114036125045801/ef20057458_10k.htm
- MICRON TECHNOLOGY INC (MU) 12 hits, 10-K filed 2026-10-09
  > The availability of materials or components, such as chemicals, silicon wafers, gases, photoresists, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
- UNITED MICROELECTRONICS CORP (UMC) 12 hits, 20-F filed 2026-04-30
  > 2 Table of Contents Mask or Photomask A piece of glass on which an integrated circuit circuitry design is laid out.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 8 hits, 20-F filed 2026-04-30
  > The typical stages in the sales cycle process, from initial contact until production, are: • technical evaluation; • wafer design to our specifications, including integration of third-party intellectual property; • photomask–- design and order third-party photomasks; • silicon prototyping; • assembly and test; • validation and qualification; and • production.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01
  > Wafer Fabrication Process begins with the generation of a photomask through the definition of the circuit design pattern on a photographic negative, known as a mask, by an electron beam or laser beam writer.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > A lithography 1 system essentially projects light through or from a blueprint of a pattern (known as a ‘mask’ or ‘reticle’), shrinking and focusing it onto a photosensitive silicon wafer.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11
  > Wafer and Reticle Transport .
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27
  > The rest of our net revenue was mainly derived from photomask manufacturing, sourcing services, post-fab manufacturing services and earning intellectual property license and royalty fees.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- KLA CORP (KLAC) 6 hits, 10-K filed 2026-08-06
  > We provide advanced process control and process-enabling solutions for manufacturing wafers, reticles/masks, chemicals/materials, integrated circuits (“ICs” or “chips”), packaged ICs and printed circuit boards (“PCBs”), as well as comprehensive support and services across our installed base.
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26
  > stm-20251231 False FY 2025 0000932787 http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherOperatingIncomeExpenseNet http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/20...
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- BRUKER CORP (BRKR, BRKRP) 4 hits, 10-K filed 2026-02-27
  > In addition, the division manufacturers and markets automated X-ray metrology, automated AFM defect-detection, and photomask repair and cleaning equipment for semiconductor process control.
  https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm
- Nano Labs Ltd (NA) 4 hits, 20-F filed 2026-04-13
  > We will continue to make capital expenditures to meet the expected growth of our business, including for procurement of photomask, mold and various intellectual properties.
  https://www.sec.gov/Archives/edgar/data/1872302/000121390026042816/ea0282601-20f_nanolabs.htm
- Canaan Inc. (CAN) 3 hits, 20-F filed 2026-04-15
  > Canaan Inc._December 31, 2025 FY 0001780652 false true http://fasb.org/us-gaap/2025#LiabilitiesFairValueAdjustment http://fasb.org/us-gaap/2025#LiabilitiesFairValueAdjustment http://fasb.org/us-gaap/2025#UsefulLifeShorterOfTermOfLeaseOrAssetUtilityMember http://fasb.org/us-gaap/2025#LiabilitiesFairValueAdjustment 0.15 0.15 0001780652 can:SharesRepurchaseMember us-gaap:CommonClassAMember 2025-01-01 2025-12-31 0001780652 can:SharesRepurchaseMember dei:AdrMember 2025-01-01 2025-12-31 0001780652 us-gaap:AdditionalPaidInCapitalMember can:RegisteredDirectOfferingMember 2025-01-01 2025-12-31 00017806...
  https://www.sec.gov/Archives/edgar/data/1780652/000110465926043786/can-20251231x20f.htm
- Intchains Group Ltd (ICG) 3 hits, 20-F filed 2026-04-13
  > ● “tape-out” refers to the final result of the design process for ICs when the graphic for the photomask of the IC is sent to the fabrication facility, and a successful tape-out means all the stages in the design and verification process of ICs have been completed.
  https://www.sec.gov/Archives/edgar/data/1895597/000149315226016360/form20-f.htm

Buyers (they say they purchase it): MICROCHIP TECHNOLOGY INC (MCHP, MCHPP); CHIPMOS TECHNOLOGIES INC (IMOS); Ebang International Holdings Inc. (EBON); Bionano Genomics, Inc. (BNGO); Block, Inc. (BSQKZ, XYZ); GrabAGun Digital Holdings Inc. (PEW, PEW-WT); SkyWater Technology, Inc (SKYT)

## Wafer and mask inspection and metrology for yield

Inspection tools photograph or scan every wafer and mask at nanometre scale to find defects (particles, scratches, mis-printed patterns, voids in bonded stacks). Metrology tools measure things: film thickness, line widths, how well one layer lines up with the one below, bump heights, TSV depth. A leading-edge AI GPU or HBM stack passes through hundreds of steps and one undetected excursion can scrap thousands of wafers, so fabs buy these tools in large numbers and re-measure after almost every critical step. Optical tools use deep-UV or broadband light, high-speed cameras and heavy image-processing software; electron-beam tools (ASML HMI, Hitachi High-Tech, Applied Materials) see smaller defects but slowly; actinic mask inspectors (Lasertec) check EUV masks with EUV light itself. KLA dominates overall (market-research estimates range from about 50% to 74% depending on definition), with Applied Materials, ASML (HMI), Hitachi High-Tech, Lasertec, Onto, Nova and Camtek in niches. It is hard because defects must be found at sizes of a few nanometres at wafer-per-hour throughput, the algorithms are trained on decades of customer defect libraries, and every tool must be qualified inside the fab's process flow. Demand for 2.5D packaging and HBM adds new inspection steps (3D bump/TSV metrology, void and warpage inspection) that benefit Camtek, Onto and Nova.

- KLA CORP (KLAC) 21 hits, also in our research, 10-Q filed 2026-10-29
  > klac-20260930 false 2027 Q1 0000319201 06-30 http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#Secu...
  https://www.sec.gov/Archives/edgar/data/319201/000031920126000034/klac-20260930.htm
- ASML HOLDING NV (ASML, ASMLF) 12 hits, also in our research, 20-F filed 2026-02-25
  > EMS Environmental management system EoL End of life EPE Edge placement error EPS Earnings per share ERM Enterprise risk management ERP Enterprise resource planning eScan ASML’s e-beam wafer inspection system family for targeted in-line defect detection.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CAMTEK LTD (CAMT) 6 hits, also in our research, 20-F filed 2026-03-19
  > Third parties, including one of our competitors in the field of semiconductor wafer inspection equipment, previously asserted claims, and may assert additional claims in the future, that we have infringed their patents or intellectual property rights.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23
  > ipgp-20251231 false FY 2025 0001111928 P7Y P1Y 1 1 1 1 1 1 1 1 1 1 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#DeferredIncomeTaxesAndOtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#DeferredIncomeTaxesAndOtherLiabilitiesNoncurrent P1Y iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure iso4217:EUR ipgp:claim ipgp:patent ipgp:segment 0001111928 2025-01-01 2025-12-31 0001111928 2025-06-...
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Fabrinet (FN) 3 hits, 10-K filed 2026-08-18
  > fn-20260626 FALSE 2026 FY 0001408710 P1Y http://xbrl.sec.gov/country/2026#TH http://xbrl.sec.gov/country/2026#TH http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherAssetsCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2026#SellingGeneralAndAdministrativeExpense P3Y 1 1 iso4217:USD xbrli:shares iso4217:USD xbrli:shares fn:region xbrli:pure iso4217:TWD iso4217:CAD fn:contract iso4217:THB iso4217:CNY fn:seg...
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000028/fn-20260626.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, also in our research, 10-K filed 2026-02-24
  > Industry Background We participate in the sale, design, manufacture, marketing and support of process control systems across all major segments of the semiconductor industry for optical critical dimension (“OCD”) metrology, thin film metrology, silicon wafer inspection, including 2D and 3D macro inspection and lithography tools for advanced packaging and advanced analytical software for semiconductor manufacturing as well as inspection systems for certain industrial applications and scientific research.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- APPLIED MATERIALS INC /DE (AMAT) 2 hits, also in our research, 10-K filed 2023-12-15
  > SEMVision eBeam Review PROVision eBeam Metrology PrimeVision eBeam Inspection Enlight Optical Inspection UVision Optical Inspection VeritySEM CD-SEM Metrology Aera Mask Inspection 5 Table of Contents Applied Global Services The Applied Global Services® (AGS) segment provides integrated solutions to optimize equipment and fab performance and productivity, including spares, upgrades, services, remanufactured earlier generation equipment and factory automation software for semiconductor, display and other products. Customer demand for products and services is fulfilled through a global distributi...
  https://www.sec.gov/Archives/edgar/data/6951/000000695123000041/amat-20231029.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28
  > This technology is used in OEM and research and development (R&D) high-impact applications, including x-ray photoelectron spectroscopy (XPS) for elemental surface analysis applications in semiconductor wafer inspection, life science and micro-probe chemical analysis.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm
- PDF SOLUTIONS INC (PDFS) 2 hits, 10-K filed 2026-02-24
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

- ENTEGRIS INC (ENTG) 25 hits, 10-Q filed 2026-10-29
  > • The Materials Solutions segment, or MS, provides materials-based solutions, such as chemical vapor and atomic layer deposition materials, chemical mechanical planarization (“CMP”) slurries and pads, ion implantation specialty gases, formulated etch and clean materials, and other specialty materials that enable our customers to achieve better device performance and faster time to yield, while providing for lower total cost of ownership.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- VEECO INSTRUMENTS INC (VECO) 23 hits, 10-K filed 2026-02-25
  > Our comprehensive collection of ion beam, laser annealing, metal organic chemical vapor deposition (“MOCVD”), chemical vapor deposition (“CVD”), advanced packaging lithography, single wafer wet processing, molecular beam epitaxy (“MBE”), and atomic layer deposition (“ALD”) technologies play an integral role in the fabrication of key devices that are enabling the 4th industrial revolution of all things connected.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- APPLIED OPTOELECTRONICS, INC. (AAOI) 15 hits, 10-Q filed 2026-11-05
  > We design, manufacture and integrate our own analog and digital lasers using a proprietary Molecular Beam Epitaxy ("MBE"), and Metal Organic Chemical Vapor Deposition ("MOCVD") alternative processes for the fabrication of lasers.
  https://www.sec.gov/Archives/edgar/data/1158114/000143774926035282/aaoi20260930_10q.htm
- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12
  > One of these consolidated companies produces pyrolytic boron nitride (pBN) crucibles used in the high temperature (typically in the range 500 °C to 1,500 °C) growth process of single crystal ingots, effusion rings when growing OLED (Organic Light Emitting Diode) tools, epitaxial layer growth in MOCVD (Metal-Organic Chemical Vapor Deposition) reactors and MBE (Molecular Beam Epitaxy) reactors.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- Amprius Technologies, Inc. (AMPX, AMPX-WT) 12 hits, 10-Q filed 2025-11-06
  > Some of the processes in the manufacturing of our silicon anodes require chemical vapor deposition, for which equipment is more costly than those involved in standard anode production techniques.
  https://www.sec.gov/Archives/edgar/data/1899287/000162828025050308/ampx-20250930.htm
- ACM Research, Inc. (ACMR) 10 hits, 10-Q filed 2026-11-06
  > By product line, we estimate an approximately $7.4 billion market opportunity is addressed by our wafer cleaning equipment, $6.2 billion by our Plasma-Enhanced Chemical Vapor Deposition, or PECVD, equipment, $3.5 billion by our Track equipment, $1.7 billion by our furnace equipment, $1.8 billion by our electro-chemical plating, or ECP, equipment, and $1.5 billion by our stress-free polishing, advanced packaging, wafer processing, and other processing equipment.
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- ICHOR HOLDINGS, LTD. (ICHR) 8 hits, 10-K filed 2026-02-20
  > Additionally, as semiconductor devices become more complex, atomic layer deposition (“ALD”), etch, and chemical vapor deposition (“CVD”), and extreme ultraviolet (“EUV”) lithography require more precise gas control, with faster response times, tighter repeatability, and cleaner, more corrosion-resistant systems.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- LAM RESEARCH CORP (LRCX) 8 hits, 10-K filed 2026-08-07
  > Products Market Process/Application Technology Products Deposition Metal Films Electrochemical Deposition (“ECD”) (Copper & Other) SABRE ® family Chemical Vapor Deposition (“CVD”) Atomic Layer Deposition (“ALD”) (Tungsten & Molybdenum) ALTUS ® family Dielectric Films Plasma-enhanced CVD (“PECVD”) ALD VECTOR ® family Striker ® family Etch Conductor Etch Reactive Ion Etch Kiyo ® family Versys ® Metal family Akara ® family Dielectric Etch Reactive Ion Etch Flex ® family Vantex ® family Through-silicon Via (“TSV”) Etch Deep Reactive Ion Etch Syndion ® family Selective Etch Selective Etch Argos ® f...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- Solidion Technology Inc. (STI) 8 hits, 10-K filed 2026-04-15
  > Unlike common silicon anode production methods that rely on silane gas and chemical vapor deposition (CVD) processes, Solidion’s approach is silane-free and CVD-free, utilizing low-cost metallurgical-grade or reclaimed silicon as a feedstock.
  https://www.sec.gov/Archives/edgar/data/1881551/000121390026044126/ea0276988-10k_solidion.htm
- APPLIED MATERIALS INC /DE (AMAT) 6 hits, 10-K filed 2024-12-13
  > In addition to display applications, the segment’s Chemical Vapor Deposition (CVD) technology is used to manufacture solar energy cells.
  https://www.sec.gov/Archives/edgar/data/6951/000000695124000044/amat-20241027.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30
  > Overview CVD has served the advanced materials markets with chemical vapor deposition, physical vapor transport and thermal process equipment for over 40 years.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11
  > Our coating facilities employ both physical vapor deposition techniques as well as chemical vapor deposition techniques.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- STMicroelectronics N.V. (STM, STMEF) 6 hits, 20-F filed 2026-02-26
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 6 hits, 20-F filed 2026-04-16
  > The principal pieces of equipment used by us to manufacture semiconductors are scanners, cleaners and track equipment, inspection equipment, etchers, furnaces, wet stations, strippers, implanters, sputterers, chemical vapor deposition (“CVD”) equipment, chemical mechanism polish (“CMP”) equipment, testers and probers.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30
  > Our primary market risk exposures relate to interest rate movements on borrowings and exchange rate movements on foreign currency-denominated accounts receivable, capital expenditures relating to equipment used in manufacturing processes (including lithography, etching and chemical vapor deposition) and purchased primarily from Europe, Japan and the United States.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm

Buyers (they say they purchase it): DALRADA FINANCIAL CORP (DHTI); Forge Nano Holdings, Inc. (NANO, NANOW)

## Ion implantation tools

Machines that fire charged atoms (boron, phosphorus, arsenic) into the silicon to set its electrical properties. They need high-vacuum beamlines, ultra-pure dopant gases, and parts that can survive the beam.

- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20
  > The Semiconductor Systems segment includes semiconductor capital equipment to enable materials engineering steps including etch, rapid thermal processing, deposition, chemical mechanical planarization, metrology and inspection, wafer packaging, and ion implantation.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- ENTEGRIS INC (ENTG) 15 hits, 10-Q filed 2026-10-29
  > • The Materials Solutions segment, or MS, provides materials-based solutions, such as chemical vapor and atomic layer deposition materials, chemical mechanical planarization (“CMP”) slurries and pads, ion implantation specialty gases, formulated etch and clean materials, and other specialty materials that enable our customers to achieve better device performance and faster time to yield, while providing for lower total cost of ownership.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 12 hits, 10-K filed 2026-02-26
  > (“Axcelis,” the “Company,” “we,” “us,” or “our”) designs, manufactures and services ion implantation and other processing equipment used in the fabrication of semiconductor chips.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > Ion implantation : The wafer may be bombarded with ions to tune the semiconductor’s properties.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30
  > We perform a series of processes, in which photosensitive material is deposited on the wafer and exposed to light through a mask, and hundreds of steps (moves) per wafer, including photolithography, oxidation, etching and stripping of different layers and materials, ion implantation, deposition of thin film layers, chemical mechanical polishing and thermal processing.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- HUHUTECH International Group Inc. (HUHU) 2 hits, 20-F filed 2026-04-28
  > Through the high purity system, supporting equipment connects to the process chamber of oxidation/diffusion, etching, ion implantation, deposition, grinding, cleaning and other processes as a working system.
  https://www.sec.gov/Archives/edgar/data/1945415/000121390026048296/ea0287116-20f_huhutech.htm
- SkyWater Technology, Inc (SKYT) 2 hits, 10-K filed 2025-03-14
  > Front-end semiconductor foundry wafer manufacturing services utilize unique combinations of film process steps including photolithography, film deposition, etching and ion implantation.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997425000010/skyt-20241229.htm
- ADVANCED ENERGY INDUSTRIES INC (AEIS) 1 hits, 10-Q filed 2026-11-02
  > Our semiconductor market products are incorporated into a wide range of applications, including dry etch and strip, deposition, ion implantation, inspection and metrology, rapid thermal processing, epitaxy, and back-end test and packaging.
  https://www.sec.gov/Archives/edgar/data/927003/000092700326000039/aeis-20260930x10q.htm

Buyers (they say they purchase it): MICRON TECHNOLOGY INC (MU); INTEL CORP (INTC); Infinera Corp (INFN)

## EUV and ArF photoresists and high-purity process chemicals

A photoresist is a light-sensitive polymer coating spun onto a silicon wafer. The scanner projects the circuit pattern onto it, and developing removes the exposed (or unexposed) parts, leaving a stencil that etch and deposition tools use. Every critical layer of a GPU, ASIC or HBM DRAM die needs a resist matched to its light source: KrF (248 nm), ArF dry and immersion (193 nm) and EUV (13.5 nm; chemically amplified, and increasingly metal-oxide resists such as JSR/Inpria's). Around the resist sit developers, rinses, anti-reflective and underlayer coatings, and ultra-pure acids, solvents, peroxide and ammonia used for cleaning and etching. Resists are made by synthesising specialty polymers and photo-acid generators, blending them with solvents and filtering to parts-per-trillion metal and particle levels. Japan dominates: JSR, Tokyo Ohka Kogyo (TOK) and Shin-Etsu hold roughly 85-90% of EUV resist volume (industry-report figures), with Sumitomo Chemical, Fujifilm and DuPont behind. It is hard because each resist is co-developed with a specific fab for years, tiny defects ruin yield, and the monomers and purification know-how are scarce. Press reports from Dec 2026 say JSR lead times reached about 4 months and the three leaders raised prices from 1 Oct 2026; these are secondary reports I could not verify.

- MICRON TECHNOLOGY INC (MU) 7 hits, 10-Q filed 2025-06-26
  > The availability of materials or components such as chemicals, silicon wafers, gases, photoresist, semiconductors, substrates, lead frames, printed circuit boards, targets, and reticle glass blanks is impacted by various factors.
  https://www.sec.gov/Archives/edgar/data/723125/000072312525000021/mu-20250529.htm
- ACM Research, Inc. (ACMR) 6 hits, 10-K filed 2026-03-02
  > We develop, manufacture and sell a wide range of advanced packaging equipment, such as coaters, developers, photoresist strippers, scrubbers, wet etchers and copper-plating equipment.
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026013231/acmr-20251231.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > Photoresist coating : The wafer is coated with a light-sensitive layer called photoresist.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26
  > Certain areas of the silicon wafer are blocked off by a polymer material known as photoresist, which acts as a “stencil” to pattern devices so that the dopants will only enter the wafer where needed.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19
  > for the measurement of photoresist (PR) coatings and structuring, through silicon vias (TSVs) or trenches after etching, μ-bumps and Cu pillars, as well as for the measurement in thinning, bonding and stacking processes.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- ENTEGRIS INC (ENTG) 6 hits, also in our research, 10-K filed 2026-02-11
  > The wafer is coated with a thin film of light-sensitive photoresist, exposed to light, and developed to create the pattern.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- GLOBALFOUNDRIES Inc. (GFS) 6 hits, 20-F filed 2026-02-27
  > Our production operations require that we obtain adequate supplies of raw materials, such as silicon wafers, gases, chemicals and photoresist, on a timely basis and at commercially reasonable prices, many of which are not commodities easily replaced with substitutions.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (TSM, TSMWF) 6 hits, 20-F filed 2026-04-16
  > Our production operations require that we obtain adequate supplies of raw materials, such as silicon wafers, gases, chemicals, and photoresist, on a timely basis and at commercially reasonable prices.
  https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24
  > Substrates are aligned on the system and the mask is imaged through a projection lens onto photoresist material coated on the substrate.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- SkyWater Technology, Inc (SKYT) 3 hits, 10-K filed 2026-03-11
  > These raw materials include silicon wafers, high-purity compressed gases, high-purity metals for film deposition processes, high-purity acid, base, and cleaning solutions for various wet processing steps, and semiconductor grade photoresist and developer for photolithography.
  https://www.sec.gov/Archives/edgar/data/1819974/000181997426000009/skyt-20251228.htm
- ELTEK LTD (ELTK) 2 hits, 20-F filed 2024-03-26
  > During 2023, we invested in machinery and equipment, including UV LED exposure unit for direct imaging of solder mask, two routing machines, CCD equipped routing machine, CCD equipped drilling machine, 2 drilling machine (4 drilling heads each), Laser direct imaging of dry film photoresist (inner & outer layer) and AOI (automatic optical inspection) machine.
  https://www.sec.gov/Archives/edgar/data/1024672/000117891324001087/zk2431155.htm
- LAM RESEARCH CORP (LRCX) 2 hits, 10-K filed 2026-08-07
  > lrcx-20260628 false 2026 FY 0000707549 P3Y P3Y P1Y P2Y http://xbrl.sec.gov/country/2026#US http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent 367 350 iso4217:USD xbrli:shares iso4217:USD xbrli:shares lrcx:segment lrcx:primary_market xbrli:pure lrcx:day lrcx:purchase_date lrcx:financial_institution lrcx:region lrcx:employee 00...
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- VEECO INSTRUMENTS INC (VECO) 2 hits, 10-K filed 2024-02-16
  > Additionally, our lithography systems for Advanced Packaging are used for packaging approaches such as fan out wafer level packaging and other advanced packaging applications, while our wet processing systems are used for Photoresist Strip, Solvent Cleans, and flux removal.
  https://www.sec.gov/Archives/edgar/data/103145/000155837024001289/veco-20231231x10k.htm
- VIA optronics AG (VIAOY) 2 hits, 20-F filed 2024-04-26
  > First, a photoresist material is applied to the copper electrode base film.
  https://www.sec.gov/Archives/edgar/data/1769116/000155837024005900/viao-20221231x20f.htm
- Xanadu Quantum Technologies Ltd (XNDU) 2 hits, 20-F filed 2026-04-09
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

- SemiLEDs Corp (LEDS) 10 hits, 10-Q filed 2026-04-14
  > 10-Q false --08-31 0001333822 Q2 http://fasb.org/us-gaap/2025#RelatedPartyMember http://fasb.org/us-gaap/2025#RelatedPartyMember http://fasb.org/us-gaap/2025#AccountingStandardsUpdate202307Member Estimating expected forfeitures Estimating expected forfeitures 2020 2021 2022 2023 2024 0001333822 us-gaap:CommonStockMember 2026-02-28 0001333822 leds:CommonStockToBeIssuedMember 2024-09-01 2024-11-30 0001333822 leds:ChairmanAndChiefExecutiveOfficerAndLargestShareholderMember 2026-02-28 0001333822 us-gaap:LeaseholdImprovementsMember 2026-02-28 0001333822 leds:LoanAgreementMember leds:TrungDoanMember...
  https://www.sec.gov/Archives/edgar/data/1333822/000119312526153745/leds-20260228.htm
- DIODES INC /DEL/ (DIOD) 6 hits, 10-K filed 2026-02-10
  > 10-K false FY 0000029002 DIODES INC /DEL/ One May 31, 2028 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/...
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- WOLFSPEED, INC. (WOLF) 6 hits, 10-K filed 2026-08-20
  > 5 Table of Contents Products Silicon Carbide and Gallium Nitride ("GaN") Materials Our silicon carbide materials products consist of silicon carbide bare wafers, epitaxial wafers, and GaN epitaxial layers on silicon carbide wafers.
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm
- COHERENT CORP. (COHR) 3 hits, 10-K filed 2025-08-15
  > SiC epitaxial wafers Continuous improvement to maintain world-class, high-quality, large-diameter substrates and epitaxial wafers; develop SiC epitaxial wafers.
  https://www.sec.gov/Archives/edgar/data/820318/000082031825000014/iivi-20250630.htm
- POET TECHNOLOGIES INC. (POET) 2 hits, 20-F filed 2025-04-01
  > We depend on a limited number of suppliers of epitaxial wafers and contract manufacturers for our Indium Phosphide (“InP”) laser developments and optical interposer production activities.
  https://www.sec.gov/Archives/edgar/data/1437424/000164117225002143/form20-f.htm
- Navitas Semiconductor Corp (NVTS) 1 hits, 10-K filed 2026-02-27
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

- DAQO NEW ENERGY CORP. (DQ) 6 hits, 20-F filed 2026-04-20
  > For example, in the production of polysilicon, we use trichlorosilane, or TCS, which is a highly combustible substance if brought into contact with moisture in the air and is therefore potentially destructive and extremely dangerous if mishandled or used in uncontrolled circumstances.
  https://www.sec.gov/Archives/edgar/data/1477641/000110465926045134/dq-20251231x20f.htm
- CORETEC GROUP INC. (CRTG) 4 hits, 10-Q filed 2024-08-14
  > CHS is superior to other silicon precursor in many ways compared to materials commonly used for manufacturing silicon-based semiconductors and solar cells (monosilane or trichlorosilane), which have much lower boiling points that require more prescriptive handling that results in higher shipping and handling costs.
  https://www.sec.gov/Archives/edgar/data/1375195/000143774924026718/crtg20240630_10q.htm

## High-purity quartz sand and fused-quartz crucibles for crystal growth

Almost every 300 mm silicon wafer starts as a single crystal grown by the Czochralski method: polysilicon is melted in a bowl-shaped fused-quartz crucible at about 1,420 C and a seed is slowly pulled up through the melt. The crucible touches the molten silicon for days and dissolves slowly, so any impurity in the quartz (iron, aluminium, alkali metals, boron) can end up in the crystal and cut wafer yield. Each pull consumes a crucible, which is why this is a recurring consumable and not a one-time purchase. Crucibles are made by fusing high-purity quartz sand (typically 99.998 to 99.999+ percent SiO2) in an arc-melting mould, with an ultra-pure inner layer and a cheaper outer layer. The sand comes from very few deposits, and the best known is the Spruce Pine district of North Carolina, worked by Sibelco and The Quartz Corp (the USGS says two US producers made high-purity quartz in 2025, both near Spruce Pine). The crucibles are then made by a handful of firms: Shin-Etsu Quartz, Heraeus, Momentive, Ferrotec and others, with Chinese firms dominant in solar-grade crucibles. Semiconductor-grade crucibles for 300 mm wafers need the purest inner layer, which is the hard part. Chinese sand (Jiangsu Pacific Quartz) is reported to be starting to pass semiconductor certifications, but not yet at scale for the top tier.

- UFP INDUSTRIES INC (UFPI) 12 hits, 10-Q filed 2026-11-04
  > UFP INDUSTRIES, INC._September 26, 2026 58257224 http://www.ufpi.com/20260926#NetLossGainOnDispositionAndImpairmentOfAssets 0000912767 --12-26 2026 Q3 false 0000912767 us-gaap:SubsequentEventMember 2026-09-27 2026-09-27 0000912767 ufpi:StockPurchasePlanMember 2025-12-28 2026-09-26 0000912767 ufpi:StockGiftProgramMember 2025-12-28 2026-09-26 0000912767 ufpi:LtsipMember 2025-12-28 2026-09-26 0000912767 ufpi:ExecutiveStockMatchGrantsMember 2025-12-28 2026-09-26 0000912767 ufpi:DirectorCompensationPlanMember 2025-12-28 2026-09-26 0000912767 ufpi:DeferredCompensationPlansMember 2025-12-28 2026-09-2...
  https://www.sec.gov/Archives/edgar/data/912767/000110465926122507/ufpi-20260926x10q.htm
- WEST FRASER TIMBER CO., LTD (WFG) 7 hits, 40-F filed 2026-02-11
  https://www.sec.gov/Archives/edgar/data/1402388/000140238826000009/exhibit993-2025annualmda.htm
- Domtar CORP (no ticker) 6 hits, 10-K filed 2026-03-30
  https://www.sec.gov/Archives/edgar/data/1381531/000119312526131800/ck0001381531-20251231.htm
- Ferroglobe PLC (GSM) 6 hits, also in our research, 20-F filed 2026-03-26
  > Although quartzite is relatively abundant from a geological standpoint, deposits of high-purity quartzite with the thermo-mechanical properties required for metallurgical silicon production are extremely scarce.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- MERCER INTERNATIONAL INC. (MERCQ) 5 hits, 10-K filed 2026-02-12
  https://www.sec.gov/Archives/edgar/data/1333274/000119312526048855/merc-20251231.htm
- STAR EQUITY HOLDINGS, INC. (STRR, STRRP) 4 hits, 10-K filed 2025-03-21
  https://www.sec.gov/Archives/edgar/data/707388/000070738825000040/digirad-20241231.htm
- BRP Inc. (DOO) 3 hits, 40-F filed 2026-03-26
  > 18 Spruce Pine, United States 100,000 Mainly components for Rotax engines Shawinigan, Canada 40,000 Existing and new mechatronic components Denkendorf, Germany 4,000 Mechanical gearboxes for traditional and electric bicycles The Company’s manufacturing strategy, including the products manufactured and the operational activities carried out in each manufacturing facility, is based on a variety of factors such as the proximity to key retail markets, the presence and cost of skilled labour, production capacity, international and local laws, rules and regulations (including custom duties, tariffs...
  https://www.sec.gov/Archives/edgar/data/1748797/000119312526125055/d76000dex991.htm
- Graphene & Solar Technologies Ltd (GSTX) 1 hits, 10-K filed 2026-02-25
  > Ausquartz specializes in the processing of high-purity quartz, a key upstream material for solar manufacturing.
  https://www.sec.gov/Archives/edgar/data/1497649/000190359626000052/gstx_10k.htm
- Star Equity Holdings, Inc. (STRR, STRRP) 1 hits, 10-K filed 2026-03-20
  https://www.sec.gov/Archives/edgar/data/1210708/000121070826000038/strr-20251231.htm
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

- Canadian Solar Inc. (CSIQ) 5 hits, 20-F filed 2026-04-10
  > Our research and development activities include: ● developing Czochralski (“CZ”) mono pulling technologies compatible with 182 mm x 182 mm, 182 mm x 210 mm and 210 mm x 210 mm ingot size with a competitive cost structure; ● developing novel diamond wire sawing technology compatible with 182 mm x 182 mm, 182 mm x 210 mm and 210 mm x 210 mm mono ingots with thickness range from 110 μm to 140 μm; ● continuously improving the conversion efficiency of existing solar cells and reducing costs through process and material improvements and innovation; ● developing new N-type based cell structures and t...
  https://www.sec.gov/Archives/edgar/data/1375877/000110465926041976/csiq-20251231x20f.htm
- JinkoSolar Holding Co., Ltd. (JKS) 3 hits, 20-F filed 2026-04-29
  > We optimized Outer-furnace Czochralski technology and charging technology and developed and verified N7/N8 technology, which greatly improved the quality and efficiency of silicon wafers while increasing manufacturing capacity and reducing costs.
  https://www.sec.gov/Archives/edgar/data/1481513/000110465926050737/jks-20251231x20f.htm

## Specialty and rare gases: helium, neon, NF3, WF6, silane, ammonia, hydrogen, xenon/krypton and dopant gases

Hydrogen flows protect optics from tin contamination.

- Aptiv PLC (APTV) 18 hits, 10-K filed 2026-02-06
  > Ukraine and Russia are significant global producers of raw materials used in our supply chain, including copper, aluminum, palladium and neon gases.
  https://www.sec.gov/Archives/edgar/data/1521332/000152133226000009/aptv-20251231.htm
- Apyx Medical Corp (APYX) 15 hits, 10-Q filed 2026-11-05
  > The Company is a surgical aesthetics company with a passion for elevating people’s lives through innovative products, including its Helium Plasma Platform Technology products marketed and sold as Renuvion ® and the AYON Body Contouring System TM in the cosmetic surgery market and J-Plasma ® in the hospital surgical market.
  https://www.sec.gov/Archives/edgar/data/719135/000143774926035127/apyx20260930_10q.htm
- BHP Group Ltd (BHP, BHPLF) 12 hits, 20-F filed 2026-08-18
  > helium and carbon dioxide), geothermal fields, and water.
  https://www.sec.gov/Archives/edgar/data/811809/000119312526354647/bhp-20260630.htm
- WORTHINGTON ENTERPRISES, INC. (WOR) 12 hits, 10-Q filed 2026-10-09
  > Our Trade & Specialty Solutions business provides market-leading products used by professional tradespeople and consumers across tools, portable propane and helium, and other specialty categories.
  https://www.sec.gov/Archives/edgar/data/108516/000119312526418645/wor-20260831.htm
- YUNHONG GREEN CTI LTD. (YHGJ) 9 hits, 10-K filed 2026-03-23
  > These balloons remain buoyant when filled with helium for much longer periods than latex balloons and permit the printing of graphic designs on the surface.
  https://www.sec.gov/Archives/edgar/data/1042187/000149315226012156/form10-k.htm
- ONTO INNOVATION INC. (ONTO) 7 hits, 10-K filed 2026-02-24
  > For example, the Ukraine–Russia geographic region is a major source of critical raw materials used for semiconductor manufacturing (such as neon and palladium), and any supply chain disruptions or shortages of such materials due to the ongoing conflict in that region could impact our customers in a manner that reduces demand for our products.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ACTELIS NETWORKS INC (ASNS) 6 hits, 10-K filed 2026-03-18
  > Our operations would be particularly vulnerable to potential interruptions in the supply of certain critical materials and metals, such as neon gas and palladium, which are used in semiconductor manufacturing.
  https://www.sec.gov/Archives/edgar/data/1141284/000121390026030942/ea0280379-10k_actelis.htm
- ASP Isotopes Inc. (ASPI) 6 hits, 10-Q filed 2026-11-16
  > 10-Q 0001921865 Q3 false --12-31 http://fasb.org/srt/2026#ChiefExecutiveOfficerMember September 30, 2028 0.03 0.01 0.013 0.013 October 31 2025 October 31 2025 January 31 2026 March 31 2056 0001921865 aspi:ProvedReservesMember 2026-09-30 0001921865 aspi:PrefundedWarrantMember aspi:ENDRALifeSciencesIncMember 2026-05-27 0001921865 us-gaap:NoncontrollingInterestMember 2025-12-31 0001921865 us-gaap:USTreasurySecuritiesMember us-gaap:FairValueInputsLevel1Member 2025-12-31 0001921865 aspi:RenergenLimitedMember 2026-04-01 2026-06-30 0001921865 us-gaap:StockOptionMember 2026-09-30 0001921865 aspi:Noble...
  https://www.sec.gov/Archives/edgar/data/1921865/000119312526463698/aspi-20260930.htm
- Air Products & Chemicals, Inc. (APD) 6 hits, 10-K filed 2026-11-19
  > apd-20260930 0000002969 2026 FY false http://fasb.org/us-gaap/2026#IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest http://fasb.org/us-gaap/2026#IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest http://fasb.org/us-gaap/2026#IncomeLossFromContinuingOperationsIncludingPortionAttributableToNoncontrollingInterest P3Y P5Y0M0D P5Y0M0D 0.3333 50 50 http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccountsPayableAndAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#Secure...
  https://www.sec.gov/Archives/edgar/data/2969/000000296926000050/apd-20260930.htm
- CHART INDUSTRIES INC (GTLS, GTLS-PB) 6 hits, 10-K filed 2026-02-27
  > Our Specialty Products segment supplies products used in specialty end-market applications including engineered liquefaction, storage and compression equipment for hydrogen and helium, LNG for over-the-highway vehicles, biofuels, carbon capture, food and beverage, aerospace, nuclear, marine, metals and mining, lasers, gas by rail, energy recovery, infrastructure and water treatment end markets.
  https://www.sec.gov/Archives/edgar/data/892553/000089255326000027/gtls-20251231.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12
  > Availability of resources, such as ores, minerals, polymers, lithium, helium and processed chemicals, required in our manufacturing operations appear to be adequate.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Corsair Gaming, Inc. (CRSR) 6 hits, 10-K filed 2026-02-25
  > 10-K false FY 0001743759 P2Y http://fasb.org/us-gaap/2025#AccountingStandardsUpdate202309Member P2M http://fasb.org/us-gaap/2025#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2025#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2025#OtherNonoperatingIncomeExpense http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#AccruedLiabilitiesAndOtherLiabilities http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025...
  https://www.sec.gov/Archives/edgar/data/1743759/000119312526067833/crsr-20251231.htm
- ESCO TECHNOLOGIES INC (ESE) 6 hits, 10-K filed 2026-11-30
  > USG purchases only a limited amount of raw materials, although some USG products require helium, which may at times be in short supply.
  https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm
- GE HealthCare Technologies Inc. (GEHC) 6 hits, 10-K filed 2026-02-04
  > We rely upon supplies of certain raw materials, including helium, iodine, and rare earth minerals.
  https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm
- JABIL INC (JBL) 6 hits, 10-K filed 2026-10-23
  > Although the impact of the Russia/Ukraine conflict on our supply chain has not been significant, some sub-tier suppliers providing raw materials such as palladium, neon gas, and high-grade aluminum are partially dependent on supply from the regions that may be impacted by the conflict.
  https://www.sec.gov/Archives/edgar/data/898293/000162828026067038/jbl-20260831.htm

Buyers (they say they purchase it): LINDE PLC (LIN); XBP Global Holdings, Inc. (XBP, XBPEW); First Eagle Private Credit Fund (no ticker); BOSTON BEER CO INC (SAM); Enpro Inc. (NPO); Graphene & Solar Technologies Ltd (GSTX); IMAX CORP (IMAX); INTEL CORP (INTC)

## CMP slurries, pads and post-CMP cleaners

Each RDL layer is planarised.

- ENTEGRIS INC (ENTG) 42 hits, 10-Q filed 2026-10-29
  > For example, we have the capabilities and core competencies to develop and co-optimize offerings solving customers’ complex manufacturing challenges across the deposition, CMP process and post-CMP modules, with solutions including advanced deposition materials, CMP slurries, pads and post-CMP cleaning chemistries (each from our MS segment), and CMP slurry filters, high-purity packaging and fluid monitoring systems (each from our APS segment).
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000162/entg-20260926.htm
- APPLIED MATERIALS INC /DE (AMAT) 15 hits, 10-Q filed 2026-08-20
  > The Semiconductor Systems segment includes semiconductor capital equipment to enable materials engineering steps including etch, rapid thermal processing, deposition, chemical mechanical planarization, metrology and inspection, wafer packaging, and ion implantation.
  https://www.sec.gov/Archives/edgar/data/6951/000162828026058235/amat-20260726.htm
- AMTECH SYSTEMS INC (ASYS) 6 hits, 10-K filed 2026-12-09
  > Within the fabrication consumables and services market our Semiconductor Fabrication Solutions business segment provides proprietary consumables, including CMP slurries, as well as equipment and services for wafer manufacturing and precision surface processing.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- ACM Research, Inc. (ACMR) 4 hits, 10-K filed 2025-03-03
  > SAPS technology can enhance removal of random defects following planarization and deposition, which are among the most important, and most repeated, steps in the fabrication process: • Post CMP : Chemical mechanical planarization, or CMP, uses an abrasive chemical slurry following other fabrication processes, such as deposition and etching, in order to achieve a smooth wafer surface in preparation for subsequent processing steps.
  https://www.sec.gov/Archives/edgar/data/1680062/000168006225000003/acmr-20241231.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- NOVA LTD. (NVMI) 3 hits, 20-F filed 2026-02-17
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- ONTO INNOVATION INC. (ONTO) 3 hits, 10-K filed 2026-02-24
  > In front-end processes, OCD metrology, thin film metrology, wafer stress metrology and macro defect detection and classification technologies allow yield enhancement for critical processes such as photolithography, diffusion, etch, chemical mechanical planarization (“CMP”) and outgoing quality control.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- Qnity Electronics, Inc. (Q) 3 hits, 10-K filed 2026-02-26
  > 6 Table of Contents Semiconductor Technologies Segment Semiconductor Technologies lines of business and applications are as follows: Line of Business Applications Advanced Cleans and CMP Slurries We are a leading provider of CMP slurries and specialty cleaning chemistries for liquid and dry film photoresist removal, post-CMP cleaning, selective etching and post-etch residue cleaning.
  https://www.sec.gov/Archives/edgar/data/2058873/000205887326000010/q-20251231.htm
- DuPont de Nemours, Inc. (DD) 2 hits, 10-K filed 2025-02-14
  > The segment offers a broad portfolio of semiconductor and advanced packaging materials, providing chemical mechanical planarization ("CMP") pads and slurries, photoresists and advanced coatings for lithography, removers and cleaners; dielectric and metallization solutions for advanced chip packaging; along with silicones for light emitting diode ("LED") packaging and semiconductor applications.
  https://www.sec.gov/Archives/edgar/data/1666700/000166670025000005/dd-20241231.htm
- SCHMID Group N.V. (SHMD, SHMDW) 2 hits, 20-F filed 2026-05-15
  > This system enables panel-level CMP (Chemical Mechanical Planarization) processes, which are critical as the final process step in the ET production chain and therefore of high strategic importance.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465926062643/shmd-20251231x20f.htm

Buyers (they say they purchase it): Firsthand Technology Value Fund, Inc. (SVVC); MICRON TECHNOLOGY INC (MU)

## Deposition precursors and sputter targets (tungsten, cobalt, ruthenium, hafnium, tantalum, copper and high-k precursors)

TSV and RDL wiring metals.

- Niagen Bioscience, Inc. (NAGE) 17 hits, 10-Q filed 2026-11-04
  > NAD+ levels in humans have been shown to decline with age, among other factors, and may be increased through administration of NAD+ precursors.
  https://www.sec.gov/Archives/edgar/data/1386570/000138657026000056/cdcx-20260930.htm
- CF Industries Holdings, Inc. (CF) 16 hits, 10-Q filed 2026-11-05
  > cf-20260930 0001324404 false December 31 2026 Q3 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure utr:T iso4217:CAD 0001324404 2026-01-01 2026-09-30 0001324404 2026-11-02 0001324404 2026-07-01 2026-09-30 0001324404 2025-07-01 2025-09-30 0001324404 2025-01-01 2025-09-30 0001324404 us-gaap:VariableInterestEntityPrimaryBeneficiaryMember 2026-09-30 0001324404 us-gaap:VariableInterestEntityPrimaryBeneficiaryMember 2025-12-31 0001324404 2026-09-30 0001324404 2025-12-31 0001324404 2025-09-30 0001324404 us-gaap:CommonStockMember 2026-06-30 0001324404 us-gaap:TreasuryStockCommonMember 2026-...
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- OLIN Corp (OLN) 15 hits, 10-Q filed 2026-10-30
  > The Epoxy segment produces and sells a full range of epoxy materials and precursors, including aromatics (acetone and phenol), allyl chloride, epichlorohydrin, liquid epoxy resins, solid epoxy resins and formulated solutions products such as converted epoxy resins and additives.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm
- Bon Natural Life Ltd (BON) 12 hits, 20-F filed 2026-01-23
  > ● The successful in-depth study of biosynthesis of tryptanthrin in isatis indigotica fortune and its verification by extra addition of precursors.
  https://www.sec.gov/Archives/edgar/data/1816815/000149315226003270/form20-f.htm
- Phillips 66 (PSX) 12 hits, 10-Q filed 2026-10-28
  > For examples of legislation and regulation or precursors for possible regulation that do or could affect our operations, see the “Climate Change” section in Management’s Discussion and Analysis of Financial Condition and Results of Operations in our 2025 Annual Report on Form 10-K.
  https://www.sec.gov/Archives/edgar/data/1534701/000153470126000037/psx-20260930.htm
- Clean Vision Corp (CLNV) 10 hits, 10-Q filed 2025-11-19
  > Currently, we are focused on providing a solution to the plastic waste problem by converting the waste (feedstock) into saleable byproducts, such as precursors for new plastic products, hydrogen and other clean-burning fuels that can be used to generate clean energy.
  https://www.sec.gov/Archives/edgar/data/1391426/000190359625000549/clnv_10q.htm
- Longeveron Inc. (LGVN) 7 hits, 10-K filed 2026-03-17
  > We have in-licensed the exclusive right to use CD271+ MSC precursors from bone marrow to treat certain aging-related conditions and diseases, such as frailty, Metabolic Syndrome, loss of muscle due to aging or frailty and neurocognitive disorders.
  https://www.sec.gov/Archives/edgar/data/1721484/000119312526110664/lgvn-20251231.htm
- ASHLAND INC. (ASH) 6 hits, 10-K filed 2026-11-20
  > 10-K --09-30 FY false 0001674862 http://fasb.org/us-gaap/2026#AccountingStandardsUpdate202309Member http://fasb.org/us-gaap/2026#AccountsReceivableNetCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2026#CostOfRevenue http://fasb.org/us-gaap/2026#CostOfRevenue http://fasb.org/us-gaap/2026#CostOfRevenue http://fasb.org/us-gaap/2026#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2026#Proper...
  https://www.sec.gov/Archives/edgar/data/1674862/000119312526469716/ash-20260930.htm
- ASPEN AEROGELS INC (ASPN) 6 hits, 10-K filed 2026-03-13
  > The core raw material in the production of our aerogel insulation products are alkyl silicate and silane precursors.
  https://www.sec.gov/Archives/edgar/data/1145986/000119312526106453/aspn-20251231.htm
- BAXTER INTERNATIONAL INC (BAX) 6 hits, 10-K filed 2026-02-12
  > We aim for a zero-harm workplace and prioritize the elimination of risks and incident precursors to drive improvement.
  https://www.sec.gov/Archives/edgar/data/10456/000162828026007733/bax-20251231.htm
- BRASKEM SA (BAK) 6 hits, 20-F filed 2026-04-20
  > As a result of these nonattainment designations by the EPA, state or local air pollution control agencies are required to apply permitting and/or control requirements intended to reduce emissions of ozone precursors (nitrogen oxides and volatile organic compounds), and fine particles (including PM2.5 precursors) in order to demonstrate attainment with the applicable NAAQS.
  https://www.sec.gov/Archives/edgar/data/1071438/000129281426002427/bakform20f_2025.htm
- BioXcel Therapeutics, Inc. (BTAIQ) 6 hits, 10-K filed 2026-03-27
  > Non-clinical (pharmaco-toxicological) studies must be conducted in compliance with the principles of good laboratory practice (“GLP”) as set forth in EU Directive 2004/10/EC (unless otherwise justified for certain particular medicinal products, e.g., radio-pharmaceutical precursors for radio-labeling purposes).
  https://www.sec.gov/Archives/edgar/data/1720893/000110465926036214/btai-20251231x10k.htm
- CBAK Energy Technology, Inc. (CBAT) 6 hits, 10-K filed 2026-03-31
  > Expansion of Manufacturing Capabilities We have three major manufacturing centers for new energy batteries, including lithium and sodium batteries in Nanjing, Dalian and Shangqiu, and a manufacturing plant for precursors and cathode materials in Shaoxing.
  https://www.sec.gov/Archives/edgar/data/1117171/000121390026036952/ea0283349-10k_cbak.htm
- CEMEX SAB DE CV (CX, CXMSF) 6 hits, 20-F filed 2026-04-24
  > The EU CBAM applies to imports of certain goods and selected precursors whose production is carbon intensive and at most significant risk of carbon leakage: cement, iron and steel, aluminum, fertilizers, electricity, and hydrogen (“ CBAM Goods ”).
  https://www.sec.gov/Archives/edgar/data/1076378/000119312526177605/d120395d20f.htm
- CHEMICAL & MINING CO OF CHILE INC (SQM) 6 hits, 20-F filed 2026-04-22
  > • Explosives Precursors: SQM participates in the implementation of Regulation (EU) 2019/1148 and has trained its personnel in Europe through an e-learning course.
  https://www.sec.gov/Archives/edgar/data/909037/000090903726000023/sqm-20251231.htm

Buyers (they say they purchase it): IN8BIO, INC. (INAB); CYBIN INC. (HELP); 3M CO (MMM); AIM ImmunoTech Inc. (AIM); Abivax S.A. (AAVXF, ABVX); Cronos Group Inc. (CRON); ENSIGN GROUP, INC (ENSG); Entera Bio Ltd. (ENTX)

## Vacuum pumps, abatement (scrubbers) and gas exhaust systems for fab tools

Used by e-beam inspection tools.

- HERTZ GLOBAL HOLDINGS, INC (HTZ, HTZWW) 24 hits, 10-Q filed 2025-08-07
  > 15 2.6 Hell-or-High-Water Lease Each Lessee’s obligation to pay all rent and other sums hereunder shall be absolute and unconditional, and shall not be subject to any abatement, set-off (except as required under Clause 4.8.6 Tax gross-up below), counterclaim, deduction or reduction for any reason whatsoever.
  https://www.sec.gov/Archives/edgar/data/1657853/000165785325000094/ex1011-italianmasterleasea.htm
- Vulcan Materials CO (VMC) 24 hits, 10-Q filed 2026-10-29
  > Litigation and Environmental Matters We are subject to occasional governmental proceedings and orders pertaining to occupational safety and health or to protection of the environment, such as proceedings or orders relating to noise abatement, air emissions or water discharges.
  https://www.sec.gov/Archives/edgar/data/1396009/000162828026068102/vmc-20260930.htm
- Main Street Capital CORP (MAIN) 21 hits, 10-Q filed 2026-11-06
  > Recreational Vehicle Dealer Secured Debt (9) (25) 10/31/2019 SF+ 8.75 % 11/15/2027 — ( 2 ) — Secured Debt (9) 11/15/2016 12.54 % SF+ 8.75 % 11/15/2027 15,191 15,152 15,191 Common Stock (8) 6/10/2010 2,000 2,150 16,110 Common Stock (8) (29) 6/14/2022 238,421 238 678 17,538 31,979 Principle Environmental, LLC Noise Abatement Service Provider Secured Debt 7/1/2011 13.00 % 8/12/2031 6,397 6,335 6,397 Preferred Member Units (8) 2/1/2011 21,806 5,709 14,670 Common Stock 1/27/2021 1,037 1,200 700 13,244 21,767 11 Table of contents MAIN STREET CAPITAL CORPORATION Consolidated Schedule of Investments (...
  https://www.sec.gov/Archives/edgar/data/1396440/000139644026000159/main-20260930.htm
- Optex Systems Holdings Inc (OPXS) 20 hits, 10-Q filed 2026-08-11
  > The initial term included 2 months of rent abatement for April and May of 2021.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315226037119/form10-q.htm
- ESTABLISHMENT LABS HOLDINGS INC. (ESTA) 19 hits, 10-Q filed 2026-05-08
  > The ROU asset also includes other adjustments, such as for the effects of escalating rents, rent abatement or initial lease costs.
  https://www.sec.gov/Archives/edgar/data/1688757/000168875726000041/esta-20260331.htm
- CF Industries Holdings, Inc. (CF) 16 hits, 10-Q filed 2026-11-05
  > With our employees focused on safe and reliable operations, environmental stewardship, and disciplined capital and corporate management, we are on a path to decarbonize our ammonia production network – the world’s largest – to enable low-carbon hydrogen and nitrogen products for energy, fertilizer, emissions abatement, and other industrial activities.
  https://www.sec.gov/Archives/edgar/data/1324404/000132440426000025/cf-20260930.htm
- Chemours Co (CC) 15 hits, 10-Q filed 2026-11-05
  > The complaint seeks damages and abatement.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- RICHTECH ROBOTICS INC. (RR) 14 hits, 10-K/A filed 2026-08-07
  > Designed with professional cleaning applications, the MX is a floor scrubber tailored to large industrial spaces such as warehouses, factories, large hotel floors, event spaces, schools and universities and department stores.
  https://www.sec.gov/Archives/edgar/data/1963685/000121390026086751/ea0298288-10ka1_richtech.htm
- EQUINOR ASA (EQNR, STOHF) 13 hits, 20-F filed 2026-03-19
  > However, CCS is progressing faster than low-carbon fuels due to lower unit-abatement cost and premiums from carbon-dioxide-removal (CDR) credit sales.
  https://www.sec.gov/Archives/edgar/data/1140625/000114062526000013/exhibit154equinor2025ann.htm
- MANNKIND CORP (MNKD) 13 hits, 10-Q filed 2026-11-05
  > The total annual rent under the Lease started at approximately $ 9.4 million per year, subject to a 50% rent abatement during the first year of the Lease, and will increase annually by (i) 2.5% in the second through fifth year of the Lease and (ii) 3% in the sixth and each subsequent year of the Lease, including any renewal term, utilizing a weighted average discount rate of 9.0 %.
  https://www.sec.gov/Archives/edgar/data/899460/000119312526449776/mnkd-20260930.htm
- Vaxcyte, Inc. (PCVX) 13 hits, 10-Q filed 2026-11-04
  > Thereafter, we were obligated to pay an aggregate of approximately $ 1.9 million in rent payments for the remaining nine months of the first year, with a 3 % rent adjustment (not inclusive of rent abatement) every year thereafter.
  https://www.sec.gov/Archives/edgar/data/1649094/000164909426000054/pcvx-20260930.htm
- Amprius Technologies, Inc. (AMPX, AMPX-WT) 12 hits, 10-Q filed 2025-11-06
  > In addition, the Adams County Regional Economic Partnership approved incentives in the form of tax abatement with performance-based contingencies.
  https://www.sec.gov/Archives/edgar/data/1899287/000162828025050308/ampx-20250930.htm
- FIRSTENERGY CORP (FE) 12 hits, 10-Q filed 2026-10-28
  > On September 30, 2015, the EPA finalized new, more stringent effluent limits for the Steam Electric Power Generating category (40 CFR Part 423) for arsenic, mercury, selenium and nitrogen for wastewater from wet scrubber systems and zero discharge of pollutants in ash transport water.
  https://www.sec.gov/Archives/edgar/data/1031296/000103129626000144/fe-20260930.htm
- INTEVAC INC (IVAC) 12 hits, 10-K/A filed 2025-03-19
  > Dickinson held various management and engineering roles at the Edwards Group, a leading developer and manufacturer of sophisticated vacuum products, abatement solutions and related value-added services.
  https://www.sec.gov/Archives/edgar/data/1001902/000119312525057827/d896482d10ka.htm
- Marathon Petroleum Corp (MPC) 12 hits, 10-Q filed 2026-11-03
  > Plaintiffs are seeking unspecified damages and abatement under various tort theories, as well as breaches of consumer protection and unfair trade statutes.
  https://www.sec.gov/Archives/edgar/data/1510295/000151029526000071/mpc-20260930.htm

Buyers (they say they purchase it): TXNM ENERGY INC (TXNM); OGE ENERGY CORP. (OGE); Viking Therapeutics, Inc. (VKTX); Waste Connections, Inc. (WCN); Crexendo, Inc. (CXDO); Ventyx Biosciences, Inc. (VTYX); CarParts.com, Inc. (PRTS); Instil Bio, Inc. (TIL)

## RF power generators and matching networks, gas panels, mass flow controllers and valves

Plasma tools ignite their plasma with radio-frequency power from generators and matching boxes that tune the power in microseconds. Gas panels feed precise amounts of process gases through mass flow controllers and ultra-clean valves. These are sold as subsystems to the equipment makers.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04
  > ​ Compound Semiconductor ​ The Compound Semiconductor market includes Photonics, Power Electronics, RF Filters and Amplifiers, and Solar applications.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ULTRALIFE CORP (ULBI) 10 hits, 10-Q filed 2026-11-05
  > Recent Business Developments In connection with the importation of certain raw materials and components used in the manufacture of its products, the Company previously paid tariffs imposed pursuant to the International Emergency Economic Powers Act ("IEEPA").
  https://www.sec.gov/Archives/edgar/data/875657/000143774926035323/ulbi20260930_10q.htm
- WOLFSPEED, INC. (WOLF) 8 hits, 10-K filed 2026-08-20
  > wolf-20260628 0000895419 2026 FY FALSE P1Y 0.25 http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2026#OtherLiabilitiesNoncurrent http://fasb.or...
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm
- NXP Semiconductors N.V. (NXPI) 6 hits, 10-K filed 2026-02-19
  > We provide leading solutions that leverage our combined portfolio of intellectual property, deep application knowledge, process technology and manufacturing expertise in the domains of embedded processing, mixed-signal analog-digital (mixed A/D), power management, digital signal processing, cryptography-security, high-speed interface, radio frequency (RF), and embedded system design.
  https://www.sec.gov/Archives/edgar/data/1413447/000141344726000008/nxpi-20251231.htm
- Ultra Clean Holdings, Inc. (UCTT) 6 hits, 10-K filed 2026-02-23
  > • Gas delivery systems: A typical OEM gas delivery system consists of one or more gas lines, comprised of weldments, filters, mass flow controllers, regulators, pressure transducers and valves, component heaters, and an integrated electronic and/or pneumatic control system.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14
  > • We contract with a number of large end-user service providers and product companies that have considerable bargaining power, which may require us to agree to terms and conditions that could have an adverse effect on our 3 Table of Contents business or ability to recognize revenues.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- GILAT SATELLITE NETWORKS LTD (GILT) 4 hits, 20-F filed 2026-03-16
  > We design and manufacture ground-based satellite communications equipment and provide comprehensive secure end-to-end solutions, end-to-end services for mission-critical operations, powered by our innovative technology.
  https://www.sec.gov/Archives/edgar/data/897322/000117891326000929/zk2634518.htm
- GLOBALFOUNDRIES Inc. (GFS) 4 hits, 20-F filed 2026-02-27
  > • Aging infrastructure and power grids and risks to the supply of natural gas, electricity or fresh water could interrupt production.
  https://www.sec.gov/Archives/edgar/data/1709048/000170904826000022/gfs-20251231.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30
  > During the last two years, we have initiated plans to invest an aggregate of $920 million in capital expenditures (primarily machinery and facilities), mainly to expand our silicon photonics (SiPho) and silicon germanium (SiGe) capacity and capabilities, as well as to enhance our power, next-generation and other capacity.
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- TTM TECHNOLOGIES INC (TTMI) 4 hits, 10-K filed 2025-02-21
  > Examples of 3 RF components offered are: Hybrid and Directional Couplers, Baluns, Power Dividers, and RF Resistors.
  https://www.sec.gov/Archives/edgar/data/1116942/000095017025024839/ttmi-20241230.htm
- UNITED MICROELECTRONICS CORP (UMC) 4 hits, 20-F filed 2025-04-24
  > An integrated circuit and one of the most important components for power management integration circuits.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312525092142/d846836d20f.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20
  > Our gas delivery systems consist of a number of gas lines, each controlled by a series of mass flow controllers, regulators, pressure transducers, valves, and an integrated electronic control system.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- MACOM Technology Solutions Holdings, Inc. (MTSI) 3 hits, 10-K filed 2026-11-12
  > mtsi-20261002 false 2026 FY 0001493594 P2Y P2Y http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent P4Y P3Y P3Y http://xbrl.sec.gov/country/2025#US 507 iso4217:USD xbrli:shares iso4217:USD xbrli:shares mtsi:segmen...
  https://www.sec.gov/Archives/edgar/data/1493594/000149359426000044/mtsi-20261002.htm
- SEQUANS COMMUNICATIONS (SQNS) 3 hits, 20-F filed 2026-05-11
  > We may lack the purchasing power to acquire at competitive prices certain components required to produce modules, and we do not expect to be able to command selling prices for those modules that allow us to maintain traditional semiconductor-only margins for the full module.
  https://www.sec.gov/Archives/edgar/data/1383395/000138339526000082/sqns-20251231.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 10-K (Mark One) ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended June 30 , 2024 or ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the transition period from ____________________ to ____________________ Commission file number: 001-38029 AKOUSTIS TECHNOLOGIES, INC. (Exact name of registrant as specified in its charter) Delaware 33-1229046 (State or other jurisdiction of incorporation or organization) (IRS Empl...
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm

Buyers (they say they purchase it): SKYWORKS SOLUTIONS, INC. (SWKS); Venus Concept Inc. (VERO)

## Precision ceramic and quartz parts and electrostatic chucks (alumina, AlN, yttria-coated, SiC, fused quartz)

Bond head and stage materials.

- AMTECH SYSTEMS INC (ASYS) 22 hits, 10-K filed 2026-12-09
  > ROU Right-of-use RSU Restricted stock unit SEC Securities and Exchange Commission Securities Act Securities Act of 1933, as amended SG&A Selling, general and administrative expenses Si Silicon SiC Silicon carbide SSP Standalone selling price Subsidiaries Subsidiaries of Amtech Systems, Inc.
  https://www.sec.gov/Archives/edgar/data/720500/000072050026000015/asys-20260930.htm
- WOLFSPEED, INC. (WOLF) 22 hits, 10-Q filed 2026-11-05
  > (the "Company") is an innovator of wide bandgap semiconductors, focused on silicon carbide materials and devices for power applications.
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000081/wolf-20260927.htm
- Navitas Semiconductor Corp (NVTS) 14 hits, 10-K/A filed 2026-04-30
  > Prior to that he conducted research on silicon carbide (“SiC”) power devices, first at Cree Inc.
  https://www.sec.gov/Archives/edgar/data/1821769/000110465926052971/nvts-20251231x10ka.htm
- LITTELFUSE INC /DE (LFUS) 13 hits, 10-Q filed 2026-10-28
  > lfus-20260926 LITTELFUSE INC /DE 0000889331 --12-26 2026 Q3 FALSE 3.00 219 xbrli:shares iso4217:USD iso4217:USD xbrli:shares lfus:country lfus:associate lfus:customer iso4217:EUR lfus:site xbrli:pure lfus:series lfus:segment 0000889331 2025-12-28 2026-09-26 0000889331 2026-10-23 0000889331 2026-09-26 0000889331 2025-12-27 0000889331 2026-06-28 2026-09-26 0000889331 2025-06-29 2025-09-27 0000889331 2024-12-29 2025-09-27 0000889331 2024-12-28 0000889331 2025-09-27 0000889331 us-gaap:CommonStockMember 2025-12-27 0000889331 us-gaap:AdditionalPaidInCapitalMember 2025-12-27 0000889331 us-gaap:Treasu...
  https://www.sec.gov/Archives/edgar/data/889331/000162828026067807/lfus-20260926.htm
- AEHR TEST SYSTEMS (AEHR) 12 hits, 10-Q filed 2026-11-06
  > The FOX-XP and FOX-NP systems are full wafer contact and singulated die/module test and burn-in systems that can test, burn-in, and stabilize a wide range of devices such as leading-edge silicon carbide-based and gallium nitride power semiconductors, memory semiconductors, processors, microcontrollers, systems-on-a-chip, and photonics and integrated optical devices used in artificial intelligence.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm
- ENTEGRIS INC (ENTG) 12 hits, 10-K filed 2026-02-11
  > Our products used during ion implant include: • Implant process gases and mixtures delivered through our Safe Delivery Source® (“SDS®”) and Vacuum Actuated Cylinders (“VAC®”) systems for safe, effective and efficient delivery; and • Electrostatic chucks and proprietary low-temperature plasma coatings for core components critical to ion implantation equipment.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- Qorvo, Inc. (QRVO) 12 hits, 10-K filed 2026-05-08
  > In our GaN and GaAs manufacturing operations, we use several raw materials, including GaN on silicon carbide ("SiC") wafers and GaAs wafers.
  https://www.sec.gov/Archives/edgar/data/1604778/000162828026032873/rfmd-20260328.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 11 hits, 10-K filed 2026-08-27
  > We have also deployed our 1200V SiC (Silicon carbide) products based on our AlphaSiC platform, designed to address high efficiency, high density industrial applications such as solar inverters, UPS, and battery management systems.
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026059261/aosl-20260630.htm
- POWER INTEGRATIONS INC (POWI) 11 hits, 10-K filed 2026-02-06
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- Sintx Technologies, Inc. (SINT) 10 hits, 10-K filed 2025-03-19
  > In July 2021, the Company acquired the equipment and obtained certain proprietary know-how rights with the intention of developing, manufacturing, and commercializing protective armor from boron carbide and a composite material of silicon carbide and boron carbide for military, law enforcement and civilian uses.
  https://www.sec.gov/Archives/edgar/data/1269026/000149315225010870/form10-k.htm
- COHERENT CORP. (COHR) 9 hits, 10-Q filed 2026-11-04
  > Noncontrolling Interests On December 4, 2023, Silicon Carbide LLC (“Silicon Carbide”), one of the Company’s subsidiaries, completed (i) the sale of 16,666,667 Class A Common Units to Denso Corporation (“Denso”) for $ 500,000,000 pursuant to an Investment Agreement, dated as of October 10, 2023, by and between Silicon Carbide and Denso and (ii) the sale of 16,666,667 Class A Common 18 Table of Contents Units to Mitsubishi Electric Corporation (“MELCO”) for $ 500,000,000 pursuant to an Investment Agreement, dated as of October 10, 2023, by and between Silicon Carbide and MELCO (collectively, the...
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000023/iivi-20260930.htm
- CPS TECHNOLOGIES CORP/DE/ (CPSH) 9 hits, 10-K filed 2026-03-03
  > Typically, the ceramic is silicon carbide (SiC) and the metal is aluminum (Al), resulting in an aluminum silicon carbide (AlSiC) composite.
  https://www.sec.gov/Archives/edgar/data/814676/000143774926006687/cpsh20251227_10k.htm
- VEECO INSTRUMENTS INC (VECO) 9 hits, 10-K filed 2026-02-25
  > However, demand has been rapidly growing for applications in automotive driven by adoption of electric vehicles (“EV”), energy and industrial end-markets which require compound semiconductor devices such as those made from gallium nitride and silicon carbide to address higher voltages and higher power requirements.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- VISHAY INTERTECHNOLOGY INC (VSH) 8 hits, 10-K filed 2026-02-13
  > ("MaxPower") adds leading edge silicon and silicon carbide technology to our MOSFETs product line.
  https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm
- CHARLES & COLVARD LTD (no ticker) 7 hits, 10-Q filed 2025-08-04
  > We have historically been dependent on a single supplier for substantially all of our silicon carbide, or SiC, crystals, the raw materials we use to produce moissanite jewels; if our supply of high-quality SiC crystals is interrupted, our business may be materially harmed; 6.
  https://www.sec.gov/Archives/edgar/data/1015155/000114036125028619/ef20047787_10q.htm

Buyers (they say they purchase it): ON SEMICONDUCTOR CORP (ON); Firsthand Technology Value Fund, Inc. (SVVC); Ideal Power Inc. (IPWR); ZOOZ Power Ltd. (ZOOZ, ZOOZW); MICRON TECHNOLOGY INC (MU); INTEL CORP (INTC); Infinera Corp (INFN)

## Ultra-low-expansion glass and synthetic fused silica for masks and optics

The substrate that defines mask flatness and thermal stability.

- CORNING INC /NY (GLW) 12 hits, 10-K filed 2026-02-12
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03
  > We also design and fabricate application-specific crystals, lenses, prisms, mirrors, laser components, and substrates (collectively referred to as “customized optics”) and other custom and standard borosilicate, clear fused quartz, and synthetic fused silica glass products (collectively referred to as “customized glass”).
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- SYNAPTICS Inc (SYNA) 6 hits, 10-K filed 2026-08-10
  > syna-20260627 0000817720 False 2026 FY 0.0100308 http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OtherAssetsNoncurrent http://fasb.org/us-gaap/2026#OperatingLeaseLiability http://fasb.org/us-gaap/2026#OperatingLeaseLiability http://fasb.org/us-gaap/2026#OperatingLeaseLiability P2Y iso4217:USD xbrli:shares iso4217:USD xbrli:shares syna:day syna:developedTechnology syna:roadmapTechnology xbrli:pure syna:productCategory syna:covenant syna:exerciseDate syna:Segment 0000817720 2025-06-29 2026-06-27 0000817720 2025-12-27 0000817720 2026-08-04 0000817720 2026-06-27 000...
  https://www.sec.gov/Archives/edgar/data/817720/000081772026000055/syna-20260627.htm
- Global Crossing Airlines Group Inc. (JETBF, JETMF) 5 hits, 10-K/A filed 2026-06-10
  > EX-10.43 4 jetmf-ex10_43.htm EX-10.43 EX-10.43 Exhibit 10.43 EXECUTION VERSION UMB Bank, N.A. , not in its individual capacity but solely as owner trustee (as Lessor) Global Crossing Airlines, Inc. (as Lessee) AIRCRAFT OPERATING LEASE AGREEMENT in respect of one Airbus A319-111 Aircraft with manufacturer’s serial number 2477 Dated June 6, 2025 [COUNTERPART NO. OF [ ] CONSECUTIVELY NUMBERED, MANUALLY EXECUTED COUNTERPARTS. TO THE EXTENT THAT THIS AIRCRAFT OPERATING LEASE AGREEMENT CONSTITUTES CHATTEL PAPER UNDER THE UNIFORM COMMERCIAL CODE IN THE UNITED STATES OF AMERICA OR ANY CORRESPONDING LA...
  https://www.sec.gov/Archives/edgar/data/1846084/000119312526265739/jetmf-ex10_43.htm
- Fortitude Gold Corp (FTCO) 4 hits, 10-K filed 2026-03-03
  > FORTITUDE GOLD CORPORATION_December 31, 2025 0001828377 2025 FY false http://xbrl.sec.gov/stpr/2024#NV http://xbrl.sec.gov/stpr/2024#NV NONE http://xbrl.sec.gov/country/2024#US http://xbrl.sec.gov/country/2024#US http://fasb.org/us-gaap/2024#ShareBasedPaymentArrangementEmployeeMember 0001828377 us-gaap:CommonStockMember 2025-01-01 2025-12-31 0001828377 us-gaap:CommonStockMember 2024-01-01 2024-12-31 0001828377 us-gaap:RetainedEarningsMember 2025-12-31 0001828377 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0001828377 us-gaap:RetainedEarningsMember 2024-12-31 0001828377 us-gaap:AdditionalPa...
  https://www.sec.gov/Archives/edgar/data/1828377/000110465926022879/ftco-20251231x10k.htm
- INNOVATIVE DESIGNS INC (IVDN) 3 hits, 10-Q filed 2025-09-15
  > YES ☐ No ☒ Indicate by c heck mark whe t her the reg i strant has sub m itted e l ectronica l ly and posted on its corporate web site, i f an y , every Interactive Data Fi l e required to be sub m itted and posted pursuant to Rule 405 of regulation S-T during the preceding 12 months (or such shorter period that the registr a nt w a s r e quired to submit and post such f i les).
  https://www.sec.gov/Archives/edgar/data/1190370/000173112225001250/e6848_10-q.htm
- BARNES GROUP INC (B) 2 hits, 10-K filed 2024-02-26
  > b-20231231 false 2023 FY 0000009984 P4Y http://fasb.org/us-gaap/2023#LongTermDebt http://fasb.org/us-gaap/2023#LongTermDebt http://fasb.org/us-gaap/2023#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2023#AccruedLiabilitiesCurrent P1Y P1Y P1Y http://fasb.org/us-gaap/2023#OtherAssetsNoncurrent http://fasb.org/us-gaap/2023#OtherAssetsNoncurrent http://fasb.org/us-gaap/2023#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2023#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2023#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2023#OtherLiabilitiesNoncurrent 0000009984 2023-01-0...
  https://www.sec.gov/Archives/edgar/data/9984/000000998424000051/b-20231231.htm
- CERAGON NETWORKS LTD (CRNT) 2 hits, 20-F filed 2026-04-15
  > Indicate by check mark if the registrant is a well-known seasoned issuer, as defined in Rule 405 of the Securities Act.
  https://www.sec.gov/Archives/edgar/data/1119769/000117891326002118/zk2634939.htm
- GERON CORP (GERN) 2 hits, 10-Q filed 2025-08-06
  > Employer incorporation or organization) Identification No.) 919 EAST HILLSDALE BOULEVARD , SUITE 250 , FOSTER CITY , CA 94404 (Address of principal executive offices) (Zip Code) ( 650 ) 473-7700 (Registrant’s telephone number, including area code) N/A (Former name, former address and former fiscal year, if changed since last report) Securities registered pursuant to Section 12(b) of the Act: Title of each class: Trading symbol(s): Name of each exchange on which registered: Common Stock, $0.001 par value GERN The Nasdaq Stock Market LLC Indicate by check mark whether the registrant (1) has file...
  https://www.sec.gov/Archives/edgar/data/886744/000088674425000052/gern-20250630.htm
- Great Elm Capital Corp. (GECC, GECCG, GECCH, GECCI) 2 hits, 10-K filed 2025-03-10
  > 10-K 0001675033 false FY http://fasb.org/srt/2024#AffiliatedEntityMember http://fasb.org/srt/2024#AffiliatedEntityMember http://fasb.org/srt/2024#AffiliatedEntityMember http://fasb.org/srt/2024#AffiliatedEntityMember 0.17 http://fasb.org/us-gaap/2024#RealizedInvestmentGainsLosses http://fasb.org/us-gaap/2024#RealizedInvestmentGainsLosses 0.17 2021 2022 2023 2024 0001675033 Manchester Acquisition Sub, LLC 251 Little Falls Drive, Wilmington, DE 19808 Industry Chemicals Security 1st Lien Secured Loan Interest Rate 3M SOFR + 5.75%, 6.50% Floor (11.28%) Initial Acquisition Date 09/26/2023 Maturity...
  https://www.sec.gov/Archives/edgar/data/1675033/000095017025036517/gecc-20241231.htm
- ICON PLC (ICLR) 2 hits, 20-F filed 2026-05-27
  > Indicate by check mark if the registrant is a well-known seasoned issuer, as defined in Rule 405 of the Securities Act.
  https://www.sec.gov/Archives/edgar/data/1060955/000162828026038487/iclr-20251231.htm
- MP Materials Corp. / DE (MP) 2 hits, 10-K filed 2026-02-26
  > mp-20251231 FALSE 0001801368 2025 FY MP Materials Corp. / DE http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent P5D P5D P5D P10D 0.0225861 0.0459939 P1Y http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent P5Y http://fa...
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000008/mp-20251231.htm
- UNILEVER PLC (UL, UNLYF) 2 hits, 20-F filed 2025-03-13
  > The total number of outstanding shares of the issuer’s capital stock at the close of the period covered by the annual report was: 2,524,997,338 Indicate by check mark if the registrant is a well-known seasoned issuer, as defined in Rule 405 of the Securities Act: Yes x No o If this report is an annual or transition report, indicate by check mark if the registrant is not required to file reports pursuant to Section 13 or 15(d) of the Securities Exchange Act of 1934: Yes o No x Note – Checking the box above will not relieve any registrant required to file reports pursuant to Section 13 or 15(d)...
  https://www.sec.gov/Archives/edgar/data/217410/000021741025000015/ul-20241231.htm
- DallasNews Corp (DALN) 1 hits, 10-K filed 2025-03-18
  > daln-20241231x10k false FY 2024 0001413898 P5Y http://fasb.org/us-gaap/2024#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherAccruedLiabilitiesCurrent 0001413898 daln:OtherDeferredTaxAssetsMember 2024-01-01 2024-12-31 0001413898 us-gaap:CommonClassAMember us-gaap:TreasuryStockCommonMember 2024-12-31 0001413898 us-gaap:CommonClassAMember us-gaap:TreasuryStockCommonMember 2023-12-31 0001413898 us-gaap:CommonClassAMember us-gaap:TreasuryStockCommonMember 2022-12-31 0001413898 us-gaap:TreasuryStockCommonMember 2024-12-31 0001413898 us-gaap:RetainedEarningsMember 2024-12-31 00014138...
  https://www.sec.gov/Archives/edgar/data/1413898/000141389825000019/daln-20241231x10k.htm
- ENI SPA (E, EIPAF) 1 hits, 20-F filed 2024-04-05
  > e-20231231.htm one day one day 3 four years four years four years fifty year 3 3 3 3 3 3 3 3 3 3 3 3 3 3 2023 0001002242 false FY --12-31 true 0001002242 ifrs-full:GoodwillMember 2021-12-31 0001002242 ifrs-full:GoodwillMember 2023-12-31 0001002242 ifrs-full:GoodwillMember 2023-01-01 2023-12-31 0001002242 ifrs-full:GoodwillMember 2022-12-31 0001002242 e:EniliveAndRefiningMember 2022-12-31 0001002242 e:EniliveAndRefiningMember 2023-12-31 0001002242 e:AdnocGlobalTradingLtdMember 2022-01-01 2022-12-31 0001002242 e:NovamontSpAMember 2022-01-01 2022-12-31 0001002242 e:QatarLiquefiedGasCompanyLimited...
  https://www.sec.gov/Archives/edgar/data/1002242/000155485524000249/e-20231231.htm

Buyers (they say they purchase it): HOVNANIAN ENTERPRISES INC (HOV, HOVNP, HOVVB); PENNANTPARK INVESTMENT CORP (PNNT); PennantPark Floating Rate Capital Ltd. (PFLA, PFLT); Crescent Private Credit Income Corp (no ticker); MARIMED INC. (MRMD); Monroe Capital Enhanced Corporate Lending Fund (no ticker); Nkarta, Inc. (NKTX); Portman Ridge Finance Corp (BCIC)

## FC-BGA substrate equipment: laser via drilling, plating lines, vacuum laminators, direct imaging and AOI

An FC-BGA substrate is a small, many-layered circuit board under an AI accelerator package that fans the chip's thousands of tiny connections out to the board. It is built layer by layer: ABF insulating film is vacuum-pressed onto a core (vacuum laminator), tiny holes (vias) are burnt through the film with lasers, holes and surfaces are cleaned and copper-plated, circuit patterns are exposed by direct imaging machines and etched, and each layer is checked by automated optical inspection (AOI). This repeats for 10-20 or more layers, so a substrate maker needs many sets of each tool. The tools come from a handful of mostly Japanese, European, US and Israeli suppliers and are low-volume, custom machines. Recent reporting says delivery times rose from about 6 to about 30 months, so substrate capex ordered now yields output in 2028 or later. The reported root cause is a shortage of Japanese precision motors, servo drives and controllers inside the machines. The maker list is mostly from general knowledge (hypothesis); the lead-time claim rests on one Korean outlet relayed by TrendForce and was not confirmed by a primary company document.

- MKS INSTRUMENTS INC (MKSI) 6 hits, also in our research, 10-K filed 2026-02-24
  > This increase was primarily due to higher chemistry and equipment sales in the electronics market at MSD as well as higher sales of PCB via drilling systems at PSD.
  https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm
- Norris Industries, Inc. (NRIS) 3 hits, 10-K filed 2026-05-29
  > Our operation strategy is to identify niche hydrocarbon land leases in Texas with in-depth studies and develop proven reserves via drilling new wells and re-entering existing low production wells to maximize production and enhance valuation of our production assets.
  https://www.sec.gov/Archives/edgar/data/1603793/000149315226026291/form10-k.htm
- ELDORADO GOLD CORP /FI (EGO) 2 hits, 40-F filed 2026-03-27
  > (Integra) – Kalahari Between 2003 and 2014, exploration work was completed on the Lamaque South property, mainly via drilling campaigns.
  https://www.sec.gov/Archives/edgar/data/918608/000091860826000007/a2025aifego2026-03x27991.htm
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

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24
  > General Onto Innovation ® is a worldwide leader in the design, development, manufacture and support of metrology and inspection tools for the semiconductor industry, including process control tools that perform optical metrology and inspection on patterned and unpatterned wafers, including macro defect inspection of both 2D and 3D wafer features, wafer substrate and panel substrate lithography systems, and process control analytical software.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ENTERPRISE PRODUCTS PARTNERS L.P. (EPD, EPDU) 6 hits, 10-K filed 2026-02-27
  > Changes such as advances in pipeline inspection tools, identification of additional threats to a pipeline’s integrity and changes to the amount of pipe determined to be located in HCAs can have a significant impact on the costs to perform integrity testing and repairs.
  https://www.sec.gov/Archives/edgar/data/1061219/000106121926000006/epd-20251231.htm
- Mistras Group, Inc. (MG) 6 hits, 10-K filed 2026-03-11
  > MISTRAS expects growth in these markets to be supported by increased adoption of advanced asset protection technologies, including robotics, automation, and unmanned inspection tools, which are increasingly replacing traditional inspection methods.
  https://www.sec.gov/Archives/edgar/data/1436126/000162828026016765/mg-20251231.htm
- TPI COMPOSITES, INC (TPIC) 6 hits, 10-K filed 2026-03-25
  > Research and Development We conduct research and development in close collaboration with our customers and suppliers in areas of design for manufacturing and deployment of innovative manufacturing processes, including automation, advanced materials, and emerging product quality inspection tools.
  https://www.sec.gov/Archives/edgar/data/1455684/000119312526124194/tpicq-20251231.htm
- AgEagle Aerial Systems Inc. (UAVS) 4 hits, 10-K filed 2026-03-31
  > 6 Table of Contents Market Opportunity for UAVs Drones have transformed from being freelance videographer toys to mission critical inspection tools for enterprise businesses like construction, energy and agriculture, and for military/defense applications worldwide.
  https://www.sec.gov/Archives/edgar/data/8504/000143774926010682/uavs20251231_10k.htm
- Atomera Inc (ATOM) 3 hits, 10-K filed 2026-02-24
  > The terms of both tool leases include the lessor’s maintenance and support as well as access to a cleanroom with advanced cleaning and inspection tools.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316826001291/atomera_i10k-123125.htm
- Energy Transfer LP (ET, ET-PI) 3 hits, 10-K filed 2026-02-19
  > PHMSA’s second final rule, published in October 2019, applicable to hazardous liquid transmission and gathering pipelines, significantly extended and expanded the reach of certain integrity management requirements, use of in-line inspection tools by 2039 (unless the pipeline cannot be modified to permit such use), increased annual, accident, and safety-related conditional reporting requirements, and expanded use of leak detection systems beyond HCAs.
  https://www.sec.gov/Archives/edgar/data/1276187/000127618726000013/et-20251231.htm
- GENESIS ENERGY LP (GEL) 3 hits, 10-K filed 2026-02-18
  > Among other things, the rules require all hazardous liquid pipelines in or affecting an HCA to be capable of accommodating in-line inspection tools within the next 20 years.
  https://www.sec.gov/Archives/edgar/data/1022321/000102232126000008/gel-20251231.htm
- PDF SOLUTIONS INC (PDFS) 3 hits, 10-K filed 2026-02-24
  > Types of CV test chips include: ■ Our full-reticle and shared-reticle CV test chips are designed to provide a fast-learning cycle and are fully integrated with third-party failure analysis and inspection tools for a diagnosis to understand root causes.
  https://www.sec.gov/Archives/edgar/data/1120914/000143774926005366/pdfs20251231d_10k.htm
- Roivant Sciences Ltd. (ROIV) 3 hits, 10-K filed 2026-05-20
  > Even with the mostly complete resumption of the FDA’s normal inspection program and continued use of alternative inspection tools, there may be delays to product approvals in the future based on a resurgence of, or new problems with respect to the FDA’s ability to conduct inspections and then, even after a complete resumption of the FDA’s normal inspection program, a possible backlog in applications under review by the agency.
  https://www.sec.gov/Archives/edgar/data/1635088/000163508826000061/roiv-20260331.htm
- Sable Offshore Corp. (SOC) 3 hits, 10-K filed 2026-02-27
  > The final rule also requires all pipelines in or affecting an HCA to be capable of accommodating in-line inspection tools within the next 20 years.
  https://www.sec.gov/Archives/edgar/data/1831481/000183148126000026/socc-20251231.htm
- APPLIED MATERIALS INC /DE (AMAT) 2 hits, 10-K filed 2023-12-15
  > Endura and Producer Systems Metrology and Inspection Metrology and inspection tools are used to locate, measure, and analyze defects and features on the wafer during various stages of the fabrication processes.
  https://www.sec.gov/Archives/edgar/data/6951/000000695123000041/amat-20231029.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2024-02-14
  > These include choices of resist and their stochastic (randomly variable) effects, reticle absorber materials and the necessary metrology and inspection tools to examine the quality of the printed features on a chip.
  https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm
- Amplify Energy Corp. (AMPY) 2 hits, 10-K filed 2025-03-05
  > The final rule also requires all pipelines in or affecting an HCA to be capable of accommodating in-line inspection tools within the next 20 years.
  https://www.sec.gov/Archives/edgar/data/1533924/000155837025002273/ampy-20241231x10k.htm
- Chord Energy Corp (CHRD) 2 hits, 10-K filed 2025-02-27
  > PHMSA published a second final rule in October 2019 for hazardous liquid transmission and gathering pipelines that significantly extends and expands the reach of certain of its integrity management requirements, requires accommodation of in-line inspection tools by 2039 unless the pipeline cannot be modified to permit such accommodation, increased annual, accident and safety-related conditional reporting requirements, and expanded the use of leak detection systems beyond HCAs.
  https://www.sec.gov/Archives/edgar/data/1486159/000148615925000005/chrd-20241231.htm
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

- AMTECH SYSTEMS INC (ASYS) 13 hits, 10-K filed 2025-12-10
  > The primary driver for this acquisition was to add CMP and wafer cleaning equipment to our existing substrate polishing and wet process chemical offerings.
  https://www.sec.gov/Archives/edgar/data/720500/000119312525314147/asys-20250930.htm
- Atlas Energy Solutions Inc. (AESI) 6 hits, 10-K filed 2026-02-24
  > Applying this recovery factor to the in-place resource results in the estimated run-of-mine (“ROM”) sand tonnage that will be delivered to the wet process plant.
  https://www.sec.gov/Archives/edgar/data/1984060/000119312526067145/aesi-20251231.htm
- CEMEX SAB DE CV (CX, CXMSF) 6 hits, 20-F filed 2026-04-24
  > There are two primary processes used to manufacture clinker: the dry process and the wet process.
  https://www.sec.gov/Archives/edgar/data/1076378/000119312526177605/d120395d20f.htm
- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11
  > entg-20251231 false 2025 FY 0001101302 --12-31 337 http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherAssetsCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#CostOfRevenue http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense htt...
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- Vale S.A. (VALE) 6 hits, 20-F filed 2026-03-27
  > Another plant applies both natural moisture and wet processing in distinct lines.
  https://www.sec.gov/Archives/edgar/data/917851/000129281426001844/valeform20f_2025.htm
- VEECO INSTRUMENTS INC (VECO) 4 hits, 10-Q filed 2026-11-04
  > Our proven ion beam, laser annealing, lithography, MOCVD, and single wafer wet processing technologies play an integral role in the fabrication and packaging of advanced semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- MAMMOTH ENERGY SERVICES, INC. (TUSK) 3 hits, 10-K filed 2026-03-06
  > We reuse the water that does not evaporate in our wet process.
  https://www.sec.gov/Archives/edgar/data/1679268/000162828026015693/tusk-20251231.htm
- NOVA LTD. (NVMI) 3 hits, 20-F filed 2026-02-17
  > Additionally, our chemical metrology equipment requires coverage of various elements and sub-systems performing various types of chemical analysis of the process chemicals and semiconductor wet process control – including electrodeposition, wet etch and clean and CMP sectors.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm
- Atlas Lithium Corp (ATLX) 2 hits, 10-K/A filed 2026-08-14
  > The crushed ore will be fed to the wet process plant with the -0.85 mm material being removed and material with size fraction between 0.85 to 9.5 mm will be processed employing two stages of DMS in a rougher and cleaner configuration.
  https://www.sec.gov/Archives/edgar/data/1540684/000149315226038339/ex96-1.htm
- IPERIONX Ltd (IPX) 2 hits, 20-F filed 2026-09-29
  > 106 10.1.2 Wet Process Circuit ..............................................................................................
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/finalprojecttitantrsipx1.htm
- SCHMID Group N.V. (SHMD, SHMDW) 2 hits, 20-F filed 2024-05-15
  > Our modular equipment kit includes equipment for processes such as automation, wet processes (horizontal, vertical and single panel) and vacuum processes.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465924062029/shmd-20231231x20f.htm
- VIA optronics AG (VIAOY) 2 hits, 20-F filed 2024-04-26
  > Unlike Max VU , competing technologies typically use a wet process that dispenses a liquid adhesive onto a display, and then applies pressure to the cover lens with mechanical force to squeeze the liquid adhesive from the middle of the substrate to the edges of the display.
  https://www.sec.gov/Archives/edgar/data/1769116/000155837024005900/viao-20221231x20f.htm
- ICL Group Ltd. (ICL) 1 hits, 20-F filed 2025-03-13
  https://www.sec.gov/Archives/edgar/data/941221/000117891325000821/exhibit_15-6.htm

## HBM known-good-die, stack test and burn-in (probe cards, ATE, burn-in boards)

A single bad die scraps a stack, so each die and stack is tested.

- TRIO-TECH INTERNATIONAL (TRT) 9 hits, 10-Q filed 2026-11-12
  > Our equipment includes burn-in systems, burn-in boards and related equipment that is used in the testing of structural integrity of integrated circuits.
  https://www.sec.gov/Archives/edgar/data/732026/000143774926036465/trt20260930_10q.htm
- ASE Technology Holding Co., Ltd. (ASX) 6 hits, 20-F filed 2026-04-01
  > However, we often design and outsource the manufacturing of test interface products such as load boards, probe cards, system level test boards, burn-in boards and required kits.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- AEHR TEST SYSTEMS (AEHR) 5 hits, 10-Q filed 2026-11-06
  > Revenue from package level burn-in systems increased by $10.9 million, while revenue from wafer-level burn-in contactors and package level burn-in boards and modules increased by a combined $10.9 million.
  https://www.sec.gov/Archives/edgar/data/1040470/000165495426009601/aehr_10q.htm

## Copper foil, plating chemistry and drill/laser consumables

Plating copper wiring in the build-up layers.

- TTM TECHNOLOGIES INC (TTMI) 10 hits, 10-K filed 2026-02-17
  > A core is the basic inner-layer building block material from which PCBs are constructed and consists of a flat sheet of material comprised of glass-reinforced resin with copper foil laminated on either side.
  https://www.sec.gov/Archives/edgar/data/1116942/000119312526051976/ttmi-20251229.htm
- ROGERS CORP (ROG) 6 hits, 10-K filed 2026-02-19
  > Manufacturing and Raw Materials The key raw materials used in our business are as follows: for our AES operating segment, copper, including copper foil, polymer, polytetrafluoroethylene, fiberglass materials, ceramic and brazing paste materials, including silver, and various fillers and flame retardants; and for our EMS operating segment, polyol, isocyanates, polytetrafluoroethylene, ultra-high molecular weight polyethylene materials and silicone materials.
  https://www.sec.gov/Archives/edgar/data/84748/000008474826000007/rog-20251231.htm
- SCHMID Group N.V. (SHMD, SHMDW) 4 hits, 20-F filed 2026-02-13
  > In the energy storage field, we focus on technologies related to the structuring of copper foil for current collectors, equipment for fuel cell production, and support for business partners in the vanadium redox flow battery (VRFB) segment for large-scale energy storage applications.
  https://www.sec.gov/Archives/edgar/data/1987240/000110465926014740/shmd-20241231x20f.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 4 hits, 20-F filed 2025-04-25
  > Iridium-coated electrodes are important in a wide range of electrochemical processes; production of copper foil for use in batteries is a growth area.
  https://www.sec.gov/Archives/edgar/data/1786909/000178690925000021/sbsw-20241231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, 20-F filed 2026-03-27
  > Himax Technologies, Inc._December 31, 2025 0001342338 --12-31 2025 FY Himax Technologies, Inc. E9 TW 0.0044 0.0044 0.0479 0.0479 0.0453 0.0453 0.0085 0.0085 0.0108 0.0108 0.0042 0.0042 6872000 7847000 false 0001342338 himx:CmVisualTechnologyCorpMember himx:StockOption2021PlanMember 2022-01-01 2022-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OtherPropertyPlantAndEquipmentMember srt:MaximumMember 2025-01-01 2025-12-31 0001342338 ifrs-full:OfficeEquipmentMember srt:MinimumMember 2025-01-01 2025-12-31 0001342338 ifrs-...
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- DuPont de Nemours, Inc. (DD) 2 hits, 10-K filed 2025-02-14
  > Key Raw Materials The major commodities, raw materials and supplies for the Electronics & Industrial segment include: p-acetoxystyrene, monomers, pigments and dyes, styrenic block copolymers, copper foil, diglycolamine, hydroxylamine, filler alumina, nickel silver, oxydianiline, palladium, photoactive compounds, polyester and other polymer films, polyethylene resins, polyurethane resins, polyvinyl chloride compounds, pyromellitic dianhydride and silicones.
  https://www.sec.gov/Archives/edgar/data/1666700/000166670025000005/dd-20241231.htm
- J-Star Holding Co., Ltd. (YMAT) 2 hits, 20-F filed 2026-04-30
  > Sung holds various management positions in different companies, and among others, he served as the Methanol/Solvent Business Unit Vice President of LCY Chemical Corp., a company engaged in manufacturing various chemical products, including but not limited to TPE and copper foil, from May 2012 to November 2016, and has subsequently been serving as the Performance Plastics Business Unit Senior Vice President since November 2016.
  https://www.sec.gov/Archives/edgar/data/1875016/000149315226019802/form20-f.htm
- Micware Co., Ltd. (MWC) 1 hits, 20-F filed 2026-06-30
  > false 2026 FY 0002083526 0002083526 2025-03-01 2026-02-28 0002083526 dei:BusinessContactMember 2025-03-01 2026-02-28 0002083526 CIK0002083526:AmericanDepositarySharesMember 2025-03-01 2026-02-28 0002083526 CIK0002083526:OrdinarySharesMember 2025-03-01 2026-02-28 0002083526 2026-03-31 0002083526 2025-02-28 0002083526 2026-02-28 0002083526 2023-03-01 2024-02-29 0002083526 2024-03-01 2025-02-28 0002083526 us-gaap:CommonStockMember 2023-02-28 0002083526 CIK0002083526:TreasurySharesMember 2023-02-28 0002083526 us-gaap:AdditionalPaidInCapitalMember 2023-02-28 0002083526 us-gaap:RetainedEarningsMembe...
  https://www.sec.gov/Archives/edgar/data/2083526/000182912626007060/micware_20f.htm
- XINXU COPPER INDUSTRY TECHNOLOGY Ltd (XXC) 1 hits, 20-F filed 2025-11-18
  > The copper soft connection bars are constructed by stacking multiple layers of copper foil, each ranging from 0.05 to 0.3 mm in thickness.
  https://www.sec.gov/Archives/edgar/data/1875994/000121390025111691/ea0265744-20f_xinxu.htm

Buyers (they say they purchase it): Chilean Cobalt Corp. (COBA)

## Actinic EUV mask-blank and mask inspection tools

Without it blank defects cannot be found at 13.5 nm.

- VEECO INSTRUMENTS INC (VECO) 10 hits, 10-Q filed 2026-08-05
  https://www.sec.gov/Archives/edgar/data/103145/000110465926091158/veco-20260630x10q.htm

## Ion beam deposition tools for multilayer mirror coating on blanks

Required for expanding Hoya and AGC blank capacity.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04
  > Our proven ion beam, laser annealing, lithography, MOCVD, and single wafer wet processing technologies play an integral role in the fabrication and packaging of advanced semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26
  > Each implant step is characterized by four key parameters: dopant type, dose (amount of dopant), energy (depth into the silicon) and tilt/twist (angle of wafer relative to the ion beam).
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2025-02-20
  > Veeco is a developer and manufacturer of MOCVD, molecular beam epitaxy, ion beam and other advanced semiconductor processes equipment.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192825000023/ipgp-20241231.htm

## High-speed TDI/CMOS image sensors and GPU compute for defect classification

Wafer-per-hour throughput needs fast sensors and image-processing hardware; note competes for GPUs with the AI chain itself.

- CapsoVision, Inc (CV) 12 hits, 10-Q filed 2026-11-12
  > cv-20260930 0001378325 12/31 2026 Q3 FALSE http://fasb.org/us-gaap/2026#LeaseholdImprovementsMember xbrli:shares iso4217:USD iso4217:USD xbrli:shares cv:segment xbrli:pure utr:sqft 0001378325 2026-01-01 2026-09-30 0001378325 2026-11-11 0001378325 2026-09-30 0001378325 2025-12-31 0001378325 2026-07-01 2026-09-30 0001378325 2025-07-01 2025-09-30 0001378325 2025-01-01 2025-09-30 0001378325 us-gaap:CommonStockMember 2025-12-31 0001378325 us-gaap:AdditionalPaidInCapitalMember 2025-12-31 0001378325 us-gaap:RetainedEarningsMember 2025-12-31 0001378325 us-gaap:CommonStockMember 2026-01-01 2026-03-31 0...
  https://www.sec.gov/Archives/edgar/data/1378325/000137832526000056/cv-20260930.htm
- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24
  > Our products are also used for process control in a number of other specialty device manufacturing markets, including light emitting diodes (“LED”), vertical-cavity surface-emitting lasers (“VCSEL”), micro-electromechanical systems (“MEMS”), CMOS image sensors (“CIS”), silicon and compound semiconductor (SiC and GaN) power devices, analog devices, RF filters, data storage, and certain industrial and scientific applications.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > It offers up to four times higher productivity compared to existing solutions, making it a cost-effective technology to support our customers in 3D integration applications, including advanced packaging, as well as other emerging technologies, such as image sensors, displays and photonics.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26
  > These chips are used in power management, data input, such as image sensors, which are often manufactured using mature processing technologies, as well as for memory to support the storage of data, internet streaming and “cloud computing” data analytics.
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19
  > Camtek’s systems inspect wafers for the most demanding semiconductor market segments, including Advanced Packaging, Chiplets, HBM, Compound Semiconductors, Memory, CMOS Image Sensors, Power, RF and MEMS, serving the industry’s leading global IDMs, OSATs, and foundries.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20
  > form-20251227 0001039399 FALSE 2025 FY 91 http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet http://fasb.org/us-gaap/2025#PropertyPlantAndEquipmentNet 1 1 http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#ResearchAndDevelopmentExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2...
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30
  > Moreover, we offer 55/28/22nm BSI-CSI for image sensors, 110/55nm BCD for power management circuits, and RF-SOI technologies of 110/90/55/40nm nodes, covering both custom and platform for RF device applications.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- ASE Technology Holding Co., Ltd. (ASX) 4 hits, 20-F filed 2026-04-01
  > Liu held various leadership roles, including business unit vice president for CuClip, Image Sensors, and Memory.
  https://www.sec.gov/Archives/edgar/data/1122411/000119312526135585/d50802d20f.htm
- TOWER SEMICONDUCTOR LTD (TSEM) 4 hits, 20-F filed 2026-04-30
  > We use standard analog CMOS process technology, as well as specialized specific technologies including CMOS image sensors, non-imaging sensors, micro-electromechanical systems (MEMS), wireless antenna switch Silicon-on-Insulator (SOI), mixed-signal, radio frequency CMOS (RFCMOS), bipolar CMOS (BiCMOS), silicon-germanium BiCMOS (SiGe BiCMOS or SiGe), silicon photonics (SiPho), including silicon and advanced low-loss silicon nitride waveguides, high voltage CMOS, and power management technologies. To better serve our customers, we have developed and are continuously expanding our technology offe...
  https://www.sec.gov/Archives/edgar/data/928876/000117891326002318/zk2635149.htm
- Techpoint, Inc. (THPTF) 4 hits, 10-K filed 2025-03-05
  > Automotive HD-TVI Transmitters: Our automotive HD-TVI transmitters are designed to work specifically with current automotive camera processors and image sensors.
  https://www.sec.gov/Archives/edgar/data/1556898/000095017025033305/ck0001556898-20241231.htm
- Aeluma, Inc. (ALMU) 3 hits, 10-K filed 2026-09-16
  > Silicon image sensors generally offer low-cost and high-volume manufacturing but have declining sensitivity at longer NIR wavelengths and an absorption cutoff near 1,100 nanometers.
  https://www.sec.gov/Archives/edgar/data/1828805/000121390026100584/ea0305364-10k_aeluma.htm
- GoPro, Inc. (GPRO) 3 hits, 10-K/A filed 2026-10-19
  > These solutions include GoPro’s custom designed system-on-chip, which allows our cameras to perform advanced image computation, unparalleled image quality and next-level image stabilization, new image silicon processors, image sensors and lenses, as well as the core algorithms that enable the systems to operate and provide optimal performance and features.
  https://www.sec.gov/Archives/edgar/data/1500435/000150043526000068/gpro-20251231.htm
- Himax Technologies, Inc. (HIMX) 3 hits, 20-F filed 2026-03-27
  > In March 2007, we established Himax Imaging, Inc., which develops and markets CMOS image sensors with an initial focus on camera applications used in cell phones and notebook computers.
  https://www.sec.gov/Archives/edgar/data/1342338/000110465926035507/himx-20251231x20f.htm
- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07
  > In addition, our products are well-suited for related markets that rely on semiconductor processes and require production-proven manufacturing capability, such as complementary metal-oxide-semiconductor image sensors (“CIS”) and micro-electromechanical systems (“MEMS”).
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm
- KULICKE & SOFFA INDUSTRIES INC (KLIC) 2 hits, 10-K filed 2025-11-20
  > Typical applications include complementary metal-oxide semiconductor (“CMOS”) image sensors, surface acoustical wave (“SAW”) filters and high brightness LEDs.
  https://www.sec.gov/Archives/edgar/data/56978/000005697825000081/klic-20251004.htm

Buyers (they say they purchase it): Alarm.com Holdings, Inc. (ALRM); AMBARELLA INC (AMBA); ARM HOLDINGS PLC /UK (ARM); ON SEMICONDUCTOR CORP (ON); Sony Group Corp (SNEJF, SONY); Hesai Group (HSAI, HSIGF)

## Ultra-precise air-bearing wafer stages and vibration isolation

Nanometre positioning at speed.

- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > asml-20251231 0000937966 2025 FY FALSE TRUE FALSE FALSE FALSE http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsNoncurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2025#PrepaidExpenseAndOtherAssetsNoncurrent ht...
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm

## Calibration wafers, defect standards and reference materials

Needed to qualify and expand inspection fleets.

- Sibanye Stillwater Ltd (SBSW, SBYSF) 7 hits, 20-F filed 2026-04-24
  > Analysis of the QA/QC samples consists of checks on the certified reference materials&#8217; expected values, and analysis of blank material.
  https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/sbsw-20251231.htm
- ArcelorMittal (AMSYF, ARCXF, MT) 6 hits, 20-F filed 2026-03-06
  > Field quality control processes and procedures will vary based on the specific nature of the drilling or sampling program, but will nominally include the use of duplicate samples, blank control samples and certified reference materials.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- Ferroglobe PLC (GSM) 6 hits, 20-F filed 2026-03-26
  > Our security awareness program commenced in 2023 to improve awareness through training, including training workshops, reference materials and phishing simulations campaigns, among others.
  https://www.sec.gov/Archives/edgar/data/1639877/000110465926034859/gsm-20251231x20f.htm
- INTERLINK ELECTRONICS INC (LINK) 6 hits, 10-K filed 2026-03-26
  > While we perform extensive engineering services for our customers and support them with reference materials and open-source designs, we cannot guarantee our customers’ success, and this remains a risk for our portfolio.
  https://www.sec.gov/Archives/edgar/data/828146/000110465926035244/link-20251231x10k.htm
- NATIONAL STEEL CO (SID) 6 hits, 20-F filed 2026-04-30
  > In terms of quality control and quality assurance practices, we regularly inspect analytical and sample preparation laboratories, and we use five certified reference materials, blanks and laboratories duplicates, which are all inserted at appropriate frequencies to the primary and secondary laboratories.
  https://www.sec.gov/Archives/edgar/data/1049659/000129281426002714/sidform20f_2025.htm
- TAKEDA PHARMACEUTICAL CO LTD (TAK, TKPHF) 6 hits, 20-F filed 2026-06-17
  > The time, the place, and the purpose thereof and certain other matters relating to the general meeting of shareholders, including the information contained in the reference materials, must be uploaded onto the website at least three weeks prior to the date set for the meeting, and notice of the URL of the website to be used and certain other matters relating to the meeting must be mailed to each shareholder having voting rights (or, in the case of a non-resident shareholder, to his or her standing proxy or mailing address in Japan) at least two weeks prior to the date set for such a meeting. T...
  https://www.sec.gov/Archives/edgar/data/1395064/000139506426000177/tak-20260331.htm
- RIO TINTO PLC (RIO, RTPPF) 5 hits, 20-F filed 2026-02-19
  > Geological logging consistency is secured via formal logging procedures and training, reference materials, application of geological code libraries and digital logging directly to the geological database.
  https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm
- Aura Minerals Inc. (AUGO) 4 hits, 20-F/A filed 2026-04-29
  > 160 Aura’s Quality Assurance and Quality Control (QA/QC) program included the systematic insertion of certified reference materials (CRMs), blank samples, and field duplicates.
  https://www.sec.gov/Archives/edgar/data/1468642/000117184326002783/f20fa_033126.htm
- BUENAVENTURA MINING CO INC (BVN) 4 hits, 20-F filed 2026-04-30
  > The control samples inserted in the preparation phase are coarse duplicates, fine duplicates, certified reference materials or standards, coarse blanks, and fine blanks, with the insertion distribution designed by the quality assurance/ quality control Supervisor in accordance with the protocols established for the project.
  https://www.sec.gov/Archives/edgar/data/1013131/000110465926053101/tmb-20251231x20f.htm
- NOKIA CORP (NOK, NOKBF) 4 hits, 20-F filed 2026-03-05
  > (4) Other fees include fees billed for Company establishments, liquidations, forensic accounting, data security, other consulting services and reference materials and services.
  https://www.sec.gov/Archives/edgar/data/924613/000162828026015034/nok-20251231.htm
- Piedmont Lithium Inc. (PLL, PLLTL) 4 hits, 10-K filed 2025-02-26
  > 103 8.3.3 Certified reference materials (standards) .........................................................................
  https://www.sec.gov/Archives/edgar/data/1728205/000172820525000047/ex962s-k1300authierlithi.htm
- Snow Lake Resources Ltd. (FNUC) 4 hits, 20-F/A filed 2024-05-31
  > It was noted that there was a fair amount of scatter for the Certified Reference Materials especially for OREAS 148 and 149.
  https://www.sec.gov/Archives/edgar/data/1769697/000109690624001272/litm-20230630.htm
- WATERS CORP /DE/ (WAT) 4 hits, 10-K filed 2026-02-23
  > The Company’s precision chemistry consumable products also include environmental and nutritional safety testing products, including Certified Reference Materials and Proficiency Testing products.
  https://www.sec.gov/Archives/edgar/data/1000697/000119312526062604/d778470d10k.htm
- ChromaDex Corp. (NAGE) 3 hits, 10-K filed 2025-03-04
  > Grace, for NRC and a limited number of third-party suppliers for the raw materials required to produce our products." In our pursuit of excellence, we believe that we have identified reliable sources and suppliers of ingredients, chemicals, phytochemicals, and reference materials.
  https://www.sec.gov/Archives/edgar/data/1386570/000162828025009774/cdxc-20241231.htm
- Coeur Mining, Inc. (CDE) 3 hits, 10-K filed 2026-02-18
  > cde-20251231 0000215466 FALSE 2025 FY 6 6 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#DebtCurrent http://fasb.org/us-gaap/2025#DebtCurrent http://www.coeur.com/20251231#LongTermDebtAndLeaseObligationNet http://www.coeur.com/20251231#LongTermDebtAndLeaseObligationNet iso4217:USD xbrli:shares iso...
  https://www.sec.gov/Archives/edgar/data/215466/000021546626000004/cde-20251231.htm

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

- Stevanato Group S.p.A. (STVN) 6 hits, 20-F filed 2026-03-04
  > 20-F false 0001849853 FY two years two years P5Y P3Y 0001849853 stvn:BiopharmaceuticalAndDiagnosticSolutionsMember 2025-01-01 2025-12-31 0001849853 stvn:PerformanceShareUnitsMember 2025-01-01 2025-12-31 0001849853 stvn:BancaMonteDeiPaschiMember 2025-12-31 0001849853 ifrs-full:ReserveOfCashFlowHedgesMember 2022-12-31 0001849853 ifrs-full:OtherPropertyPlantAndEquipmentMember ifrs-full:TopOfRangeMember stvn:HoldingSegmentMember 2025-01-01 2025-12-31 0001849853 ifrs-full:FinancialAssetsAtFairValueThroughProfitOrLossClassifiedAsHeldForTradingCategoryMember ifrs-full:Level1OfFairValueHierarchyMember...
  https://www.sec.gov/Archives/edgar/data/1849853/000119312526091540/stvn-20251231.htm
- Amphastar Pharmaceuticals, Inc. (AMPH) 5 hits, 10-K filed 2026-02-26
  > We have multiple injectable manufacturing facilities that include aseptic filling lines dedicated to the sterile production of injectable products.
  https://www.sec.gov/Archives/edgar/data/1297184/000129718426000009/amph-20251231x10k.htm
- MANNKIND CORP (MNKD) 4 hits, 10-K filed 2025-02-26
  > In addition, we are currently expanding production capacity with additional filling lines and other equipment in order to meet the demand for Tyvaso DPI projected by UT over the next several years.
  https://www.sec.gov/Archives/edgar/data/899460/000095017025027735/mnkd-20241231.htm
- Cizzle Brands Corp (CZZL) 2 hits, 40-F/A filed 2026-10-28
  > The Company has uncommitted capacity available at the Facility and the ability to add further filling lines there, which management believes positions the Manufacturing Business to compete for United States volumes in that format.
  https://www.sec.gov/Archives/edgar/data/2105038/000110465926119629/tm2628397d2_ex99-1.htm
- GSK plc (GLAXF, GSK) 2 hits, 20-F filed 2025-03-03
  > The first of three filling lines is already installed and operational .
  https://www.sec.gov/Archives/edgar/data/1131399/000113139925000007/gsk-20241231.htm
- LIFECORE BIOMEDICAL, INC. \DE\ (LFCR) 2 hits, 10-K filed 2025-08-07
  > We also operate semi-automated Restricted Access Barrier Systems (“RABS”) and fully automated aseptic filling lines with isolators.
  https://www.sec.gov/Archives/edgar/data/1005286/000100528625000108/lfcr-20250525.htm
- LakeShore Biopharma Co., Ltd. (LSB, LSBPW) 2 hits, 20-F filed 2025-07-31
  > Manufacturing machinery and equipment Our manufacturing facilities in Shenyang are equipped with machinery and equipment owned by it, including reactors, purifiers, automated media preparation station and lines, freeze-dryer, filling lines, probs and monitoring system, quality inspection and other equipment for different stages of our manufacturing process.
  https://www.sec.gov/Archives/edgar/data/1946399/000121390025069880/ea0248839-20f_lakeshore.htm
- CureVac N.V. (CVAC) 1 hits, 20-F filed 2024-04-25
  > Under his leadership, six isolator filling lines for insulins, oncology drugs and biologics were set up including one for a COVID-19 vaccine.
  https://www.sec.gov/Archives/edgar/data/1809122/000141057824000531/cvac-20231231x20f.htm
- Eastside Distilling, Inc. (BLNE) 1 hits, 10-K filed 2024-04-01
  > Craft C+P operates mobile filling lines and offers co-packing services with end-to-end production capabilities in Portland, Oregon.
  https://www.sec.gov/Archives/edgar/data/1534708/000149315224012410/form10-k.htm

## Ultra-precision motion: linear motors, air bearings, granite/ceramic stages and encoders

Sets placement accuracy and throughput of bonders

- Tungray Technologies Inc (TRSG) 9 hits, 20-F filed 2026-04-23
  > We also offer compatible control modules for our linear motors to maximize its performance and precision.
  https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm
- ALLIENT INC (ALNT) 2 hits, 10-K filed 2024-03-05
  > Airex combines its patented winding technology with robotic manufacturing to produce linear motors – ironless and iron core, rotary motors, voice coils, wound electromagnetic components and sub-components.
  https://www.sec.gov/Archives/edgar/data/46129/000155837024002487/alnt-20231231x10k.htm

Buyers (they say they purchase it): Hyliion Holdings Corp. (HYLN)

## Heated bond heads: AlN/SiC ceramic heaters, fast-cycle heat and cooling, tooling

Head flatness and temperature uniformity set bond yield

No suppliers found.


## Machine vision, alignment optics and lasers/cameras

Sub-micron alignment

- AXT INC (AXTI) 15 hits, 10-Q filed 2026-11-12
  > Semi-conducting GaAs substrates are used to create opto-electronic products, such as light emitting diodes (LEDs) that are used in a wide range of applications, including automotive lighting, horticulture, signage, display, sensors and machine vision.
  https://www.sec.gov/Archives/edgar/data/1051627/000143774926036542/axti20261101_10q.htm
- NOVANTA INC (NOVT, NOVTU) 14 hits, 10-K filed 2026-02-23
  > Imaging, Identification and RFID Solutions Camera-based machine vision products and solutions used for image analysis within medical devices and advanced industrial applications, RFID technologies via High-Frequency (HF) and Ultra-High Frequency (UHF) readers, writers and antennas for applications such as surgical part tracking and counterfeit detection, and embedded and handheld data collection products for barcode identification. Advanced Motion Control Solutions High-precision, customized subsystems and components, specializing in proprietary precision motion and advanced motion control sol...
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526064230/novt-20251231.htm
- MAGNA INTERNATIONAL INC (MGA) 12 hits, 40-F filed 2026-03-27
  https://www.sec.gov/Archives/edgar/data/749098/000119312526128771/d20215dex9911.pdf
- DUOS TECHNOLOGIES GROUP, INC. (DUOT) 11 hits, 10-Q filed 2026-11-16
  > It designed, developed, deployed and supported machine vision and artificial intelligence technologies for the inspection of moving railcars, principally the Railcar Inspection Portal, together with related technology systems and support services, and for much of the Company’s history represented the substantial majority of the Company’s operations, revenues and workforce.
  https://www.sec.gov/Archives/edgar/data/1396536/000107997326001535/duos_10q-093026.htm
- OMNIQ Corp. (OMQS) 11 hits, 10-Q filed 2026-11-24
  > (July 2021) We use patented and proprietary artificial intelligence (AI) technology to deliver machine vision image processing solutions including data collection, real-time surveillance and monitoring for supply chain management, homeland security, public safety, traffic & parking management, and access control applications.
  https://www.sec.gov/Archives/edgar/data/278165/000149315226053964/form10-q.htm
- Lumentum Holdings Inc. (LITE) 10 hits, 10-Q filed 2025-11-05
  > Additionally, we expect 3D-enabled machine vision solutions to expand significantly in industrial applications in the coming years.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828025049073/lite-20250927.htm
- RICHTECH ROBOTICS INC. (RR) 10 hits, 10-K/A filed 2025-03-04
  > Secondary sensors such as RGBD cameras that detect color and depth of images, ultrasonic proximity sensors, and standard AI machine vision that can recognize objects are used in sync to create an in-depth understanding of the robot’s environment.
  https://www.sec.gov/Archives/edgar/data/1963685/000121390025019499/ea0232237-10ka2_richtech.htm
- Tungray Technologies Inc (TRSG) 9 hits, 20-F filed 2026-04-23
  > Our automatic induction welding units are equipped with patented machine vision technologies (2019SR0205465 and 2019SR0208252) to recognize and track metal tubes endings, before sending welding commands to the actuators for welding tip movements and subsequent induction welding.
  https://www.sec.gov/Archives/edgar/data/1943444/000109690626000600/trsg-20251231_20f.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 8 hits, 10-K filed 2026-09-11
  > LightPath products are incorporated into a variety of applications by customers in many industries, including defense products, border security, perimeter security, night vision systems, medical devices, laser aided industrial tools, automotive safety applications, telecommunications, machine vision and sensors, among others.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- CNH Industrial N.V. (CNH) 6 hits, 10-K filed 2026-02-26
  > In 2023, we acquired Augmenta Holding SAS ("Augmenta"), a machine vision company that automates and optimizes farming operations using real-time, multi-spectral sensors and agronomic insights.
  https://www.sec.gov/Archives/edgar/data/1567094/000156709426000006/cnhi-20251231.htm
- NXP Semiconductors N.V. (NXPI) 6 hits, 10-K filed 2026-02-19
  > Our i.MX 8 family is a feature and performance scalable multi-core platform that includes single, dual and quad-core families based on the Arm Cortex architecture for advanced graphics, imaging, machine vision, audio, voice, video, and safety-critical applications.
  https://www.sec.gov/Archives/edgar/data/1413447/000141344726000008/nxpi-20251231.htm
- Optex Systems Holdings Inc (OPXS) 6 hits, 10-K filed 2025-12-17
  > There are a wide variety of products in the medical, machine vision, automotive and outdoor recreation fields that can benefit from our capabilities.
  https://www.sec.gov/Archives/edgar/data/1397016/000149315225028071/form10-k.htm
- Orthofix Medical Inc. (OFIX) 6 hits, 10-K filed 2026-02-24
  > 7 Enabling Technologies Within Enabling Technologies, we design, develop, and market a portfolio of navigation technologies including tracked surgical tools, intelligent software and imaging equipment based on machine vision and optical innovations.
  https://www.sec.gov/Archives/edgar/data/884624/000119312526065189/ofix-20251231.htm
- TELEDYNE TECHNOLOGIES INC (TDY) 6 hits, 10-K filed 2026-02-20
  > Through this segment, we provide visible spectrum sensors and digital cameras for industrial machine vision and automated quality control, as well as for medical, research and scientific applications.
  https://www.sec.gov/Archives/edgar/data/1094285/000109428526000017/tdy-20251228.htm
- ZEBRA TECHNOLOGIES CORP (ZBRA) 6 hits, 10-K filed 2026-02-12
  > We also provide 4 Table of Contents machine vision and self-serve touchscreen solutions; a full range of services, including maintenance, technical support, repair, managed and professional services; as well as cloud-based software subscriptions.
  https://www.sec.gov/Archives/edgar/data/877212/000162828026007668/zbra-20251231.htm

Buyers (they say they purchase it): COGNEX CORP (CGNX); LATTICE SEMICONDUCTOR CORP (LSCC); Evolution Metals & Technologies Corp. (EMAT); MicroCloud Hologram Inc. (HOLO, HOLOW); ON SEMICONDUCTOR CORP (ON); VISTEON CORP (VC); AMBARELLA INC (AMBA); Ainos, Inc. (AIMD, AIMDW)

## Hybrid-bond surface prep: CMP planarization, plasma activation, wafer metrology

Required before a hybrid bonder can work

- ASML HOLDING NV (ASML, ASMLF) 6 hits, 20-F filed 2026-02-25
  > Our suite of optical and e-beam wafer metrology and inspection products measure features on the wafers to assess pattern quality which helps control the process window and maximize lithography performance.
  https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm
- CAMTEK LTD (CAMT) 6 hits, 20-F filed 2026-03-19
  > MicroProf® AP The FRT MicroProf® AP is a fully automated wafer metrology tool for a wide range of applications at different 3D packaging process steps, e.g.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891326001561/zk2634678.htm
- NOVA LTD. (NVMI) 2 hits, 20-F filed 2026-02-17
  > In January 2025, we acquired Sentronics Metrology GmbH, a privately held company with headquarters in Mannheim, Germany which is a global provider of wafer metrology tools for the backend semiconductor fabrication.
  https://www.sec.gov/Archives/edgar/data/1109345/000117891326000504/zk2634307.htm

## Fluxless oxide-removal modules (formic acid vapor, plasma) and cleanroom enclosures

Needed for fluxless TCB

- TOMI Environmental Solutions, Inc. (TOMZ) 2 hits, 10-K filed 2026-03-31
  > Launched in the second half of 2024, the SIS achieved its first commercial installation in Q2 2025 at a leading CDMO and has since been adopted across pharmaceutical isolators, biosafety cabinets, and OEM cleanroom enclosures.
  https://www.sec.gov/Archives/edgar/data/314227/000165495426003091/tomz_10k.htm

## Ultra-fine spherical fused silica (and alumina) filler for underfill and EMC

Filler is 60-90% of mass; controls CTE, thermal conductivity and flow; low-alpha purity required.

No suppliers found.


## Electronic-grade epoxy resins, phenolic/anhydride hardeners and catalysts

Base polymer chemistry of all underfill and mold compounds.

- OLIN Corp (OLN) 15 hits, 10-Q filed 2026-10-30
  > The Epoxy segment produces and sells a full range of epoxy materials and precursors, including aromatics (acetone and phenol), allyl chloride, epichlorohydrin, liquid epoxy resins, solid epoxy resins and formulated solutions products such as converted epoxy resins and additives.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm
- WESTLAKE CORP (WLK) 12 hits, 10-K filed 2026-02-26
  > We are a leading supplier of liquid and solid epoxy resins that are used in a wide variety of industrial coating applications.
  https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm
- Huntsman CORP (HUN) 6 hits, 10-K filed 2026-02-18
  > 8 Table of Contents Raw Materials The principal raw materials we purchase for the manufacture of basic and advanced epoxy resins are epichlorohydrin, bisphenol A, MDA, phenol and aminophenols.
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- RPM INTERNATIONAL INC/DE/ (RPM) 6 hits, 10-K filed 2026-07-22
  > 10-K 0000110621 false FY http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#RestructuringCharges one year http://fasb.org/us-gaap/2025#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#UnderfundedPlanMember http://fasb.org/us-gaap/2025#SellingG...
  https://www.sec.gov/Archives/edgar/data/110621/000119312526312142/rpm-20260531.htm
- Sacks Parente Golf, Inc. (NWTG) 6 hits, 10-K filed 2026-03-31
  > The materials and components that we use, and that are used by our suppliers, involve raw materials, including aluminum, magnesium, stainless steel, carbon steel, synthetic rubbers, thermoplastics, and carbon fiber for the manufacturing of our golf shafts, titanium alloys, and epoxy resins and other materials for the assembly of our golf equipment, can experience significant price fluctuations or shortages.
  https://www.sec.gov/Archives/edgar/data/1934245/000149315226014164/form10-k.htm
- AdvanSix Inc. (ASIX) 3 hits, 10-K filed 2026-02-20
  > Major end-uses for acetone are methyl methacrylate, polycarbonate, epoxy resins, ketones and solvents used widely in automotive and construction, as well as agrochemicals.
  https://www.sec.gov/Archives/edgar/data/1673985/000167398526000008/asix-20251231.htm

## Precision film coating, dispersion/milling and molding equipment for NCF and compression molding

Needed to scale film and compression-molding capacity.

- SONO TEK CORP (SOTK) 9 hits, 10-Q filed 2026-10-14
  > We are the world leader in the design and manufacture of ultrasonic coating systems for applying precise, thin film coatings to add functional properties, protect or strengthen surfaces on parts and components for the microelectronics/electronics, alternative energy, medical, industrial and emerging research & development and other markets.
  https://www.sec.gov/Archives/edgar/data/806172/000117152026000305/eps12281_sotk.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11
  > Thin film coatings are designed to reduce losses and protect the optical material, which are a key part of any optical system.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- SYNTEC OPTICS HOLDINGS, INC. (OPTX, OPTXW) 6 hits, 10-K filed 2026-03-31
  > Thin film coating laboratory and glass molding technique was developed from grounds up organically to further support the optical element performances.
  https://www.sec.gov/Archives/edgar/data/1866816/000149315226014180/form10-k.htm
- Ultra Clean Holdings, Inc. (UCTT) 4 hits, 10-K filed 2025-02-25
  > Scholhamer worked for Applied Films Corporation as COO/CTO and Vice President of Operations, Engineering and Research Development in the company’s German office from September 2002 to July 2006 and as Vice President of Thin Film Coating Division and Thin Film Equipment Division in the company’s Colorado office from July 2000 to September 2002.
  https://www.sec.gov/Archives/edgar/data/1275014/000162828025007865/uctt-20241227.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16
  > We use advanced engineered materials growth technologies and proprietary high-precision fabrication, microassembly, optical thin-film coating, and electronic integration to manufacture complex optoelectronic devices and modules.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28
  > Manufacturing capabilities include super-precision optical surfacing, precision diamond turning, the ability to handle large substrates, proprietary optical contacting processes, thin film coatings, and high resolution in-process metrology.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm
- SCI Engineered Materials, Inc. (SCIA) 2 hits, 10-K filed 2026-02-17
  > We intend to continue to develop innovative materials and integrate those advances to thin film coating applications within the industry.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm
- Semilux International Ltd. (SELX) 2 hits, 20-F filed 2025-11-10
  > Wang served as a technical consultant to Calin Technology (Taiwan Stock Exchange: 4976), a provider of optical lenses, on optical thin-film coating technology.
  https://www.sec.gov/Archives/edgar/data/1990950/000121390025108334/ea0262667-20f_semilux.htm
- BGM Group Ltd. (BGM) 1 hits, 20-F filed 2026-07-21
  > Gansu QLS independently researched and developed Gan Di Xin using their patented purification, thin-film coating and inclusion technology (the “3-in-1 technology”, Patent Number ZL 200410030776.4, issued on October 25, 2006).
  https://www.sec.gov/Archives/edgar/data/1779578/000110465926085247/bgm-20250930x20f.htm

Buyers (they say they purchase it): EASTMAN KODAK CO (KODK); Forge Nano Holdings, Inc. (NANO, NANOW)

## Temporary bonding adhesives, release layers and glass/silicon carriers

Glue and carrier hold the 30 micron wafer during grinding and must release cleanly by laser or heat; co-qualified with the tool.

- AVIENT CORP (AVNT) 3 hits, 10-K filed 2025-02-18
  > Vice President, Aerospace of Cytec Engineered Materials (a producer of specialty bonding adhesives and composite materials) from November 2009 to February 2016.
  https://www.sec.gov/Archives/edgar/data/1122976/000112297625000008/avnt-20241231.htm

## Diamond grinding wheels, dicing blades, back-grind and dicing tapes (DAF)

Consumables set thinning quality and chipping and recur with every wafer.

No suppliers found.


## TSV deep-silicon etch and copper plating/liner/CMP tools

TSV fill and RDL copper plating require specialised etch and plating tools.

- LAM RESEARCH CORP (LRCX) 3 hits, 10-K filed 2026-08-07
  https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm

Buyers (they say they purchase it): Bionano Genomics, Inc. (BNGO)

## TSV copper electroplating chemistry and precursors

Void-free fill of high-aspect-ratio vias depends on additives.

No suppliers found.


## UV/IR laser sources and precision spindles/air-bearing stages used in laser debond and grinders

Laser debond and laser saws need industrial lasers; grinders need air-bearing spindles (largely in-house at Disco, hypothesis).

- Nuburu, Inc. (BURU, BURUW) 14 hits, 10-Q filed 2026-11-23
  > Lyocon Acquisition On January 15, 2026 (the “Lyocon Closing Date”), the Company consummated the acquisition of all of the ownership interests in Lyocon, an Italian laser-engineering and photonics company specializing in advanced laser sources, precision optical systems and customized laser platforms (the “Lyocon Acquisition”).
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- NOVANTA INC (NOVT, NOVTU) 8 hits, 10-Q filed 2026-11-09
  > Automation Enabling Technologies The Automation Enabling Technologies segment designs, manufactures and markets laser beam steering and scanning solutions, laser sources, robotic and precision motion, robotic end-of-arm tooling, and bearing spindles to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526453802/novt-20261002.htm
- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- APPLIED ENERGETICS, INC. (AERG, AERGP) 5 hits, 10-Q filed 2024-11-14
  > Harrison is an experienced professional in the area of laser sources including design, manufacturing, program management and business development, with an emphasis on semiconductor and solid-state lasers.
  https://www.sec.gov/Archives/edgar/data/879911/000121390024097856/ea0219100-10q_applied.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14
  > Our products include CW lasers for microscopy, advanced ultrafast-pulsed laser sources, and high-energy pulsed excimer gas lasers.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23
  > Systems In addition to selling laser sources, we also offer a range of integrated and custom-developed laser systems designed to meet specific customer manufacturing requirements.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Innoviz Technologies Ltd. (INVZ) 2 hits, 20-F filed 2026-03-04
  > While ~1550nm systems can send stronger light pulses within eye-safety limits, they generally require more expensive laser sources and indium gallium arsenide (“InGaAs”) detectors (as silicon detectors cannot efficiently detect ~1550nm light), consume more electrical power, generate more heat, and result in larger form factors.
  https://www.sec.gov/Archives/edgar/data/1835654/000117891326000724/zk2634434.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28
  > Our tunable laser sources allow us to write holographic gratings efficiently and with great flexibility while avoiding compromises on the optical function.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): POET TECHNOLOGIES INC. (POET)

## i-line/KrF steppers and scanners with large-field stitching for interposer wiring

Interposers exceed one reticle field, so exposure must be stitched across fields; this needs mature-node litho tools.

No suppliers found.


## Polyimide/PBO and low-k dielectric films for RDL

Insulate fine copper RDL lines.

No suppliers found.


## Glass-melting furnaces and platinum-rhodium fibre-drawing bushings

Glass is melted and drawn through hundreds of tiny platinum-alloy nozzles to form filaments; bushing and furnace know-how limit yield and ramp speed.

- O-I Glass, Inc. /DE/ (OI) 4 hits, 10-K filed 2026-02-12
  > Factory machinery and equipment is depreciated over periods ranging from 5 to 25 years with the majority of such assets (principally glass-melting furnaces and forming machines) depreciated over 7 to 15 years .
  https://www.sec.gov/Archives/edgar/data/812074/000110465926014319/oi-20251231x10k.htm

## Air-jet and rapier looms for ultra-thin glass cloth, with heat-cleaning and finishing lines

Weaving 10-30 micron cloth without defects needs specialized looms; Nittobo outsources to Nan Ya and Chien Jung because loom and skilled capacity is short.

- Novelis Inc. (no ticker) 11 hits, 10-Q filed 2026-11-05
  > nvl-20260930 0001304280 FALSE 2027 Q2 03/31 adopted adopted terminated terminated xbrli:shares iso4217:USD nvl:country nvl:segement nvl:plant iso4217:USD xbrli:shares xbrli:pure iso4217:INR iso4217:CNY iso4217:EUR iso4217:CHF utr:kt utr:MMBTU utr:Boe nvl:gallon nvl:metric_tons 0001304280 2026-04-01 2026-09-30 0001304280 2026-11-04 0001304280 2026-07-01 2026-09-30 0001304280 2025-07-01 2025-09-30 0001304280 2025-04-01 2025-09-30 0001304280 2026-09-30 0001304280 2026-03-31 0001304280 us-gaap:NonrelatedPartyMember 2026-09-30 0001304280 us-gaap:NonrelatedPartyMember 2026-03-31 0001304280 us-gaap:R...
  https://www.sec.gov/Archives/edgar/data/1304280/000130428026000042/nvl-20260930.htm
- TENARIS SA (TNRSF, TS) 6 hits, 20-F filed 2026-03-31
  > It includes: a plant comprising two welding lines producing 2 3 ⁄ 8 to 5 1 ⁄ 2 inches API products with two finishing lines and two heat treatment lines; a plant comprising of a welding line producing 6 to 16 inches API products and a finishing line; and a coating facility for coating sizes up to 16 inches.
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- Ternium S.A. (TX) 6 hits, 20-F filed 2026-03-31
  > The project includes a push-pull pickling line and new finishing lines, already in operation, and a hot-dip galvanizing line and a cold-rolling mill, which recently began operations and are ramping up production.
  https://www.sec.gov/Archives/edgar/data/1342874/000134287426000020/tx-20251231.htm
- ArcelorMittal (AMSYF, ARCXF, MT) 4 hits, 20-F filed 2026-03-06
  > mt-20251231 0001243429 2025 FY FALSE P10Y P10Y P6M no no P5Y P3Y P3Y P3Y P3Y P3Y P3Y P3Y P3Y P3Y P3Y P3Y P3Y 0.66 0.66 1.33 1.33 P3Y 0.20 0.10 0.0666 xbrli:shares iso4217:USD iso4217:USD xbrli:shares iso4217:EUR mt:tonne mt:eAF utr:GW utr:T mt:project mt:shipment utr:km xbrli:pure utr:t mt:plant mt:acquistion mt:facility mt:service_center mt:plant_system mt:joint_venture utr:MWd iso4217:EUR xbrli:shares mt:board_member mt:segment mt:uSDPerTonne iso4217:EUR utr:t mt:basis_point mt:cash_generating_unit mt:extension_option iso4217:JPY iso4217:ZAR mt:Loan iso4217:INR mt:employee mt:performance_mea...
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- UNITED STATES STEEL CORP (X) 4 hits, 10-K filed 2025-01-31
  > Our steel production depends on the operation of critical structures and pieces of equipment, such as blast furnaces, electric arc furnaces, steel shops, casters, hot strip mills and various structures and operations, including information technology systems, that support them, as well as finishing lines at our facilities and certain of our joint ventures.
  https://www.sec.gov/Archives/edgar/data/1163302/000116330225000018/x-20241231.htm
- STEEL DYNAMICS INC (STLD) 3 hits, 10-K filed 2026-02-27
  > Our product offerings will be supported by various value-added finishing lines that are being commissioned, including two CASH (Continuous Annealing Solutions Heat Treating) lines, a can end and tab coating line, and downstream processing and packaging lines.
  https://www.sec.gov/Archives/edgar/data/1022671/000110465926021395/stld-20251231x10k.htm
- USA Rare Earth, Inc. (USAR) 1 hits, 10-Q filed 2025-11-06
  > usar-20250930 2025 0001970622 --12-31 Q3 false P20D P30D P20D P30D 0.3333 one one xbrli:shares iso4217:USD xbrli:pure iso4217:USD xbrli:shares usar:tranche usar:segment 0001970622 2025-01-01 2025-09-30 0001970622 usar:CommonStockParValue00001PerShareMember 2025-01-01 2025-09-30 0001970622 usar:WarrantsEachWholeWarrantExercisableForOneShareOfCommonStockEachAtAnExercisePriceOf1150PerShareMember 2025-01-01 2025-09-30 0001970622 2025-10-31 0001970622 2025-09-30 0001970622 2024-12-31 0001970622 usar:SeriesACumulativeConvertiblePreferredStockSubjectToPossibleRedemptionMember 2025-09-30 0001970622 us...
  https://www.sec.gov/Archives/edgar/data/1970622/000197062225000074/usar-20250930.htm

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

- RPM INTERNATIONAL INC/DE/ (RPM) 6 hits, 10-K filed 2026-07-22
  > 10-K 0000110621 false FY http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#AccountsPayableCurrent http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2025#RestructuringCharges one year http://fasb.org/us-gaap/2025#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#UnderfundedPlanMember http://fasb.org/us-gaap/2025#SellingG...
  https://www.sec.gov/Archives/edgar/data/110621/000119312526312142/rpm-20260531.htm

## Precision roll-to-roll coating, drying and lamination lines for dry film

Needed to build any new film capacity; clean-coating lines are slow to build and tune.

- SCI Engineered Materials, Inc. (SCIA) 6 hits, 10-K filed 2026-02-17
  > SCI is also involved in supplying target materials to the roll-to-roll coating industry.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm

Buyers (they say they purchase it): EASTMAN KODAK CO (KODK)

## Precision servo motors, drives, linear stages and motion controllers (Japan)

Every laser drill, laminator and imaging stage needs sub-micron positioning; shortage here gates all tool output.

- REGAL REXNORD CORP (RRX) 6 hits, 10-K filed 2026-02-20
  > Revenue Recognition The Company recognizes revenue from the sale of premium-efficiency electric motors and air moving subsystems, highly engineered industrial power transmission components and subsystems, and a portfolio of discrete automation products that include controls, actuators, drives, and high-precision servo motors.
  https://www.sec.gov/Archives/edgar/data/82811/000008281126000054/rbc-20251231.htm

## CO2/UV laser sources, galvo scanners and UV LED/lamp exposure light sources

Core energy source for via drilling and direct imaging.

- Nuburu, Inc. (BURU, BURUW) 14 hits, 10-Q filed 2026-11-23
  > Lyocon Acquisition On January 15, 2026 (the “Lyocon Closing Date”), the Company consummated the acquisition of all of the ownership interests in Lyocon, an Italian laser-engineering and photonics company specializing in advanced laser sources, precision optical systems and customized laser platforms (the “Lyocon Acquisition”).
  https://www.sec.gov/Archives/edgar/data/1814215/000119312526472658/buru-20260930.htm
- NOVANTA INC (NOVT, NOVTU) 8 hits, 10-Q filed 2026-11-09
  > Automation Enabling Technologies The Automation Enabling Technologies segment designs, manufactures and markets laser beam steering and scanning solutions, laser sources, robotic and precision motion, robotic end-of-arm tooling, and bearing spindles to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000119312526453802/novt-20261002.htm
- Lumentum Holdings Inc. (LITE) 6 hits, 10-K filed 2026-08-17
  > Beyond standard offerings, we deliver customized solutions tailored to specific customer needs, such as high-power laser sources, compact laser arrays, and advanced packaging schemes enabling co-packaged optics and integrated photonics assemblies.
  https://www.sec.gov/Archives/edgar/data/1633978/000162828026057358/lite-20260627.htm
- APPLIED ENERGETICS, INC. (AERG, AERGP) 5 hits, 10-Q filed 2024-11-14
  > Harrison is an experienced professional in the area of laser sources including design, manufacturing, program management and business development, with an emphasis on semiconductor and solid-state lasers.
  https://www.sec.gov/Archives/edgar/data/879911/000121390024097856/ea0219100-10q_applied.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14
  > Our products include CW lasers for microscopy, advanced ultrafast-pulsed laser sources, and high-energy pulsed excimer gas lasers.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23
  > Systems In addition to selling laser sources, we also offer a range of integrated and custom-developed laser systems designed to meet specific customer manufacturing requirements.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- Innoviz Technologies Ltd. (INVZ) 2 hits, 20-F filed 2026-03-04
  > While ~1550nm systems can send stronger light pulses within eye-safety limits, they generally require more expensive laser sources and indium gallium arsenide (“InGaAs”) detectors (as silicon detectors cannot efficiently detect ~1550nm light), consume more electrical power, generate more heat, and result in larger form factors.
  https://www.sec.gov/Archives/edgar/data/1835654/000117891326000724/zk2634434.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28
  > Our tunable laser sources allow us to write holographic gratings efficiently and with great flexibility while avoiding compromises on the optical function.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

Buyers (they say they purchase it): POET TECHNOLOGIES INC. (POET)

## Plating, desmear and etch chemistry and plating-line tanks/rectifiers

Copper fill quality sets yield on microvias.

- Element Solutions Inc (ESI) 24 hits, 10-Q filed 2026-10-22
  > Our high-performance functional coatings improve resistance to wear and tear, such as chrome plating of shock absorbers for cars, or provide corrosion resistance for appliance parts.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000073/esi-20260930.htm
- Main Street Capital CORP (MAIN) 24 hits, 10-Q filed 2026-11-06
  > main-20260930 0001396440 12-31 2026 Q3 false one one P5Y P3Y P3Y P5Y xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure main:company main:investment main:segment main:entity main:investmentManager main:lender main:plan 0001396440 2026-01-01 2026-09-30 0001396440 2026-11-05 0001396440 us-gaap:InvestmentAffiliatedIssuerControlledMember 2026-09-30 0001396440 us-gaap:InvestmentAffiliatedIssuerControlledMember 2025-12-31 0001396440 us-gaap:InvestmentAffiliatedIssuerNoncontrolledMember 2026-09-30 0001396440 us-gaap:InvestmentAffiliatedIssuerNoncontrolledMember 2025-12-31 0001396440 us-gaap...
  https://www.sec.gov/Archives/edgar/data/1396440/000139644026000159/main-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27
  > Once qualified and in production, defective packages primarily result from one or more of the following: • contaminants in the manufacturing environment; • human error; • equipment malfunction; • changing processes to address environmental requirements; • defective raw materials; or • defective plating services.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- QUAKER CHEMICAL CORP (KWR) 16 hits, 10-Q filed 2026-10-29
  > Dipsol is headquartered in Japan and is a leading supplier of surface treatment and plating solutions and services primarily for the automotive and other industrial applications end markets.
  https://www.sec.gov/Archives/edgar/data/81362/000162828026068284/kwr-20260930.htm
- TTM TECHNOLOGIES INC (TTMI) 14 hits, 10-K filed 2026-02-17
  > Through plating and etching processes, we selectively add and remove conductive materials to form horizontal layers of thin circuitry, which are separated by electrical insulating material.
  https://www.sec.gov/Archives/edgar/data/1116942/000119312526051976/ttmi-20251229.htm
- ACM Research, Inc. (ACMR) 12 hits, 10-Q filed 2026-11-06
  > acmr-20260930 0001680062 2026 False --12-31 Q3 274 361 xbrli:shares iso4217:USD iso4217:USD xbrli:shares xbrli:pure iso4217:CNY xbrli:shares acmr:class utr:sqm iso4217:CNY acmr:installment acmr:vote acmr:legalProceeding acmr:segment 0001680062 2026-01-01 2026-09-30 0001680062 us-gaap:CommonClassAMember 2026-11-02 0001680062 us-gaap:CommonClassBMember 2026-11-02 0001680062 2026-09-30 0001680062 2025-12-31 0001680062 us-gaap:NonrelatedPartyMember 2026-09-30 0001680062 us-gaap:NonrelatedPartyMember 2025-12-31 0001680062 us-gaap:RelatedPartyMember 2026-09-30 0001680062 us-gaap:RelatedPartyMember 2...
  https://www.sec.gov/Archives/edgar/data/1680062/000162828026071670/acmr-20260930.htm
- DIODES INC /DEL/ (DIOD) 11 hits, 10-K filed 2026-02-10
  > In addition, our subsidiaries in China lease their manufacturing facilities in Shanghai from, and subcontract a portion of our manufacturing process (metal plating and environmental services) to, Keylink.
  https://www.sec.gov/Archives/edgar/data/29002/000119312526044918/diod-20251231.htm
- VIRCO MFG CORPORATION (VIRC) 9 hits, 10-Q filed 2026-09-04
  > EX-10.1 2 virc-20260731xex101ngxpncx.htm EX-10.1 Document Exhibit 10.1 AMENDMENT NO. 8 TO AMENDED AND RESTATED REVOLVING CREDIT AND SECURITY AGREEMENT This AMENDMENT NO. 8 TO AMENDED AND RESTATED REVOLVING CREDIT AND SECURITY AGREEMENT (this “ Amendment ”) is entered into as of September 3, 2026 by and among VIRCO MFG. CORPORATION , a Delaware corporation (“ VMC ”), VIRCO INC. , a Delaware corporation (“ Virco ”, and together with VMC, “ Borrowers ” and, each individually, a “ Borrower ”), the financial institutions from time to time party to the Credit Agreement (as defined below) as lenders...
  https://www.sec.gov/Archives/edgar/data/751365/000162828026060657/virc-20260731xex101ngxpncx.htm
- NN INC (NNBR) 8 hits, 10-K filed 2026-03-04
  > nnbr-20251231 0000918541 12/31 2025 FY False http://fasb.org/us-gaap/2024#CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization http://fasb.org/us-gaap/2024#CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization http://fasb.org/us-gaap/2024#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2024#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesNoncurrent http://fasb.org/u...
  https://www.sec.gov/Archives/edgar/data/918541/000091854126000006/nnbr-20251231.htm
- Sibanye Stillwater Ltd (SBSW, SBYSF) 8 hits, 20-F filed 2026-04-24
  > The balance of the nickel product was sold to catalyst producers and plating product distributors.
  https://www.sec.gov/Archives/edgar/data/1786909/000162828026026991/sbsw-20251231.htm
- Chemours Co (CC) 7 hits, 10-Q filed 2026-11-05
  > In May 2025, the Utilities Board of the City of Foley, Alabama d/b/a Riviera Utilities (“Riviera”) sued the Company, Corteva, DuPont, EID, 3M, Daikin and Vulcan in Alabama state court alleging that the defendants permitted PFAS contaminated waste streams from metal plating and other manufacturing in the area to discharge into plaintiffs’ water supply.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- BHP Group Ltd (BHP, BHPLF) 6 hits, 20-F filed 2026-08-18
  > Electrowinning/electrowon An electrochemical process in which metal is recovered by dissolving a metal within an electrolyte and plating it onto an electrode.
  https://www.sec.gov/Archives/edgar/data/811809/000119312526354647/bhp-20260630.htm
- CCSC Technology International Holdings Ltd (CCTG) 6 hits, 20-F filed 2026-07-17
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 20-F ☐ REGISTRATION STATEMENT PURSUANT TO SECTION 12(b) OR (g) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended March 31 , 2026 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☐ SHELL COMPANY REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 Date of event requiring this shell company report For the transition period from to Commission fil...
  https://www.sec.gov/Archives/edgar/data/1931717/000121390026079169/ea0297385-20f_ccsctech.htm
- FORMFACTOR INC (FORM) 6 hits, 10-K filed 2026-02-20
  > The manufacturing process includes a complex interconnection system-level design process; a front-end process, which may include wire bonding, photolithography, plating and metallurgical processes, dry and electro-deposition, and pick and place assembly; and a back-end process, which includes general assembly and test.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939926000009/form-20251227.htm
- HAWKINS INC (HWKN) 6 hits, 10-K filed 2026-05-13
  > Our Industrial Solutions Group specializes in providing industrial chemicals, products and services to industries such as industrial manufacturing, chemical processing, electronics, energy, plating, and surface finishing.
  https://www.sec.gov/Archives/edgar/data/46250/000004625026000018/hwkn-20260329.htm

Buyers (they say they purchase it): Aqua Metals, Inc. (AQMS); BAIYU Holdings, Inc. (BYU); AMERICAN BATTERY TECHNOLOGY Co (ABAT); First Watch Restaurant Group, Inc. (FWRG); QuantumScape Corp (QS); MASTERBEEF GROUP (MB); THC Therapeutics, Inc. (no ticker); CCH Holdings Ltd (CCHH, FDVS)

## Picometre-class interferometers and surface metrology

Cannot polish what cannot be measured; paces mirror throughput.

- CAMTEK LTD (CAMT) 4 hits, 20-F filed 2025-03-19
  > Developed technology acquired primarily consists of existing technology related to hybrid 3D surface metrology measurement equipment.
  https://www.sec.gov/Archives/edgar/data/1109138/000117891325000945/zk2532834.htm
- FORMFACTOR INC (FORM) 2 hits, 10-K filed 2024-02-23
  > Until the sale of FRT in November 2023, we offered surface metrology systems for various applications including the development, production and quality control of semiconductor products.
  https://www.sec.gov/Archives/edgar/data/1039399/000103939924000007/form-20231230.htm

## Ion beam figuring and multilayer deposition systems for mirrors

Final figure correction and Mo/Si coating of mirrors.

- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04
  > Our proven ion beam, laser annealing, lithography, MOCVD, and single wafer wet processing technologies play an integral role in the fabrication and packaging of advanced semiconductor devices.
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- AXCELIS TECHNOLOGIES INC (ACLS) 6 hits, 10-K filed 2026-02-26
  > Each implant step is characterized by four key parameters: dopant type, dose (amount of dopant), energy (depth into the silicon) and tilt/twist (angle of wafer relative to the ion beam).
  https://www.sec.gov/Archives/edgar/data/1113232/000110465926020461/acls-20251231x10k.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2025-02-20
  > Veeco is a developer and manufacturer of MOCVD, molecular beam epitaxy, ion beam and other advanced semiconductor processes equipment.
  https://www.sec.gov/Archives/edgar/data/1111928/000111192825000023/ipgp-20241231.htm

## High-power pulsed CO2 drive laser and amplifier chain

Delivers the energy that turns tin droplets into EUV-emitting plasma.

- IPG PHOTONICS CORP (IPGP) 7 hits, 10-K filed 2026-02-23
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm

## EUV collector: multilayer-coated large ellipsoidal mirror

Gathers EUV light from the plasma; its reflectivity and lifetime set usable power and uptime.

No suppliers found.


## CO2 laser optics: diamond/ZnSe windows, mirrors, lenses

Transmit and steer tens of kW of 10.6 micron laser light into the vessel.

- RICHARDSON ELECTRONICS, LTD. (RELL) 15 hits, 10-Q filed 2026-10-08
  > PMT focuses on various applications including broadcast transmission, CO2 laser cutting, diagnostic imaging, dielectric and induction heating, high energy transfer, high voltage switching, plasma, power conversion, radar and radiation oncology.
  https://www.sec.gov/Archives/edgar/data/355948/000035594826000019/rell-20260829.htm
- Apyx Medical Corp (APYX) 6 hits, 10-K filed 2026-03-10
  > The helium-based plasma generated from these devices has been shown to provide increased precision and control and cause less thermal damage to tissue than CO2 laser, argon plasma and RF energy products currently available on the market.
  https://www.sec.gov/Archives/edgar/data/719135/000143774926007471/apyx20251231_10k.htm
- Mayville Engineering Company, Inc. (MEC) 6 hits, 10-K filed 2026-03-04
  > ● Laser Cutting ¾ Our programmable fiber and CO2 laser cutting capabilities eliminate expensive hard tooling.
  https://www.sec.gov/Archives/edgar/data/1766368/000110465926023496/tmb-20251231x10k.htm
- NOVANTA INC (NOVT, NOVTU) 5 hits, 10-Q filed 2024-11-05
  > NOTES TO CONSOLIDATED FINANCIAL STATEMENTS AS OF SEPTEMBER 27, 2024 (Unaudited) Precision Medicine and Manufacturing The Precision Medicine and Manufacturing segment designs, manufactures and markets photonics-based solutions, including laser scanning, laser beam delivery, CO2 laser, solid state laser, ultrafast laser, and optical light engine products to customers worldwide.
  https://www.sec.gov/Archives/edgar/data/1076930/000095017024121113/novt-20240927.htm
- Edible Garden AG Inc (EDBL, EDBLW) 3 hits, 10-K filed 2026-03-31
  > The CO2 laser perforation creates well-defined holes which allow for a controllable and consistent environment in the bag, while other typical bagged herbs are perforated with a cold needle, which produce inconsistent holes and, therefore, an uncontrollable atmosphere.
  https://www.sec.gov/Archives/edgar/data/1809750/000147793226001867/edbl_10k.htm
- Vivos Therapeutics, Inc. (VVOS) 2 hits, 10-K filed 2026-04-15
  > Our Guided Growth and Development program features the Vivos Guide and PE x appliances along with CO2 laser treatments and other adjunctive therapies designed for treating palatal growth and expansion in pediatric patients as they grow.
  https://www.sec.gov/Archives/edgar/data/1716166/000149315226016854/form10-k.htm
- Alps Group Inc (ALPS, ALPWF) 1 hits, 20-F filed 2026-08-06
  > Fractional CO2 Laser The procedure involves directing short-pulsed energy onto the skin’s surface in a scanning pattern, removing damaged outer layers in thin increments.
  https://www.sec.gov/Archives/edgar/data/2025774/000149315226036364/form20-f.htm
- CUTERA INC (CUTR) 1 hits, 10-K filed 2024-05-10
  > cutr-20231231 0001162461 false FY 2023 P1Y P2Y P1Y P4Y 25 50 50 P1Y http://fasb.org/us-gaap/2023#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2023#PropertyPlantAndEquipmentAndFinanceLeaseRightOfUseAssetAfterAccumulatedDepreciationAndAmortization http://fasb.org/us-gaap/2023#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2023#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2023#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2023#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2023#RevenueFromContractWithCu...
  https://www.sec.gov/Archives/edgar/data/1162461/000162828024022628/cutr-20231231.htm

## Tin droplet generator and high-purity tin

Produces the fuel droplets.

- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16
  > These CO 2 lasers and beam delivery systems leverage our broad portfolio of CO 2 laser optics, CdTe modulators, and high-power damage-resistant polycrystalline CVD diamond windows to route the powerful laser beam to a tin droplet from which EUV light will emanate.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm

## Multilayer (Mo/Si) deposition and metrology tools for collector mirrors

Needed to expand collector production.

No suppliers found.


## EUV actinic mask and blank inspection tools

Qualifying defect-free blanks and masks needs EUV-wavelength inspection.

- ONTO INNOVATION INC. (ONTO) 8 hits, 10-K filed 2026-02-24
  > General Onto Innovation ® is a worldwide leader in the design, development, manufacture and support of metrology and inspection tools for the semiconductor industry, including process control tools that perform optical metrology and inspection on patterned and unpatterned wafers, including macro defect inspection of both 2D and 3D wafer features, wafer substrate and panel substrate lithography systems, and process control analytical software.
  https://www.sec.gov/Archives/edgar/data/704532/000119312526066937/onto-20260103.htm
- ENTERPRISE PRODUCTS PARTNERS L.P. (EPD, EPDU) 6 hits, 10-K filed 2026-02-27
  > Changes such as advances in pipeline inspection tools, identification of additional threats to a pipeline’s integrity and changes to the amount of pipe determined to be located in HCAs can have a significant impact on the costs to perform integrity testing and repairs.
  https://www.sec.gov/Archives/edgar/data/1061219/000106121926000006/epd-20251231.htm
- Mistras Group, Inc. (MG) 6 hits, 10-K filed 2026-03-11
  > MISTRAS expects growth in these markets to be supported by increased adoption of advanced asset protection technologies, including robotics, automation, and unmanned inspection tools, which are increasingly replacing traditional inspection methods.
  https://www.sec.gov/Archives/edgar/data/1436126/000162828026016765/mg-20251231.htm
- TPI COMPOSITES, INC (TPIC) 6 hits, 10-K filed 2026-03-25
  > Research and Development We conduct research and development in close collaboration with our customers and suppliers in areas of design for manufacturing and deployment of innovative manufacturing processes, including automation, advanced materials, and emerging product quality inspection tools.
  https://www.sec.gov/Archives/edgar/data/1455684/000119312526124194/tpicq-20251231.htm
- AgEagle Aerial Systems Inc. (UAVS) 4 hits, 10-K filed 2026-03-31
  > 6 Table of Contents Market Opportunity for UAVs Drones have transformed from being freelance videographer toys to mission critical inspection tools for enterprise businesses like construction, energy and agriculture, and for military/defense applications worldwide.
  https://www.sec.gov/Archives/edgar/data/8504/000143774926010682/uavs20251231_10k.htm
- Atomera Inc (ATOM) 3 hits, 10-K filed 2026-02-24
  > The terms of both tool leases include the lessor’s maintenance and support as well as access to a cleanroom with advanced cleaning and inspection tools.
  https://www.sec.gov/Archives/edgar/data/1420520/000168316826001291/atomera_i10k-123125.htm
- Energy Transfer LP (ET, ET-PI) 3 hits, 10-K filed 2026-02-19
  > PHMSA’s second final rule, published in October 2019, applicable to hazardous liquid transmission and gathering pipelines, significantly extended and expanded the reach of certain integrity management requirements, use of in-line inspection tools by 2039 (unless the pipeline cannot be modified to permit such use), increased annual, accident, and safety-related conditional reporting requirements, and expanded use of leak detection systems beyond HCAs.
  https://www.sec.gov/Archives/edgar/data/1276187/000127618726000013/et-20251231.htm
- GENESIS ENERGY LP (GEL) 3 hits, 10-K filed 2026-02-18
  > Among other things, the rules require all hazardous liquid pipelines in or affecting an HCA to be capable of accommodating in-line inspection tools within the next 20 years.
  https://www.sec.gov/Archives/edgar/data/1022321/000102232126000008/gel-20251231.htm
- PDF SOLUTIONS INC (PDFS) 3 hits, 10-K filed 2026-02-24
  > Types of CV test chips include: ■ Our full-reticle and shared-reticle CV test chips are designed to provide a fast-learning cycle and are fully integrated with third-party failure analysis and inspection tools for a diagnosis to understand root causes.
  https://www.sec.gov/Archives/edgar/data/1120914/000143774926005366/pdfs20251231d_10k.htm
- Roivant Sciences Ltd. (ROIV) 3 hits, 10-K filed 2026-05-20
  > Even with the mostly complete resumption of the FDA’s normal inspection program and continued use of alternative inspection tools, there may be delays to product approvals in the future based on a resurgence of, or new problems with respect to the FDA’s ability to conduct inspections and then, even after a complete resumption of the FDA’s normal inspection program, a possible backlog in applications under review by the agency.
  https://www.sec.gov/Archives/edgar/data/1635088/000163508826000061/roiv-20260331.htm
- Sable Offshore Corp. (SOC) 3 hits, 10-K filed 2026-02-27
  > The final rule also requires all pipelines in or affecting an HCA to be capable of accommodating in-line inspection tools within the next 20 years.
  https://www.sec.gov/Archives/edgar/data/1831481/000183148126000026/socc-20251231.htm
- APPLIED MATERIALS INC /DE (AMAT) 2 hits, 10-K filed 2023-12-15
  > Endura and Producer Systems Metrology and Inspection Metrology and inspection tools are used to locate, measure, and analyze defects and features on the wafer during various stages of the fabrication processes.
  https://www.sec.gov/Archives/edgar/data/6951/000000695123000041/amat-20231029.htm
- ASML HOLDING NV (ASML, ASMLF) 2 hits, 20-F filed 2024-02-14
  > These include choices of resist and their stochastic (randomly variable) effects, reticle absorber materials and the necessary metrology and inspection tools to examine the quality of the printed features on a chip.
  https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm
- Amplify Energy Corp. (AMPY) 2 hits, 10-K filed 2025-03-05
  > The final rule also requires all pipelines in or affecting an HCA to be capable of accommodating in-line inspection tools within the next 20 years.
  https://www.sec.gov/Archives/edgar/data/1533924/000155837025002273/ampy-20241231x10k.htm
- Chord Energy Corp (CHRD) 2 hits, 10-K filed 2025-02-27
  > PHMSA published a second final rule in October 2019 for hazardous liquid transmission and gathering pipelines that significantly extends and expands the reach of certain of its integrity management requirements, requires accommodation of in-line inspection tools by 2039 unless the pipeline cannot be modified to permit such accommodation, increased annual, accident and safety-related conditional reporting requirements, and expanded the use of leak detection systems beyond HCAs.
  https://www.sec.gov/Archives/edgar/data/1486159/000148615925000005/chrd-20241231.htm

Buyers (they say they purchase it): PEMBINA PIPELINE CORP (PBA, PBNAF, PBPRF, PMBPF, PMMBF, PPLAF, PPLOF); Boardwalk Pipeline Partners, LP (no ticker); Pheton Holdings Ltd (ITOC); Summit Midstream Corp (SMC); Equitrans Midstream Corp (EQTNP); Infinera Corp (INFN); NATIONAL GRID PLC (NEWEN, NGG, NGGTF, NMKBP, NMKCP, NMPWP); PG&E Corp (PCG, PCG-PX)

## Carbon nanotube and polysilicon pellicle membranes and frames

Pellicle membrane is the critical element.

- CABOT CORP (CBT) 6 hits, 10-K filed 2026-11-20
  > Our conductive additives consist of conductive carbons, carbon nanotubes and carbon nano structures, and blends of these materials, each of which offers different levels of conductivity and formulation flexibility for battery manufacturers to address performance (energy density, cycle life, fast charging), cost and safety.
  https://www.sec.gov/Archives/edgar/data/16040/000119312526469897/cbt-20260930.htm
- CVD EQUIPMENT CORP (CVV) 6 hits, 10-K filed 2026-03-30
  > EV Battery Materials / Energy Storage We have experienced interest and demand for nanotechnology materials including carbon nanotubes (CNTs), graphene and silicon nanowires (Si-NWs) to support the development and manufacturing for battery materials used in electric vehicles.
  https://www.sec.gov/Archives/edgar/data/766792/000149315226013567/form10-k.htm
- Huntsman CORP (HUN) 6 hits, 10-K filed 2026-02-18
  > hun20251231_10k.htm 0001307954 false --12-31 FY 2024 true true true false true true false false false false true true 8 8 281 233 0.01 0.01 1,200,000,000 1,200,000,000 263,229,465 262,751,907 172,622,337 172,144,779 90,607,128 90,607,128 0.95 1 0.8375 8 8 281 233 2,728 2,728 2,728 2,728 3 3 3 0 9 49 49 30 30 50 50 50 50 http://fasb.org/us-gaap/2025#AccountsPayableCurrent 1 1 40 40 http://www.huntsman.com/20251231#RestructuringSettlementAndImpairmentProvisionsCredits 750 744 400 398 350 346 December 31, 2028 0.85 July 31, 2027 1.45 118 59 3 316 315 0 0 2 0 1 1 2024 2025 2015 2016 2017 2018 2019...
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- Solidion Technology Inc. (STI) 2 hits, 10-K filed 2026-04-15
  > Army provided the third grant (the “Third Grant”) to develop an advanced fiber-based electronic battery system built on a coaxial carbon nanotube (“CNT”) yarn architecture.
  https://www.sec.gov/Archives/edgar/data/1881551/000121390026044126/ea0276988-10k_solidion.htm
- Sunrise New Energy Co., Ltd. (EPOW) 1 hits, 20-F filed 2024-05-16
  > UNITED STATES SECURITIES AND EXCHANGE COMMISSION WASHINGTON, D.C. 20549 FORM 20-F ☐ REGISTRATION STATEMENT PURSUANT TO SECTION 12(b) OR (g) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☒ ANNUAL REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 For the fiscal year ended December 31 , 2023 OR ☐ TRANSITION REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 OR ☐ SHELL COMPANY REPORT PURSUANT TO SECTION 13 OR 15(d) OF THE SECURITIES EXCHANGE ACT OF 1934 Date of event requiring this shell company report: For the transition period from _________ to...
  https://www.sec.gov/Archives/edgar/data/1780731/000121390024043843/ea0204158-20f_sunrisenew.htm

## Nonlinear crystals (BBO, LBO, CLBO) for 266 nm and 193 nm frequency conversion

Crystals convert infrared to UV; their lifetime and size limit laser power and lifetime.

- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16
  > iivi-20240630 FALSE 2024 FY 0000820318 http://fasb.org/us-gaap/2024#AccountingStandardsUpdate202006Member http://fasb.org/us-gaap/2024#CostsAndExpenses http://fasb.org/us-gaap/2024#CostOfGoodsAndServicesSold http://fasb.org/us-gaap/2024#SellingGeneralAndAdministrativeExpense http://fasb.org/us-gaap/2024#OtherAccruedLiabilitiesCurrent http://fasb.org/us-gaap/2024#OtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpenseAndOtherAssetsCurrent http://fasb.org/us-gaap/2024#OtherAssetsNoncurrent http://fasb.org/us-gaap/2024#PrepaidExpen...
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm

## UV-grade fused silica and calcium fluoride optical blanks

Optics must transmit DUV with low absorption and stay damage-free; links to fused-silica-ule-substrates in this chain.

- Fabrinet (FN) 12 hits, 10-Q filed 2026-11-03
  > We also design and fabricate application-specific crystals, lenses, prisms, mirrors, laser components, and substrates (collectively referred to as “customized optics”) and other custom and standard borosilicate, clear fused quartz, and synthetic fused silica glass products (collectively referred to as “customized glass”).
  https://www.sec.gov/Archives/edgar/data/1408710/000140871026000041/fn-20260925.htm
- CORNING INC /NY (GLW) 6 hits, 10-K filed 2026-02-12
  > Our semiconductor optics include high-performance optical materials including Corning® HPFS® Fused Silica and Corning® ULE® Ultra-Low Expansion Glass, optical-based metrology instruments and custom optical assemblies for applications in the global semiconductor industry.
  https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm
- Mirion Technologies, Inc. (MIR) 4 hits, 10-K filed 2026-02-19
  > The key non-metal materials used in our manufacturing processes include amorphous and crystalline scintillator materials, ceramics, epoxies, silicon and fused silica, polyethylene, polyurethane and injection molded plastic parts and components such as lenses, monitors, sensors, dosimeters, electronic boards, detectors and cables.
  https://www.sec.gov/Archives/edgar/data/1809987/000162828026009869/mir-20251231.htm
- Pacira BioSciences, Inc. (PCRX) 3 hits, 10-K filed 2026-02-26
  > For example, several of our earliest filed patents cover the structural aspects of a handheld cryogenic device with single needle and needle arrays, tissue-penetrating needle probes that may be detachable, fused silica tubing fluid delivery paths, methods of applying cryotherapy using the cryogenic device and methods for using replaceable needle probes.
  https://www.sec.gov/Archives/edgar/data/1396814/000162828026012297/pcrx-20251231.htm
- Akoustis Technologies, Inc. (AKTS) 2 hits, 10-K filed 2024-10-08
  > Its services process multiple materials including silicon, silicon carbide, silicon germanium, fused silica, quartz, alumina, ceramics, MEMS, optical filers and components, gallium nitride and PZT.
  https://www.sec.gov/Archives/edgar/data/1584754/000121390024085984/ea0209774-10k_akoustis.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28
  > Planar, prismatic, and spherical components are fabricated from glass and synthetic crystals, including fused silica, germanium, quartz, silicon, zinc selenide, zinc sulfide, and other optical glasses.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm

Buyers (they say they purchase it): 3M CO (MMM)

## Low-damage UV optical coatings and precision polishing services

Coating and polishing quality determine UV throughput and lifetime.

- PRECISION OPTICS CORPORATION, INC. (POCI) 24 hits, 10-Q filed 2026-11-16
  > Products often include thin film optical coatings applied using our in-house coating department.
  https://www.sec.gov/Archives/edgar/data/867840/000168316826008853/poci_i10q-093026.htm
- VEECO INSTRUMENTS INC (VECO) 16 hits, 10-Q filed 2026-11-04
  > ​ Scientific & Other ​ Scientific & Other refers to advanced materials research and a range of manufacturing applications including optical coatings (laser mirrors, optical filters, and anti-reflective coatings).
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- SCI Engineered Materials, Inc. (SCIA) 11 hits, 10-K filed 2026-02-17
  > We are focused on markets within the PVD industry including Aerospace, Automotive, Defense , Glass, Optical Coatings, and Solar.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926015820/scia-20251231x10k.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 6 hits, 10-K filed 2026-09-11
  > 6 Table of Contents Along those lines, we continue to focus on developing, acquiring and licensing new, innovative capabilities and technologies in all of our engineering and manufacturing groups, including systems design and testing, optical fabrication of components, material production, optical coatings, and electro mechanical design and production such as the following: ● Infrared Imaging Technologies.
  https://www.sec.gov/Archives/edgar/data/889971/000143774926030106/lpth20260630_10k.htm
- Enpro Inc. (NPO) 4 hits, 10-K filed 2025-02-21
  > The optical coatings market is highly fragmented, with numerous small competitors to Alluxa.
  https://www.sec.gov/Archives/edgar/data/1164863/000116486325000009/npo-20241231.htm
- IPG PHOTONICS CORP (IPGP) 4 hits, 10-K filed 2026-02-23
  > ipgp-20251231 false FY 2025 0001111928 P7Y P1Y 1 1 1 1 1 1 1 1 1 1 http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#OtherAssetsNoncurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#AccruedLiabilitiesCurrent http://fasb.org/us-gaap/2025#DeferredIncomeTaxesAndOtherLiabilitiesNoncurrent http://fasb.org/us-gaap/2025#DeferredIncomeTaxesAndOtherLiabilitiesNoncurrent P1Y iso4217:USD xbrli:shares iso4217:USD xbrli:shares xbrli:pure iso4217:EUR ipgp:claim ipgp:patent ipgp:segment 0001111928 2025-01-01 2025-12-31 0001111928 2025-06-...
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000040/ipgp-20251231.htm
- COHERENT CORP. (COHR) 2 hits, 10-K filed 2024-08-16
  > Optical coatings also provide the desired spectral characteristics, ranging from the ultraviolet to the far-infrared.
  https://www.sec.gov/Archives/edgar/data/820318/000082031824000016/iivi-20240630.htm
- IDEX CORP /DE/ (IEX) 2 hits, 10-K filed 2026-02-19
  > The IDEX 3 Table of Contents Optical Technologies businesses of Advanced Thin Films, CVI Laser Optics, CVI Infrared Optics, Iridian Spectral Technologies and Micro-LAM (acquired in July 2025) specialize in precision substrate forming, complex optical coatings and optical assemblies.
  https://www.sec.gov/Archives/edgar/data/832101/000083210126000003/iex-20251231.htm
- Inrad Optics, Inc. (no ticker) 2 hits, 10-K filed 2024-03-28
  > It develops, manufactures, and delivers precision custom optics and thin film optical coatings.
  https://www.sec.gov/Archives/edgar/data/719494/000141057824000337/inrd-20231231x10k.htm
- Strong Global Entertainment, Inc. (SGE) 2 hits, 10-K filed 2024-03-29
  > We have also supplied the Illuminarium Intermediate (Cayman), LLC in Atlanta, Georgia with screen products and are working on other immersive screens, flooring and other projects utilizing our proprietary optical coatings.
  https://www.sec.gov/Archives/edgar/data/1893448/000149315224012001/form10-k.htm
- VIAVI SOLUTIONS INC. (VIAV) 2 hits, 10-K filed 2026-08-13
  > Competition OSP competitors include providers of anti-counterfeiting technologies such as Giesecke & Devrient and Crane NXT; special-effect pigments such as GNMI Group and FYOTEC; optical coatings companies such as Materion, Zhejiang Crystal-Optech Co Ltd.
  https://www.sec.gov/Archives/edgar/data/912093/000162828026056765/viav-20260627.htm
- META MATERIALS INC. (MMATQ) 1 hits, 10-K filed 2024-03-28
  > PLASMAfusion ® deposition enables design of surfaces and a path to industrial surface manufacturing for a variety of applications including batteries, semiconductors and metamaterials, printed circuit boards and protective optical coatings.
  https://www.sec.gov/Archives/edgar/data/1431959/000095017024038010/mmat-20231231.htm

## Pump lasers and diodes for DPSS UV lasers

Source of the 1064/532 nm light converted to UV.

- Nuburu, Inc. (BURU, BURUW) 8 hits, 10-K/A filed 2024-11-08
  > However, the lamp pump lasers still had poor absorption in materials such as aluminum and copper given the IR wavelength of these lasers.
  https://www.sec.gov/Archives/edgar/data/1814215/000095017024124234/buru-20231231.htm
- COHERENT CORP. (COHR) 5 hits, 10-K filed 2026-08-14
  > • VCSELs, EELs, pump lasers, and other components, optics and ICs for datacenter and communication applications.
  https://www.sec.gov/Archives/edgar/data/820318/000082031826000020/iivi-20260630.htm
- Lumentum Holdings Inc. (LITE) 4 hits, 10-K filed 2026-08-17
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

- AGILENT TECHNOLOGIES, INC. (A) 3 hits, 10-K filed 2025-12-22
  https://www.sec.gov/Archives/edgar/data/1090872/000109087225000087/a-20251031.htm

## Electron detectors, scintillators, PMTs and high-speed cameras

Detectors capture secondary electrons and set signal-to-noise and speed for inspection throughput.

- TruGolf Holdings, Inc. (TRUG) 1 hits, 10-K filed 2025-04-15
  > - 6 - Professional – Our Signature and Premium indoor golf simulators include complete, permanent enclosures, including three high-speed cameras to capture ball flight with high accuracy.
  https://www.sec.gov/Archives/edgar/data/1857086/000164117225004877/form10-k.htm

## Vibration-isolated precision stages, wafer handlers and active isolation

Without nanometre-stable stages the column cannot map wafers fast.

No suppliers found.


## Spruce Pine pegmatite quartz ore and beneficiation (flotation, acid leach, hot chlorination)

Feedstock that sets crucible inner-layer purity.

- UFP INDUSTRIES INC (UFPI) 12 hits, 10-Q filed 2026-11-04
  > UFP INDUSTRIES, INC._September 26, 2026 58257224 http://www.ufpi.com/20260926#NetLossGainOnDispositionAndImpairmentOfAssets 0000912767 --12-26 2026 Q3 false 0000912767 us-gaap:SubsequentEventMember 2026-09-27 2026-09-27 0000912767 ufpi:StockPurchasePlanMember 2025-12-28 2026-09-26 0000912767 ufpi:StockGiftProgramMember 2025-12-28 2026-09-26 0000912767 ufpi:LtsipMember 2025-12-28 2026-09-26 0000912767 ufpi:ExecutiveStockMatchGrantsMember 2025-12-28 2026-09-26 0000912767 ufpi:DirectorCompensationPlanMember 2025-12-28 2026-09-26 0000912767 ufpi:DeferredCompensationPlansMember 2025-12-28 2026-09-2...
  https://www.sec.gov/Archives/edgar/data/912767/000110465926122507/ufpi-20260926x10q.htm
- WEST FRASER TIMBER CO., LTD (WFG) 7 hits, 40-F filed 2026-02-11
  https://www.sec.gov/Archives/edgar/data/1402388/000140238826000009/exhibit993-2025annualmda.htm
- Domtar CORP (no ticker) 6 hits, 10-K filed 2026-03-30
  https://www.sec.gov/Archives/edgar/data/1381531/000119312526131800/ck0001381531-20251231.htm
- MERCER INTERNATIONAL INC. (MERCQ) 5 hits, 10-K filed 2026-02-12
  https://www.sec.gov/Archives/edgar/data/1333274/000119312526048855/merc-20251231.htm
- STAR EQUITY HOLDINGS, INC. (STRR, STRRP) 4 hits, 10-K filed 2025-03-21
  https://www.sec.gov/Archives/edgar/data/707388/000070738825000040/digirad-20241231.htm
- BRP Inc. (DOO) 3 hits, 40-F filed 2026-03-26
  > 18 Spruce Pine, United States 100,000 Mainly components for Rotax engines Shawinigan, Canada 40,000 Existing and new mechatronic components Denkendorf, Germany 4,000 Mechanical gearboxes for traditional and electric bicycles The Company’s manufacturing strategy, including the products manufactured and the operational activities carried out in each manufacturing facility, is based on a variety of factors such as the proximity to key retail markets, the presence and cost of skilled labour, production capacity, international and local laws, rules and regulations (including custom duties, tariffs...
  https://www.sec.gov/Archives/edgar/data/1748797/000119312526125055/d76000dex991.htm
- Star Equity Holdings, Inc. (STRR, STRRP) 1 hits, 10-K filed 2026-03-20
  https://www.sec.gov/Archives/edgar/data/1210708/000121070826000038/strr-20251231.htm

## Synthetic silica (SiCl4 / sol-gel) for crucible inner layers

Potential way around the natural-sand bottleneck.

- Oil-Dri Corp of America (ODC) 3 hits, 10-K filed 2026-10-08
  > Our crystal cat litter is made from synthetic silica-gel granules and, like lightweight clay-based litter, offers a lightweight format with superior odor control.
  https://www.sec.gov/Archives/edgar/data/74046/000162828026065453/odc-20260731.htm

## Arc-fusion crucible moulding furnaces and graphite moulds/electrodes

Needed to expand crucible output.

No suppliers found.


## HPQ purification lines (acid leach, hot chlorination, magnetic and optical sorting)

Required to turn crude quartz into 4N8+ sand.

- PureCycle Technologies, Inc. (PCT, PCTBP, PCTTU, PCTTW) 2 hits, 10-K filed 2025-02-27
  > The Augusta Facility is planned to be the Company’s first multi-line facility, currently expected to be comprised of up to eight purification lines and is designed to ultimately produce approximately 130 million pounds annually per line.
  https://www.sec.gov/Archives/edgar/data/1830033/000095017025028422/pct-20241231.htm

## Companies ranked by number of parts supplied, then size

| Company | Ticker | Parts | Hits | Revenue | Market cap | New to engine |
|---|---|---|---|---|---|---|
| ASML HOLDING NV | ASML, ASMLF | 15 | 92 | n/a | n/a | no |
| VEECO INSTRUMENTS INC | VECO | 14 | 176 | $664.3M | n/a | no |
| APPLIED MATERIALS INC /DE | AMAT | 11 | 65 | $28.4B | n/a | no |
| COHERENT CORP. | COHR | 11 | 40 | $7.1B | n/a | no |
| ASE Technology Holding Co., Ltd. | ASX | 10 | 86 | $20.6B | n/a | no |
| CAMTEK LTD | CAMT | 9 | 48 | $496.1M | n/a | no |
| UMC (United Microelectronics) | UMC | 8 | 42 | $7.1B | n/a | no |
| AMKOR TECHNOLOGY, INC. | AMKR | 8 | 53 | $6.7B | n/a | no |
| ENTEGRIS INC | ENTG | 8 | 118 | $3.2B | n/a | no |
| ONTO INNOVATION INC. | ONTO | 8 | 48 | $1.0B | n/a | no |
| IPG PHOTONICS CORP | IPGP | 7 | 31 | $1.0B | n/a | yes |
| FORMFACTOR INC | FORM | 7 | 42 | $785.0M | n/a | yes |
| LAM RESEARCH CORP | LRCX | 6 | 28 | $23.2B | n/a | no |
| KLA CORP | KLAC | 6 | 63 | $13.6B | n/a | no |
| ACM Research, Inc. | ACMR | 6 | 51 | $901.3M | n/a | no |
| NOVA LTD. | NVMI | 6 | 10 | $880.6M | n/a | no |
| AXCELIS TECHNOLOGIES INC | ACLS | 6 | 42 | $839.0M | n/a | yes |
| MICRON TECHNOLOGY INC | MU | 5 | 57 | $133.2B | n/a | no |
| TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD | TSM, TSMWF | 5 | 24 | $88.3B | n/a | no |
| CORNING INC /NY | GLW | 5 | 30 | $15.6B | n/a | no |
| SCHMID Group N.V. | SHMD, SHMDW | 5 | 16 | n/a | n/a | no |
| INTEL CORP | INTC | 4 | 10 | $52.9B | n/a | no |
| STMicroelectronics N.V. | STM, STMEF | 4 | 22 | $11.8B | n/a | yes |
| GlobalFoundries | GFS | 4 | 16 | $6.8B | n/a | no |
| Lumentum Holdings Inc. | LITE | 4 | 26 | $3.0B | n/a | no |
| TTM TECHNOLOGIES INC | TTMI | 4 | 30 | $2.9B | n/a | no |
| TOWER SEMICONDUCTOR LTD | TSEM | 4 | 20 | $1.6B | n/a | yes |
| NOVANTA INC | NOVT, NOVTU | 4 | 35 | $980.6M | n/a | yes |
| ICHOR HOLDINGS, LTD. | ICHR | 4 | 17 | $947.7M | n/a | yes |
| AMTECH SYSTEMS INC | ASYS | 4 | 42 | $85.7M | n/a | yes |
| LIGHTPATH TECHNOLOGIES INC | LPTH | 4 | 26 | $71.7M | n/a | yes |
| Inrad Optics, Inc. | - | 4 | 8 | $12.9M | n/a | yes |
| DuPont (Rohm and Haas Electronic Materials) | DD | 3 | 4 | $6.8B | n/a | no |
| Fabrinet | FN | 3 | 27 | $4.6B | n/a | no |
| Ultra Clean Holdings, Inc. | UCTT | 3 | 28 | $2.1B | n/a | yes |
| KULICKE & SOFFA INDUSTRIES INC | KLIC | 3 | 12 | $1.2B | n/a | no |
| WOLFSPEED, INC. | WOLF | 3 | 36 | $757.6M | n/a | no |
| SkyWater Technology, Inc | SKYT | 3 | 7 | $442.1M | n/a | no |
| PDF SOLUTIONS INC | PDFS | 3 | 8 | $219.0M | n/a | yes |
| AEHR TEST SYSTEMS | AEHR | 3 | 35 | $50.0M | n/a | yes |
| Akoustis Technologies, Inc. | AKTS | 3 | 8 | $27.4M | n/a | yes |
| SCI Engineered Materials, Inc. | SCIA | 3 | 19 | $19.6M | n/a | yes |
| META MATERIALS INC. | MMATQ | 3 | 3 | $8.0M | n/a | yes |
| Lasertec Corporation | 6920 | 3 | 0 | n/a | n/a | no |
| Nuburu, Inc. | BURU, BURUW | 3 | 36 | $0 | n/a | yes |
| Samsung Electronics | 005930 | 3 | 0 | n/a | n/a | no |
| Sibanye Stillwater Ltd | SBSW, SBYSF | 3 | 19 | n/a | n/a | yes |
| VIA optronics AG | VIAOY | 3 | 6 | n/a | n/a | yes |
| Energy Transfer LP | ET, ET-PI | 2 | 6 | $85.5B | n/a | yes |
| ArcelorMittal | AMSYF, ARCXF, MT | 2 | 10 | $68.7B | n/a | yes |
| RIO TINTO PLC | RIO, RTPPF | 2 | 9 | $57.6B | n/a | yes |
| ENTERPRISE PRODUCTS PARTNERS L.P. | EPD, EPDU | 2 | 12 | $52.6B | n/a | yes |
| BHP Group Ltd | BHP, BHPLF | 2 | 18 | $51.3B | n/a | yes |
| CEMEX SAB DE CV | CX, CXMSF | 2 | 12 | $16.2B | n/a | yes |
| NXP Semiconductors N.V. | NXPI | 2 | 12 | $12.3B | n/a | no |
| TENARIS SA | TNRSF, TS | 2 | 12 | $12.0B | n/a | yes |
| HERTZ GLOBAL HOLDINGS, INC | HTZ, HTZWW | 2 | 26 | $8.5B | n/a | yes |
| RPM INTERNATIONAL INC/DE/ | RPM | 2 | 12 | $7.9B | n/a | yes |
| CF Industries Holdings, Inc. | CF | 2 | 32 | $7.1B | n/a | yes |
| Domtar CORP | - | 2 | 12 | $6.9B | n/a | yes |
| OLIN Corp | OLN | 2 | 30 | $6.8B | n/a | yes |
| UFP INDUSTRIES INC | UFPI | 2 | 24 | $6.3B | n/a | yes |
| Chemours Co | CC | 2 | 22 | $5.8B | n/a | no |
| Huntsman CORP | HUN | 2 | 12 | $5.7B | n/a | yes |
| WEST FRASER TIMBER CO., LTD | WFG | 2 | 14 | $5.5B | n/a | yes |
| Chord Energy Corp | CHRD | 2 | 4 | $4.9B | n/a | yes |
| MKS INSTRUMENTS INC | MKSI | 2 | 6 | $3.9B | n/a | no |
| Element Solutions Inc | ESI | 2 | 48 | $2.6B | n/a | yes |
| MERCER INTERNATIONAL INC. | MERCQ | 2 | 10 | $1.9B | n/a | yes |
| Ferroglobe PLC | GSM | 2 | 12 | $1.7B | n/a | no |
| GENESIS ENERGY LP | GEL | 2 | 6 | $1.6B | n/a | yes |
| DIODES INC /DEL/ | DIOD | 2 | 17 | $1.5B | n/a | yes |
| Corsair Gaming, Inc. | CRSR | 2 | 19 | $1.5B | n/a | yes |
| TPI COMPOSITES, INC | TPIC | 2 | 12 | $918.5M | n/a | yes |
| Mistras Group, Inc. | MG | 2 | 12 | $724.0M | n/a | yes |
| Himax Technologies, Inc. | HIMX | 2 | 6 | $685.2M | n/a | yes |
| ALPHA & OMEGA SEMICONDUCTOR Ltd | AOSL | 2 | 14 | $678.9M | [withheld] | yes |
| MANNKIND CORP | MNKD | 2 | 17 | $349.0M | n/a | yes |
| ASPEN AEROGELS INC | ASPN | 2 | 12 | $271.1M | n/a | yes |
| Amplify Energy Corp. | AMPY | 2 | 4 | $263.4M | n/a | yes |
| Star Equity Holdings, Inc. | STRR, STRRP | 2 | 2 | $172.2M | n/a | yes |
| Niagen Bioscience, Inc. | NAGE | 2 | 20 | $129.4M | n/a | yes |
| AXT INC | AXTI | 2 | 30 | $88.3M | [withheld] | yes |
| Amprius Technologies, Inc. | AMPX, AMPX-WT | 2 | 24 | $73.0M | n/a | yes |
| TRIO-TECH INTERNATIONAL | TRT | 2 | 21 | $62.6M | n/a | yes |
| Innoviz Technologies Ltd. | INVZ | 2 | 4 | $55.1M | n/a | yes |
| STAR EQUITY HOLDINGS, INC. | STRR, STRRP | 2 | 8 | $53.4M | n/a | yes |
| Apyx Medical Corp | APYX | 2 | 21 | $52.8M | n/a | yes |
| SEQUANS COMMUNICATIONS | SQNS | 2 | 9 | $48.3M | n/a | yes |
| Navitas Semiconductor Corp | NVTS | 2 | 15 | $45.9M | n/a | yes |
| Optex Systems Holdings Inc | OPXS | 2 | 26 | $41.3M | n/a | yes |
| CVD EQUIPMENT CORP | CVV | 2 | 12 | $25.8M | n/a | yes |
| Tungray Technologies Inc | TRSG | 2 | 18 | $15.6M | n/a | yes |
| AgEagle Aerial Systems Inc. | UAVS | 2 | 8 | $12.8M | n/a | yes |
| Roivant Sciences Ltd. | ROIV | 2 | 6 | $8.3M | n/a | yes |
| RICHTECH ROBOTICS INC. | RR | 2 | 24 | $5.0M | n/a | yes |
| Nano Labs Ltd | NA | 2 | 8 | $3.8M | n/a | yes |
| APPLIED ENERGETICS, INC. | AERG, AERGP | 2 | 10 | $461,727 | n/a | yes |
| Atomera Inc | ATOM | 2 | 6 | $65,000 | n/a | yes |
| Solidion Technology Inc. | STI | 2 | 10 | $13,350 | n/a | yes |
| AGC Inc. | 5201 | 2 | 0 | n/a | n/a | no |
| BRP Inc. | DOO | 2 | 6 | n/a | n/a | yes |
| Carl Zeiss (Zeiss SMT / Semiconductor Manufacturing Technology) | - | 2 | 0 | n/a | n/a | no |
| Carl Zeiss SMT GmbH (Carl Zeiss AG, foundation-owned) | - | 2 | 0 | n/a | n/a | no |
| Ferrotec Holdings | 6890 | 2 | 0 | n/a | n/a | no |
| HOYA Corporation | 7741 | 2 | 0 | n/a | n/a | no |
| Hitachi High-Tech Corporation | - | 2 | 0 | n/a | n/a | no |
| Main Street Capital CORP | MAIN | 2 | 45 | n/a | n/a | yes |
| Mitsui Chemicals Inc. | 4183 | 2 | 0 | n/a | n/a | no |
| Momentive Technologies | - | 2 | 0 | n/a | n/a | no |
| Resonac Holdings Corporation | 4004 | 2 | 0 | n/a | n/a | no |
| Sable Offshore Corp. | SOC | 2 | 6 | $0 | n/a | yes |
| Shin-Etsu Chemical (Shin-Etsu MicroSi) | 4063 | 2 | 0 | n/a | n/a | no |
| Ushio Inc | 6925 | 2 | 0 | n/a | n/a | no |
| NVIDIA CORP | NVDA | 1 | 6 | $215.9B | n/a | no |
| Marathon Petroleum Corp | MPC | 1 | 12 | $132.7B | n/a | yes |
| Phillips 66 | PSX | 1 | 12 | $132.4B | n/a | yes |
| EQUINOR ASA | EQNR, STOHF | 1 | 13 | $106.5B | n/a | yes |
| CISCO SYSTEMS, INC. | CSCO | 1 | 6 | $63.3B | n/a | no |
| Vale S.A. | VALE | 1 | 6 | $48.8B | n/a | yes |
| Thermo Fisher Scientific (FEI) | TMO | 1 | 0 | $44.6B | n/a | no |
| MAGNA INTERNATIONAL INC | MGA | 1 | 12 | $42.0B | n/a | yes |
| LITHIA MOTORS INC | LAD | 1 | 2 | $37.6B | n/a | yes |
| JABIL INC | JBL | 1 | 6 | $36.0B | n/a | no |
| ADVANCED MICRO DEVICES INC | AMD | 1 | 5 | $34.6B | n/a | no |
| STRYKER CORP | SYK | 1 | 3 | $25.1B | n/a | yes |
| GE HealthCare Technologies Inc. | GEHC | 1 | 6 | $20.6B | n/a | yes |
| Aptiv PLC | APTV | 1 | 18 | $20.4B | n/a | yes |
| Novelis Inc. | - | 1 | 11 | $18.4B | n/a | yes |
| STEEL DYNAMICS INC | STLD | 1 | 3 | $18.2B | n/a | no |
| CNH Industrial N.V. | CNH | 1 | 6 | $18.1B | n/a | yes |
| LG Display Co., Ltd. | LPL | 1 | 6 | $17.2B | n/a | yes |
| UNITED STATES STEEL CORP | X | 1 | 4 | $15.6B | n/a | yes |
| Ternium S.A. | TX | 1 | 6 | $15.6B | n/a | yes |
| FIRSTENERGY CORP | FE | 1 | 12 | $15.1B | n/a | yes |
| Air Products & Chemicals, Inc. | APD | 1 | 6 | $13.0B | n/a | no |
| CELESTICA INC | CLS | 1 | 6 | $12.4B | n/a | no |
| BAXTER INTERNATIONAL INC | BAX | 1 | 6 | $11.2B | n/a | yes |
| WESTLAKE CORP | WLK | 1 | 12 | $11.2B | n/a | yes |
| JinkoSolar Holding Co., Ltd. | JKS | 1 | 3 | $9.4B | n/a | yes |
| ICON PLC | ICLR | 1 | 2 | $8.3B | n/a | yes |
| Marvell Technology, Inc. | MRVL | 1 | 6 | $8.2B | n/a | no |
| Vulcan Materials CO | VMC | 1 | 24 | $7.9B | n/a | no |
| ICL Group Ltd. | ICL | 1 | 1 | $7.2B | n/a | yes |
| AGILENT TECHNOLOGIES, INC. | A | 1 | 3 | $6.9B | n/a | yes |
| O-I Glass, Inc. /DE/ | OI | 1 | 4 | $6.4B | n/a | yes |
| TELEDYNE TECHNOLOGIES INC | TDY | 1 | 6 | $6.1B | n/a | yes |
| REGAL REXNORD CORP | RRX | 1 | 6 | $5.9B | n/a | yes |
| Canadian Solar Inc. | CSIQ | 1 | 5 | $5.6B | n/a | yes |
| ZEBRA TECHNOLOGIES CORP | ZBRA | 1 | 6 | $5.4B | n/a | yes |
| CADENCE DESIGN SYSTEMS INC | CDNS | 1 | 4 | $5.3B | n/a | yes |
| Qnity Electronics, Inc. | Q | 1 | 3 | $4.8B | n/a | yes |
| CHEMICAL & MINING CO OF CHILE INC | SQM | 1 | 6 | $4.5B | n/a | yes |
| CHART INDUSTRIES INC | GTLS, GTLS-PB | 1 | 6 | $4.3B | n/a | yes |
| Solstice Advanced Materials Inc. | SOLS | 1 | 2 | $3.9B | n/a | yes |
| CABOT CORP | CBT | 1 | 6 | $3.7B | n/a | yes |
| Qorvo, Inc. | QRVO | 1 | 12 | $3.7B | n/a | yes |
| Pure Storage, Inc. | P | 1 | 12 | $3.7B | n/a | yes |
| IDEX CORP /DE/ | IEX | 1 | 2 | $3.5B | n/a | yes |
| BRUKER CORP | BRKR, BRKRP | 1 | 4 | $3.4B | n/a | yes |
| AVIENT CORP | AVNT | 1 | 3 | $3.3B | n/a | yes |
| WATERS CORP /DE/ | WAT | 1 | 4 | $3.2B | n/a | yes |
| VISHAY INTERTECHNOLOGY INC | VSH | 1 | 8 | $3.1B | n/a | no |
| MASONITE INTERNATIONAL CORP | - | 1 | 2 | $2.8B | n/a | yes |
| BENCHMARK ELECTRONICS INC | BHE | 1 | 3 | $2.7B | n/a | yes |
| LITTELFUSE INC /DE | LFUS | 1 | 13 | $2.4B | n/a | yes |
| Coeur Mining, Inc. | CDE | 1 | 3 | $2.1B | n/a | yes |
| Callaway Golf Co | CALY | 1 | 5 | $2.1B | n/a | yes |
| QUAKER CHEMICAL CORP | KWR | 1 | 16 | $1.9B | n/a | yes |
| ASHLAND INC. | ASH | 1 | 6 | $1.9B | n/a | yes |
| ELDORADO GOLD CORP /FI | EGO | 1 | 2 | $1.8B | n/a | yes |
| VinFast Auto Ltd. | VFS, VFSWW | 1 | 6 | $1.8B | n/a | yes |
| ADVANCED ENERGY INDUSTRIES INC | AEIS | 1 | 1 | $1.8B | n/a | yes |
| AdvanSix Inc. | ASIX | 1 | 3 | $1.5B | n/a | yes |
| VIAVI SOLUTIONS INC. | VIAV | 1 | 2 | $1.5B | n/a | yes |
| BARNES GROUP INC | B | 1 | 2 | $1.5B | n/a | yes |
| WORTHINGTON ENTERPRISES, INC. | WOR | 1 | 12 | $1.4B | n/a | yes |
| MACOM Technology Solutions Holdings, Inc. | MTSI | 1 | 3 | $1.3B | n/a | yes |
| ESCO TECHNOLOGIES INC | ESE | 1 | 6 | $1.3B | n/a | yes |
| SYNAPTICS Inc | SYNA | 1 | 6 | $1.2B | n/a | yes |
| SOLAREDGE TECHNOLOGIES, INC. | SEDG | 1 | 8 | $1.2B | n/a | yes |
| BUENAVENTURA MINING CO INC | BVN | 1 | 4 | $1.2B | n/a | yes |
| Enpro Inc. | NPO | 1 | 4 | $1.1B | n/a | yes |
| Atlas Energy Solutions Inc. | AESI | 1 | 6 | $1.1B | n/a | yes |
| HAWKINS INC | HWKN | 1 | 6 | $1.1B | n/a | yes |
| Mirion Technologies, Inc. | MIR | 1 | 4 | $925.4M | n/a | yes |
| Silicon Motion Technology CORP | SIMO | 1 | 1 | $885.6M | n/a | yes |
| PHOTRONICS INC | PLAB | 1 | 19 | $849.3M | n/a | yes |
| Orthofix Medical Inc. | OFIX | 1 | 6 | $822.3M | n/a | yes |
| ROGERS CORP | ROG | 1 | 6 | $810.8M | n/a | yes |
| Pacira BioSciences, Inc. | PCRX | 1 | 3 | $726.4M | n/a | yes |
| Amphastar Pharmaceuticals, Inc. | AMPH | 1 | 5 | $719.9M | n/a | yes |
| DAQO NEW ENERGY CORP. | DQ | 1 | 6 | $665.4M | n/a | yes |
| GoPro, Inc. | GPRO | 1 | 3 | $651.5M | n/a | yes |
| ALLIENT INC | ALNT | 1 | 2 | $554.5M | n/a | yes |
| Mayville Engineering Company, Inc. | MEC | 1 | 6 | $546.5M | n/a | yes |
| Canaan Inc. | CAN | 1 | 3 | $529.7M | n/a | yes |
| Oil-Dri Corp of America | ODC | 1 | 3 | $493.8M | n/a | yes |
| APPLIED OPTOELECTRONICS, INC. | AAOI | 1 | 15 | $455.7M | n/a | no |
| VICOR CORP | VICR | 1 | 6 | $452.7M | n/a | no |
| GILAT SATELLITE NETWORKS LTD | GILT | 1 | 4 | $451.7M | n/a | yes |
| ZimVie Inc. | ZIMV | 1 | 4 | $449.7M | n/a | yes |
| LIVE VENTURES Inc | LIVE | 1 | 3 | $444.9M | n/a | yes |
| POWER INTEGRATIONS INC | POWI | 1 | 11 | $443.5M | n/a | yes |
| Adeia Inc. | ADEA | 1 | 3 | $443.4M | n/a | yes |
| NN INC | NNBR | 1 | 8 | $422.2M | n/a | yes |
| CERAGON NETWORKS LTD | CRNT | 1 | 2 | $338.7M | n/a | yes |
| Quest Resource Holding Corp | QRHC | 1 | 2 | $250.2M | n/a | yes |
| Global Crossing Airlines Group Inc. | JETBF, JETMF | 1 | 5 | $246.3M | n/a | yes |
| RICHARDSON ELECTRONICS, LTD. | RELL | 1 | 15 | $228.6M | n/a | yes |
| MP Materials Corp. / DE | MP | 1 | 2 | $224.4M | n/a | no |
| CUTERA INC | CUTR | 1 | 1 | $212.4M | n/a | yes |
| ESTABLISHMENT LABS HOLDINGS INC. | ESTA | 1 | 19 | $211.1M | n/a | yes |
| VIRCO MFG CORPORATION | VIRC | 1 | 9 | $199.7M | n/a | yes |
| CBAK Energy Technology, Inc. | CBAT | 1 | 6 | $195.2M | n/a | yes |
| ULTRALIFE CORP | ULBI | 1 | 10 | $191.2M | n/a | yes |
| NETLIST INC | NLST | 1 | 7 | $188.6M | n/a | yes |
| Altus Power, Inc. | AMPS | 1 | 1 | $155.2M | n/a | yes |
| Micware Co., Ltd. | MWC | 1 | 1 | $140.3M | n/a | yes |
| LIFECORE BIOMEDICAL, INC. \DE\ | LFCR | 1 | 2 | $128.9M | n/a | yes |
| DallasNews Corp | DALN | 1 | 1 | $125.4M | n/a | yes |
| XINXU COPPER INDUSTRY TECHNOLOGY Ltd | XXC | 1 | 1 | $113.3M | n/a | yes |
| SURF AIR MOBILITY INC. | SRFM | 1 | 5 | $106.6M | n/a | yes |
| Piedmont Lithium Inc. | PLL, PLLTL | 1 | 4 | $99.9M | n/a | yes |
| LakeShore Biopharma Co., Ltd. | LSB, LSBPW | 1 | 2 | $85.7M | n/a | yes |
| Techpoint, Inc. | THPTF | 1 | 4 | $70.6M | n/a | yes |
| INTEVAC INC | IVAC | 1 | 12 | $64.0M | n/a | yes |
| ELTEK LTD | ELTK | 1 | 2 | $51.8M | n/a | yes |
| Sunrise New Energy Co., Ltd. | EPOW | 1 | 1 | $46.4M | n/a | yes |
| MAMMOTH ENERGY SERVICES, INC. | TUSK | 1 | 3 | $44.3M | n/a | yes |
| Strong Global Entertainment, Inc. | SGE | 1 | 2 | $42.6M | n/a | yes |
| Ostin Technology Group Co., Ltd. | OST | 1 | 6 | $39.7M | n/a | yes |
| BGM Group Ltd. | BGM | 1 | 1 | $37.9M | n/a | yes |
| OMNIQ Corp. | OMQS | 1 | 11 | $32.7M | n/a | yes |
| CPS TECHNOLOGIES CORP/DE/ | CPSH | 1 | 9 | $32.6M | n/a | yes |
| Intchains Group Ltd | ICG | 1 | 3 | $31.6M | n/a | yes |
| PRECISION OPTICS CORPORATION, INC. | POCI | 1 | 24 | $31.5M | n/a | yes |
| SYNTEC OPTICS HOLDINGS, INC. | OPTX, OPTXW | 1 | 6 | $28.1M | n/a | yes |
| DUOS TECHNOLOGIES GROUP, INC. | DUOT | 1 | 11 | $27.0M | n/a | yes |
| GSI TECHNOLOGY INC | GSIT | 1 | 6 | $25.1M | n/a | yes |
| ASP Isotopes Inc. | ASPI | 1 | 6 | $23.8M | n/a | yes |
| CHARLES & COLVARD LTD | - | 1 | 7 | $22.0M | n/a | yes |
| HUHUTECH International Group Inc. | HUHU | 1 | 2 | $21.4M | n/a | yes |
| SONO TEK CORP | SOTK | 1 | 9 | $20.9M | n/a | yes |
| SuperX AI Technology Ltd | SUPX | 1 | 4 | $20.3M | n/a | yes |
| YUNHONG GREEN CTI LTD. | YHGJ | 1 | 9 | $19.7M | n/a | yes |
| SemiLEDs Corp | LEDS | 1 | 10 | $19.1M | n/a | yes |
| TruGolf Holdings, Inc. | TRUG | 1 | 1 | $18.9M | n/a | yes |
| Bon Natural Life Ltd | BON | 1 | 12 | $18.7M | n/a | yes |
| Fortitude Gold Corp | FTCO | 1 | 4 | $18.4M | n/a | yes |
| Vivos Therapeutics, Inc. | VVOS | 1 | 2 | $17.4M | n/a | yes |
| CCSC Technology International Holdings Ltd | CCTG | 1 | 6 | $17.3M | n/a | yes |
| Transphorm, Inc. | - | 1 | 1 | $16.5M | n/a | yes |
| Arbutus Biopharma Corp | ABUS | 1 | 8 | $14.1M | n/a | yes |
| CapsoVision, Inc | CV | 1 | 12 | $13.6M | n/a | yes |
| Edible Garden AG Inc | EDBL, EDBLW | 1 | 3 | $12.8M | n/a | yes |
| INTERLINK ELECTRONICS INC | LINK | 1 | 6 | $11.9M | n/a | yes |
| PureCycle Technologies, Inc. | PCT, PCTBP, PCTTU, PCTTW | 1 | 2 | $8.4M | n/a | yes |
| Sacks Parente Golf, Inc. | NWTG | 1 | 6 | $8.1M | n/a | yes |
| Eastside Distilling, Inc. | BLNE | 1 | 1 | $7.8M | n/a | yes |
| TOMI Environmental Solutions, Inc. | TOMZ | 1 | 2 | $5.6M | n/a | yes |
| Aeluma, Inc. | ALMU | 1 | 3 | $4.5M | n/a | yes |
| ACTELIS NETWORKS INC | ASNS | 1 | 6 | $3.7M | n/a | yes |
| Semilux International Ltd. | SELX | 1 | 2 | $3.7M | n/a | yes |
| INNOVATIVE DESIGNS INC | IVDN | 1 | 3 | $2.8M | n/a | yes |
| USA Rare Earth, Inc. | USAR | 1 | 1 | $1.6M | n/a | yes |
| Longeveron Inc. | LGVN | 1 | 7 | $1.2M | n/a | yes |
| POET TECHNOLOGIES INC. | POET | 1 | 2 | $1.1M | n/a | yes |
| Sintx Technologies, Inc. | SINT | 1 | 10 | $1.0M | n/a | yes |
| Quantum Computing Inc. | QUBT | 1 | 2 | $682,000 | n/a | yes |
| BioXcel Therapeutics, Inc. | BTAIQ | 1 | 6 | $642,000 | n/a | yes |
| Norris Industries, Inc. | NRIS | 1 | 3 | $286,086 | n/a | yes |
| GERON CORP | GERN | 1 | 2 | $237,000 | n/a | yes |
| Clean Vision Corp | CLNV | 1 | 10 | $231,040 | n/a | yes |
| Atlas Lithium Corp | ATLX | 1 | 2 | $92,491 | n/a | yes |
| AMEC (Advanced Micro-Fabrication Equipment) | 688012 | 1 | 0 | n/a | n/a | no |
| ASMPT | 0522 | 1 | 0 | n/a | n/a | no |
| AT&S Austria Technologie & Systemtechnik AG | ATS | 1 | 0 | n/a | n/a | no |
| ATSC Solartech | - | 1 | 0 | n/a | n/a | no |
| Ajinomoto Co., Inc. (Ajinomoto Fine-Techno makes the film) | 2802 | 1 | 0 | n/a | n/a | no |
| Alps Group Inc | ALPS, ALPWF | 1 | 1 | n/a | n/a | yes |
| Asahi Kasei (Asahi-Schwebel) | 3407 | 1 | 0 | n/a | n/a | no |
| Aura Minerals Inc. | AUGO | 1 | 4 | n/a | n/a | yes |
| BE Semiconductor Industries (Besi) | BESI | 1 | 0 | n/a | n/a | no |
| BRASKEM SA | BAK | 1 | 6 | n/a | n/a | yes |
| Blue Owl Capital Corp | OBDC | 1 | 1 | n/a | n/a | yes |
| Blue Owl Capital Corp II | - | 1 | 1 | n/a | n/a | yes |
| Blue Owl Credit Income Corp. | - | 1 | 1 | n/a | n/a | yes |
| Blue Owl Technology Finance Corp. | OTF | 1 | 1 | n/a | n/a | yes |
| Blue Owl Technology Income Corp. | - | 1 | 1 | n/a | n/a | yes |
| CORETEC GROUP INC. | CRTG | 1 | 4 | $0 | n/a | yes |
| Canatu | - | 1 | 0 | n/a | n/a | no |
| ChangXin Memory Technologies (CXMT) | - | 1 | 0 | n/a | n/a | no |
| Chien Jung / Jian Rong (建榮, Baotek) | 5340 | 1 | 0 | n/a | n/a | no |
| Chinese 300 mm entrants (NSIG / National Silicon Industry Group, Zhonghuan Advanced, Gritek, Zing Semiconductor) | - | 1 | 0 | n/a | n/a | no |
| Chinese and Korean entrants (e.g. Taiwan/China resin-film developers; Doosan, Kukdo-type epoxy houses) | - | 1 | 0 | n/a | n/a | no |
| Chinese weavers (e.g. Honghe/Grace Fabric, China Jushi, Sinoma Science & Technology/Taishan Fiberglass) | - | 1 | 0 | n/a | n/a | no |
| Cizzle Brands Corp | CZZL | 1 | 2 | n/a | n/a | yes |
| CureVac N.V. | CVAC | 1 | 1 | n/a | n/a | yes |
| Daeduck Electronics, Shennan Circuits, Zhen Ding, Simmtech, Korea Circuit, Victory Giant (not researched) | - | 1 | 0 | n/a | n/a | no |
| Denka Co., Ltd. | 4061 | 1 | 0 | n/a | n/a | no |
| Disco Corporation | 6146 | 1 | 0 | n/a | n/a | no |
| Dongjin Semichem | 005290 | 1 | 0 | n/a | n/a | no |
| ENI SPA | E, EIPAF | 1 | 1 | n/a | n/a | yes |
| EV Group (EVG) | - | 1 | 0 | n/a | n/a | no |
| EV Group, SUSS MicroTec, Toray Engineering, SET (France), Finetech, LG Electronics | - | 1 | 0 | n/a | n/a | no |
| FST | 036810 | 1 | 0 | n/a | n/a | no |
| Fujian Castech Crystals | 002222.SZ | 1 | 0 | n/a | n/a | no |
| Fujifilm Electronic Materials | - | 1 | 0 | n/a | n/a | no |
| Fulltech Fiber Glass (富喬 / Fu Chiao) | 1815 | 1 | 0 | n/a | n/a | no |
| Fulong Glass Fiber (福隆玻纖), Chiayi, Taiwan | - | 1 | 0 | n/a | n/a | no |
| GAS TRANSPORTER OF THE SOUTH INC | TGS | 1 | 2 | n/a | n/a | yes |
| GSK plc | GLAXF, GSK | 1 | 2 | n/a | n/a | yes |
| GlobalWafers Co., Ltd. | 6488 | 1 | 0 | n/a | n/a | no |
| Graphene & Solar Technologies Ltd | GSTX | 1 | 1 | $0 | n/a | yes |
| Great Elm Capital Corp. | GECC, GECCG, GECCH, GECCI | 1 | 2 | n/a | n/a | yes |
| Hamamatsu Photonics | 6965.T | 1 | 0 | n/a | n/a | no |
| Hanmi Semiconductor | 042700 | 1 | 0 | n/a | n/a | no |
| Hanwha Semitech | - | 1 | 0 | n/a | n/a | no |
| Hemlock Semiconductor (Corning) | - | 1 | 0 | n/a | n/a | no |
| Henkel (Loctite) | HEN3 | 1 | 0 | n/a | n/a | no |
| Heraeus Covantics (Heraeus Quarzglas) | - | 1 | 0 | n/a | n/a | no |
| Heraeus Covantics / Heraeus Quarzglas | - | 1 | 0 | n/a | n/a | no |
| IMS Nanofabrication (Intel majority-owned, Bain Capital minority; Austria) | - | 1 | 0 | n/a | n/a | no |
| IPERIONX Ltd | IPX | 1 | 2 | n/a | n/a | yes |
| Ibiden Co., Ltd. | 4062 | 1 | 0 | n/a | n/a | no |
| J-Star Holding Co., Ltd. | YMAT | 1 | 2 | n/a | n/a | yes |
| JEOL Ltd. | 6951 | 1 | 0 | n/a | n/a | no |
| JSR Corporation (Inpria subsidiary) | - | 1 | 0 | n/a | n/a | no |
| Jiangsu Pacific Quartz Co (Pacific Quartz) | 603688 | 1 | 0 | n/a | n/a | no |
| Jingrui Electronic Materials (晶瑞电材) | 300655 | 1 | 0 | n/a | n/a | no |
| Kinsus Interconnect Technology Corp. | 3189 | 1 | 0 | n/a | n/a | no |
| Korean and Taiwanese specialists (Nextin, Park Systems, Muetec, Hermes Epitek, Machvision, Utechzone) and Chinese domestic makers (Skyverse, RSIC) | - | 1 | 0 | n/a | n/a | no |
| LG Innotek | 011070 | 1 | 0 | n/a | n/a | no |
| Lianyungang Southeast Quartz | - | 1 | 0 | n/a | n/a | no |
| Meiki Co., Ltd. | - | 1 | 0 | n/a | n/a | no |
| Merck KGaA / EMD Electronics (AZ Electronic Materials) | MRK | 1 | 0 | n/a | n/a | no |
| Mitsubishi Electric | 6503 | 1 | 0 | n/a | n/a | no |
| Mynaric AG | MOYFF, MYNA | 1 | 2 | n/a | n/a | yes |
| NATIONAL STEEL CO | SID | 1 | 6 | n/a | n/a | yes |
| NOKIA CORP | NOK, NOKBF | 1 | 4 | n/a | n/a | yes |
| Namics Corporation | 4971 | 1 | 0 | n/a | n/a | no |
| Nan Ya Plastics | 1303 | 1 | 0 | n/a | n/a | no |
| Nan Ya Printed Circuit Board Corp. | 8046 | 1 | 0 | n/a | n/a | no |
| Nanda Optoelectronic (南大光电) | 300346 | 1 | 0 | n/a | n/a | no |
| Naura Technology | 002371 | 1 | 0 | n/a | n/a | no |
| Nhanced Semiconductors (being acquired by Quantum Computing Inc.) | - | 1 | 0 | n/a | n/a | no |
| Nitto Boseki Co., Ltd. (Nittobo) | 3110 | 1 | 0 | n/a | n/a | no |
| NuFlare Technology (Toshiba group) | - | 1 | 0 | n/a | n/a | no |
| OCI Holdings | 010060 | 1 | 0 | n/a | n/a | no |
| Plasma-Therm | - | 1 | 0 | n/a | n/a | no |
| Raith GmbH (private, Germany) | - | 1 | 0 | n/a | n/a | no |
| S&S Tech | 101490 | 1 | 0 | n/a | n/a | no |
| SCHOTT AG | - | 1 | 0 | n/a | n/a | no |
| SEMES | - | 1 | 0 | n/a | n/a | no |
| SK Siltron | - | 1 | 0 | n/a | n/a | no |
| SK hynix | 000660 | 1 | 0 | n/a | n/a | no |
| SUMCO Corporation | 3436 | 1 | 0 | n/a | n/a | no |
| SUSS MicroTec SE | SMHN | 1 | 0 | n/a | n/a | no |
| Samsung Electro-Mechanics | 009150 | 1 | 0 | n/a | n/a | no |
| Samsung SDI / Hanwha / Dongjin / Korean EMC makers | - | 1 | 0 | n/a | n/a | no |
| Screen Holdings; Camtek; C. Uyemura; Han's Laser; Utechzone | - | 1 | 0 | n/a | n/a | no |
| Sekisui Chemical Co., Ltd. | 4204 | 1 | 0 | n/a | n/a | no |
| Shin-Etsu Chemical | 4063 | 1 | 0 | n/a | n/a | no |
| Shin-Etsu Quartz (Shin-Etsu Chemical) | - | 1 | 0 | n/a | n/a | no |
| Shinko Electric Industries (Fujitsu group; taken private by JIC in 2025, hypothesis) | - | 1 | 0 | n/a | n/a | no |
| Sibelco (Spruce Pine HPQ) | - | 1 | 0 | n/a | n/a | no |
| Silicon Box | - | 1 | 0 | n/a | n/a | no |
| Siliconware Precision Industries (SPIL) | - | 1 | 0 | n/a | n/a | no |
| Siltronic AG | WAF | 1 | 0 | n/a | n/a | no |
| SkyWater Technology | SKYT | 1 | 0 | n/a | n/a | no |
| Snow Lake Resources Ltd. | FNUC | 1 | 4 | n/a | n/a | yes |
| Stevanato Group S.p.A. | STVN | 1 | 6 | n/a | n/a | yes |
| Sumitomo Bakelite | 4203 | 1 | 0 | n/a | n/a | no |
| Sumitomo Chemical | 4005 | 1 | 0 | n/a | n/a | no |
| TAKEDA PHARMACEUTICAL CO LTD | TAK, TKPHF | 1 | 6 | n/a | n/a | yes |
| TRUMPF (TRUMPF Lasersystems for Semiconductor Manufacturing) | - | 1 | 0 | n/a | n/a | no |
| TRUMPF SE + Co. KG (CO2 drive laser) | - | 1 | 0 | n/a | n/a | no |
| Taiwan Glass Industry Corp. | 1802 | 1 | 0 | n/a | n/a | no |
| Tescan (private, Czech Republic) | - | 1 | 0 | n/a | n/a | no |
| The Quartz Corp | - | 1 | 0 | n/a | n/a | no |
| Tokuyama Corporation | 4043 | 1 | 0 | n/a | n/a | no |
| Tokyo Electron | 8035 | 1 | 0 | n/a | n/a | no |
| Tokyo Electron / Bruker / Cohu / PDF Solutions / Ebara etc. (secondary) | - | 1 | 0 | n/a | n/a | no |
| Tokyo Ohka Kogyo (TOK) | 4186 | 1 | 0 | n/a | n/a | no |
| Tokyo Seimitsu (Accretech) | 7729 | 1 | 0 | n/a | n/a | no |
| Tongcheng New Materials / Kempur (彤程新材) | 603650 | 1 | 0 | n/a | n/a | no |
| ULTRAPAR HOLDINGS INC | UGP | 1 | 3 | n/a | n/a | yes |
| UNILEVER PLC | UL, UNLYF | 1 | 2 | n/a | n/a | yes |
| Unimicron Technology Corp. | 3037 | 1 | 0 | n/a | n/a | no |
| Unitika | 3103 | 1 | 0 | n/a | n/a | no |
| Vanguard International Semiconductor (VIS) | 5347 | 1 | 0 | n/a | n/a | no |
| Vaxcyte, Inc. | PCVX | 1 | 13 | n/a | n/a | yes |
| Wacker Chemie | WCH | 1 | 0 | n/a | n/a | no |
| Xanadu Quantum Technologies Ltd | XNDU | 1 | 2 | n/a | n/a | yes |
