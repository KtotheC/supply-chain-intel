# AI data center electrical distribution: grid and site transformers, switchgear and the materials and parts they are built from: who supplies each part (from SEC filings)

Built 2026-12-11 from SEC EDGAR filings made 2023-12-12 to 2026-12-11. A filer is listed when its reports use the part's name near wording such as "we manufacture" or "we supply". "Hits" counts matching filings: more hits means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed separately as buyers.

[note kept private]

## AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power)

End demand node: GW of new load at hyperscale campuses, each needing utility-side large power transformers and GSUs, on-site substation transformers, MV switchgear, busway, UPS and PDUs.

- VEECO INSTRUMENTS INC (VECO) 7 hits, 10-Q filed 2026-11-04 [only mentions it]
  > ...mpound Semiconductor revenue increased by 268% in the third quarter from the comparable prior year period, comprising 19% of total revenue. In the Compound Semiconductor market, our broad portfolio of ion beam deposition, wet processing, and MOCVD technologies are gaining momentum as investments in AI data center infrastructure drive demand for higher-speed optical connectivity and more power efficient semiconductor devices. ​ We continue to benefit from demand tied to AI infrastructure, particularly through our exposure to Silicon Photonics and the Indium Phosphide (“InP”) lasers used in opti...
  https://www.sec.gov/Archives/edgar/data/103145/000110465926122721/veco-20260930x10q.htm
- TTM TECHNOLOGIES INC (TTMI) 6 hits, 10-Q filed 2026-10-28 [only mentions it]
  > ...1 million, or 59.9%, to $1,203.9 million for the quarter ended September 28, 2026, from $752.7 million for the quarter ended September 29, 2025. The primary drivers of this increase were due to continued strong demand in our data center and networking end market driven by the continued build out of AI data centers and related applications, as well as strong growth in our medical, industrial, and instrumentation and aerospace and defense end markets. Total net sales increased $921.9 million, or 43.2%, to $3,053.9 million for the three quarters ended September 28, 2026, from $2,132.0 million for...
  https://www.sec.gov/Archives/edgar/data/1116942/000119312526435875/ttmi-20260928.htm

Buyers (they say they purchase it): ON SEMICONDUCTOR CORP (ON); INTUIT INC. (INTU); Oklo Inc. (OKLO); Cloudflare, Inc. (NET); AMJ Global Technology (reporting: current (10-Q 2026-05-08, 0001477932-26-002852); equity: not listed (no ticker in SEC company_tickers_exchange.json); formerly AMJT (type unknown), KGNR (type unknown)); Helport AI Ltd (HPAI, HPAIW (warrant)); SYNOPSYS INC (SNPS); Aurora Mobile Ltd (JG)

## Large power transformers and generator step-up units (>=100 MVA, 115-765 kV)

A large power transformer is a very big oil-filled steel tank holding copper windings around a core of special electrical steel. It steps voltage up or down so power can travel through the grid and reach a site. For an AI data center campus, a 345 or 230 kV substation transformer steps utility power down to the 34.5 or 13.8 kV used on site, and a generator step-up (GSU) transformer ties an on-site or nearby gas turbine to the grid. Each unit is custom designed. The windings are wound, wrapped in pressboard and paper, dried under vacuum for days, fitted in the tank with bushings and a tap changer, then tested at very high voltage. Order to delivery takes years. Hitachi Energy, Siemens Energy, GE Vernova (through Prolec GE) and the Korean trio Hyosung, HD Hyundai Electric and LS Electric dominate Western supply; Chinese makers dominate at home. It is hard because every unit is bespoke, factory test and crane capacity is limited, key inputs (grain-oriented steel, insulation board, bushings) are scarce, and utilities only buy from proven suppliers because a failure on a live grid is costly.

- EVERSOURCE ENERGY (ES) 8 hits, 10-Q filed 2026-11-06 [buys it]
  > The new 115/13.8-kV, 35,000 square foot substation will be located in an underground vault and includes three distribution power transformers supplying thirty-six distribution circuits.
  https://www.sec.gov/Archives/edgar/data/72741/000162828026071541/es-20260930.htm
- AMERICAN SUPERCONDUCTOR CORP /DE/ (AMSC) 6 hits, 10-K filed 2026-05-27 [makes it]
  Checked: power transformers up to 245 kV / 250 MVA via Comtrafo
  > This includes oil-filled transformers up to 36 kV, dry-type transformers for indoor and safety-critical applications, and power transformers up to 245 kV and 250 MVA for transmission and large industrial uses.
  https://www.sec.gov/Archives/edgar/data/880807/000143774926018542/amsc20260331_10k.htm
- QUANTA SERVICES, INC. (PWR) 5 hits, 10-K filed 2026-02-19 [makes it]
  Checked: liquid-filled power transformers for utilities (in-house subsidiary)
  > ...ibution equipment for the 7 electric utility industry (primarily included in the Electric segment); a business that provides services and equipment related to aerial telecommunications infrastructure and networks (primarily included in the Electric segment); a business that provides services related to fiber optic networks (primarily included in the Electric segment); and a business that specializes in designing, manufacturing, and distributing liquid-filled power transformers primarily for electrical companies and utilities (primarily included in the Electric segment)............................
  https://www.sec.gov/Archives/edgar/data/1050915/000105091526000006/pwr-20251231.htm
- ESCO TECHNOLOGIES INC (ESE) 4 hits, 10-K filed 2026-11-30 [only mentions it]
  > Morgan Schaffer designs, develops, manufactures and markets an integrated offering of dissolved gas analysis, oil testing and data management solutions which enhance the ability of electric utilities to accurately monitor the health of critical power transformers.
  https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm
- GE Vernova Inc. (GEV) 4 hits, also in our research, 10-K filed 2026-01-29 [makes it]
  Checked: power transformers, GSUs, substation equipment
  > Several of the key offerings in this segment, for example, include our high-voltage direct current transmission (HVDC) and alternating current substation solutions, power transformers, switchgear, synchronous condensers, and our grid automation related products and services.
  https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm
- ReNew Energy Global plc (RNW) 4 hits, 20-F filed 2026-07-30 [buys it]
  > For utility-scale solar energy projects, commissioning involves testing the inverters and power transformers and integrating them within the project and with the transmission system.
  https://www.sec.gov/Archives/edgar/data/1848763/000119312526325073/rnw-20260331.htm
- SPX Technologies, Inc. (SPXC) 4 hits, 10-K filed 2025-02-26 [only mentions it]
  > ...f the Spin-Off held the businesses comprising our Flow Technology reportable segment, our Hydraulic Technologies business, and certain of our corporate subsidiaries. Based on a review of our portfolio of businesses, and the belief that a recovery within the power generation markets was unlikely in the foreseeable future, we decided in 2015 that our strategic focus would be on our (i) scalable growth businesses that serve the heating, ventilation and cooling (“HVAC”) and detection and measurement markets and (ii) power transformers and process cooling systems businesses............................
  https://www.sec.gov/Archives/edgar/data/88205/000008820525000007/spxc-20241231.htm
- POSCO HOLDINGS INC. (PKX) 3 hits, 20-F filed 2026-04-29 [supplies inputs or tools]
  Checked: silicon (electrical) steel sheets for transformer cores
  > Silicon Steel Sheets Silicon steel sheets are used mainly in the manufacture of power transformers and generators, rotating machines and electric motors.
  https://www.sec.gov/Archives/edgar/data/889132/000119312526188766/d26797d20f.htm
- Enel Chile S.A. (ENIC) 2 hits, 20-F filed 2025-04-29 [buys it]
  > ​ In progress ​ 7,715 ​ — ​ 7,715 ​ 2,580 ​ 11-30-2022 ​ 10,295 ​ ​ ​ ​ Nests and Others ​ In progress ​ 1,590 ​ — ​ 1,590 ​ 6,010 ​ 11-30-2022 ​ 7,600 ​ ​ Silica gel replacement in power transformers ​ Considers the replacement of silica gel (hygroscopic salt) to one (1) power transformer.
  https://www.sec.gov/Archives/edgar/data/1659939/000155837025005756/enic-20241231x20f.htm
- Kenon Holdings Ltd. (KEN) 2 hits, 20-F filed 2026-03-30 [only mentions it]
  > AD/CVD duties have also been placed on large power transformers from South Korea.
  https://www.sec.gov/Archives/edgar/data/1611005/000117891326001842/zk2634883.htm
- SOLV Energy, Inc. (MWH) 2 hits, 10-K filed 2026-03-25 [only mentions it]
  > For example, the availability of power transformers utilized in electric power plants has been negatively impacted by the inability of manufacturers to meet current market demand, which has increased and is expected to continue to increase.
  https://www.sec.gov/Archives/edgar/data/2065636/000119312526124117/d31834d10k.htm
- BKV Corp (BKV) 1 hits, 10-Q filed 2026-05-07 [buys it]
  > “ GSU Transformer ” means that spare Generator Step-Up Transformer procured form MARS Transformers, LLC pursuant to Temple II’s Purchase Order PO-22-1251, dated as of September 28, 2022.
  https://www.sec.gov/Archives/edgar/data/1838406/000162828026032241/bkv-templeiiacquisitionxcr.htm
- Baoding Tianwei Baobian Electric (SSE:600550; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to 500 kV
- Bharat Heavy Electricals (NSE:BHEL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to 400-765 kV
- CG Power and Industrial Solutions (NSE:CGPOWER; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to 400-765 kV class
- China XD Electric (SSE:601179; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > UHV transformers, switchgear
- Elsewedy Electric (EGX:ELSE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to about 500 kV class
- Fuji Electric (TSE:6504; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers to about 275 kV class
- HD Hyundai Electric (KRX:267260; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Extra-high-voltage power transformers up to 765 kV; Ulsan, Montgomery Alabama
- Hitachi Energy (no ticker) [research]
  > Large power transformers and GSUs up to 800 kV
- Hitachi Energy India (parent NSE:POWERINDIA) [research]
  > Large power transformers, India plants
- Hyosung Heavy Industries (KRX:298040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Extra-high-voltage power transformers incl. 765 kV; Changwon, Memphis TN
- Iljin Electric (KRX:103590; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Mid-size power transformers, exports to US
- LS Electric (KRX:010120; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > HV power transformers; large-LPT share smaller than Hyosung/HD (hypothesis)
- Meidensha (TSE:6508; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to 500 kV class
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Large power transformers (Japan; US via MEPPI)
- SGB-SMIT, Efacec, Tamini (Terna), Pennsylvania Transformer, JSHP (no ticker) [research]
  > Mid to large power transformers
- Siemens Energy (XETRA:ENR; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) [research]
  > Large power transformers and GSUs; Charlotte NC plant from 2027
- Sieyuan Electric (SZSE:002028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Transformers and reactors up to 500 kV, switchgear
- TBEA Co. (SSE:600089; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > UHV and EHV transformers up to 1000 kV
- Toshiba (private) (no ticker) [research]
  > Large power transformers in Japan
- Transformers and Rectifiers (India) (NSE:TARIL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to 400 kV
- Virginia Transformer (no ticker) [research]
  > Large power transformers, Rincon GA expansion
- WEG (B3:WEGE3; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power transformers up to about 400 kV, expanding in US/Mexico

Buyers (they say they purchase it): CEMENTOS PACASMAYO SAA (CPAC); Innate Pharma SA (IPHA, IPHYF (type unknown)); SolarMax Technology, Inc. (SMXT); EDENOR (EDN)

## Substation and pad-mount distribution transformers, liquid-filled and dry-type (incl. data-center unit substations)

A distribution transformer steps grid voltage (for example 12-35 kV) down to the lower voltage data center power equipment uses. Inside a steel tank (liquid-filled, the green pad-mount box on a concrete slab) or an air-cooled enclosure (dry-type), copper or aluminium coils are wound around a stack of thin silicon-steel sheets. The unit is dried under vacuum, filled with insulating oil or cast in resin, and high-voltage tested. A hyperscale campus needs dozens to hundreds plus spares, so a utility-style product became a bottleneck for AI buildout. Large old-line makers (Eaton/Cooper, Hubbell, Hitachi Energy, GE Vernova/Prolec GE, Siemens Energy, Schneider, ABB, WEG) share the market with specialists (Virginia Transformer, Hammond Power, Forgent, Howard, ERMCO, Pioneer Power) and Korean and Indian exporters. It is hard because of core steel supply, skilled winding labor, drying and test capacity, and utility/hyperscaler qualification.

- Forgent Power Solutions, Inc. (FPS) 16 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: liquid-filled and dry-type transformers, unit substations
  > Major product categories of electrical distribution equipment that the Company sells include automatic transfer switches, dry type transformers, electrical houses, generator connection cabinets, liquid filled transformers, panelboards, power distribution units, power skids, remote power panels, switchboards, switchgear, and tap boxes.
  https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm
- AMERICAN SUPERCONDUCTOR CORP /DE/ (AMSC) 2 hits, also in our research, 10-K filed 2026-05-27 [makes it]
  Checked: oil-filled and dry-type distribution transformers via Comtrafo
  https://www.sec.gov/Archives/edgar/data/880807/000143774926018542/amsc20260331_10k.htm
- ABB (SIX:ABBN; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) [research]
  > Dry-type distribution transformers (sold liquid-filled business to Hitachi); data center electrification
- Candidates for later verification (not confirmed) (no ticker) [research]
  > Fuji Electric 6504, Meidensha 6508, Toshiba, Mitsubishi Electric, Daihen 6622 (Japan); Voltamp Transformers, Transformers and Rectifiers India, Shilchar, Hitachi Energy India, CG Power, Bharat Bijlee, Hind Rectifiers (India); TBEA, Sieyuan 002028, Jinpan, China XD (China); Fortune Electric 1519, Chu
- Eaton Corporation plc (Cooper Power Systems) (ETN) [research]
  > Pad-mount and substation liquid-filled and dry-type transformers, unit substations
- GE Vernova / Prolec GE (GEV) [research]
  > Power and distribution transformers via Prolec GE (acquired SPX Transformer Solutions; GE Vernova buying remaining Prolec stake)
- HD Hyundai Electric (KRX:267260; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power and distribution transformers; Alabama plant
- Hammond Power Solutions (TSX:HPS.A; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry-type transformers (Guelph, Mexico), liquid-filled via Hammond/ Southwest; data center focus
- Hitachi Energy (no ticker) [research]
  > Distribution and power transformers (South Boston VA, Pennsylvania)
- Hubbell Inc (Systems Control) (HUBB) [research]
  > Distribution/power transformers via Systems Control and utility products
- Hyosung Heavy Industries (KRX:298040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Power and distribution transformers; Memphis plant; North America sales over 1 trillion won
- Iljin Electric (KRX:103590; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]
- Jeryong Electric (KRX:033100; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]
- Kwangmyung Electric (KRX:017040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]
- LS Electric (KRX:010120; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Transformers and switchgear; Utah switchgear plant
- Sanmina Corporation (SANM) [research]
  > Energy products incl. medium voltage distribution transformers, instrument transformers, switchgear (small share of revenue)
- Schneider Electric (Euronext Paris:SU; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Dry-type and liquid-filled distribution transformers (Square D, Trihal cast resin)
- Siemens Energy (XETRA:ENR; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) [research]
  > Power and distribution transformers (Weiz, Charlotte, Richland MS)
- Virginia Transformer Corp (no ticker) [research]
  > Liquid-filled power and distribution transformers
- WEG S.A. (B3:WEGE3; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Distribution and power transformers (Brazil, Mexico, US via Transformers Business)

Buyers (they say they purchase it): SILVERCORP METALS INC (SVM)

## Medium-voltage switchgear, switchboards, e-houses and power control rooms

Switchgear is a set of heavy steel cabinets that takes power from the utility or a site transformer, splits it into circuits and uses breakers to cut power in milliseconds when a fault occurs. In an AI data center, medium-voltage (5-38 kV) switchgear sits between the substation transformer and the step-down transformers feeding the halls. An e-house or power control room puts the whole lineup, relays, batteries and cooling inside a prefabricated steel building wired and tested in the factory, saving weeks of field work. Makers fabricate and paint steel enclosures, fit copper busbars and insulators, install vacuum circuit breakers (the vacuum interrupter is bought in or made in-house by the biggest groups), wire protection relays, then run short-circuit and arc-flash tests. Eaton, Schneider, Siemens and ABB dominate; Powell, Forgent, Vertiv, nVent, AZZ, Hitachi Energy and Asian heavy-electric groups follow. It is hard because the gear is safety-critical, engineered per project, and needs certified type tests, skilled labour and test-lab slots.

- Forgent Power Solutions, Inc. (FPS) 8 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: medium voltage switchgear, e-houses, switchboards
  https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm
- Vertiv Holdings Co (VRT) 6 hits, also in our research, 10-K filed 2026-02-13 [makes it]
  Checked: low/medium voltage switchgear, busbar, integrated power
  https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm
- FLEX LTD. (FLEX) 2 hits, 10-K filed 2025-05-21 [makes it]
  Checked: medium voltage switchgear and power distribution via Crown / Anord Mardix
  https://www.sec.gov/Archives/edgar/data/866374/000086637425000027/flex-20250331.htm
- GAS TRANSPORTER OF THE SOUTH INC (TGS) 2 hits, 20-F filed 2025-04-24 [buys it]
  > The following developments stand out: installation of a new electrical distribution transformer at the Galván Plant, a new Safety Instrumented System for boilers and cryogenic operations, new medium-voltage switchgear at the Cryogenic Plant, and the upgrade of the excitation control system for the generators.
  https://www.sec.gov/Archives/edgar/data/931427/000114036125015473/ef20034691_20f.htm
- PIONEER POWER SOLUTIONS, INC. (PPSI) 2 hits, 10-K filed 2024-07-26 [makes it]
  Checked: low and medium voltage switchgear, switchboards, e-houses (E-Bloc)
  https://www.sec.gov/Archives/edgar/data/1449792/000149315224029269/form10-k.htm
- Sigma Lithium Corp (SGML) 1 hits, 40-F filed 2025-03-31 [buys it]
  https://www.sec.gov/Archives/edgar/data/1848309/000117184325001837/ex_796089.htm
- XINXU COPPER INDUSTRY TECHNOLOGY Ltd (reporting: current (20-F 2025-11-18, 0001213900-25-111691); annual report overdue (no 20-F for the fiscal year ended 2026-06-30 on file; due by 2026-10-31); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001213900-26-052849 (2026-05-06; a registration statement withdrawn), RW 0001213900-26-007637 (2026-01-26; a registration statement withdrawn), 8-A12B 0001213900-25-093513 (2025-09-30; a class registered for an exchange listing); formerly XXC (type unknown)) 1 hits, 20-F filed 2025-11-18 [supplies inputs or tools]
  Checked: copper busbars used in switchgear
  https://www.sec.gov/Archives/edgar/data/1875994/000121390025111691/ea0265744-20f_xinxu.htm
- ABB (SIX:ABBN; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) [research]
  > MV switchgear (UniGear, ZX, SafeGear), vacuum breakers
- AZZ Inc (AZZ) [research]
  > Custom switchgear, enclosures, MV/HV bus duct (Infrastructure Solutions)
- Beijing Creative Distribution Automation (Kelin) (SZSE:002350; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV switchgear and ring main units
- CG Power and Industrial Solutions (NSE:CGPOWER; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV switchgear
- COL Group (to be acquired by Eaton) (no ticker) [research]
  > MV SF6-free switchgear, grid automation, modular power; Turin, Milan, Bergamo, Catania
- Eaton (ETN) [research]
  > MV and LV switchgear, vacuum interrupters and breakers; buying COL Group
- Fuji Electric (TSE:6504; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV switchgear, power distribution
- GE Vernova (incl. Prolec GE) (GEV) [research]
  > Switchgear in Power Transmission and substation solutions
- HD Hyundai Electric (KRX:267260; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV/HV switchgear and transformers
- Hitachi Energy (Hitachi Ltd) (parent TSE:6501) [research]
  > MV and HV switchgear incl. AirPlus SF6-free GIS
- Hyosung Heavy Industries (KRX:298040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV/HV switchgear, GIS and transformers
- LS Electric (KRX:010120; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV/LV switchgear, e-houses, busway
- Larsen & Toubro (Electrical and Automation) (NSE:LT; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV and LV switchgear
- Meidensha (TSE:6508; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV switchgear and vacuum interrupters
- Mission Critical Group; Toshiba; Ormazabal (Velatia); Lucy Electric; Alfanar; Terasaki; Tavrida (no ticker) [research]
  > MV/LV switchgear and e-houses (privately held; names from knowledge, group entry)
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV switchgear and vacuum interrupters
- Powell Industries (POWL) [research]
  > Metal-clad and arc-resistant MV switchgear, MV breakers, PCRs, e-houses, bus duct
- Regal Rexnord (Thomson Power Systems) (RRX) [research]
  > Paralleling and transfer switchgear (low and medium voltage)
- Riot Platforms (ESS Metron) (RIOT) [research]
  > ESS Metron makes low and medium voltage switchgear and PDUs, mainly captive
- Schneider Electric (Euronext Paris:SU; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV switchgear (SM6, RM6, Premset, SF6-free), LV switchboards
- Siemens AG (XETRA:SIE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) [research]
  > MV switchgear (NXAIR, 8DJH, Blue GIS), Virginia plant with Jabil
- Sieyuan Electric (SZSE:002028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > MV/HV switchgear, GIS
- Zhejiang Chint Electrics (SSE:601877; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > LV and MV switchgear and breakers
- nVent Electric (Electrical Products Group) (NVT) [research]
  > Switchgear, enclosures and bus systems from Avail EPG

## Busway, bus duct, UPS, static switches and PDUs (white-space power)

After the site transformer and main switchgear bring power to the building, this layer carries it to every rack. The UPS (uninterruptible power supply) is a large cabinet of power electronics plus batteries that cleans the power and rides through grid blips until generators start. Static transfer switches flip a load between two feeds in milliseconds. PDUs and remote power panels are breaker cabinets that split big feeds into branch circuits. Busway is a metal track holding copper or aluminium bars with plug-in tap boxes, replacing cable runs so rows can be energised or reconfigured quickly. These are made by sheet-metal fabrication, copper/aluminium bar bending, plating, insulation, then assembly with breakers, IGBT/SiC power modules, capacitors, controls, and factory testing to UL/IEC. The market is dominated by a few global electrical groups (Vertiv, Schneider/APC, Eaton, ABB, Siemens, Legrand/Starline, Mitsubishi Electric, Delta) with a long tail of regional fabricators and Chinese UPS makers. It is hard mainly because of certification (UL 891/UL 1778/IEC 62040), sheet-metal and test capacity, copper, breakers and power semiconductors, and the speed hyperscalers want (prefabricated skids).

- EnerSys (ENS) 10 hits, also in our research, 10-K filed 2026-05-20 [supplies inputs or tools]
  Checked: batteries and energy systems for UPS applications
  > The Company identifies the following as its four operating segments, based on lines of business: • Energy Systems - uninterruptible power systems, or “UPS” applications for computer and computer-controlled systems, as well as telecommunications systems, switchgear and electrical control systems used in industrial facilities and electric utilities, large-scale energy storage and energy pipelines.
  https://www.sec.gov/Archives/edgar/data/1289308/000162828026036900/ens-20260331.htm
- Forgent Power Solutions, Inc. (FPS) 8 hits, also in our research, 10-Q filed 2026-11-12 [makes it]
  Checked: power distribution units, remote power panels, switchgear
  > Major product categories of electrical distribution equipment that the Company sells include automatic transfer switches, dry type transformers, electrical houses, generator connection cabinets, liquid filled transformers, panelboards, power distribution units, power skids, remote power panels, switchboards, switchgear, and tap boxes.
  https://www.sec.gov/Archives/edgar/data/2080126/000208012626000046/fps-20260930.htm
- AMETEK INC/ (AME) 6 hits, also in our research, 10-K filed 2026-02-17 [makes it]
  Checked: uninterruptible power systems
  > It is a leader in power quality monitoring and metering, uninterruptible power systems, programmable power equipment, electromagnetic compatibility test equipment, sensors for gas turbines, dashboard instruments for heavy trucks, and instrumentation and controls for the food and beverage industries.
  https://www.sec.gov/Archives/edgar/data/1037868/000103786826000016/ame-20251231.htm
- Eaton Corp plc (ETN) 4 hits, also in our research, 10-K filed 2024-02-29 [makes it]
  Checked: UPS and rack PDUs (via Tripp Lite)
  > Tripp Lite is a leading supplier of power quality products and connectivity solutions including single-phase uninterruptible power supply systems, rack power distribution units, surge protectors, and enclosures for data centers, industrial, medical, and communications markets in the Americas.
  https://www.sec.gov/Archives/edgar/data/1551182/000155118224000006/etn-20231231.htm
- FLEX LTD. (FLEX) 4 hits, also in our research, 10-K filed 2025-05-21 [makes it]
  Checked: busway, switchgear and power distribution via Anord Mardix
  > At data center facilities, Anord Mardix, a Flex company, offers a broad array of critical power capabilities including building information modelling and prefabricated construction and turnkey installation of switchgear, busway, power distribution and modular power pods, along with monitoring solutions and services.
  https://www.sec.gov/Archives/edgar/data/866374/000086637425000027/flex-20250331.htm
- Vertiv Holdings Co (VRT) 4 hits, also in our research, 10-K filed 2026-02-13 [makes it]
  Checked: busway and modular power infrastructure (SmartRun)
  > Our SmartRun overhead infrastructure portfolio accelerates data center build-outs through pre-engineered and modular power, busway, and integrated infrastructure solutions, enabling faster installation, improved quality, and greater scalability.
  https://www.sec.gov/Archives/edgar/data/1674101/000167410126000008/vrt-20251231.htm
- Snap One Holdings Corp. (reporting: terminated 2024-06-24 (15-12G 0001104659-24-074070); equity: delisted 2024-06-14 (25-NSE 0001354457-24-000406); former ticker SNPO) 2 hits, 10-K filed 2024-03-08 [only mentions it]
  > Many vendors have emerged, and may continue to emerge, to provide point products with advanced functionality for use in home and commercial applications, such as thermostats, lighting, power distribution units, doorbells, or surveillance systems that can be controlled by an application on a smartphone or control panel.
  https://www.sec.gov/Archives/edgar/data/1856430/000185643024000016/snpo-20231229.htm
- Accelevation Holdings Corp. (ACCV) 1 hits, also in our research, 10-Q filed 2026-11-13 [makes it]
  Checked: custom power distribution units and remote power panels
  > This acquisition enhances the Company’s data center power offerings, adding the design, manufacture, and installation of custom power distribution units, remote power panels, and other UL-certified power distribution solutions to the Company’s portfolio of Power Products and solutions.
  https://www.sec.gov/Archives/edgar/data/2141406/000162828026073820/accv-20260930.htm
- AirJoule Technologies Corp. (AIRJ, AIRJW (warrant)) 1 hits, also in our research, 10-Q filed 2026-11-16 [makes it]
  Checked: power distribution units, switchboards
  > Its products include closed-loop dry coolers for liquid cooling, UL-listed switchboards and control panels, coolant distribution units, power distribution units, server rack systems and modular solutions that integrate cooling and power equipment.
  https://www.sec.gov/Archives/edgar/data/1855474/000185547426000006/airj-20260930.htm
- Telesat Corp (TSAT) 1 hits, 20-F filed 2024-03-28 [buys it]
  > Some of our operations require continuous power supply, and, as a result, current and past operations at our earth stations and other technical facilities include fuel storage, and batteries for back -up generators and uninterruptible power systems.
  https://www.sec.gov/Archives/edgar/data/1845840/000121390024026869/f20f2023_telesatcorp.htm
- XINXU COPPER INDUSTRY TECHNOLOGY Ltd (reporting: current (20-F 2025-11-18, 0001213900-25-111691); annual report overdue (no 20-F for the fiscal year ended 2026-06-30 on file; due by 2026-10-31); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001213900-26-052849 (2026-05-06; a registration statement withdrawn), RW 0001213900-26-007637 (2026-01-26; a registration statement withdrawn), 8-A12B 0001213900-25-093513 (2025-09-30; a class registered for an exchange listing); formerly XXC (type unknown)) 1 hits, 20-F filed 2025-11-18 [supplies inputs or tools]
  Checked: copper busbar used in busway enclosures
  > In electrical power distribution, a copper busbar is used within various applications such as switchgear, panel boards and busway enclosures for the purpose of local high current power distribution.
  https://www.sec.gov/Archives/edgar/data/1875994/000121390025111691/ea0265744-20f_xinxu.htm
- Hubbell, ABB, Siemens, Mitsubishi Electric (6503.T), Fuji Electric (6504.T), Delta Electronics (2308.TW), LS Electric (010120.KS), Mersen (MRN.PA), Kehua Data (002335.SZ), Shenzhen Kstar (002518.SZ), Toshiba, Socomec/Riello/Piller (private), HD Hyundai Electric (no ticker) [research]
  > Hypothesis only: UPS, busway or low-voltage distribution; not verified in this pass (no search budget). Tickers are from my knowledge and unverified.
- IES Holdings (custom engineered solutions) (IESC) [research]
  > Metal-enclosed bus duct, custom power distribution equipment (mainly a contractor; manufacturing is a segment)
- Legrand (Starline busway, Raritan PDUs, UPS) (Euronext Paris:LR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Starline track busway, rack PDUs, UPS
- Pioneer Power Solutions (PPSI) [research]
  > Power electronics incl. UPS and e-Boost; transformers/switchgear
- Powell Industries (POWL) [research]
  > Switchgear, bus duct (isolated phase/non-segregated), power control rooms with PDUs; data center share of backlog rising
- Riot Platforms (ESS Metron, captive) (RIOT) [research]
  > LV/MV switchgear and PDUs, mostly for own use
- Schneider Electric (APC, Galaxy UPS, I-Line busway, Motivair) (Euronext Paris:SU; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > UPS, busway, PDUs, switchgear
- nVent Electric (NVT) [research]
  > Data center power distribution, racks, enclosures

Buyers (they say they purchase it): CoreWeave, Inc. (CRWV); Rackspace Technology, Inc. (RXT); EDENOR (EDN); Corvex, Inc. (MOVE); Scage Future (SCAG, SCAGW (warrant)); VivoPower PLC (VIVO)

## Laminated transformer cores (cut, stacked, step-lap)

A transformer core is the iron backbone that channels magnetic flux between the input and output windings. To keep energy losses low it is not one block of iron but a stack of hundreds of very thin sheets (laminations) of grain-oriented electrical steel (GOES), each coated with insulation. A core shop slits wide coils of steel into strips, cuts them to length at precise angles (mitred and step-lap joints, which let magnetic flux cross the joints with little loss), and stacks them into limbs and yokes, or winds amorphous ribbon into wound cores. The cutting machines are fast, but the work is exacting. Steel supply, cutting-line capacity and skilled labour all limit output, and a poor core makes the transformer noisy and lossy. Production is split between the transformer OEMs' own captive core shops and independent processors such as Worthington/Tempel and Indian and Mexican cutters. Because the steel is scarce, the core is hard to scale quickly, though it is less scarce than GOES itself.

- Worthington Steel, Inc. (WS) 6 hits, also in our research, 10-K filed 2026-07-30 [supplies inputs or tools]
  Checked: electrical steel laminations for transformer cores
  > We are a value-added processor of carbon flat-rolled steel and a producer of laser welded solutions and electrical steel laminations.
  https://www.sec.gov/Archives/edgar/data/1968487/000196848726000026/ws-20260531.htm
- Cleveland-Cliffs Inc. (CLF) [research]
  > The sole US GOES and amorphous-adjacent steel supplier. Core shop (Butler lamination) status not verified.
- Forgent Power Solutions (FPS) [research]
  > Transformers. Core steel is bought. In-house core cutting is not verified.
- HD Hyundai Electric (KRX:267260; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Captive core cutting and stacking, automated in its Ulsan plant
- Hyosung Heavy Industries (KRX:298040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Captive core processing (inferred, not verified)
- Ilijin Electric (KRX:103590; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Transformers using GOES cores, with captive core work (inferred)
- Mangal Electrical Industries (no ticker) [research]
  > CRGO slit coils and cut-to-length step-lap and mitred laminations
- PTTX (no ticker) [research]
  > Transformer cores, new Turkey base in 2026
- Prolec GE (GE Vernova) (no ticker) [research]
  > Captive core cutting for its own transformers (Goldsboro, Mexico)
- Virginia Transformer (no ticker) [research]
  > Captive core cutting (new machine at VTCR)
- Zhongneng Xingong Power Technology (Wuhan) (no ticker) [research]
  > Silicon-steel slitting and cross-cutting for transformer cores

Buyers (they say they purchase it): Equinox Gold Corp. (EQX); BHP Group Ltd (BHP, BHPLF (type unknown)); First Mining Gold Corp. (FFMGF); Integra Resources Corp. (ITRG); Osisko Development Corp. (OGG, OGGWZ (type unknown), OSDVF (type unknown)); Aura Minerals Inc. (AUGO (type unknown); reporting: current (20-F 2026-04-01, 0001171843-26-002127); equity security unresolved); RIO TINTO PLC (RIO, RTPPF (type unknown)); SOUTHERN COPPER CORP/ (SCCO)

## Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades

Silicon steel with a Goss texture and insulating coating; sets transformer no-load losses.

- CLEVELAND-CLIFFS INC. (CLF) 48 hits, also in our research, 10-Q filed 2026-10-20 [makes it]
  Checked: grain-oriented electrical steel (GOES)
  https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm
- Baoshan Iron & Steel (Baosteel, China Baowu) (SSE:600019; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Hi-B GOES; listed by Zhiyan as a main listed GOES maker
- Hunan Valin Steel (Hunan Hualing) (SZSE:000932; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Reported new GOES lines: phase 1 100 kt, phase 2 H1 2027
- JFE Steel (JFE Holdings) (TSE:5411; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GOES in Japan; with JSW in India, targeting 350 kt/yr
- JSW Steel (JSW Electrical Steel JV with JFE) (JSWSTEEL (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GOES at Vijayanagar and Nashik, jointly with JFE Steel
- NLMK / VIZ-Stal; Aperam South America (Timoteo); Acciai Speciali Terni; Tata Steel; Jiugang; Baotou Weifeng; Puyang (no ticker) [research]
  > Named in hint or search results as GOES makers. Not verified.
- Nippon Steel Corporation (TSE:5401; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Hi-B and domain-refined GOES; owner of US Steel, which plans a GOES line at Big River
- POSCO Holdings (POSCO, POSCO-Poggenamp Electrical Steel India JV) (PKX, KRX:005490) [research]
  > GOES at Pohang; 20-F lists POSCO-Poggenamp Electrical Steel Pvt (India). Product detail not read.
- Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) (PKOH) [research]
  > Induction heating and melting equipment; the filing names 'electrical steel processing' and 'electrical steel and power infrastructure' as end markets of its Engineered Products segment. Whether it supplies GOES annealing or coating line furnaces is not confirmed.
- Shougang Co., Ltd (Shougang Zhixin / Qian'an) (SZSE:000959; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Hi-B and laser-refined GOES (Qian'an); named in the Zhiyan list
- Stalprodukt S.A. (WSE:STP; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Named in the node hint as a GOES maker; not confirmed by any source I read
- thyssenkrupp Electrical Steel (Gelsenkirchen, Isbergues) (parent XETRA:TKA) [research]
  > Hi-B GOES (Powercore, Isovac)

Buyers (they say they purchase it): BICYCLE THERAPEUTICS PLC (BCYC); TTEC Holdings, Inc. (TTEC); TXNM ENERGY INC (TXNM); ACUITY INC. (DE) (AYI); Kalaris Therapeutics, Inc. (KLRS); BROADRIDGE FINANCIAL SOLUTIONS, INC. (BR); Direct Digital Holdings, Inc. (DRCT); Mosaic ImmunoEngineering Inc. (CPMV)

## Amorphous metal ribbon (iron-based, e.g. Metglas)

Amorphous metal ribbon is an iron-boron-silicon alloy cast as a very thin foil, about 20-25 micrometres thick. A jet of molten alloy is dropped onto a fast-spinning cooled copper wheel and freezes at about a million degrees per second, so the atoms never form crystals. Wound into the magnetic core of a distribution transformer, it wastes far less energy when the transformer is idle but energised (no-load loss), roughly 60-80% less than conventional grain-oriented electrical steel (GOES). That matters for transformers that sit energised around the clock. The ribbon is hard to make because the casting must stay stable and give a flawless, uniform thin ribbon, and the finished material is brittle and has to be annealed in a magnetic field. It is also costly: the 10-K of Forgent Power Solutions says amorphous steel is significantly more expensive than GOES. Supply is concentrated in Proterial (Metglas, Japan/US) and Chinese casters led by Qingdao Yunlu and AT&M (Antai). Proterial says it supplies the large majority of the Western market; I could not verify that figure, so it is hypothesis. Amorphous is a niche for dense utility and data-centre distribution transformers, not for large power transformers.

- CLEVELAND-CLIFFS INC. (CLF) 8 hits, 10-K filed 2025-02-25 [only mentions it]
  > The originally proposed distribution transformer rule would have required the use of amorphous metal in nearly all transformer production in the U.S., putting demand for our GOES product at serious risk.
  https://www.sec.gov/Archives/edgar/data/764065/000076406525000058/clf-20241231.htm
- Forgent Power Solutions, Inc. (FPS) 2 hits, 10-K filed 2026-09-15 [buys it]
  > Meeting the new standards will require using amorphous steel, rather than grain-oriented electrical steel, in a portion of our transformer products.
  https://www.sec.gov/Archives/edgar/data/2080126/000208012626000035/fps-20260630.htm
- M2i Global, Inc. (MTWO) 1 hits, 10-K filed 2025-02-27 [only mentions it]
  > The full list of critical materials includes aluminum, cobalt, copper*, dysprosium, electrical steel* (grain-oriented electrical steel, non-grain-oriented electrical steel, and amorphous steel), fluorine, gallium, iridium, lithium, magnesium, natural graphite, neodymium, nickel, platinum, praseodymium, terbium, silicon*, and silicon carbide* (asterisked materials are unique to the critical materials list).
  https://www.sec.gov/Archives/edgar/data/1753373/000149315225008533/form10-k.htm
- Advanced Technology & Materials Co. (AT&M, Antai Technology) (Shenzhen:000969; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Amorphous and nanocrystalline ribbon and strip; AT&M's ownership is by China Iron & Steel Research Institute (CISRI) and its ticker 000969 comes from my knowledge, not from a source I read
- Proterial, Ltd. (Metglas Inc., Conway SC) (no ticker) [research]
  > Metglas Fe-based amorphous ribbon for transformer cores (casting in Japan and the US; India plant planned)
- Qingdao Yunlu Advanced Materials Technology Co. (Shanghai STAR:688190; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Amorphous and nanocrystalline ribbon, strips and cores (identified from the map and the engine's known list; Yunlu's own product page not opened)

Buyers (they say they purchase it): VICTORY CLEAN ENERGY, INC. (reporting: reports not current (latest periodic report 10-Q 2024-11-19, 0001079973-24-001590; more than 15 months old); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001079973-24-000028 (2024-01-05; item 2.01), 8-K 0001213900-18-010101 (2018-08-02; item 2.01), 8-A12G 0001628280-18-007077 (2018-05-23; a class registered under section 12(g)); formerly VYEY (type unknown))

## Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC)

Every transformer is two or more coils of insulated metal wire wound around an iron core; the coils are the 'windings' and they carry the current that is stepped up or down. For small and distribution units this is ordinary enamelled round or flat copper wire (magnet wire) or aluminium strip. Large power transformers (the grid and data-centre substation units) carry thousands of amps, so the conductor is a continuously transposed cable (CTC): many thin flat enamelled copper strands bundled and braided so each strand takes every position in the bundle in turn, which cuts eddy-current heating, then wrapped in insulating paper. It is made by drawing copper rod into flat wire, coating it with enamel in long ovens, then bundling and transposing it on special machines, followed by paper wrapping. Production is a mix of large wire groups (Furukawa/Essex, Sumitomo, Prysmian, Proterial, Chinese flat-wire makers) and a small set of CTC specialists (Apar, Hongyuan, von Roll/Isovolta, Elektrisola, Synflex and others); it is hard because enamel layers must be pinhole-free over kilometres of wire, the transposition machines are specialised, and EHV transformer makers qualify each source over multi-year cycles. Copper is the main cost, so prices follow the LME/COMEX metal plus a conversion margin.

- Polar Power, Inc. (POLA) 6 hits, 10-K filed 2026-04-15 [buys it]
  > ...ions and meet all UL2200 standards. To maximize operational life, we incorporate (over and above our competition) the following: ● all aluminum, powder coated, enclosure with stainless hardware, which is lightweight and corrosion resistant; ● 105 C rated signal wire, tinned copper strands; ● stainless steel braided covering hoses for fuel and coolant lines; ● Class 220 C magnet wire for alternator windings; ● watertight connectors in place of terminal strips and other non-sealed connectors; and ● our proprietary Supra Controller™ modules that are environmentally sealed............................
  https://www.sec.gov/Archives/edgar/data/1622345/000149315226016671/form10-k.htm
- Apar Industries (APARINDS (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > CTC and transformer winding wire (conductors segment), with enamelled wire
- Elektrisola (no ticker) [research]
  > Fine and enamelled wire, CTC
- Furukawa Electric (owner of Essex Furukawa Magnet Wire) (TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Magnet wire (Furukawa Magnet Wire, Essex Furukawa) incl. rectangular wire for transformers
- Jinbei Electric (金杯电工) (Shenzhen:002533; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Flat magnet wire for transformers and EV motors, cables
- Precision Wires India (PRECWIRE (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Winding wires and CTC (my knowledge, unverified)
- Proterial (formerly Hitachi Metals) (no ticker) [research]
  > Magnet wire (rectangular and enamelled)
- Prysmian (Essex/Encore) (PRYMF (type unknown), Borsa Italiana:PRY; not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) [research]
  > Magnet wire and building wire (Encore); mainly cable
- Ram Ratna Wires (RAMRAT (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Winding wires (my knowledge, unverified)
- Southwire (no ticker) [research]
  > Magnet wire (map says private)
- Sumitomo Electric Industries (TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company)) [research]
  > Enamelled and magnet wire (Sumitomo Electric Wintec)
- WEG S.A. (B3:WEGE3; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Enamelled wire for own transformers and motors (captive; my knowledge)
- Zhejiang Hongyuan (Hongyuan Co., 宏远股份) (Beijing Stock Exchange:920018; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Transformer magnet wire, CTC (transposed conductor), paper-insulated wire
- von Roll / Isovolta (no ticker) [research]
  > Paper-insulated conductors and CTC, insulation systems

Buyers (they say they purchase it): Kontoor Brands, Inc. (KTB); UPAY (UPYY); Despegar.com, Corp. (reporting: terminated 2025-05-27 (15F-12B 0000950103-25-006429); equity: delisted 2025-05-15 (25-NSE 0000876661-25-000335); former ticker DESP); ITC Holdings Corp. (reporting: current (10-Q 2026-11-03, 0001317630-26-000022); equity: delisted 2016-10-14 (8-K 0001104659-16-150305)); NORFOLK SOUTHERN CORP (NSC); NORTHWEST BIOTHERAPEUTICS INC (NWBO); PENNANTPARK INVESTMENT CORP (PNNT); PennantPark Floating Rate Capital Ltd. (PFLT, PFLA (debt))

## Transformer board, pressboard and insulation paper (cellulose)

Every large oil-filled transformer is wrapped in layers of specially made paper and thick cardboard-like board. This cellulose (wood-fibre) insulation keeps the high-voltage windings apart from each other and from the steel core, and it holds shape under enormous short-circuit forces while soaked in hot insulating oil. It is made like paper: very clean, low-conductivity softwood kraft pulp is formed into sheets or thick board on a paper machine, pressed and dried (thick blocks are glued up from many layers), then cut and moulded into rings, barriers and spacers. It looks like a commodity but is not: impurities cause electrical breakdown, so board must pass strict purity, density and ageing tests, and customers take years to approve a new source. A small group of specialists (Weidmann, Hitachi Energy in-house plants, Delfort, Cottrell and a few Chinese and Japanese makers) supply the world, so board can become a hidden bottleneck as transformer factories expand. Capacity figures are not public, so this map is hypothesis-grade.

- Ahlstrom (electrotechnical papers) (no ticker) [research]
  > Electrical insulating kraft paper (transformer use not verified)
- Chinese pressboard makers (names unresolved) (no ticker) [research]
  > Transformer board for domestic OEMs
- Cottrell Paper Company (no ticker) [research]
  > Pressboard (named in map record as Pucaro/Cottrell); scope unverified
- Delfort Group (Pucaro legacy brand, unverified) (no ticker) [research]
  > Electrical insulation papers and pressboard; adding new pressboard machine
- DuPont (Nomex aramid paper; substitute, not cellulose) (DD) [research]
  > Nomex aramid insulation paper
- Hitachi Energy (in-house pressboard plants incl. Ludvika, Mysore; Ontario planned) (parent TSE:6501) [research]
  > Captive and some merchant pressboard and insulation for own transformers
- Nippon Kodoshi Corporation (TSE:3891; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Cellulose specialty and electrical insulating papers; transformer role unverified (own knowledge)
- Weidmann Electrical Technology (Weidmann Holding AG) (no ticker) [research]
  > Transformerboard, pressboard, insulating paper and moulded insulation components; plants in Switzerland, US, China, India and elsewhere

## High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials

Insulated feed-throughs that carry HV leads out of the tank.

- Huntsman CORP (HUN) 6 hits, also in our research, 10-K filed 2026-02-18 [supplies inputs or tools]
  Checked: epoxy-based insulating materials for insulators and bushings in electrical power applications
  > We are a leading global supplier of insulating materials for motors, generators, switchgears, distribution and instrument transformers, and insulators and bushings for electrical power applications.
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- BHEL (no ticker) [research]
  > OIP condenser bushings 52-525 kV
- CG Power and Industrial Solutions (listing not verified; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > RIP bushings (claims ~650% capacity increase in 12 months)
- Hitachi Energy (parent TSE:6501) [research]
  > OIP, RIP and dry bushings to 800 kV AC and HVDC; also captive supply for its transformers
- Standex International (Grid Technologies) (SXI) [research]
  > Instrument transformers, current sensors and bushings (small grid-tech segment)
- TARIL (Transformers and Rectifiers India) (no ticker) [research]
  > Plans bushings (OIP, RIP, RIF to 800 kV) in Gujarat
- Trench Group (incl. HSP US, Hochspannungsgeraete Porz) (no ticker) [research]
  > RIP/dry and OIP bushings to 800 kV, instrument transformers
- Yash Highvoltage (no ticker) [research]
  > RIP/RIS and OIP bushings up to 245 kV, extending to 550 kV

Buyers (they say they purchase it): ASIA PACIFIC WIRE & CABLE CORP LTD (APWC); Blue Moon Metals Inc. (BMM)

## On-load tap changers and de-energized tap changers for power transformers

Mechanisms that change turns ratio under load; a mechanical component whose reliability utilities audit.

- EVERSOURCE ENERGY (ES) 8 hits, 10-Q filed 2026-11-06 [buys it]
  > The new 115/13.8-kV, 35,000 square foot substation will be located in an underground vault and includes three distribution power transformers supplying thirty-six distribution circuits.
  https://www.sec.gov/Archives/edgar/data/72741/000162828026071541/es-20260930.htm
- AMERICAN SUPERCONDUCTOR CORP /DE/ (AMSC) 6 hits, 10-K filed 2026-05-27 [buys it]
  > This includes oil-filled transformers up to 36 kV, dry-type transformers for indoor and safety-critical applications, and power transformers up to 245 kV and 250 MVA for transmission and large industrial uses.
  https://www.sec.gov/Archives/edgar/data/880807/000143774926018542/amsc20260331_10k.htm
- QUANTA SERVICES, INC. (PWR) 5 hits, 10-K filed 2026-02-19 [buys it]
  > ...ibution equipment for the 7 electric utility industry (primarily included in the Electric segment); a business that provides services and equipment related to aerial telecommunications infrastructure and networks (primarily included in the Electric segment); a business that provides services related to fiber optic networks (primarily included in the Electric segment); and a business that specializes in designing, manufacturing, and distributing liquid-filled power transformers primarily for electrical companies and utilities (primarily included in the Electric segment)............................
  https://www.sec.gov/Archives/edgar/data/1050915/000105091526000006/pwr-20251231.htm
- ESCO TECHNOLOGIES INC (ESE) 4 hits, 10-K filed 2026-11-30 [only mentions it]
  > Morgan Schaffer designs, develops, manufactures and markets an integrated offering of dissolved gas analysis, oil testing and data management solutions which enhance the ability of electric utilities to accurately monitor the health of critical power transformers.
  https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm
- GE Vernova Inc. (GEV) 4 hits, 10-K filed 2026-01-29 [buys it]
  > Several of the key offerings in this segment, for example, include our high-voltage direct current transmission (HVDC) and alternating current substation solutions, power transformers, switchgear, synchronous condensers, and our grid automation related products and services.
  https://www.sec.gov/Archives/edgar/data/1996810/000199681026000015/gev-20251231.htm
- ReNew Energy Global plc (RNW) 4 hits, 20-F filed 2026-07-30 [buys it]
  > For utility-scale solar energy projects, commissioning involves testing the inverters and power transformers and integrating them within the project and with the transmission system.
  https://www.sec.gov/Archives/edgar/data/1848763/000119312526325073/rnw-20260331.htm
- SPX Technologies, Inc. (SPXC) 4 hits, 10-K filed 2025-02-26 [buys it]
  > ...f the Spin-Off held the businesses comprising our Flow Technology reportable segment, our Hydraulic Technologies business, and certain of our corporate subsidiaries. Based on a review of our portfolio of businesses, and the belief that a recovery within the power generation markets was unlikely in the foreseeable future, we decided in 2015 that our strategic focus would be on our (i) scalable growth businesses that serve the heating, ventilation and cooling (“HVAC”) and detection and measurement markets and (ii) power transformers and process cooling systems businesses............................
  https://www.sec.gov/Archives/edgar/data/88205/000008820525000007/spxc-20241231.htm
- POSCO HOLDINGS INC. (PKX) 3 hits, 20-F filed 2026-04-29 [only mentions it]
  > Silicon Steel Sheets Silicon steel sheets are used mainly in the manufacture of power transformers and generators, rotating machines and electric motors.
  https://www.sec.gov/Archives/edgar/data/889132/000119312526188766/d26797d20f.htm
- Enel Chile S.A. (ENIC) 2 hits, 20-F filed 2025-04-29 [buys it]
  > ​ In progress ​ 7,715 ​ — ​ 7,715 ​ 2,580 ​ 11-30-2022 ​ 10,295 ​ ​ ​ ​ Nests and Others ​ In progress ​ 1,590 ​ — ​ 1,590 ​ 6,010 ​ 11-30-2022 ​ 7,600 ​ ​ Silica gel replacement in power transformers ​ Considers the replacement of silica gel (hygroscopic salt) to one (1) power transformer.
  https://www.sec.gov/Archives/edgar/data/1659939/000155837025005756/enic-20241231x20f.htm
- Kenon Holdings Ltd. (KEN) 2 hits, 20-F filed 2026-03-30 [only mentions it]
  > AD/CVD duties have also been placed on large power transformers from South Korea.
  https://www.sec.gov/Archives/edgar/data/1611005/000117891326001842/zk2634883.htm
- SOLV Energy, Inc. (MWH) 2 hits, 10-K filed 2026-03-25 [only mentions it]
  > For example, the availability of power transformers utilized in electric power plants has been negatively impacted by the inability of manufacturers to meet current market demand, which has increased and is expected to continue to increase.
  https://www.sec.gov/Archives/edgar/data/2065636/000119312526124117/d31834d10k.htm
- FORTUNA SILVER MINES INC (FSM) 1 hits, 40-F filed 2024-03-28 [buys it]
  > Energy requirements at the operation are provided by a State power line of 115 kV which supplies two power transformers of 7 to 8 MVA capacity.
  https://www.sec.gov/Archives/edgar/data/1341335/000155837024004237/tmb-20231231xex99d1.htm
- ABB (SIX:ABBN; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) [research]
  > Vacuum interrupters; Mitsubishi lists interrupters for OLTC
- Elprom Heavy Industries (no ticker) [research]
  > OLTCs (named in market report listing as major global maker)
- Hitachi Energy (ABB Power Grids heritage; owned by Hitachi) (no ticker) [research]
  > UZ/VUCG tap changers (own brand) for in-house and third-party transformers
- Hyosung Heavy Industries (tap changers) (listing not verified (research names KRX); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > OLTCs (mentioned as capturing regional procurement share)
- Maschinenfabrik Reinhausen GmbH (MR) (no ticker) [research]
  > OLTCs (vacuum and oil), drives, motor-drives, monitoring; ~50% global share per broker snippet
- Mitsubishi Electric (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters; Mitsubishi lists interrupters for OLTC
- Shandong/Jiangsu Huaming Power Equipment (华明装备) (SZSE:002270; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > On-load tap changers (core business, incl. vacuum OLTCs), de-energized tap changers, transformer accessories
- Suzhou Silver Technology (no ticker) [research]
  > OLTCs (named in market report)

Buyers (they say they purchase it): CEMENTOS PACASMAYO SAA (CPAC); Innate Pharma SA (IPHA, IPHYF (type unknown)); SolarMax Technology, Inc. (SMXT); EDENOR (EDN)

## Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators)

A power transformer is a steel core and copper windings sitting in a sealed, welded steel box (the tank) filled with insulating oil. The tank holds the oil and active part, carries the weight and short-circuit forces, and must be leak-tight for 30-40 years. Radiators (banks of thin pressed-steel panels or corrugated fins bolted or welded to the tank) shed the heat the oil carries away; the cover, conservator (an oil expansion drum) and fittings complete the enclosure. They are made by cutting and bending carbon-steel plate and sheet, welding with certified procedures, stress-relieving large tanks, then vacuum, pressure and leak testing and painting. The work is low-tech compared with cores or windings but needs large floor space, cranes, skilled welders and QA. Most big transformer OEMs (Hitachi Energy, Siemens Energy, GE Vernova/Prolec, Hyosung, HD Hyundai Electric, LS Electric, Chinese majors) fabricate in house; independent tank and radiator shops (India, Turkey, Eastern Europe, US Midwest) supply smaller OEMs and overflow. It is rarely the hardest bottleneck but can be a local one when welders and heavy-fab floor space are short. Evidence on this node is thin; most maker information below is hypothesis.

- ArcelorMittal (MT, AMSYF (type unknown), ARCXF (type unknown)) 6 hits, 20-F filed 2026-03-06 [only mentions it]
  > Its products are mainly used in the automotive industry and in household appliances, tubes, containers, radiators and construction.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- MODINE MANUFACTURING CO (MOD) 6 hits, 10-K filed 2026-05-27 [makes it]
  Checked: transformer oil coolers and radiators for power transmission markets
  > Modine’s “Turbotube” radiators became standard equipment on the famous Ford Motor Company Model T.
  https://www.sec.gov/Archives/edgar/data/67347/000110465926066795/mod-20260331x10k.htm
- Ares Group (no ticker) [research]
  > Transformer tanks (Turkey, Serbia planned) and transformer cooling fans
- Atlanta Electricals Ltd (ATLANTA (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Transformer tanks and radiators (robotic facility) alongside power and distribution transformers; may be mainly captive
- Hi-Tech Radiators (no ticker) [research]
  > Transformer radiators and tanks
- Hitachi Energy / Siemens Energy / GE Vernova-Prolec / Hyosung Heavy / HD Hyundai Electric / LS Electric (no ticker) [research]
  > Captive tank and radiator fabrication for their own transformers (hypothesis from industry practice)
- Sieyuan Electric (SZSE:002028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Transformers; tanks presumed in-house

Buyers (they say they purchase it): Kingfish Holding Corp (reporting: current (10-Q 2026-08-14, 0001477932-26-005001); equity: delisted 2010-01-15 (8-K 0001165527-10-000043)); AUTOZONE INC (AZO); IES Holdings, Inc. (IESC); Solaris Energy Infrastructure, Inc. (SEI)

## Insulating oil: naphthenic mineral oil, natural esters and synthetic esters

Insulating oil fills the tank of a liquid-filled transformer. It insulates between the live windings and the grounded tank, and carries heat to the radiators. Most is naphthenic mineral oil, a petroleum product from special crudes that stays fluid in cold and resists breakdown; very few refineries make it. Natural esters (soy, rapeseed, sunflower oil, refined and additised) and synthetic esters (fatty acids reacted with alcohols) cost more but ignite at much higher temperatures, so they are chosen for indoor, urban and data-center sites. A handful of specialist suppliers dominate, and expansion is slow because suitable base oil comes from few niche refineries and each transformer maker must approve a fluid. Caveat: this pass used one web search, SEC searches and prior knowledge, so non-SEC facts are hypothesis.

- KOREA ELECTRIC POWER CORP (KEP) 3 hits, 20-F filed 2026-04-29 [buys it]
  > For example, under the Persistent Organic Pollutants Management Act enacted in 2007, we are required to remove polychlorinated biphenyl, or PCBs, a toxin, from the insulating oil of our transformers by 2027.
  https://www.sec.gov/Archives/edgar/data/887225/000119312526190113/d86100d20f.htm
- [note kept private]
  > Jersey City, New Jersey Subsurface Feeder Cable Matter In October 2016, a discharge of dielectric fluid from subsurface feeder cables located in the Hudson River near Jersey City, New Jersey, was identified and reported to the NJDEP.
  https://www.sec.gov/Archives/edgar/data/788784/000162828024006885/pseg-20231231.htm
- Calumet, Inc. (CLMT) [research]
  > Naphthenic lubricating oils including transformer oil base (Shreveport, Princeton, Cotton Valley, Louisiana, per 10-K product list)
- Cargill (FR3 natural ester) (no ticker) [research]
  > Envirotemp FR3 natural ester fluid
- Ergon Refining / Ergon, Inc. (no ticker) [research]
  > Naphthenic base and transformer oils (named by Calumet as primary competitor)
- Martin Midstream Partners (MMLP) [research]
  > Naphthenic lubricants from Smackover, Arkansas refinery, 7,700 bpd (Cross Oil); transformer-grade share not stated
- Nynas AB (no ticker) [research]
  > Naphthenic transformer oil (Nytro); owned by Neste/Finnish and Venezuelan PDVSA interests historically
- Petro-Canada Lubricants (HF Sinclair) (no ticker) [research]
  > Paraffinic and some naphthenic-type electrical oils (hypothesis)
- Shell, Idemitsu, ENEOS, Sinopec, PetroChina Kunlun, Apar Industries, Gandhar Oil, Savita Oil (no ticker) [research]
  > [note kept private]

Buyers (they say they purchase it): CONSOLIDATED EDISON INC (ED); NextDecade Corp (NEXT); CLEVELAND-CLIFFS INC. (CLF); Worthington Steel, Inc. (WS); AMTECH SYSTEMS INC (ASYS); GoPro, Inc. (GPRO); Liberty Energy Inc. (LBRT); PURE CYCLE CORP (PCYO)

## Vacuum interrupters and vacuum circuit breaker poles

Sealed contact bottles that break MV current.

- POWELL INDUSTRIES INC (POWL) 3 hits, 10-K filed 2026-11-17 [makes it]
  Checked: medium-voltage vacuum circuit breakers and switchgear
  > For example, Powell’s expertise in vacuum circuit breaker engineering is internationally recognized, and leveraging this expertise in the development of new products will help us expand into a broader range of application spaces and industry sectors.
  https://www.sec.gov/Archives/edgar/data/80420/000008042026000143/powl-20260930.htm
- ABB Ltd (SIX:ABBN; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) [research]
  > [note kept private]
- Chengdu Xuguang Electronics (旭光电子) (SSE:600353; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters and ceramic parts (named in market-report vendor lists). Ticker and listing come from my own knowledge, not from the search.
- Eaton Corporation plc (ETN) [research]
  > [note kept private]
- Maschinenfabrik Reinhausen (MR) (no ticker) [research]
  > Its own OLTC-specific vacuum interrupters ('Advanced Interrupter Technology') used in VACUTAP. Captive supply.
- Meidensha Corporation (TSE:6508; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters and vacuum circuit breakers (including 'green' SF6-free HV VCBs). Sells interrupters externally from North America.
- Mitsubishi Electric Corporation (TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]
- Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) (SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters (MV, with 126 kV and 252 kV in development). Largest Chinese maker by its own claim.
- Siemens AG (XETRA:SIE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) [research]
  > [note kept private]
- Toshiba (private since 2023) (no ticker) [research]
  > Vacuum interrupters named in market lists. Ownership statement is from my own knowledge.
- Wuhan Feite (no ticker) [research]
  > Listed in directory only. Not independently confirmed.

## SF6-free insulating gases and clean-air switchgear (fluoronitrile mixtures, dry air)

Switchgear is the heavy electrical equipment that switches and protects power circuits in a data center substation. Compact versions seal the live parts in a tank of gas that insulates them and snuffs out electric arcs. For decades that gas was sulfur hexafluoride (SF6), a greenhouse gas about 25,000 times as potent as CO2. The EU F-gas Regulation 2024/573 and similar rules push it out. Replacements are blends of CO2 and oxygen with a small amount of a fluorinated chemical (fluoronitrile 'g3' at GE Vernova, fluoroketone 'AirPlus' at Hitachi Energy), or plain dry air combined with vacuum switching (ABB, Siemens, Schneider, Eaton, Mitsubishi Electric). The fluorinated additives come from a few fluorochemical plants. 3M, the original maker of both (Novec 4710 and 5110), announced an exit from PFAS manufacturing by end 2025, so supply moved to successors. Dry-air designs need no special chemical but make bigger equipment and rely on vacuum interrupters. Switchgear OEMs dominate the finished product. The additive supply is concentrated and PFAS-regulated, which makes it hard to scale. Most statements here are from general knowledge (hypothesis); only one web search was allowed and it did not confirm maker details.

- GENERAL ELECTRIC CO (GE) 4 hits, 10-Q filed 2024-04-23 [makes it]
  Checked: SF6-free switchgear (in development)
  > We secured a position in the rapidly growing offshore interconnection market with new products and technology supporting a 2 GW HVDC solution standard and are developing new technology, such as Grid-forming Static Synchronous Compensators and SF6-free switchgears, that solves for a denser, more resilient, stable and efficient electric grid; a grid with lower future greenhouse gas emissions.
  https://www.sec.gov/Archives/edgar/data/40545/000004054524000113/ge-20240331.htm
- EVERSOURCE ENERGY (ES) 2 hits, 10-K filed 2026-02-17 [buys it]
  > ...ssions from 2018 through 2024 from initiatives including improved energy efficiency at our buildings, utilizing alternative fuels and introducing more hybrid and electric vehicles into the company fleet, reducing emissions of methane by replacing leak-prone natural gas pipes, improving maintenance of SF6 gas-insulated electrical equipment and piloting innovative SF6-free technologies thereby reducing SF6 emissions, and supporting the overall interconnection of clean energy to the region thereby helping reduce the carbon intensity of line losses across the electric grid............................
  https://www.sec.gov/Archives/edgar/data/72741/000162828026008461/es-20251231.htm
- ABB (SIX:ABBN; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company)) [research]
  > SF6-free MV switchgear using dry air (UniSec Air, SafeRing Air)
- GE Vernova (GEV) [research]
  > SF6-free GIS using g3 (fluoronitrile/CO2/O2) gas mixture; finished switchgear, not the additive chemical
- Hitachi Energy (AirPlus) (no ticker) [research]
  > SF6-free GIS using AirPlus (C5-FK/CO2/O2) mixture; finished switchgear
- Siemens Energy (XETRA:ENR; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) [research]
  > Blue GIS (clean air, vacuum interrupter) HV switchgear; Siemens AG also dry-air MV

Buyers (they say they purchase it): GE Vernova Inc. (GEV)

## Copper and aluminum conductor (bar, rod, busbar stock)

Copper and aluminum conductor stock is the metal that carries current inside transformers, switchgear and busway. It comes as continuous cast rod (about 8 mm, the feedstock for drawing wire) and as flat or rectangular bar and busbar (solid strips that carry heavy current inside cabinets and bus ducts). Rod is made by melting refined cathode copper (or aluminum ingot) and casting and rolling it continuously; bar is extruded, rolled or drawn, and often tin- or silver-plated at contact points. The underlying metal is a global commodity dominated by miners and smelters (Freeport, Southern Copper, Codelco, KGHM, Aurubis, Hydro, Alcoa). Rod and bar fabrication is fragmented and regional: integrated miners, cable makers and brass-mill style fabricators. The difficulty is less process than price and supply: copper hit records in 2026 and refined supply is geographically concentrated; electrical grade needs high purity (ETP, 99.9%+) and tight dimensions and temper.

- Koppers Holdings Inc. (KOP) 24 hits, 10-Q filed 2026-11-06 [only mentions it]
  > The primary risks that we manage by using derivative instruments are commodity price risk associated with copper, fuel oil, foreign currency exchange risk and interest rate risk associated with variable rate borrowings.
  https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm
- ITT INC. (ITT) 23 hits, 10-Q filed 2026-11-05 [only mentions it]
  > and its trading partners, political and social unrest, and the availability and fluctuations in prices of energy and commodities, including steel, oil, copper and tin; • the imposition of new or increased tariffs by the U.S.
  https://www.sec.gov/Archives/edgar/data/216228/000021622826000076/itt-20261003.htm
- KAISER ALUMINUM CORP (KALU) 21 hits, 10-Q filed 2026-10-22 [unclear]
  > ...d EBITDA Earnings before interest, taxes, depreciation and amortization adjusted for non-run-rate items Aero/HS Products 2000, 7000 and certain 6000 series alloy products used in the Aerospace, Defense, Space and other end markets requiring high strength applications Alloy(s) Certain metals such as copper, zinc, magnesium, manganese and silicon added to primary aluminum to obtain certain attributes AOCI Accumulated other comprehensive income (loss) ASC Accounting Standards Codification ASU Accounting Standards Update Automotive Extrusions 6000 series extruded aluminum products used in automoti...
  https://www.sec.gov/Archives/edgar/data/811596/000119312526429090/kalu-20260930.htm
- Shoals Technologies Group, Inc. (SHLS) 20 hits, 10-Q filed 2026-11-04 [buys it]
  > Tariffs and other trade restrictions may increase the cost of raw materials and components used in our products, including copper, aluminum and other materials, and may also result in higher supplier prices, changes in sourcing arrangements or disruptions to our supply chain.
  https://www.sec.gov/Archives/edgar/data/1831651/000183165126000123/shls-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [buys it]
  > We are a large buyer of gold and other commodity materials, including substrates and copper.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- KADANT INC (KAI) 16 hits, 10-Q filed 2026-11-10 [only mentions it]
  > Department of Commerce has imposed tariffs of 50% on numerous categories of steel, aluminum, and copper products, under Section 232 of the Trade Expansion Act of 1962, and has expanded these tariffs to include certain derivative products subject to a 25% tariff.
  https://www.sec.gov/Archives/edgar/data/886346/000088634626000064/kai-20261003.htm
- Aurubis (Xetra:NDA; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Copper wire rod and shapes (busbar profiles), per IEA note on rod fabrication.
- Freeport-McMoRan (FCX) [research]
  > Continuous cast copper rod from its own cathode (Freeport Copper Products).
- KGHM Polska Miedz (WSE:KGH; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Copper wire rod (Cu-OFE and ETP) from own cathode (knowledge).
- Mueller Industries (MLI) [research]
  > Copper and brass bar, rod and shapes (from knowledge; not verified in this pass).
- Prysmian (incl. Encore Wire) (PRYMF (type unknown), Borsa Italiana:PRY; not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line) [research]
  > Copper rod in-house for wire and cable (Encore rod mill in Texas, from knowledge).
- Southern Copper (SCCO) [research]
  > Refined copper rod from a copper rod plant in Mexico; also lists copper busbar in an exhibit.
- Southwire (no ticker) [research]
  > Copper rod, wire and cable (knowledge).
- Steel Dynamics (STLD) [research]
  > Operates a copper rod manufacturing facility (per management bio in 10-K; scale unknown).
- Wieland-Werke (no ticker) [research]
  > Copper bar, rod and busbar stock (knowledge).
- Xinxu Copper Industry Technology (Anhui Xinxu) (reporting: current (20-F 2025-11-18, 0001213900-25-111691); annual report overdue (no 20-F for the fiscal year ended 2026-06-30 on file; due by 2026-10-31); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001213900-26-052849 (2026-05-06; a registration statement withdrawn), RW 0001213900-26-007637 (2026-01-26; a registration statement withdrawn), 8-A12B 0001213900-25-093513 (2025-09-30; a class registered for an exchange listing)) [research]
  > T2 copper busbars, tin-plated copper bars, copper rods, electrolytic copper and aluminum bar; direct busbar maker.

Buyers (they say they purchase it): Lucid Group, Inc. (LCID); RELIANCE, INC. (RS); Star Gold Corp. (SRGZ); AURA SYSTEMS INC (AUSI (type unknown); reporting: current (10-Q 2026-10-20, 0001213900-26-111064); equity security unresolved); Ryerson Holding Corp (RYZ); Greenwave Technology Solutions, Inc. (GWAV); STANDEX INTERNATIONAL CORP/DE/ (SXI); ZHEN DING RESOURCES INC. (RBTK)

## High-voltage porcelain, alumina ceramic and silicone-rubber housings

This is the hard outer shell that lets high voltage pass into or out of a transformer or breaker without leaking to ground. It must not conduct, must shed water and pollution, survive arcing and temperature swings, and not crack under pressure. Porcelain is made by shaping a clay, feldspar and quartz mix, glazing it and firing it in a kiln for days; large hollow pieces often crack, so yield is the cost driver. Vacuum interrupter envelopes are higher-purity alumina with a metal coating, brazed to copper end caps so a vacuum holds for decades. Composite housings mould silicone rubber over a glass-fibre tube, are lighter and shatter-resistant, and are the main substitute. NGK of Japan is the best-known porcelain name; Kyocera and CoorsTek lead technical alumina; a large Chinese industry (Jiangxi, Liaoning) supplies volume. It is hard because of long kiln cycles, yield losses and type-testing rather than scarce materials. Most of this is from my own knowledge, not primary sources (hypothesis).

- Bharat Heavy Electricals (BHEL) (NSE:BHEL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Insulators at its Jagdishpur plant (from knowledge)
- CeramTec (no ticker) [research]
  > Technical ceramics
- Chinese porcelain makers (Pingxiang/Luxi Jiangxi, Dalian Insulator Group) (no ticker) [research]
  > Porcelain and composite insulators; listing status unknown
- CoorsTek (no ticker) [research]
  > Technical alumina ceramics
- Grasim Industries (Aditya Birla Insulators) (NSE:GRASIM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Porcelain and disc insulators (from knowledge)
- Hubbell Inc (HUBB) [research]
  > Porcelain and polymer insulators and bushing-related hardware via Hubbell Power Systems (from knowledge)
- [note kept private]
  > Metallized alumina ceramic components; likely interrupter envelopes (hypothesis, from knowledge)
- Morgan Advanced Materials (Wesgo/Technical Ceramics) (LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Metallized alumina ceramic and ceramic-to-metal parts, possibly interrupter envelopes (hypothesis)
- NGK Insulators (NGK Corporation) (TSE:5333; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Porcelain suspension, post and hollow insulators and bushing porcelain; world's largest HV porcelain maker (hypothesis)
- Pfisterer Holding SE (listing not verified (research names XETRA); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Composite insulators and cable accessories (from knowledge; listed in Frankfurt 2025, ticker unconfirmed)
- Preformed Line Products (PLPC) [research]
  > Polymer (composite) insulators and string hardware for utilities
- Seves Group (Sediver, Lapp-related) (no ticker) [research]
  > Glass and porcelain insulators

Buyers (they say they purchase it): VISTA GOLD CORP (VGZ)

## Core cutting and stacking lines and slitting/annealing lines

A transformer core is a stack of thin silicon-steel sheets (laminations) cut into precise shapes with angled step-lap ends so magnetism flows with little loss. Core cutting lines unroll wide coils of electrical steel, cut each strip to length with angled ends, burr-free and to a fraction of a millimetre, and stacking machines or robots lay the sheets into a core. Slitting lines first cut the mother coil to width; annealing furnaces relieve cutting stress that would raise energy losses. The machine builders are a small specialist group: Georg (Germany), Tuboly-Astronic (Switzerland), Soenen (Belgium), L.A.E. (Italy), Kuroda (Japan), plus Chinese and Indian builders, mostly private. It is hard because of precision tooling, software and know-how, and long machine lead times. Evidence here is trade press and own knowledge (hypothesis); no public pure-play builder was found in SEC filings.

- Heinrich Georg Maschinenbau (GEORG) (no ticker) [research]
  > Precision core cutting lines (TBA series up to 1,250 mm wide), autostack systems, transformer production lines
- Kuroda Precision Industries (no ticker) [research]
  > Core cutting/stacking machinery (from map record; not verified)
- L.A.E. (no ticker) [research]
  > TO 25 cutting line with IRE 25 stacking robot
- Soenen (no ticker) [research]
  > In-line E-stackers behind cut-to-length lines
- Tuboly-Astronic AG (no ticker) [research]
  > Core cutting lines (CCM) with in-line E-stackers

## Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit)

Inside a large power transformer, copper or aluminium conductor is wound into big coils around insulating cylinders, then the whole active part (coils plus steel core) must be baked dry. Even traces of moisture ruin the paper insulation at high voltage, so factories use vapor-phase drying (VPD, a hot solvent vapour bath under vacuum, mostly used for the largest units) or hot-air vacuum ovens, which take days to weeks per unit. Finished transformers are then proved in high-voltage test halls: impulse tests (simulated lightning strikes using multi-million-volt generators) and, for type testing, short-circuit tests in a few specialist labs that can supply tens of thousands of amps for a fraction of a second. These steps are slow, capital-heavy and need skilled crews. Machines and ovens are built by few specialist firms (often private European and Chinese builders), and most large OEMs (Hitachi Energy, Siemens Energy, GE Vernova/Prolec, Hyundai, Hyosung, HD Hyundai Electric, TBEA) own their own plants and labs. The binding constraint is drying-oven and test-bay hours inside factories, plus the very few independent short-circuit labs (CESI/KEMA, CERDA, Siemens, KERI). Little of this was verifiable here: SEC search found nothing, so most specifics are hypothesis.

- ACTOM Power Transformers (no ticker) [research]
  > In-house accredited transformer test lab
- CERDA (EDF-related lab, France) (no ticker) [research]
  > 800 kV high-power test hall, short-circuit tests on power transformers
- CESI (KEMA Labs) (no ticker) [research]
  > Independent short-circuit and impulse test labs (Arnhem, Chalfont up to 245 kV/63 kA)
- Hitachi Energy (no ticker) [research]
  > Own VPD plants and HV test halls (e.g. Ludvika); in-house for its transformers
- Maschinenfabrik Reinhausen (MR) (no ticker) [research]
  > Named on the map as a VPD maker; unverified in this pass
- Virginia Transformer (no ticker) [research]
  > In-house transformer testing in the US

Buyers (they say they purchase it): Verde Clean Fuels, Inc. (VGAS, VGASW (warrant)); PERPETUA RESOURCES CORP. (PPTA); Tactical Resources Corp. (TREO)

## Transformer monitoring, DGA sensors, protection relays

A large power transformer is filled with insulating oil. When it starts to fail (overheating, arcing), the oil and paper break down and release tiny amounts of gases such as hydrogen, methane and acetylene. Dissolved gas analysis (DGA) sensors sit on the transformer, pull a little oil, measure those gases and warn the utility months before a failure. Bushing monitors watch the insulated through-connections, and protection relays are fast electronic switches-controllers that trip circuit breakers when a fault is detected. For data centers these devices protect transformers that take 2-3 years to replace, so owners fit them to every new unit. They are made with gas sensors (infrared, photo-acoustic, gas chromatography, hydrogen palladium sensors), oil-sampling hardware, microprocessors and communications firmware, in modest volumes. A handful of firms dominate (GE Vernova Kelman, Hitachi Energy, Qualitrol, Vaisala, Morgan Schaffer and Doble under ESCO, Megger, Schweitzer for relays); hard parts are field-proven accuracy, utility trust built over decades and cybersecurity/standards compliance, not factory scale. It is a small-ticket, low-constraint part of the chain.

- ESCO TECHNOLOGIES INC (ESE) 4 hits, also in our research, 10-K filed 2026-11-30 [makes it]
  Checked: dissolved gas analysis / transformer oil monitoring (Morgan Schaffer)
  > Morgan Schaffer designs, develops, manufactures and markets an integrated offering of dissolved gas analysis, oil testing and data management solutions which enhance the ability of electric utilities to accurately monitor the health of critical power transformers.
  https://www.sec.gov/Archives/edgar/data/866706/000110465926132741/ese-20260930x10k.htm
- FRANKLIN ELECTRIC CO INC (FELE) 3 hits, 10-K filed 2025-02-21 [unclear]
  > 2024 Energy Systems research and development expenditures were primarily related to the following activities: • Developed new overfill protection valve for the Indian market with a more robust valve design • Developed Distribution Transformer Monitoring antenna, which allows for improved wireless monitoring transmission • Developed new fiberglass tank sump and cover to withstand increased weight and side compression • Developed Remote Integration Panel to allow remote control and power cycling of breakers at fueling stations • Developed Trip Signature Monitor for continuous monitoring of subst...
  https://www.sec.gov/Archives/edgar/data/38725/000003872525000026/fele-20241231.htm
- CENTRAL PUERTO S.A. (CEPU) 2 hits, 20-F filed 2026-04-22 [buys it]
  > ...ing the year ended 2025, such as: · Implementation of motion amplification diagnostics on cooling pumps to identify root causes of recurring failures; 65 Table of Contents · Repair of the 18 MVA turbine-generator auxiliary transformer for Unit 6 following predictive maintenance diagnostics based on dissolved gas analysis; · Repair of the transformer workshop overhead crane, enabling in-house transformer maintenance; · Installation of load limiters on river water intake cranes; · Replacement of the main natural gas valve at the Puerto Nuevo plant; and · Installation of partial discharge monitor...
  https://www.sec.gov/Archives/edgar/data/1717161/000129281426002446/cepuform20f_2025.htm
- GE Vernova (Kelman DGA 900 range) (GEV) [research]
  > Kelman DGA900/DGA900PLUS, MULTITRANS, TAPTRANS online multi-gas monitors
- Hitachi Energy (Hitachi Ltd) (no ticker) [research]
  > Online monitoring for transformers, bushings, relays (map record)
- Megger Group (no ticker) [research]
  > InsuLogix G2 online DGA monitor plus test instruments
- Qualitrol (Fortive; possibly now Ralliant) (no ticker) [research]
  > Transformer monitoring, bushing monitors, sensors, fault recorders
- Schweitzer Engineering Laboratories (SEL), Camlin, Beckwith, Basler, Siemens, ABB, Eaton, Littelfuse (relays) (no ticker) [research]
  > Protection relays and monitoring; SEL is employee-owned private; Littelfuse (NASDAQ:LFUS) makes protection and monitoring relays
- Vaisala (Nasdaq Helsinki:VAIAS; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Optimus OPT100 online multi-gas DGA monitor, hydrogen and moisture sensors

## Crepe/kraft paper cores and condenser foils plus epoxy for RIP/RIS impregnation

Condenser core materials for HV bushings: (a) crepe paper (RIP) or polyester-based synthetic fabric/mat (RIS) wound with aluminium grading foils, vacuum-impregnated with epoxy; (b) kraft paper for OIP cores (oil-impregnated); (c) bushing-grade cycloaliphatic/anhydride-cured epoxy casting systems. Specification: low partial discharge, low tan delta, void-free impregnation up to 245-800 kV class.

- CG Power and Industrial Solutions (CGPOWER (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > RIP bushings, with capacity reportedly up about 650% in 12 months. Whether it makes its own cores is unknown.
- GE Vernova (GEV) [research]
  > RIP/RIS dry bushings up to 245 kV (Sesto San Giovanni)
- Hitachi Energy (ABB heritage) (parent TSE:6501) [research]
  > OIP, RIP and RIS bushings, with cores made in-house
- Hubbell Inc (HUBB) [research]
  > [note kept private]
- Huntsman Corporation (Advanced Materials, Araldite) (HUN) [research]
  > Epoxy and polyurethane insulating materials; the 10-K names insulating materials for motors, generators, switchgear, distribution and instrument transformers, and insulators and bushings for electrical power applications.
- Pfiffner Group (Moser Glaser) (no ticker) [research]
  > Originated RIP in 1958; developed RIS (polyester). Makes DURESCA RIP/RIS bushings.
- Sieyuan Electric (SZSE:002028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > 420 kV RIP bushings (Greek national grid project press release); core supply chain unknown.
- Yash Highvoltage Ltd (BSE:544310; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > RIP/RIS and other HV transformer bushings. It is a core consumer rather than a core maker today; it plans in-house RIP/RIS cores at the new Vadodara plant.

## High-temperature box annealing, decarburization and coating line furnaces for GOES

Process furnaces for GOES: (a) high-temperature annealing (secondary recrystallisation, c.1,150-1,200 C, hydrogen/nitrogen atmosphere) as batch box/bell furnaces or, newer, continuous tunnel furnaces; (b) continuous decarburizing/nitriding and MgO/insulation-coating lines (typically ~100 kt/yr per line); (c) annealing/pickling and flattening/coating lines. Large custom-engineered, multi-year turnkey lines.

- Andritz (Andritz Metals) (Vienna:ANDR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Annealing/coating lines and a new furnace concept for electrical steel, mainly NGO
- Chugai Ro (TSE:1964; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Industrial furnaces incl. annealing lines; GOES capability unconfirmed
- Danieli (Borsa Italiana:DAN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Electrical steel processing equipment (not confirmed for GOES in this research)
- Fives Group (Fives Stein / Fives Pillard) (no ticker) [research]
  > Complete electrical-steel processing lines: GO decarburizing and coating, annealing/pickling, annealing furnaces (Sanbao, Yongfeng, JSW)
- John Cockerill (India Limited) (no ticker) [research]
  > High-temperature tunnel furnaces for GOES annealing (JSW JFE Nashik)
- Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic) (PKOH) [research]
  > Induction heating/melting equipment; no evidence found of GOES annealing furnaces
- Primetals Technologies (parent TSE:7011) [research]
  > ESP line for GO/NGO grades (Shanxi Jingang); electrical steel lines
- SMS group (no ticker) [research]
  > Electrical steel lines (not confirmed for GOES)
- Tenova (Techint Group) (no ticker) [research]
  > Three GOES processing lines for JSW JFE (annealing and pickling, decarburizing and coating, flattening and coating); LOI Thermprocess annealing furnaces

## Laser domain-refinement (scribing) systems for Hi-B GOES

Line-integrated or standalone laser scribing stations that put periodic strain or groove lines across the width of coated, heat-flattened GOES strip, spaced 3-10 mm apart along the strip, to subdivide magnetic domains and cut core loss. They use high-power fibre (Yb) or YAG lasers, scanner or polygon optics, strip tracking, and coating-integrity and core-loss monitoring.

- Fraunhofer IWS Dresden (Laser Magnetic Domain Refinement, LMDR, test system) (no ticker) [research]
  > Research-institute LMDR test system and process development for GOES domain refinement. Not a volume equipment seller.
- IPG Photonics, Coherent, TRUMPF, Han's Laser (generic industrial laser suppliers) (no ticker) [research]
  > Possible suppliers of high-power fibre or solid-state laser sources and scanners. No source shows any supplying scribing to a GOES mill. Listed as plausible only. Coherent and TRUMPF are already in the engine's known list.
- Nippon Steel, JFE Steel, POSCO, Baosteel (in-house scribing lines) (no ticker) [research]
  > Large steelmakers are believed to run scribing lines in-house. I did not confirm this from a source. They are named as likely captive users, not as equipment sellers.
- Unnamed vendor of a 'Laser Scribing System' (Google Sites page) (no ticker) [research]
  > On-line or standalone laser scribing system for GOES at the end of a thermal flattening line.

## High-purity MgO annealing separator and insulating coating chemicals

Reactive, low-impurity MgO powder (citric acid activity CAA, hydration and slurry viscosity controlled, low CaO/B/Cl/S, fine particle-size distribution) with additives (Ti, Sb, Sr, B, rare-earth compounds, sulfates/chlorides) applied as an aqueous slurry on decarburised GOES strip before 1,100-1,200 C coil box annealing. It reacts with the SiO2 surface layer to form the forsterite (Mg2SiO4) glass film. A second layer is a phosphate/colloidal-silica tension coating applied after annealing. Patents also describe alumina or mullite separators with 28-50% MgO as an alternative for some grades (high-permeability, film-free grades).

- Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) (MLM) [research]
  > Magnesia and magnesium hydroxide products in the US. No evidence found of electrical-steel-grade MgO. Listed only as a possible Western maker.
- Shanxi Yinsheng Technology (no ticker) [research]
  > Silicon-steel-grade MgO annealing separator. It is reported to hold more than 70% of the Chinese domestic market and to supply top steelmakers.
- Tateho Chemical Industries Co., Ltd. (listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Electrical-steel-grade MgO for annealing separators, made from bittern (seawater magnesium). Its recruitment page says it makes MgO for electrical steel sheet. Likely MgO for annealing separators, listed from my training knowledge and not confirmed by any source here. It is one of the Japanese high-

## Specialist crepe paper, synthetic (polyester) substrate and aluminium grading foil for condenser cores

(a) Electrotechnical kraft paper to IEC 60554 / bushing grades, plain for OIP cores and creped (stretchable) for RIP cores, made from softwood sulphate pulp, very low conductivity and ash; (b) synthetic nonwoven (polyester) web for RIS cores (Hitachi Energy EasyDry, 52-550 kV, <=5000 A); (c) aluminium foil inserts for capacitive grading. Form: slit reels wound with foil onto the conductor.

- Ahlstrom (electrotechnical papers, ex Ahlstrom-Munksjo) (no ticker) [research]
  > Creped and plain insulation paper for OIP and RIP bushings; also power and instrument transformer papers
- Hitachi Energy (bushing maker, in-house RIS core winding) (no ticker) [research]
  > EasyDry RIS bushings using synthetic nonwoven wound with aluminium foil; nonwoven supplier not identified
- Nordic Paper Holding AB (no ticker) [research]
  > iamKraft Electro electrotechnical kraft paper incl. bushing paper, approved for 765 kV
- Weidmann Electrical Technology (no ticker) [research]
  > Transformer pressboard and insulation components; bushing crepe/core paper not confirmed

## CuCr (copper-chromium) contact material and contact discs

CuCr contact discs/cups (typically Cr 25-50 wt%, e.g. CuCr25/CuCr50) for vacuum interrupters, made by powder metallurgy (sintering/infiltration) or vacuum arc/induction melting; low-gas, high-purity, controlled Cr particle size; delivered as machined discs or cup/spiral-slot contacts (1-245 kV VCBs, vacuum-type OLTC interrupters).

- Doduco (Germany) (no ticker) [research]
  > Electrical contact materials incl. CuCr (not confirmed in this research)
- Meidensha (Japan) (TSE:6508; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters with in-house CuCr; claim of ultra-high-purity CuCr from a vendor sales page only
- Modison Metals Limited (listing not verified (research names BSE / NSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Copper chromium discs for MV/HV; powder metallurgy or melt-alloyed in house
- Plansee Group (Plansee SE) (no ticker) [research]
  > CuCr switching contacts (Plansee Shanghai CuCr production since 2013 from Swiss plant know-how) for 1-245 kV VCBs
- Shaanxi Sirui Advanced Materials (斯瑞新材) (SSE STAR:688102; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > CuCr and CuW medium/high-voltage contact products (contact discs) plus high-strength high-conductivity copper alloys, optical module bases, space thrust-chamber parts
- Zhejiang Baoguang (宝光股份, Baoguang Co.) (SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters and vacuum switchgear, reportedly with in-house CuCr (full chain control per engine notes)

## Metallized alumina ceramic insulator envelopes (95% Al2O3, Mo-Mn metallization)

Tubular 92-96% Al2O3 ceramic cylinders (often glazed) with Mo-Mn (moly-manganese) metallized ends plus Ni plating, hermetic and vacuum-tight, brazed to Cu/stainless end caps to form the vacuum interrupter envelope. Rated roughly 0.38 kV to 252 kV (Baoguang) or about 6-80 kV (Kyocera MV tubes). Needs tight dimensional tolerance and leak-free metallization.

- Carborundum Universal Ltd (CUMI) - Murugappa Group (NSE:CARBORUNIV; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity alumina metallized ceramic cylinders for vacuum interrupters (Mo-Mn plus Ni plating); self-described world no. 2 supplier
- CeramTec GmbH (no ticker) [research]
  > Listed by the task as a known maker of metallized ceramics for vacuum interrupters; not confirmed in this run
- CoorsTek (no ticker) [research]
  > Named in a market report as a ceramic vacuum interrupter participant; unverified
- [note kept private]
  > Ceramic insulator tubes (metallized) for vacuum interrupters, MV switchgear about 6-80 kV, with dedicated mass-production line
- Shaanxi Baoguang Vacuum Electric Device (宝光股份) (SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Metallized alumina ceramic envelopes for vacuum interrupters (0.38-252 kV) alongside its own vacuum interrupters; powder, forming, sintering, metallization and vacuum brazing in-house; extending to CT/X-ray tube and semiconductor-equipment ceramics
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > High-purity alumina metallized ceramic cylinders (self-described lead supplier)

## Polyester nonwoven web for RIS cores

Wide-roll (up to about 5000 mm per Freudenberg) spunbond polyester (PET) nonwoven, non-hydrophilic, uniform thickness and basis weight, wound with aluminium grading foils into condenser cores and then vacuum-impregnated with epoxy (RIS). Exact grammage and thickness for HV bushings were not found.

- Freudenberg Performance Materials (Freudenberg SE) (no ticker) [research]
  > Polyester spunbond nonwovens marketed for RIS transformer bushings, rolls up to 5000 mm wide, plus thermally bonded polyester nonwovens for motor and dry-type transformer insulation

## High-purity, controlled-reactivity MgO annealing separator

Fine silicon-steel-grade MgO powder (from calcined Mg(OH)2 or seawater/brine magnesia) applied as a water slurry to decarburized GOES strip before the coil box anneal. Key specs: high purity (low CaO, B, Cl, S, Fe), controlled citric-acid activity (reactivity) and hydration/ignition-loss behaviour, tight particle size and surface area, with additives (TiO2, Sr/Sb/B/S compounds) tuned per customer to form the forsterite glass film, retain inhibitors and set coating tension. Patent listings (search results, not opened) include US 11,097,955 and US 11,001,907 'Magnesium oxide for annealing separators, and grain-oriented magnetic steel sheet' and US 11,773,462 / 11,168,376 on separator compositions.

- Hebei Mgshen Technology (Hebei Magnesia God) (no ticker) [research]
  > Listed in a global high-purity MgO market report; steel grade not confirmed.
- ICL Group Ltd. (ICL) [research]
  > Magnesia products within specialty minerals (ICL-IP listed in a silicon-steel MgO maker report); steel-grade MgO not confirmed in the 20-F.
- Martin Marietta Materials (Magnesia Specialties, ex-Premier Magnesia) (MLM) [research]
  > Magnesia-based products; no GOES separator link found.
- Shanxi Yinsheng Technology (no ticker) [research]
  > Silicon-steel-grade MgO and additives for GOES high-temperature annealing separator; 13 rotary-kiln lines; reportedly over 70% of China domestic share (unverified).
- Tateho Chemical Industries Co., Ltd. (listing not verified (research names Tokyo); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Silicon-steel-grade MgO for annealing separators (patent filing for MgO for annealing separators and GOES, JP6472767B2 per task); also MLCC-grade MgO, where a vendor report says it leads.

Buyers (they say they purchase it): FTAI Infrastructure Inc. (FIP); ADURO CLEAN TECHNOLOGIES INC. (ADUR); Aqua Metals, Inc. (AQMS); NuCana plc (NCNA); Ocuphire Pharma, Inc. (IRD); AMERICAN BATTERY TECHNOLOGY Co (ABAT); BioNexus Gene Lab Corp (BGLC); Birchtech Corp. (BCHT)

## Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel

Grain-oriented electrical steel (GOES) is the thin silicon steel that forms the magnetic core of power transformers. After hot rolling, it arrives as a coil several millimetres thick and must be squeezed cold to 0.18-0.35 mm, with a very uniform thickness and surface, because the final magnetic quality depends on it. Silicon steel is hard and brittle, so it is rolled on reversing mills (the strip passes back and forth) of the 20-high type. In these mills, small work rolls are backed by a cluster of larger rolls inside a rigid one-piece housing, so thin hard strip can be reduced without bending the small rolls. The design comes from Sendzimir and is now built by a few companies: Primetals Technologies, SMS group, Fives, Danieli and some Chinese makers, with Andritz and Danieli also supplying 6-high and tandem mills for non-oriented grades. It is hard because the machines are precision-built, have long order books, and need years of process know-how (roll grinding, rolling lubricants, strip shape control, automation). Most GOES lines also need a single supplier to integrate this mill with the annealing and coating lines. The evidence here is thin: the SEC search found no filer naming these mill makers for electrical steel, and the one web search gave only press items, so the maker list is largely from that search plus my own knowledge.

- NATIONAL STEEL CO (SID) 8 hits, 20-F filed 2026-04-30 [only mentions it]
  > Steel, iron ore and cement production processes depend on certain critical equipment, such as blast furnaces, steel converters, continuous casting machines, rolling mills, drillers, reclaimers, conveyor belts, crushing and screening equipment and ship loaders, as well as on internal logistics and distribution channels, such as seaports and railways.
  https://www.sec.gov/Archives/edgar/data/1049659/000129281426002714/sidform20f_2025.htm
- Algoma Steel Group Inc. (ASTL) 6 hits, 40-F filed 2026-03-12 [buys it]
  > We also operate Canada’s only discrete plate rolling mill, which is 166 inches wide, as well as discrete plate heat treating.
  https://www.sec.gov/Archives/edgar/data/1860805/000119312526102628/d92446dex991.htm
- ArcelorMittal (MT, AMSYF (type unknown), ARCXF (type unknown)) 6 hits, 20-F filed 2026-03-06 [buys it]
  > Plans at ArcelorMittal Calvert include an annealing pickling line, cold-rolling mill, annealing coating line, packaging and slitter line, and ancillary equipment needed for operations.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm
- CONSTELLIUM SE (CSTM) 6 hits, 10-K filed 2026-02-25 [buys it]
  > Overview of Aluminum Rolled Products, Extrusions and Automotive Structures Our aluminum rolling process consists of passing alloyed aluminum slabs through a hot-rolling mill and then transferring it to a cold-rolling mill, which gradually reduces the thickness of the metal down to approximately 6 mm for plates and to approximately 0.2-6 mm for sheet.
  https://www.sec.gov/Archives/edgar/data/1563411/000156341126000057/cstm-20251231.htm
- GRUPO SIMEC, S.A.B. de C.V. (SIM) 6 hits, 20-F filed 2026-07-31 [only mentions it]
  > Steel manufacturing processes are dependent on critical steel-making equipment, such as furnaces, continuous casters, rolling mills and electrical equipment (such as transformers), and such equipment may incur downtime as a result of unanticipated failures or other events, such as fires, explosions, furnace breakdowns or as a result of natural disasters, accidents, epidemics or pandemics or severe weather conditions.
  https://www.sec.gov/Archives/edgar/data/887153/000121390026083889/ea0299895-20f_grupo.htm
- TENARIS SA (TS, TNRSF (type unknown)) 6 hits, 20-F filed 2026-03-31 [only mentions it]
  > ...realize anticipated synergies could harm our growth, competitive position, and profitability. 20 Annual Report 2025 Disruptions to our manufacturing processes could adversely impact our operations, affect customer service levels or our reputation, or expose us to liability and, consequently, adversely affect our financial results Our steel pipe manufacturing processes depend on the operation of critical steelmaking equipment, such as EAF, continuous casters, rolling mills, heat treatment and various operations that support them, such as our power generation facilities............................
  https://www.sec.gov/Archives/edgar/data/1190723/000155485526000490/ts-20251231.htm
- Ternium S.A. (TX) 6 hits, 20-F filed 2026-03-31 [buys it]
  > In addition, in 2021 it started-up a new hot-rolling mill in Lázaro Cárdenas that led to a further integration of its slab facility at that site.
  https://www.sec.gov/Archives/edgar/data/1342874/000134287426000020/tx-20251231.htm
- KAISER ALUMINUM CORP (KALU) 5 hits, 10-K filed 2026-02-19 [buys it]
  > The casting unit is also capable of casting full size billets and ingots for processing on the production extrusion presses and rolling mills.
  https://www.sec.gov/Archives/edgar/data/811596/000119312526059575/kalu-20251231.htm
- COMMERCIAL METALS Co (CMC) 4 hits, 10-K filed 2026-10-16 [buys it]
  > 4 Our steel mill operations consist of six EAF mini mills, four EAF micro mills and one rerolling mill.
  https://www.sec.gov/Archives/edgar/data/22444/000002244426000065/cmc-20260831.htm
- GERDAU S.A. (GGB (preferred); reporting: current (20-F 2026-03-13, 0001104659-26-027678); equity security unresolved) 4 hits, 20-F filed 2026-03-13 [only mentions it]
  > These interruptions result from: (i) unpredictable/periodic equipment failures, which are essential to the development of the production processes of Gerdau, such as steelmaking equipment, its electric arc furnaces, continuous casters, gas-fired reheat furnaces, rolling mills and electrical equipment, including high-output transformers; and/or (ii) unanticipated events such as fires, explosions or severe weather conditions.
  https://www.sec.gov/Archives/edgar/data/1073404/000110465926027678/ggb-20251231x20f.htm
- SOUTHERN COPPER CORP/ (SCCO) 3 hits, 10-K filed 2026-02-27 [buys it]
  > The resulting copper bar is gradually stretched in a rolling mill to achieve the desired diameter.
  https://www.sec.gov/Archives/edgar/data/1001838/000110465926021492/scco-20251231x10k.htm
- STEEL DYNAMICS INC (STLD) 3 hits, 10-K filed 2026-02-27 [buys it]
  > ​ 10 Table of Contents Steel Operations Segment ​ Our steel operations consist of electric arc furnace steel mills that produce steel from ferrous scrap and scrap substitutes, using continuous casting and automated rolling mills, along with numerous steel coating, processing, and warehouse operations.
  https://www.sec.gov/Archives/edgar/data/1022671/000110465926021395/stld-20251231x10k.htm
- Andritz AG (Vienna:ANDR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Reversing cold rolling mill and S6-high cold mill for electrical steel, plus annealing coating lines
- Chinese mill makers (CERI, Taiyuan Heavy Industry SSE:600169, China First Heavy / Erzhong, others) (no ticker) [research]
  > Domestic 20-high and reversing cold mills for silicon steel (my knowledge, not searched)
- Danieli & C. (Borsa Italiana:DAN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Cold rolling tandem mills (6-high) for non-oriented silicon steel; also reversing mills (hypothesis)
- Fives Group (DMS 20Hi EcoMill) (no ticker) [research]
  > 20-high cold mills (DMS 20Hi EcoMill) for electrical steel
- Primetals Technologies (parent TSE:7011) [research]
  > Sendzimir-type and split-type 20-high mills and tandem cold mills for silicon steel, with annealing lines
- SMS group GmbH (no ticker) [research]
  > Reversing cold mills for grain-oriented steel; automation upgrade on the thyssenkrupp Electrical Steel mill
- Sendzimir (Sendzimir Inc., licensor of the 20-high design) (no ticker) [research]
  > Original 20-high mill design and licences; current owner not verified

Buyers (they say they purchase it): AMPCO PITTSBURGH CORP (AP); Greenwave Technology Solutions, Inc. (GWAV); HAYNES INTERNATIONAL INC (reporting: terminated 2024-12-02 (15-12G 0000950142-24-002866); equity: delisted 2024-11-21 (25-NSE 0001354457-24-000884); former ticker HAYN)

## Low-carbon silicon steel slabs with inhibitors (AlN/MnS), hot-rolled bands

Grain-oriented electrical steel (GOES) is the special steel in transformer cores. Its magnetic quality depends on crystal grains all lining up in one direction. That alignment is set up at the very start: the steel is made with about 3% silicon and exact trace amounts of aluminium, nitrogen, manganese and sulfur, which form microscopic particles (inhibitors) that later steer grain growth. The steel is cast into slabs, heated near its melting range to dissolve the particles, hot-rolled into a coil (hot band), and cooled so the particles re-form at the right size. Each integrated GOES producer does this in its own steel plant; I found no merchant market selling these slabs or hot band. It is hard because the chemistry window is narrow, the very high slab reheat temperature is unusual, and the know-how is guarded by a handful of firms (Nippon Steel, JFE, POSCO, Cleveland-Cliffs, Baowu, thyssenkrupp). Capacity is therefore the same as GOES capacity, not a separately purchased constraint.

- Aperam (Timoteo, Brazil) (Euronext Amsterdam:APAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GOES slab/hot band at Timoteo (hypothesis)
- Baoshan Iron & Steel (Baosteel, China Baowu) (SSE:600019; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house GOES slab and hot band, Shanghai
- Baotou Steel Weifeng; Acciai Speciali Terni; Wuhan iron and steel (WISCO) (no ticker) [research]
  > GOES makers possibly with captive slab (hypothesis)
- Cleveland-Cliffs Inc. (CLF) [research]
  > Melts, casts and hot-rolls GOES slabs/hot band at Butler Works, PA (sole US GOES maker)
- Hunan Valin Steel (Hualing) (SZSE:000932; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GOES chain, slab captive (unverified)
- JFE Holdings (JFE Steel) (TSE:5411; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house GOES slab and hot band; JV JSW JFE Electrical Steel India
- JSW JFE Electrical Steel (India JV) (parent NSE:JSWSTEEL) [research]
  > GOES JV; slab likely from JSW
- NLMK (VIZ-Stal, Lipetsk) (MOEX:NLMK; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > GOES slab and hot band in house at Lipetsk
- Nippon Steel Corporation (TSE:5401; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house GOES slab and hot band (Hi-B GOES)
- POSCO Holdings (PKX, KRX:005490) [research]
  > In-house GOES slab and hot band at Pohang
- Shougang Co., Ltd (Qian'an) (SZSE:000959; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house GOES slab/hot band
- thyssenkrupp Electrical Steel (parent XETRA:TKA) [research]
  > GOES at Gelsenkirchen and Isbergues; hot band source (own or from group) unverified

## Porcelain and silicone-composite housings for bushings

A transformer bushing is the insulated pipe that lets a high-voltage conductor pass through the steel tank wall. The housing is its outer weather shell: a hollow, ribbed tube standing in open air that keeps rain, dirt and ice from causing a short circuit and holds the bushing's insulating core. Traditional housings are glazed porcelain, made by shaping clay, feldspar and alumina, drying, glazing and firing in large kilns; very tall (UHV) pieces are hard because they crack or warp during drying and firing. The alternative is a composite housing: a glass-fibre-and-epoxy tube covered with moulded silicone-rubber sheds, which is lighter and shatter-resistant. A few specialist insulator makers (NGK, European houses such as PPC/Lapp, Hubbell in the US) plus a large Chinese base dominate. Evidence is thin: SEC search found almost no filers and only one web search was available, so most maker entries come from prior knowledge (hypothesis).

- Bharat Heavy Electricals (NSE:BHEL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Porcelain insulators (insulator plant, prior knowledge)
- China XD Electric (SSE:601179; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > UHV bushings and porcelain housings (Xi'an)
- CoorsTek (no ticker) [research]
  > Technical ceramics (alumina); housing role unconfirmed
- Dalian Insulator Group (SZSE:002606; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Porcelain and composite insulators and hollow housings
- Hitachi Energy (no ticker) [research]
  > Bushings with in-house or sourced housings
- Hubbell Inc (HUBB) [research]
  > Porcelain and polymer insulators (Ohio Brass, Lapp lines)
- Jiangsu Shemar Electric (SSE:603530; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Composite hollow insulators and bushing housings
- Lapp Insulators (no ticker) [research]
  > Porcelain and composite insulators and bushing housings
- NGK Insulators (TSE:5333; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Porcelain bushing housings and HV insulators
- PPC Insulators (no ticker) [research]
  > Porcelain and composite hollow insulators
- Pinggao Electric (SSE:600312; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > UHV bushings, porcelain housings
- Seves Group (Sediver) (no ticker) [research]
  > Insulators including porcelain bushing housings
- Siemens Energy (XETRA:ENR; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company)) [research]
  > Bushings for own transformers (captive)

## UHV impulse/dielectric test and impregnation-curing equipment

High-voltage bushings are the insulated feed-throughs that carry current through a transformer's steel tank wall. Making more of them at 400-800 kV needs three kinds of capital equipment. First, vacuum impregnation and curing vessels, where a wound paper or synthetic core is dried under vacuum, soaked in epoxy or oil and baked solid. Second, impulse voltage generators, which charge a stack of capacitors in parallel and discharge them in series to simulate a lightning strike of one to several million volts. Third, AC/DC test sets with partial-discharge detectors, which listen for tiny internal sparks that signal a flaw. Every bushing is tested before shipment, so test-hall capacity limits output. The test-equipment niche is small. Haefely (Pfiffner group, Switzerland), Hipotronics (Hubbell) and Nissin Electric (Japan) are the named suppliers, and Chinese makers such as Huazheng sell to domestic plants. Impregnation vessels are usually built to order by vacuum-furnace and autoclave builders or in-house by bushing makers. The hard parts are the large clean high-voltage hall, calibrated measurement dividers and long build times. Public evidence is thin, so this record is mostly hypothesis.

- Haefely Test AG (no ticker) [research]
  > Impulse voltage generators, dividers, chopping gaps, PD and AC/DC test systems. Ownership between Hubbell and Pfiffner needs checking.
- Huazheng Electric (Wuhan) (no ticker) [research]
  > Impulse voltage generators up to 3,000 kV for transformers and reactors. Listing not confirmed.
- Hubbell Incorporated (Hipotronics / Haefely Hipotronics brand) (HUBB) [research]
  > AC/DC high-voltage test sets, partial-discharge systems and impulse generators (Hipotronics line).
- Nissin Electric Co., Ltd. (UHV test products) (TSE:6641; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-voltage test products (impulse and AC test equipment); also shown in the engine's aero-engines chain.

## Copper-chromium contact material and ceramic envelopes for interrupters

A vacuum interrupter is the sealed bottle inside a medium-voltage circuit breaker (or a tap changer) that opens and closes the current. Inside, two contacts touch to carry current and pull apart to cut it; the bottle is a ceramic tube pumped to a hard vacuum. Two parts are hard to make. The contacts are a copper-chromium alloy (typically 25 to 50 percent chromium) which conducts well, resists welding together and survives the arc when a fault current is interrupted; it is made by pressing and sintering copper and chromium powders in a vacuum, infiltrating copper, or by vacuum arc melting, and it must be very clean (low oxygen, gas and pores) or the bottle loses vacuum or fails to interrupt. The envelope is a high-purity alumina ceramic cylinder coated with a molybdenum-manganese metal layer so it can be brazed to metal end caps in a vacuum furnace, and it must stay leak-tight for decades. A handful of specialists (Plansee, Doduco, Luvata, Chinese contact makers) sell the contact material; the large interrupter makers (Siemens, ABB, Eaton, Meidensha, Baoguang, Tavrida) often make contacts and ceramics in-house, so the open market is thin and mostly hidden. Evidence for this part is thin: SEC full-text search returned no filers naming it, and this note is largely based on prior knowledge marked hypothesis.

- CeramTec (no ticker) [research]
  > Metallized alumina ceramic envelopes (unverified)
- Chengdu Xuguang Electronics (listing not verified (research names SSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters with in-house ceramic parts
- Doduco (Germany) (no ticker) [research]
  > Electrical contact materials incl. CuCr (unverified)
- [note kept private]
  > Metallized alumina ceramic envelopes (unverified)
- Luvata (copper components for vacuum interrupters) (parent TSE:5711) [research]
  > Copper components for vacuum interrupters
- Meidensha (TSE:6508; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters (in-house contacts, likely)
- Plansee Group (Plansee Shanghai) (no ticker) [research]
  > CuCr and CuW contact material for vacuum interrupters
- Shaanxi Baoguang Vacuum Electric Device (Baoguang) (SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum interrupters with in-house CuCr and ceramic chain (map says it claims full-chain control)
- Shaanxi Sirui Advanced Materials (SSE STAR:688102; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Copper-chromium contact material (listing unverified)

## Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts)

An on-load tap changer lets a power transformer change its output voltage in small steps while it is energised and carrying current. Inside, a switch moves between winding taps; each move makes and breaks an electric arc, so it needs hard-wearing contacts, usually copper-tungsten or silver-plated copper, that survive hundreds of thousands of operations. The moving parts are mounted in tubes and boards made of glass-fibre cloth soaked in epoxy resin and cured under heat and pressure, which insulate high voltage inside hot oil. A spring-loaded drive mechanism, machined to tight tolerances, makes the switch snap quickly so the arc is short. Makers are mostly the tap-changer OEMs themselves: Reinhausen (private, Germany, which even sells its own laminate tubes under the ROTAFIL name), Hitachi Energy, Huaming (China) and Hyosung HICO (Korea), who make the contacts, drives and cylinders in-house or buy laminates from insulation specialists such as Weidmann. It is hard because the parts are tied to each OEM's design and type tests, and a failure takes a transformer out of service. This research found little public-company evidence of independent merchant suppliers; most of this node is inside the OLTC makers.

- Doduco (Doduco Solutions) (no ticker) [research]
  > Silver and copper-tungsten electrical contacts and contact assemblies (candidate merchant contact supplier)
- Hitachi Energy (parent TSE:6501) [research]
  > OLTCs and transformer insulation components (laminates, pressboard) in-house
- Hyosung HICO (parent KRX:298040) [research]
  > OLTCs; components presumed in-house
- Maschinenfabrik Reinhausen (MR) (no ticker) [research]
  > OLTCs and in-house contacts, drives and glass-fibre epoxy insulating tubes (sold externally as ROTAFIL)
- Shanghai Huaming Power Equipment (Huaming) (SZSE:002270; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > OLTCs including components in-house (contacts, insulating cylinders, drives)
- Weidmann Electrical Technology (no ticker) [research]
  > Transformer insulation board and laminated insulation components (candidate supplier of OLTC cylinders)
- Wukai Electric / ZMD (Chinese OLTC makers) (no ticker) [research]
  > Chinese OLTCs (vacuum and composite); components presumed in-house

## Endurance, dielectric and mechanical test rigs for OLTCs

An on-load tap changer (OLTC) is the switch inside a big transformer that adjusts the voltage ratio while the transformer carries current. It is the only part of a transformer that moves in service, so buyers demand proof it survives roughly a million or more operations in hot oil, and withstands high-voltage surges. The test rigs are the benches that prove this: a motor drive that cycles the tap changer repeatedly while it sits in heated insulating oil, plus high-voltage sources and sensors for dielectric (insulation) checks and mechanical timing and torque measurements. Most of these rigs are not sold as catalogue products: the established OLTC makers (Reinhausen, Hitachi Energy, Huaming, Hyosung) build them in-house or buy bespoke systems from machine builders, and accredited labs (KEMA/DNV, CESI, IPH, Chinese state institutes) run type tests as a service. The open market is mostly portable field OLTC testers (Megger, Doble, Omicron, Chinese vendors), which diagnose installed units and are not endurance rigs. It matters for the chain because a new entrant or new plant must pass type testing before utilities will buy, so test capacity and lab slots gate expansion, though the rigs themselves are simple and not a scarce good. Research found no dedicated listed maker of endurance rigs; this node is thinly evidenced.

- Baoding Huazheng Electric (and other Chinese OLTC tester vendors) (no ticker) [research]
  > Portable OLTC testers (HZYA-3Z) measuring transition time, resistance, synchronization
- Doble Engineering (ESCO Technologies) (parent NYSE:ESE) [research]
  > Transformer and tap-changer diagnostic and test instruments (field OLTC testers, dielectric and partial-discharge tools); not endurance rigs
- Maschinenfabrik Reinhausen (in-house rigs) (no ticker) [research]
  > In-house OLTC endurance and dielectric rigs for own type testing
- Megger Group (no ticker) [research]
  > Field OLTC testers (dynamic resistance, one-touch OLTC testing); diagnostics not endurance rigs
- Omicron electronics (no ticker) [research]
  > Transformer and tap-changer test systems (from my knowledge)

Buyers (they say they purchase it): Elite Performance Holding Corp (reporting: current (10-Q 2026-11-16, 0001477932-26-007042); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001477932-25-006758 (2025-09-15; a registration statement withdrawn), 8-A12G 0001477932-23-006776 (2023-09-11; a class registered under section 12(g)), 8-A12G 0001753681-19-000064 (2019-06-12; a class registered under section 12(g))); PROSPECT CAPITAL CORP (PSEC, PSEC-PA (preferred)); Bain Capital Private Credit (reporting: current (10-Q 2026-11-12, 0001193125-26-458581); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-A12G 0001104659-23-010539 (2023-02-03; a class registered under section 12(g))); Bain Capital Specialty Finance, Inc. (BCSF); Pangaea Logistics Solutions Ltd. (PANL); Boot Barn Holdings, Inc. (BOOT); CHIPMOS TECHNOLOGIES INC (IMOS); Full Truck Alliance Co. Ltd. (YMM)

## Bushing-grade epoxy resin, hardener and filler casting systems

A bushing is the insulated pass-through that lets a high-voltage lead leave a transformer tank. In dry-type bushings a wound core of crepe paper or polyester fabric with metal foils is soaked in liquid epoxy under vacuum, then heat-cured into a solid, void-free insulator that withstands hundreds of kilovolts. The epoxy system is a recipe of base resin, hardener (usually an anhydride) and a mineral filler such as silica or alumina powder. Chemical makers make the resin by reacting epichlorohydrin with phenols, or by epoxidising cyclic olefins for cycloaliphatic grades, then blend and filter it. Huntsman (Araldite) is the best-known supplier of electrical casting systems; Elantas (Altana), Olin, Westlake and Asian epoxy houses also make epoxy. The base epoxy is broadly available; the hard part is the qualified, tightly controlled formulation, since a bushing maker must requalify (partial discharge, thermal ageing, long-term tests) if the grade changes. Bushing bottlenecks lie in core winding, curing capacity and qualification rather than the resin. Most claims are hypothesis because resin suppliers to bushing makers are rarely named in public filings.

- OLIN Corp (OLN) 15 hits, also in our research, 10-Q filed 2026-10-30 [supplies inputs or tools]
  Checked: liquid and solid epoxy resins (base resin for casting systems)
  > The Epoxy segment produces and sells a full range of epoxy materials and precursors, including aromatics (acetone and phenol), allyl chloride, epichlorohydrin, liquid epoxy resins, solid epoxy resins and formulated solutions products such as converted epoxy resins and additives.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm
- WESTLAKE CORP (WLK) 14 hits, also in our research, 10-K filed 2026-02-26 [supplies inputs or tools]
  Checked: liquid epoxy resin (base resin; filing frames use as industrial coatings)
  > We are a leading supplier of liquid and solid epoxy resins that are used in a wide variety of industrial coating applications.
  https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm
- TTM TECHNOLOGIES INC (TTMI) 6 hits, 10-Q filed 2024-08-06 [buys it]
  > Copper clad laminates (CCLs), a key raw material for the manufacture of PCBs, are made from epoxy resin, glass cloth, and copper foil.
  https://www.sec.gov/Archives/edgar/data/1116942/000095017024091772/ttmi-20240701.htm
- Quanex Building Products CORP (NX) 5 hits, 10-K filed 2025-12-12 [buys it]
  > Raw Materials and Supplies We purchase a diverse range of raw materials, which include PVC resin, epoxy resin, butyl, titanium dioxide (TiO2) desiccant powder, silicone and EPDM rubber compounds, polypropylene, coated and uncoated aluminum sheet, steel, stainless steel, zinc and wood (both hardwood and softwood).
  https://www.sec.gov/Archives/edgar/data/1423221/000142322125000100/nx-20251031.htm
- Huntsman Corporation (Advanced Materials, Araldite) (HUN) [research]
  > Araldite epoxy casting and impregnation systems; states it is a leading supplier of insulating materials for switchgear, transformers, insulators and bushings.
- Nan Ya Plastics (TWSE:1303; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Commodity and specialty epoxy resins (map record from another chain); no bushing link found.
- Nippon Steel Chemical & Material (no ticker) [research]
  > Epoxy resins (Epotohto); no bushing link found.

## Condenser-core winding machines, vacuum impregnation and curing autoclaves

A high-voltage bushing is the insulated feed-through that carries power out of a transformer tank. Its core is made by winding special paper (or synthetic fabric) onto a spindle together with thin aluminium foils that spread out the electric field, like layers of an onion. The wound core is then dried in a vacuum, flooded with liquid epoxy under vacuum so no air bubbles remain, and baked in an oven until the epoxy hardens. The equipment that does this is a winding lathe, a vacuum impregnation chamber with resin mixing and degassing, and curing ovens or autoclaves. Almost no one sells this as a catalogue product: dedicated winding machines are made by a few niche transformer-machinery builders (for example Tuboly-Astronic), vacuum impregnation plants by generic vacuum-furnace and VPI plant builders, and the large bushing makers (Hitachi Energy, Trench, CG Power, Chinese makers) often design or customise their lines in house. It is hard because the process know-how (winding tension, resin chemistry, cure cycle) matters more than the steel, and a voided core fails in service. Nothing here was verified beyond a single web search; the findings are hypothesis.

- CG Power and Industrial Solutions (in-house line) (CGPOWER (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Operates its own automated winding, resin processing and curing line for RIP bushings (captive, not sold as equipment)
- Mosizolyator (Moscow insulator maker) (no ticker) [research]
  > Captive winding machine, curing chambers and impregnation equipment for 40.5-172 kV RIP cores
- Tuboly-Astronic (no ticker) [research]
  > Machinery for transformer manufacturing including bushing winding machines for OIP/RIP condenser bushing insulation bodies
- YIBO Machinery (China) (no ticker) [research]
  > Vacuum equipment including VPI and casting plant and core winding machines; bushing use not confirmed

## Hydrogen/nitrogen atmosphere systems, high-temperature refractories and heating elements for 1,200 C annealing

Grain-oriented electrical steel (GOES), the core material of grid and site transformers, gets its magnetic properties in a final anneal at about 1,150-1,200 C lasting many hours in a hydrogen/nitrogen atmosphere. The furnace therefore needs three sub-parts: a gas-tight inner chamber with controlled hydrogen/nitrogen supply (industrial gases plus gas mixing and safety systems); heat-resistant brick, castable and ceramic-fibre linings (refractories, based on alumina, magnesia and silica-alumina); and heating elements or radiant tubes that survive 1,200 C (iron-chrome-aluminium alloys such as Kanthal, silicon carbide, molybdenum disilicide). They are built into furnaces by a few specialist furnace builders; the sub-parts come from mature, fragmented suppliers (refractory majors, industrial-gas majors, heating-element specialists). The scarce item is the whole turnkey furnace line and the GOES it produces, not these sub-parts. This record is mostly knowledge-based (hypothesis); little could be verified with the 1-search budget.

- Air Liquide (Euronext Paris:AI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Industrial hydrogen and nitrogen gases and on-site supply
- Air Products and Chemicals (APD) [research]
  > Industrial hydrogen and nitrogen gases and on-site supply
- Ebner Industrieofenbau (Austria, private) (no ticker) [research]
  > HITT bell annealer, up to 100% hydrogen, 1,150 C
- Krosaki Harima Corp. (TSE:5352; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refractories for steel and furnaces
- Linde plc (LIN) [research]
  > Industrial hydrogen and nitrogen gases and on-site supply
- Minerals Technologies Inc (Minteq refractories) (MTX) [research]
  > Monolithic and pre-cast refractory products for steel; GOES furnace use not confirmed
- Morgan Advanced Materials (LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Ceramic fibre insulation and thermal ceramics for high-temperature furnaces
- Puyang Refractories Group (SZSE:002225; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refractories, magnesia (listing and furnace relevance from knowledge only)
- RHI Magnesita N.V. (LSE:RHIM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refractory bricks and monolithics (magnesia, alumina) incl. for industrial furnaces
- SECO/WARWICK S.A. (WSE:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Furnaces including for electrical steels (builder of the furnace system)
- Shinagawa Refractories (TSE:5351; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Alumina/silica-alumina refractories for steel and industrial furnaces
- Taiyo Nippon Sanso (Nippon Sanso Holdings) (TSE:4091; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Industrial hydrogen and nitrogen gases
- Tenova LOI Thermprocess (Techint Group, private) (no ticker) [research]
  > Bell and ACL annealing furnaces for silicon steel
- Vesuvius plc (LSE:VSVS; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Refractory and flow-control products (steelmaking; annealing-furnace relevance unverified)

## Turnkey continuous decarburizing/coating lines

Grain-oriented electrical steel (GOES) is the special silicon steel inside large power-transformer cores. After cold rolling, the thin strip passes through a continuous decarburizing line (DCL): a long furnace that heats the strip in a wet hydrogen/nitrogen atmosphere to remove carbon and grow a thin oxide layer, often with a nitriding step, followed by coating with magnesium oxide (MgO). Coils then go to high-temperature box annealing and a flattening-and-coating line. The DCL is a custom-engineered plant (about 80-100 kt/yr per line) with tight control of atmosphere, dew point and strip tension, sold as a turnkey package by a handful of steel-plant engineering houses (Fives, Tenova/LOI Thermprocess, SMS group, Primetals, Andritz). Few have GOES-proven references, so any steelmaker adding GOES capacity must buy from this small club, and delivery takes years. Nearly all vendors are private or divisions of larger groups; the only clearly listed one is Andritz.

- Andritz AG (Andritz Metals) (Vienna:ANDR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Annealing and coating lines for electrical steel (NOES shown at AM/NS Calvert; GOES DCL not confirmed)
- Fives Group (Fives Stein) (no ticker) [research]
  > Turnkey DCL and flattening/coating lines for GOES (Sanbao 2026; TISCO 2020)
- Primetals Technologies (parent TSE:7011) [research]
  > Electrical steel rolling and processing lines; the order seen (Shanxi Jingang ESP) is casting/hot rolling, not DCL
- SMS group (no ticker) [research]
  > Silicon steel lines incl. APL, DCL, FCL (company page describes GO sequence; no specific order found)
- Tenova (LOI Thermprocess, Tenova Technologies Tianjin) (no ticker) [research]
  > DCL, annealing/pickling and flattening/coating lines for GOES; JSW JFE and Chinese orders

## High-power fibre and solid-state laser sources (kW-class Yb fibre) and scanner optics

A fibre laser makes light by pumping an optical fibre doped with ytterbium using many semiconductor diode lasers; the glass fibre acts as the amplifier, so the beam is clean and efficient. In a grain-oriented electrical steel (GOES) line, the laser beam is swept across the moving steel strip by fast mirrors (scanner) to etch fine stress lines every few millimetres, which cuts core loss in transformers. The laser is only a small, generic industrial part of the whole scribing machine. It is made by assembling pump diodes, specialty doped fibre, fibre combiners and gratings, and power supplies and cooling; the leaders are IPG Photonics (US/Germany/Russia), Coherent and TRUMPF in the West, and since about 2020 Chinese makers (Raycus, Maxphotonics, Han's, JPT) who now lead the Chinese market on price. It is not hard to buy: the product is mature, multiple qualified suppliers exist, and the real scarcity in this chain lies in the steel and the scribing systems, not the laser source.

- Coherent Corp. (COHR) [research]
  > [note kept private]
- Han's Laser Technology Industry Group (SZSE:002008; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Laser equipment and own fibre lasers (mostly integrated systems)
- IPG Photonics (IPGP) [research]
  > Yb fibre lasers 0.5 to 120 kW, fibre amplifiers, diode lasers and laser systems
- Laserline, Lumentum, JPT, Lumibird, Jenoptik, Novanta (scanners) (no ticker) [research]
  > Diode lasers or scanner optics; not verified for this use. Jenoptik (XETRA:JEN), Novanta (NASDAQ:NOVT), Lumentum (NASDAQ:LITE) are listed.
- MKS Instruments (Spectra-Physics) (MKSI) [research]
  > Continuous-wave and pulsed lasers based on diode, DPSS and fibre technologies (mostly lower power / ultrafast, not kW scribing class)
- Maxphotonics (no ticker) [research]
  > Fibre lasers, claims #1 by China volume in 2024 (unverified)
- TRUMPF (no ticker) [research]
  > Disk and fibre lasers, scanner optics
- Wuhan Raycus Fiber Laser Technologies (SZSE:300747; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Pulsed and CW fibre lasers up to tens of kW; domestic Chinese leader
- nLIGHT (LASR) [research]
  > High-power semiconductor lasers and fibre lasers sold to system builders

## Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals

Transformer cores are made of grain-oriented electrical steel, a thin silicon steel sheet. Before the final high-temperature anneal the sheet is coated with a slurry of magnesium oxide (MgO) powder so the coils do not weld together. Small amounts of additives mixed into that MgO, mainly titanium dioxide, plus boron, strontium, antimony or rare-earth compounds, control how the MgO reacts with the steel surface. They help form the thin glass-like forsterite film that bonds to the steel and that sets film adhesion and core loss. A second coat of aluminium or magnesium phosphate with colloidal silica (silica particles in water) is applied afterwards. It insulates the sheets electrically and puts the steel under tension, which lowers losses. These are ordinary industrial chemicals made in large volumes by titanium-dioxide, borate, rare-earth and silica producers. The difficulty is not making the chemicals. The exact recipe, particle size and purity are steelmaker know-how, mostly written into patents, and each steelmaker qualifies a recipe together with its MgO supplier. The additive grades are bought from general chemical suppliers, and which supplier each steelmaker uses is largely undisclosed.

- Tronox Holdings plc (TROX) 24 hits, also in our research, 10-Q filed 2026-11-05 [makes it]
  Checked: titanium dioxide incl. Ultrafine TiO2 for specialty uses
  > ...NDENSED CONSOLIDATED FINANCIAL STATEMENTS (Unaudited) (Millions of U.S. dollars, except share, per share and metric tons data or unless otherwise noted) 1. The Company Tronox Holdings plc (referred to herein as "Tronox", the "Company", "we", "us", or "our") operates titanium-bearing mineral sand mines and beneficiation operations in Australia and South Africa to produce feedstock materials that can be processed into TiO 2 for pigment, high purity titanium chemicals, including titanium tetrachloride, and Ultrafine© titanium dioxide used in certain specialty applications............................
  https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm
- Quanex Building Products CORP (NX) 20 hits, 10-Q filed 2026-09-04 [buys it]
  > Several commodities in our business are subject to pricing fluctuations, including polyvinyl resin (PVC), titanium dioxide (TiO2), petroleum products, stainless steel, zinc, aluminum and wood.
  https://www.sec.gov/Archives/edgar/data/1423221/000142322126000048/nx-20260731.htm
- Chemours Co (CC) 15 hits, also in our research, 10-Q filed 2026-11-05 [makes it]
  Checked: titanium dioxide pigment
  > The Company’s principal products include refrigerants, titanium dioxide (“TiO 2 ”) pigment and industrial fluoropolymer resins.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- NL INDUSTRIES INC (NL) 12 hits, 10-Q filed 2026-11-05 [only mentions it]
  > Kronos is a leading global producer and marketer of value-added titanium dioxide pigments (“TiO 2 ”).
  https://www.sec.gov/Archives/edgar/data/72162/000110465926123356/nl-20260930x10q.htm
- VALHI INC /DE/ (VHI) 12 hits, 10-Q filed 2026-11-05 [makes it]
  Checked: titanium dioxide pigments (via Kronos)
  > Kronos is a leading global producer and marketer of value-added titanium dioxide pigments (“TiO 2 ”).
  https://www.sec.gov/Archives/edgar/data/59255/000110465926123367/vhl-20260930x10q.htm
- ENERGY FUELS INC (UUUU) 11 hits, 10-Q filed 2026-05-06 [only mentions it]
  > 43 Tabl e of Con tent s Heavy Mineral Sands Market General HMS is typically categorized into titanium dioxide-bearing minerals such as ilmenite and rutile (but also including leucoxene and upgraded products such as slag and synthetic rutile), zircon, monazite and xenotime.
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000021/efr-20260331.htm
- Huntsman CORP (HUN) 8 hits, 10-K filed 2026-02-18 [only mentions it]
  > The decrease was primarily due to income recognized during the year ended December 31, 2024 for the resolution of certain matters related to the 2017 separation of our titanium dioxide and performance additives business.
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- MOSAIC CO (MOS) 7 hits, 10-K filed 2026-02-27 [only mentions it]
  > Since 1978, Titanium Dioxide (TiO 2 ) bearing material, mainly in the form of anatase, has been stockpiled, with more than 130,000 tonnes awaiting the implementation of an economical beneficiation method.
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/mos-20251231.htm
- Largo Inc. (LGO) 6 hits, 40-F filed 2026-04-01 [only mentions it]
  > ...roducts, ilmenite and TiO 2 ; the timing and amount of estimated future production and sales; costs of future activities and operations; the extent of capital and operating expenditures; eventual production from the ilmenite plant and/or the titanium project; the Company's ability to sell ilmenite, titanium dioxide pigment, V 2 O 5 or other vanadium commodities on a profitable basis; the Company's ability to produce V 2 O 5 , FeV and V 2 O 3 according to customer specifications; expectations regarding the continuity of mineral deposits; future prices of V 2 O 5 , V 2 O 3 , TiO 2 , FeV, and ilm...
  https://www.sec.gov/Archives/edgar/data/1400438/000106299326001778/exhibit99-1.htm
- LyondellBasell Industries N.V. (LYB) 6 hits, 10-K filed 2026-02-20 [buys it]
  > Raw Materials —The principal materials used in the production of our products are polypropylene, polyethylene, polystyrene, nylon and titanium dioxide.
  https://www.sec.gov/Archives/edgar/data/1489393/000148939326000012/lyb-20251231.htm
- SOLESENCE, INC. (SLSN) 6 hits, 10-K filed 2026-03-31 [unclear]
  > We continue to manufacture and supply hundreds of metric tons of surface engineered zinc oxide and titanium dioxide ingredients to our customers annually, and these are used by major global consumer products companies for sunscreens and skin health-focused personal care products.
  https://www.sec.gov/Archives/edgar/data/883107/000199937126007345/slsn-10k_123125.htm
- Ecolab (Nalco Water / Colloidal Technologies Group) (ECL) [research]
  > Colloidal silica sols. GOES use unconfirmed.
- Fuso Chemical Co. (TSE:4368; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Colloidal silica. GOES use unconfirmed.
- ICL Group (ICL) [research]
  > Phosphate chemicals. Candidate for coating phosphates.
- Innophos (American Securities) (no ticker) [research]
  > Phosphates, including aluminium and magnesium phosphate. Candidate.
- Ishihara Sangyo Kaisha (TSE:4028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine TiO2 (anatase and rutile) grades. Candidate for additive TiO2. GOES supply unconfirmed.
- Kronos Worldwide (KRO) [research]
  > TiO2 pigment. Candidate only.
- Neo Performance Materials (TSX:NEO; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Rare-earth separated oxides and compounds. Candidate.
- Nippon Chemical Industrial Co., Ltd. (TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Specialty inorganic chemicals including phosphates (possible phosphate coating feed). GOES use not confirmed.
- Nissan Chemical Corporation (TSE:4021; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Colloidal silica (Snowtex), the sol used in tension-insulation coatings. Use in GOES coating is not confirmed.
- Rio Tinto (US Borax) (RIO, RTPPF (type unknown)) [research]
  > Boric acid and borates, a candidate for B-compound additive.
- Sakai Chemical Industry Co. (TSE:4078; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine TiO2 and strontium and barium compounds. Candidate for Sr and Ti additives, unconfirmed.
- Shin-Etsu Chemical (SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line) [research]
  > Rare-earth oxides and compounds, a candidate source of rare-earth additives.
- Tateho Chemical Industries (no ticker) [research]
  > MgO for GOES (TATEHOMAG), and likely mixed separators. Its additives are in-house blending, not confirmed.
- Titan Kogyo K.K. (TSE:4098; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Titanium dioxide and related fine powders. GOES use unconfirmed.

Buyers (they say they purchase it): SolarWindow Technologies, Inc. (WNDW); CUTERA INC (reporting: terminated 2025-03-31 (15-12G 0001628280-25-015611); equity: delisted 2025-07-16 (25-NSE 0001354457-25-000682); former ticker CUTR); Chilwa Minerals Ltd (CHWM); First Phosphate Corp. (PHOS (type unknown), FRSPF (type unknown); reporting: terminated 2025-04-30 (15F-12G 0001753926-25-000715); equity security unresolved); Haleon plc (HLN, HLNCF (type unknown))

## High-purity MgO calcining kilns, milling and classification, and slurry-coating lines

This is the factory equipment that turns magnesium raw material (magnesium hydroxide or carbonate from brine or magnesite) into the special fine MgO powder that grain-oriented electrical steel (GOES) needs. Transformer cores are made from GOES. Before the final high-temperature anneal, the steel strip is coated with a water slurry of this powder. The powder reacts with a silica surface layer to form the glassy forsterite film. A kiln first heats the raw material to a controlled temperature, which sets how reactive the powder is. Mills and air classifiers then grind it to a tight particle-size range, and washing, additive-dosing and slurry-mixing equipment prepares it. Strip-coating rollers at the steel mill apply the slurry. The kilns are mostly standard industrial machines: rotary or multi-hearth kilns, and lined furnaces with tight atmosphere and temperature control. Fine milling and classification equipment comes from a small number of powder-processing vendors. The hard part is process know-how and iron-free, low-contamination construction, not the machines themselves. The MgO makers (Tateho, Konoshima, Japanese and Chinese specialists, steel mills' in-house units) mostly build or customise their own lines. I found no source naming a single vendor of these systems and no lead-time data. Which makers supply it is unverified. The map record said 'makers not identified', and this pass could not close that gap.

- Konoshima Chemical Co., Ltd. (listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Magnesia and MgO powders. The engine lists it as a GOES MgO maker (ticker unverified). Whether it builds its own lines is not verified.
- Tateho Chemical Industries Co., Ltd. (listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-purity MgO powders, including GOES annealing-separator grades. Whether it builds its own calcining and milling lines is not verified. It is already in the engine (the ticker is unverified there).

## Vacuum brazing and bake-out furnaces and high-vacuum pump and leak-test systems

A vacuum interrupter is a sealed ceramic bottle that holds copper-chromium contacts in a high vacuum, which lets medium-voltage switchgear break fault current without SF6 gas. To seal it, the metal and ceramic parts are heated to roughly 800-1000 C inside a vacuum furnace, where a filler metal melts and joins them. The vacuum keeps oxygen out and gives a clean bond. Many makers now braze and evacuate the bottle in one furnace cycle. A bake-out step drives gas out of the parts, a high-vacuum pumping system holds the vacuum, and helium leak testing checks the seal. The furnaces are low-volume capital equipment built by a small group of specialists, chiefly in Germany, Poland, Italy, Japan, the US and China. Each furnace is built to order, and the controls and vacuum quality must be proven for every interrupter design. This is why the equipment can set the pace of any interrupter capacity expansion. The map record's claim that this equipment is a bottleneck is an inference, and I found no lead-time or price evidence for it.

- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [buys it]
  > We offer a wide range of specialty joining technologies including orbital, tungsten inert gas, e‑beam, and laser welding, as well as hydrogen and vacuum brazing.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- ALD Vacuum Technologies GmbH (parent Euronext Amsterdam:AMG) [research]
  > Vacuum furnaces. Use in interrupter brazing is the map's inference and is unverified.
- Ipsen (no ticker) [research]
  > Vacuum furnaces. Use for interrupters is unverified.
- PVA TePla AG (Frankfurt:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > VI.Braze vacuum brazing furnace for vacuum interrupter production, and contract vacuum brazing services with 14 furnaces.
- SECO/WARWICK S.A. (Warsaw:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vector UHV, a horizontal single-chamber vacuum furnace dedicated to brazing vacuum interrupters and circuit breakers.
- TAV Vacuum Furnaces (no ticker) [research]
  > Vacuum brazing furnaces for copper, nickel and stainless steel, and for aero-engine and gas-turbine parts. A tie to interrupters was not found.

## Stainless steel welded or hydroformed metal bellows

A vacuum interrupter is a sealed bottle in which two copper contacts open and close to break fault current. One contact has to move in and out of the bottle without letting air in. The metal bellows is the flexible, accordion-shaped stainless tube that does this: it expands and compresses with the moving contact stem while keeping the vacuum sealed. It is made either by stacking thin stainless discs and welding their edges, or by pressing or hydroforming a thin tube into corrugations. The metal is a fraction of a millimetre thick, so weld quality and fatigue life are critical, and a pinhole leak ruins the interrupter. On-load tap changer interrupters need very high cycle counts, which makes the bellows the life-limiting part. Metal-bellows making is a fragmented specialist trade (Witzenmann, Senior Flexonics, MW Components, Technetics/Enpro, Japanese and Chinese specialists). Interrupter makers either buy from these or make bellows in-house; this pass found no source naming who supplies any interrupter maker, so supplier links are hypothesis. Public data on this niche is thin.

- CLEVELAND-CLIFFS INC. (CLF) 24 hits, 10-Q filed 2026-10-20 [supplies inputs or tools]
  Checked: stainless steel tubing and stainless stock
  > Our Other Businesses primarily include the operating segments that provide customer solutions with carbon and stainless steel tubing products, advanced-engineered solutions, tool design and build, hot- and cold-stamped steel components, and complex assemblies.
  https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm
- WATTS WATER TECHNOLOGIES INC (WTS) 24 hits, 10-Q filed 2026-11-05 [only mentions it]
  > ...and mitigate damage. ​ ● Heating, ventilation and air conditioning (“HVAC”) and gas—includes commercial, institutional and industrial high-efficiency gas and electric boilers, heat pump solutions, water heaters and heating solutions, hydronic and electric heating systems for under floor radiant applications, custom heat and hot water solutions, hydronic pump groups for boiler manufacturers and alternative energy control packages, thermal storage tanks, and flexible stainless steel connectors for natural and liquid propane gas in commercial and residential applications............................
  https://www.sec.gov/Archives/edgar/data/795403/000110465926123118/wts-20260927x10q.htm
- Quanex Building Products CORP (NX) 16 hits, 10-Q filed 2026-09-04 [buys it]
  > Several commodities in our business are subject to pricing fluctuations, including polyvinyl resin (PVC), titanium dioxide (TiO2), petroleum products, stainless steel, zinc, aluminum and wood.
  https://www.sec.gov/Archives/edgar/data/1423221/000142322126000048/nx-20260731.htm
- MODINE MANUFACTURING CO (MOD) 15 hits, 10-Q filed 2026-11-04 [buys it]
  > or abroad; 34 Table of Contents ​ ● The impact of potential price increases associated with raw materials, including aluminum, copper, steel and stainless steel (nickel), and other purchased component inventory including, but not limited to, increases in the underlying material cost based upon the London Metal Exchange and related premiums or fabrication costs.
  https://www.sec.gov/Archives/edgar/data/67347/000110465926122523/mod-20260930x10q.htm
- AAON, INC. (AAON) 14 hits, 10-Q filed 2026-11-09 [buys it]
  > At September 30, 2026, the price (year to date average) for copper and aluminum increased by approximately 7.8% and 18.2%, respectively, while stainless steel and galvanized steel decreased approximately 10.8% and 1.7%, respectively.
  https://www.sec.gov/Archives/edgar/data/824142/000082414226000088/aaon-20260930.htm
- LIQUIDMETAL TECHNOLOGIES INC (LQMT) 13 hits, 10-Q filed 2026-11-12 [only mentions it]
  > The Company believes these advantages could result in Liquidmetal alloys supplanting high-performance alloys, such as titanium and stainless steel, and other incumbent materials in a wide variety of applications.
  https://www.sec.gov/Archives/edgar/data/1141240/000143774926036597/lqmt20260930c_10q.htm
- CARPENTER TECHNOLOGY CORP (CRS) 12 hits, 10-Q filed 2026-10-22 [supplies inputs or tools]
  Checked: stainless steel and premium alloys
  > The SAO segment is comprised of the Company's major premium alloy and stainless steel manufacturing operations.
  https://www.sec.gov/Archives/edgar/data/17843/000001784326000045/crs-20260930.htm
- Omega Flex, Inc. (OFLX) 12 hits, 10-Q filed 2026-10-30 [only mentions it]
  > The residential and commercial construction market also utilizes corrugated stainless steel tubing (“CSST”) primarily for flexible gas piping.
  https://www.sec.gov/Archives/edgar/data/1317945/000149315226049387/form10-q.htm
- MRC GLOBAL INC. (reporting: terminated 2025-11-17 (15-12G 0001193125-25-283903); equity: delisted 2025-11-06 (25-NSE 0000876661-25-000846); former ticker MRC) 10 hits, 10-Q filed 2025-11-05 [buys it]
  > ...r 30, September 30, September 30, September 30, Type 2025 2024 2025 2024 Line Pipe $ 79 $ 99 $ 245 $ 337 Carbon Fittings and Flanges 80 96 276 294 Total Carbon Pipe, Fittings and Flanges 159 195 521 631 Valves, Automation, Measurement and Instrumentation 252 275 823 838 Gas Products 198 193 594 573 Stainless Steel and Alloy Pipe and Fittings 26 51 100 124 General Products 43 57 150 181 $ 678 $ 771 $ 2,188 $ 2,347 NOTE 11 – FAIR VALUE MEASUREMENTS With the exception of long-term debt, the fair values of our financial instruments, including cash and cash equivalents, accounts receivable, trade a...
  https://www.sec.gov/Archives/edgar/data/1439095/000143774925033127/mrc20250930_10q.htm
- TRIMAS CORP (TRS) 10 hits, 10-Q filed 2025-10-28 [buys it]
  > Our largest raw material purchases are for polypropylene, polyethylene, steel, aluminum, superalloys (such as titanium, A286 stainless steel and Inconel) and other oil and metal-based purchased components, the costs for each of which are subject to volatility.
  https://www.sec.gov/Archives/edgar/data/842633/000084263325000125/trs-20250930.htm
- Enpro Inc. (Technetics Group) (NPO) [research]
  > Edge-welded metal bellows (BELFAB) for semiconductor, space, aerospace and defense
- MS Bellows (no ticker) [research]
  > Edge welded bellows for critical applications
- MW Components (Servometer, Ameriflex, BellowsTech) (no ticker) [research]
  > Vacuum bellows by electrodeposition, hydroforming and edge-welding
- Metal-Flex Welded Bellows Inc (no ticker) [research]
  > Edge welded bellows from 0.2 inch ID to 14 inch OD
- Nippon Pillar Packing (TSE:6490; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Metal bellows and expansion joints (my own knowledge, unverified)
- Senior plc (Senior Flexonics) (LSE:SNR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Flexible metal bellows and expansion joints (flexonics); interrupter supply unverified
- Sigmanetics (no ticker) [research]
  > Stainless bellows for vacuum interrupters and adjustable capacitors
- Witzenmann GmbH (no ticker) [research]
  > Metal hoses, bellows and expansion joints (Pforzheim, Germany); interrupter supply unverified

Buyers (they say they purchase it): Greenwave Technology Solutions, Inc. (GWAV); RELIANCE, INC. (RS); Capstone Energy Plus, Inc. (CEPL); FRIEDMAN INDUSTRIES INC (FRD); Alphatec Holdings, Inc. (ATEC); BRP Inc. (DOO); Kingfish Holding Corp (reporting: current (10-Q 2026-08-14, 0001477932-26-005001); equity: delisted 2010-01-15 (8-K 0001165527-10-000043)); LGI Homes, Inc. (LGIH)

## Creping and fine-paper machines for electrotechnical grades

Bushing and condenser-core paper is made from very clean softwood kraft pulp on a paper machine. For the creped grade, the sheet is pressed against a hot cylinder and scraped off by a blade (creping), which crinkles it so it stretches when wound onto a conductor. The machine therefore needs a clean-water system that keeps conductivity and ash very low, a precise creping doctor, and a small, slow, low-speed layout. The big paper machine suppliers are Valmet (Finland), Voith (Germany, which also owns Toscotec and BTG creping technology), Andritz (Austria), Kadant (US, doctoring, cleaning and filtration) and Albany International (US, machine clothing). Almost all their output is tissue, board and printing paper machines. Any electrotechnical-grade machine would be a small, custom or rebuilt job, so the engine has no evidence of a dedicated supplier. This node is a low-volume, specialist equipment need. It is probably not the binding constraint, because the real bottleneck is the few mills that make the paper itself.

- KADANT INC (KAI) 6 hits, also in our research, 10-K filed 2026-03-03 [supplies inputs or tools]
  Checked: creping doctor blades (and paper-machine equipment)
  > – Doctor blades: We manufacture doctor and scraper blades made of a variety of materials including metal, bi-metal, reinforced composites, and synthetic materials that perform a variety of functions including cleaning, creping, web removal, flaking, and applying coatings.
  https://www.sec.gov/Archives/edgar/data/886346/000088634626000018/kai-20260103.htm
- Andritz AG (Vienna:ANDR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Tissue machines and PrimeDry Steel Yankee dryers
- Valmet Oyj (Nasdaq Helsinki:VALMT; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Paper and tissue machines including Yankee dryers; no evidence it supplies electrotechnical-grade lines specifically
- Voith GmbH (including Toscotec and BTG) (no ticker) [research]
  > Tissue and paper machines, steel Yankee dryers via Toscotec, creping technology via BTG

## Laser/mechanical domain-refinement equipment

Grain-oriented electrical steel is the thin silicon steel used for transformer cores. Its magnetic regions (domains) are wide, so each AC cycle wastes some energy as heat. Domain refinement cuts those regions into narrower ones by scribing very fine lines across the strip. A laser does this by making a line of tiny heated spots that leave a thin strain line (permanent or heat-resistant refinement). Mechanical grooving and electron beams are alternatives. The equipment sits at the end of the steel coating line. It needs a high-power laser source, scanning optics that must stay clean despite steel dust, and strip-handling control. The few steelmakers making premium low-loss grades (Nippon Steel, JFE, POSCO, Baosteel, Cogent/Cleveland-Cliffs) mostly build these systems in-house on patents and know-how. Laser sources come from generic industrial laser makers. I found no merchant vendor of turnkey GOES scribing lines. The value is in the steelmaker's recipe (scribe pitch, power, post-heat treatment), not in the laser.

- Han's Laser Technology (SZSE:002008; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > General industrial laser systems; whether it sells GOES scribing machines is unconfirmed.

## Phosphate/colloidal-silica tension insulation coating chemistry

Transformer cores are stacks of very thin steel sheets. Each sheet carries a micron-thin glass-like skin that does two jobs: it stops electricity jumping between sheets (which would cause wasteful eddy currents and heat) and, because it shrinks slightly as it cools on the steel, it keeps the sheet under tension, which lowers the energy lost each time the magnetism flips. The skin is made from a water-based liquid of metal phosphate and tiny silica particles (colloidal silica), sometimes with chromium compounds or modern chromium-free substitutes, which is rolled onto the strip in the final continuous line and baked on. The ingredients are commodity-like chemicals; the hard part is the recipe (ratios, additives, baking schedule) matched to each mill's steel and base glass film, which is why the big steelmakers (Nippon Steel, JFE, POSCO, Baosteel, Cleveland-Cliffs) hold it as in-house know-how and patents. Our search found no evidence of an independent, listed pure-play supplier of GOES tension coatings; I could not confirm third-party suppliers, so they are hypotheses. By weight the coating is tiny (a fraction of one percent of the steel), so it is a know-how input rather than a volume bottleneck.

- Baoshan Iron & Steel (Baosteel) (SSE:600019; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house insulation coating on its GOES (about 500 kt of China's 620 kt per the map record snippet).
- Cleveland-Cliffs Inc. (CLF) [research]
  > The only US GOES producer; applies insulation coating in its own lines (hypothesis; coating not named in filings I read).
- JFE Steel (JFE Holdings) (TSE:5411; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house tension insulation coating for its GOES, including the JSW JFE India JV (hypothesis).
- Nippon Steel Corporation (TSE:5401; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > In-house tension insulation coating applied to its Hi-B/domain-refined GOES (inference from being a GOES maker; the coating is not sold separately).
- Other GOES mills (Hualing/Valin 000932, Jiugang 600307, Shougang, thyssenkrupp Electrical Steel, Aperam Imphy, Tata/Cogent, JSW JFE) (no ticker) [research]
  > Each coats its own GOES; no coating-specific evidence found.
- POSCO Holdings (POSCO) (PKX, KRX:005490) [research]
  > In-house tension insulation coating for its GOES (hypothesis from being a GOES maker).
- Third-party surface-treatment chemical houses (Henkel Bonderite, Chemetall/BASF-origin, Nihon Parkerizing TSE:4095, Nippon Paint Surf Chemicals) as possible coating-liquid suppliers (no ticker) [research]
  > Unconfirmed: they sell phosphate-type metal pretreatments and may sell electrical-steel insulation coatings; no source found (the single web search returned only patents).

## Clean steelmaking and inhibitor-forming inputs (high-purity Si steel, N/Al/Mn/S control)

Needs vacuum degassing and tight chemistry control

No suppliers found.


## High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr

Chromium powder is the grey metal powder that is mixed with copper powder, then pressed and sintered (or melted) into the copper-chromium contact discs inside vacuum interrupters. These are the sealed bottles in medium-voltage switchgear that open and close the circuit. The chromium grains stop the contacts welding together and wearing away when the arc strikes. Oxygen and dissolved gas in the chromium are the main problem: they leak out inside the sealed bottle, degrade the vacuum and make current chopping unpredictable. The raw metal is made by reducing chromium oxide with aluminium (aluminothermic) or by electrolysis. It is then de-gassed or de-oxidised, crushed or atomised and sieved to a controlled particle size. China dominates chromium metal. Vacuum-grade powder is a small, specialist segment (about 1,300 t/yr at the one listed maker found), so a few contact makers either make it in-house or buy it from a handful of specialists. This pass found no SEC-filer maker. The maker list rests on one web snippet and my own knowledge, so it is incomplete.

- Delachaux (Cometal) (no ticker) [research]
  > Chromium metal (aluminothermic) and possibly powder; not confirmed for CuCr
- Plansee Group (Plansee SE) (no ticker) [research]
  > CuCr contacts from high-purity Cu and Cr powders. Whether it makes the Cr powder itself is unknown.
- Shaanxi Sirui Advanced Materials (斯瑞新材) (SSE STAR:688102; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-performance metal chromium powder (used internally for CuCr contacts, also sold for superalloy and targets), plus CuCr contacts

Buyers (they say they purchase it): Strategic Environmental & Energy Resources, Inc. (reporting: terminated 2026-08-19 (15-12G 0001493152-26-039154); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001387131-17-003824 (2017-08-01; item 2.01), RW 0001387131-13-002378 (2013-06-28; a registration statement withdrawn); formerly SENR (type unknown)); Inspira Technologies OXY B.H.N. Ltd (QTEX); NIOCORP DEVELOPMENTS LTD (NB, NIOBW (type unknown)); NaturalShrimp Inc (SHMP)

## Vacuum sintering/infiltration furnaces and vacuum arc melting furnaces

These are large sealed steel ovens that remove nearly all the air and then heat metal to very high temperatures. For the copper-chromium (CuCr) contact material inside vacuum circuit breakers, one route is to press copper and chromium powders into a shape and fuse them in a vacuum furnace (sintering, sometimes with molten copper soaking into a chromium skeleton, called infiltration). The other route is to melt the metals together with an electric arc or induction coil under vacuum so no gas is trapped. Vacuum matters because gas in the contact would be released inside the sealed interrupter and ruin its ability to break current. The furnaces are standard industrial vacuum furnaces made by a limited group of Western, Japanese and Chinese equipment builders, so the equipment is not unique, but CuCr makers tune recipes (powder size, temperature profile, vacuum level) as proprietary know-how. This pass found no evidence that furnace supply is a bottleneck. The furnace makers listed are general-purpose vacuum furnace vendors, not CuCr specialists.

- CLEVELAND-CLIFFS INC. (CLF) 8 hits, 10-K filed 2025-02-25 [buys it]
  > Our future GHG emissions reductions are expected to be primarily driven by the use of direct reduced iron in electric melting furnaces, direct reduced iron in blast furnaces, the stretching of hot metal with additional scrap, enhancing efficiency of blast furnaces, implementing hydrogen use where possible, evaluating carbon capture and utilization technologies, procuring more clean energy, electrification of process equipment and operating with higher energy efficiency. In March 2024, we were selected by the DOE's OCED for award negotiations to receive up to $575 million in total funding for t...
  https://www.sec.gov/Archives/edgar/data/764065/000076406525000058/clf-20241231.htm
- O-I Glass, Inc. /DE/ (OI) 4 hits, 10-K filed 2026-02-12 [buys it]
  > The MAGMA program was the name given to the Company’s investments in modular glass melting furnaces and melting, fining, raw material and forming technologies, which sought to reduce the amount of capital required to install, rebuild and operate glass manufacturing lines and improve the ability to easily turn on and off glass manufacturing lines and adjust based on seasonality.
  https://www.sec.gov/Archives/edgar/data/812074/000110465926014319/oi-20251231x10k.htm
- ALD Vacuum Technologies GmbH (parent Euronext Amsterdam:AMG) [research]
  > Vacuum induction and arc melting furnaces, vacuum sintering furnaces (general; not CuCr-specific in sources read)
- Centorr Vacuum Industries (no ticker) [research]
  > High-temperature vacuum and controlled atmosphere sintering furnaces
- Chinese vacuum furnace builders (e.g. Shanghai Chenhua Science Technology) (no ticker) [research]
  > Vacuum sintering furnaces, listed on an industry directory
- Chugai Ro Co., Ltd. (Tokyo Stock Exchange:1964; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Industrial furnaces including vacuum furnaces (prior knowledge; not verified for CuCr)
- Consarc (Inductotherm Group) (no ticker) [research]
  > Vacuum arc remelting and induction melting furnaces
- Ipsen International (no ticker) [research]
  > Vacuum heat treatment and brazing furnaces
- JTEKT Thermo Systems (JTEKT Corp) (parent TSE:6473) [research]
  > Industrial heat treatment equipment incl. vacuum furnaces
- Nabertherm / Carbolite Gero (no ticker) [research]
  > High-temperature and vacuum furnaces
- PVA TePla AG (Xetra:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum sintering and brazing furnaces; its VI.Braze is marketed for vacuum interrupter production
- SECO/WARWICK S.A. (incl. Retech) (Warsaw Stock Exchange:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum furnaces including vacuum melting (Retech) and sintering
- Shimadzu Corporation (Tokyo Stock Exchange:7701; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) [research]
  > Vacuum sintering and heat treatment furnaces (PHS and VESTA series per search snippet)
- ULVAC, Inc. (Tokyo Stock Exchange:6728; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > FSC series vacuum sintering furnaces and other vacuum furnaces

Buyers (they say they purchase it): Evolution Metals & Technologies Corp. (EMAT)

## Vacuum brazing and metallizing (H2 wet atmosphere) furnaces

A vacuum interrupter, the switch inside medium-voltage breakers and switchgear, has a ceramic tube sealed to metal end caps. To make the seal, the ceramic ends are coated with a molybdenum-manganese paste and fired in a furnace filled with moist hydrogen so the paste fuses to the ceramic. The ceramic and metal caps are then joined with silver-copper filler metal in a second furnace pumped to high vacuum, so the joint is airtight for decades. These are industrial ovens: sealed steel chambers, graphite or molybdenum heaters, strong vacuum pumps and tight temperature control. Vacuum furnace building is a niche led by SECO/WARWICK, Ipsen, ALD (AMG), PVA TePla, ULVAC and TAV; Chinese builders such as Shenyang Hengjin and Shanghai Gehang serve most Chinese interrupter makers. Hydrogen metallizing furnaces are less standardised and are often custom-built or made in-house by ceramics firms. Difficulty comes from leak-tight chambers, temperature uniformity, hydrogen safety and long build times. Evidence that this equipment is a real choke point is generic and weak, and many vendors exist.

- ICHOR HOLDINGS, LTD. (ICHR) 3 hits, 10-K filed 2026-02-20 [buys it]
  > We offer a wide range of specialty joining technologies including orbital, tungsten inert gas, e‑beam, and laser welding, as well as hydrogen and vacuum brazing.
  https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm
- ALD Vacuum Technologies (AMG Critical Materials) (no ticker) [research]
  > Vacuum furnaces incl. brazing and heat treatment (PVA TePla/ALD named as high-end leaders).
- Centorr Vacuum Industries (AMETEK) (no ticker) [research]
  > High-temperature vacuum furnaces (unverified for brazing).
- Ipsen (no ticker) [research]
  > Vacuum furnaces including brazing.
- PVA TePla AG (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-end vacuum brazing and sintering furnaces (named by Chinese industry portal).
- SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vector-series vacuum furnaces including vacuum brazing (VAB chamber furnaces); group includes Retech.
- Shanghai Gehang Vacuum (no ticker) [research]
  > Vacuum brazing furnaces.
- Shenyang Hengjin Vacuum Technology (no ticker) [research]
  > Vacuum brazing furnaces; named as expanding Chinese maker.
- TAV Vacuum Furnaces (no ticker) [research]
  > Vacuum furnaces incl. brazing.

## High-purity alumina powder (95% Al2O3 body grade)

This is the white ceramic powder that is pressed and fired into the hollow tube (the envelope) of a vacuum interrupter, the sealed bottle inside medium-voltage switchgear that breaks fault current. The tube has to be gas-tight, electrically insulating and strong, so the powder must be fine, consistent in particle size and low in soda and iron. Despite the name, the body grade here is 92-96% alumina with small glass-forming additives (silica, magnesia, calcia), which is far below the 99.99% (4N) 'high-purity alumina' sold for sapphire and battery separators. It is made by calcining (heating) aluminium hydroxide from the Bayer refining process, then milling it very fine. Producers with fine-powder know-how include Sumitomo Chemical, Nippon Light Metal, Almatis, Sasol, Baikowski and Chinese specialists. Interrupter makers often buy ready-made ceramic tubes, and some (Baoguang, Xuguang) prepare the powder themselves. This is a commodity-like input with many sources, so it is unlikely to be a bottleneck. The scarce steps are the metallised, leak-free tube and the interrupter.

- Energy Recovery, Inc. (ERII) 3 hits, 10-K filed 2026-02-25 [buys it]
  > For example, as part of our waste management strategies, during the machining phase, when the solid components are shaped, excess high-purity alumina powder is collected, processed, and then reused.
  https://www.sec.gov/Archives/edgar/data/1421517/000142151726000022/erii-20251231.htm
- Almatis (no ticker) [research]
  > Calcined, reactive and tabular alumina incl. ceramic-grade powders (own knowledge; owned by Platinum Equity)
- Baikowski (Polaris Capital) (no ticker) [research]
  > High-purity fine alumina powders (SM8, Baikalox) for ceramics
- Chengdu Xuguang (no ticker) [research]
  > Prepare ceramic body powder in-house for their own envelopes (captive, per map)
- Nippon Light Metal Holdings (TSE:5703; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Calcined and low-soda alumina powders and alumina chemicals
- Sasol Limited (Advanced Materials, Germany) (SSL, SASOF (type unknown)) [research]
  > High-purity alumina from its aluminium-alkoxide (Ziegler) route, plus boehmite/alumina hydrates; Sasol mentions high-purity alumina in its 20-F
- Shaanxi Baoguang (SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Prepare ceramic body powder in-house for their own envelopes (captive, per map)
- Sumitomo Chemical (TSE:4005; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > AKP-series high-purity fine alumina powders (4N+), also calcined alumina
- Sumitomo/other: Tokuyama, Tosoh, Resonac, Hindalco, Nabaltec, Alteo, Sinocera, Chalco (not verified) (no ticker) [research]
  > Candidate alumina powder makers named from knowledge; none confirmed for body grade
- Taimei Chemicals (no ticker) [research]
  > High-purity alumina powder (TM-DAR etc.), mainly 4N+ for sapphire and battery separators

## Molybdenum powder and Mo-Mn metallizing paste, Ni plating chemicals

A ceramic tube cannot be soldered to metal directly, because molten braze beads up on it. The fix is to paint the ceramic ends with a paste of very fine molybdenum powder, manganese and glass, then bake it in a hydrogen furnace at about 1500 C. The glass diffuses into the alumina and locks a thin molybdenum layer onto it, and nickel plating is added on top so braze metal will wet it. In a vacuum interrupter (the switch inside medium-voltage switchgear) this layer decides whether the ceramic-to-copper joint stays leak-tight for decades. Molybdenum powder is made by reducing molybdenum oxide with hydrogen, a mature process led by Plansee/Global Tungsten & Powders, A.L.M.T. and Chinese groups. The paste is a small-volume formulated product, mostly made in-house by ceramic makers or by thick-film paste houses. It is hard less because the metal is scarce than because paste recipe, powder particle size and furnace atmosphere form a tuned system each ceramic maker guards and requalifies.

- Elmet Group Co. (ELMT) 2 hits, also in our research, 10-Q filed 2026-11-09 [makes it]
  Checked: molybdenum powder
  > Our CMC division revenues for the three months ended October 2, 2026, increased $28.1 million, or 64.7%, compared to the three months ended September 30, 2025, driven by increases in molybdenum powder products in our medical end market, increased shipments with key missile programs Javelin and Hellfire and favorable pricing impacts associated with tungsten products in general.
  https://www.sec.gov/Archives/edgar/data/2101698/000162828026072286/elmt-20261002.htm
- A.L.M.T. Corp. (parent TSE:5802) [research]
  > Molybdenum and tungsten powder and products
- Chengdu Xuguang Electronics (SSE:600353; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Captive Mo-Mn metallization for ceramic parts (inferred)
- Jinduicheng Molybdenum Group (SSE:601958; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Molybdenum oxide, powder and products (Mo powder by knowledge)
- [note kept private]
  > Mo-Mn metallization made in-house for its own alumina ceramic parts (captive)
- Maruwa Co (TSE:5344; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company)) [research]
  > Metallized ceramics, captive paste (unverified)
- Morgan Advanced Materials (LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Mo-Mn metallising of ceramics, captive
- Noritake Co (TSE:5331; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Thick-film metallizing and electronic pastes; Mo-Mn paste not confirmed
- Plansee Group (Global Tungsten & Powders, US) (no ticker) [research]
  > Molybdenum powder and mo/W powder products (powder input)
- Shenzhen Great Precision Ceramic (no ticker) [research]
  > Proprietary Mo/Mn and Mo/Mn/W metallization coatings for ceramics (captive)
- Sryeo Electronic Paste (no ticker) [research]
  > Molybdenum-manganese paste (part 65H-1805) for AlN, SiN and Al2O3
- Xiamen Innovacera Advanced Materials (no ticker) [research]
  > Proprietary thick-film Mo/Mn and Mo/Mn/W paints on ceramic substrates (captive paste, metallized parts)
- Xiamen Tungsten (SSE:600549; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Tungsten and molybdenum powders and products (Mo by knowledge)

## Isostatic/dry presses, high-temperature sintering kilns, precision grinding

This is the factory machinery used to turn alumina (aluminium oxide) powder into the hard white ceramic tubes that house vacuum interrupters in medium-voltage switchgear. Three steps need three kinds of machine. Presses squeeze powder into a tube-shaped block, either from the sides in a rubber mould (cold isostatic press, which gives uniform density) or from the ends in a steel die (dry press). Kilns then fire the block at roughly 1,550-1,700 C so the grains fuse and it shrinks into a dense, gas-tight body. Grinding machines finish the ends flat and to tight tolerance so the metallised ends can later be brazed vacuum-tight. The market is fragmented. Japanese and European furnace and press builders and many Chinese vendors sell this equipment, and tube makers such as Kyocera, CeramTec and Baoguang often build or modify their own lines. Capacity is hard to add quickly because the kilns and presses are made to order, and the real difficulty is process know-how: getting a tube to fire without warping or leaking. This pass found no primary evidence of an equipment shortage. Maker identification relies on one web search and on the engine's existing records from other chains.

- SCI Engineered Materials, Inc. (SCIA) 14 hits, 10-Q filed 2026-07-30 [buys it]
  > New initiatives are being pursued that utilize our vacuum hot presses, cold isostatic press, and kilns for increased production and development projects, including specialty diffusion bonding processes.
  https://www.sec.gov/Archives/edgar/data/830616/000110465926088472/scia-20260630x10q.htm
- American Isostatic Presses (no ticker) [research]
  > Hot and cold isostatic presses
- Fuji Dempa Kogyo (no ticker) [research]
  > Hot isostatic and gas-pressure sintering furnaces (engine aero-engines record)
- Kobe Steel (Kobelco isostatic presses) (TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Hot and cold isostatic presses, including equipment for ceramics
- Nabertherm (no ticker) [research]
  > High-temperature ceramic kilns and furnaces
- PVA TePla AG (XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > High-pressure and vacuum sintering furnaces
- Quintus Technologies (no ticker) [research]
  > Isostatic presses
- SECO/WARWICK S.A. (Warsaw Stock Exchange:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Vacuum furnaces; ceramic sintering furnaces not verified
- Schunk Technical Ceramics (no ticker) [research]
  > Ceramic tubes for furnaces (a component, not the kilns)
- Shanghai Chenhua Science Technology (no ticker) [research]
  > Spark plasma, hot-press, gas-pressure and vacuum sintering furnaces
- Shimadzu (TSE:7701; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company)) [research]
  > Hot press furnaces for fine ceramics (small lab and production scale)

## Filled epoxy resin and anhydride hardener for vacuum impregnation

This is the plastic that turns a wound roll of polyester fabric and aluminium foil into a rigid, void-free electrical insulator inside a high-voltage transformer bushing (the RIS type, resin-impregnated synthetic). It is a two-part system. The first part is a liquid epoxy resin, usually a bisphenol-A type or a cycloaliphatic type, often loaded with fine mineral filler. The second part is an anhydride hardener such as methyl-hexahydrophthalic anhydride, which cures it with heat. The parts are mixed and degassed, drawn into the core under vacuum so no air bubbles remain, then baked to a solid. The base chemistry is a mature commodity. The basic resin is made by a handful of large producers, mainly from bisphenol A and epichlorohydrin. Anhydrides are a smaller specialty market. The hard part is qualification: a bushing maker needs a grade with very low partial discharge and dielectric loss that survives decades in service, and changing the grade means retesting the whole bushing. The sector has had surplus rather than shortage. Westlake closed its Pernis epoxy units in 2025 because of weak demand. I found no evidence of shortage or allocation for this grade.

- OLIN Corp (OLN) 15 hits, also in our research, 10-Q filed 2026-10-30 [supplies inputs or tools]
  Checked: liquid and solid epoxy resins and formulated epoxy products, the base resin for filled RIS epoxy
  > The Epoxy segment produces and sells a full range of epoxy materials and precursors, including aromatics (acetone and phenol), allyl chloride, epichlorohydrin, liquid epoxy resins, solid epoxy resins and formulated solutions products such as converted epoxy resins and additives.
  https://www.sec.gov/Archives/edgar/data/74303/000007430326000093/oln-20260930.htm
- WESTLAKE CORP (WLK) 14 hits, also in our research, 10-K filed 2026-02-26 [supplies inputs or tools]
  Checked: liquid and solid epoxy resins, base resin for formulated filled epoxy
  > We are a leading supplier of liquid and solid epoxy resins that are used in a wide variety of industrial coating applications.
  https://www.sec.gov/Archives/edgar/data/1262823/000126282326000016/wlk-20251231.htm
- TTM TECHNOLOGIES INC (TTMI) 6 hits, 10-Q filed 2024-08-06 [buys it]
  > Copper clad laminates (CCLs), a key raw material for the manufacture of PCBs, are made from epoxy resin, glass cloth, and copper foil.
  https://www.sec.gov/Archives/edgar/data/1116942/000095017024091772/ttmi-20240701.htm
- Quanex Building Products CORP (NX) 5 hits, 10-K filed 2025-12-12 [buys it]
  > Raw Materials and Supplies We purchase a diverse range of raw materials, which include PVC resin, epoxy resin, butyl, titanium dioxide (TiO2) desiccant powder, silicone and EPDM rubber compounds, polypropylene, coated and uncoated aluminum sheet, steel, stainless steel, zinc and wood (both hardwood and softwood).
  https://www.sec.gov/Archives/edgar/data/1423221/000142322125000100/nx-20251031.htm
- HEXCEL CORP /DE/ (HXL) 3 hits, 10-K filed 2026-02-11 [only mentions it]
  > ....various aerospace, defense and industrial applications Fabrics, Multi-axials and Specialty Reinforcements  Raw materials for prepregs  Composites and components used in aerospace, defense, automotive and other industrial applications Prepregs, Other Fiber-Reinforced Matrix Materials and Resins  Epoxy resin systems  Composite structures  Commercial and military aircraft  Aero-engines  Rotorcraft  Unmanned aerial vehicles  Satellites and launchers  Automotive  Bicycles and hockey sticks Structural Adhesives  Bonding of metals, honeycomb and composite materials Honeycomb  Composite....
  https://www.sec.gov/Archives/edgar/data/717605/000119312526046377/hxl-20251231.htm
- Atul Ltd (NSE:ATUL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Epoxy resins and hardeners (India). Hypothesis.
- DIC Corporation (TSE:4631; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Epoxy resins (Epiclon). Hypothesis.
- Daicel Corporation (Celloxide cycloaliphatic epoxy) (TSE:4202; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Cycloaliphatic epoxy resins (Celloxide). Hypothesis.
- Hexion Inc. (no ticker) [research]
  > Epoxy resins and formulations. Hypothesis.
- Huntsman Corporation (Advanced Materials, Araldite) (HUN) [research]
  > Basic and advanced epoxy resins and formulations, including bushing insulating materials; the existing map names Huntsman as bushing epoxy maker. Also makes maleic anhydride.
- Kingboard Holdings / Kingboard Chemical (HKEX:0148) [research]
  > Epoxy resin (captive, for laminates). Hypothesis.
- Kukdo Chemical (KRX:007690; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Epoxy resins and hardeners (large Korean producer). Bushing grades not confirmed.
- Mitsubishi Chemical Group (Mitsubishi Chemical, jER epoxy) (TSE:4188; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Epoxy resins (jER). Hypothesis.
- Nagase & Co (Nagase ChemteX, Denacol) (TSE:8012; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Nagase & Co., Ltd./ADR (CIK 2092248); not verified as this company)) [research]
  > Specialty epoxy resins (Denacol) through Nagase ChemteX. Hypothesis.
- Nan Ya Plastics (TWSE:1303; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Epoxy resins (large Asian producer). Bushing grades not confirmed.
- Nippon Steel Chemical & Material (Epotohto) (parent TSE:5401) [research]
  > Epoxy resins (Epotohto, Phenotohto). Bushing grades not confirmed.
- Polynt, Lonza, New Japan Chemical, Dixie Chemical (anhydride hardener makers) (no ticker) [research]
  > Phthalic-type and hexahydrophthalic anhydrides used as epoxy hardeners. Named from my knowledge only. Ownership and listing not checked.

## Spunbond nonwoven production lines (wide-width)

A spunbond line turns plastic chips into a fabric in one continuous run. Polyester chips are dried and melted in an extruder, pumped through a plate with thousands of tiny holes (a spin pack), and the fine filaments are cooled by air, stretched (drawn) and laid randomly on a moving belt to form a web. The web is then lightly fused between heated rollers (calender) and wound into rolls. In this chain the fabric is the polyester substrate wound with aluminium foil into the insulating core of resin-impregnated synthetic (RIS) high-voltage transformer bushings, so a line is needed only if someone wants to add bushing-grade fabric capacity. The market is small and concentrated: Reifenhauser (Reicofil, private, Germany) is widely described as the leading maker, with Oerlikon (Switzerland, listed), Andritz (Austria, listed, stronger in spunlace and needlepunch), Hills (US, private), A.T.E. (India, private), and a Chinese group (Jwell, HH Nonwovens, Dakumar and others, mostly private) as alternatives. What is hard is not building a line, but the uniformity: wide, even filament laydown, clean melt, precision spin packs and process know-how, which takes months of trials. Note: bushing cores need only a tiny share of any line's output, so this node is a weak bottleneck; hygiene and medical spunbond are the main demand for such lines. Web budget was limited, so most maker facts here are unverified hypotheses.

- A.T.E. Enterprises (no ticker) [research]
  > Spunbond and meltblown nonwoven lines
- Andritz (Vienna:ANDR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Nonwoven lines, mainly spunlace, needlepunch and hygiene; spunbond capability not confirmed
- CL Nonwoven (no ticker) [research]
  > Complete nonwoven lines, mainly spunbond
- Dakumar Machinery (no ticker) [research]
  > Spunbond nonwoven production lines
- HH Nonwovens Machinery (no ticker) [research]
  > Spunbond and meltblown machinery, including PET spunbond line
- Hills, Inc. (no ticker) [research]
  > Spunbond/meltblown bicomponent spinning systems (own knowledge)
- Jwell Extrusion Machinery (Shanghai) (no ticker) [research]
  > Spunbond non-woven production lines (JW series)
- Nordson (fiber/melt blown and spunbond dies, hypothesis) (NDSN) [research]
  > Components (dies, spin beams, filament systems) rather than whole lines; from own knowledge, not verified
- Oerlikon (Oerlikon Barmag / Nonwoven) (SIX:OERL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Spunbond and meltblown equipment and components; Barmag spinning systems. Current status of nonwoven business not verified.
- Reifenhauser Group (Reicofil) (no ticker) [research]
  > Complete Reicofil spunbond, meltblown and composite lines

## Rotary kilns, calciners, jet mills and classifiers for fine MgO

The steel sheets inside power transformers are coated with a thin layer of magnesium oxide (MgO) powder before annealing. The coating stops coils sticking together and forms an insulating film. The powder must be very pure and have controlled reactivity and grain size. It is made by firing a magnesium precursor in a rotary kiln, which is a long, slowly turning heated tube. The fired oxide is then milled very fine in jet mills, which smash particles together with high-speed air. Air classifiers sort out grains that are too coarse or too fine. The machines are general industrial equipment sold by cement, minerals and powder-processing firms, so they are not exotic. The hard part is tuning: temperature, atmosphere and contamination control set the reactivity of the MgO, and that know-how sits with the MgO makers (Tateho, Konoshima, Ube, Shanxi Yinsheng and others), who often modify or build kit in-house. Evidence found: Shanxi Yinsheng reportedly runs 13 rotary-kiln lines for about 15,000 t/year of silicon-steel MgO. No shortage, price rise or lead-time data for the equipment was found. The real barrier is the long qualification of the MgO at electrical-steel mills.

- UNITED STATES LIME & MINERALS INC (USLM) 5 hits, 10-K filed 2026-02-26 [buys it]
  > 9 Table of Contents In addition to the Company’s production of crushed limestone at each of its plants, the following Company plants produce additional lime and limestone products: The Texas Lime plant has an annual capacity of approximately 500 thousand tons of quicklime from two preheater rotary kilns.
  https://www.sec.gov/Archives/edgar/data/82020/000110465926020480/uslm-20251231x10k.htm
- Titan America SA (TTAM) 4 hits, 20-F filed 2026-03-24 [buys it]
  > The Elefsina plant’s refurbishment in 1937 and the introduction of new rotary kilns marked significant advancements in production capacity, positioning Titan Group as a key player in the Greek and global cement markets.
  https://www.sec.gov/Archives/edgar/data/2035304/000203530426000047/ttam-20251231.htm
- Vale S.A. (VALE) 4 hits, 20-F filed 2025-03-28 [buys it]
  > We are currently operating a single line with one electric furnace and two lines of calcine and rotary kilns, with nominal capacity estimated at 27,000 metric tons per year.
  https://www.sec.gov/Archives/edgar/data/917851/000129281425001137/valeform20f_2024.htm
- IPERIONX Ltd (IPX) 1 hits, 20-F filed 2026-09-29 [only mentions it]
  > Most global synthetic rutile production relies on the Becher process, which uses coal as a reductant and operates rotary kilns at temperatures above 1,100°C before removing metallic iron through an aerated salt-solution process.
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm
- U.S. SILICA HOLDINGS, INC. (reporting: terminated 2024-08-12 (15-12G 0001193125-24-198944); equity: delisted 2024-08-01 (25-NSE 0000876661-24-000615); former ticker SLCA) 1 hits, 10-K filed 2024-02-27 [buys it]
  > The Middleton facility surface-mines montmorillonite clay, a high calcium bentonite, and has two rotary kilns that have a capacity of roughly 150,000 tons per year.
  https://www.sec.gov/Archives/edgar/data/1524741/000152474124000007/slca-20231231.htm
- CITIC Heavy Industries Co. (SSE:601608; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Large rotary kilns and mineral-processing equipment (from knowledge, not verified)
- FLSmidth & Co. (FLS, Nasdaq Copenhagen:FLS) [research]
  > [note kept private]
- Fives Group (no ticker) [research]
  > Rotary kilns and calciners for minerals (from knowledge)
- Hosokawa Micron Corp. (including Hosokawa Alpine AG, Germany) (TSE:6277; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Jet mills, air classifiers and powder-processing systems (Alpine jet mills, ATP classifiers). Hosokawa Alpine is a subsidiary.
- Kurimoto, Ltd. (TSE:5602; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Industrial machinery including rotary kilns and powder-processing equipment (from knowledge)
- Metso Corporation (Nasdaq Helsinki:METSO; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > [note kept private]
- Nara Machinery Co. (no ticker) [research]
  > Powder processing equipment, dryers and calciners, mills (from knowledge)
- Netzsch Group (no ticker) [research]
  > Jet mills, classifier mills and grinding (from knowledge)
- Nippon Pneumatic Mfg. (NPK) (no ticker) [research]
  > Jet mills and classifiers (from knowledge)
- Nisshin Engineering (no ticker) [research]
  > Jet mills and air classifiers (from knowledge)
- Tsukishima Kikai Co. (TSE:6332; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Process plants and equipment including rotary kilns, dryers and calcination equipment (from knowledge; not confirmed for MgO)
- thyssenkrupp Polysius (thyssenkrupp Industrial Solutions) (no ticker) [research]
  > Rotary kilns, calciners and grinding systems for cement and minerals (from knowledge)

Buyers (they say they purchase it): CEMENTOS PACASMAYO SAA (CPAC)

## Separator additives (TiO2, boron, Sr, Sb and sulfur compounds)

When grain-oriented electrical steel (the special silicon steel in transformer cores) is made, the coiled steel is coated with a slurry of fine magnesium oxide (MgO) and baked at about 1,200 C for days. The MgO reacts with the steel surface to form a thin glass-like insulating film and helps pull out impurities so the crystal grains grow in one direction. Small amounts of additives, typically titanium dioxide, boron compounds, and antimony, strontium or other metal sulfates or chlorides, are mixed into the MgO to speed or tune this film formation and to control how the steel absorbs or releases nitrogen and sulfur. Each steelmaker keeps its exact recipe secret and tunes it per steel grade. The additives are ordinary industrial chemicals made in large volumes for pigments, glass, flame retardants and fertilizers, and are bought in small tonnages in grades of controlled purity and particle size. No evidence suggests any of them is scarce for this use. The difficulty is not making the chemical but getting it qualified inside a steelmaker's process, where tiny impurity changes can degrade the magnetic quality of the steel.

- Chemours Co (CC) [research]
  > TiO2 (Ti-Pure), a commodity grade; supply to GOES separator not confirmed
- Eti Maden (no ticker) [research]
  > Boric acid and borates (largest global boron producer)
- Hunan Gold Corp (SZSE:002155; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Antimony products (hypothesis)
- ICL Group Ltd (ICL) [research]
  > Borate salts and boric acid (some product lines)
- Ishihara Sangyo Kaisha (TSE:4028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > TiO2 including specialty grades (hypothesis; not confirmed for this use)
- LB Group (Lomon Billions) (SZSE:002601; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > TiO2 (largest Chinese producer; commodity grades)
- Nippon Chemical Industrial Co (TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Specialty inorganic chemicals, possibly including strontium or other metal compounds (hypothesis)
- Rio Tinto plc (borates) (RIO, RTPPF (type unknown)) [research]
  > Boric acid and borates (Rio Tinto Borates)
- SQM (Sociedad Quimica y Minera) (SQM) [research]
  > Boric acid (produced at Salar de Atacama, though a minor line)
- Tayca Corp (TSE:4027; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine TiO2 and other fine inorganic powders (hypothesis)
- Titan Kogyo (TSE:4098; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14)) [research]
  > Fine TiO2 and titanium-based inorganic powders (hypothesis)
- Tronox Holdings plc (TROX) [research]
  > TiO2 pigment (commodity titanium dioxide; additive-grade supply to separator makers not confirmed)
- United States Antimony Corp (UAMY) [research]
  > Antimony trioxide and antimony trisulfide (not confirmed as separator additive; antimony sulfate for steel not confirmed)

## Vacuum-grade aluminothermic or electrolytic chromium metal

Feedstock that is de-gassed and crushed into powder.

No suppliers found.


## Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines

Needed to bring oxygen and gas content below specification.

No suppliers found.


Buyers (they say they purchase it): ENTERGY CORP /DE/ (ETR); Allego N.V. (reporting: reports not current (latest periodic report 20-F 2025-04-30, 0001874474-25-000006; more than 15 months old); equity: delisted 2024-08-12 (25 0001193125-24-198451); former ticker ALLG); Axsome Therapeutics, Inc. (AXSM); Castor Maritime Inc. (CTRM); Mereo BioPharma Group plc (MREO); NORDIC AMERICAN TANKERS Ltd (NAT); Pyxis Tankers Inc. (PXS); ARGAN INC (AGX)

## High-vacuum pumps and helium leak detectors for furnaces

- AGILENT TECHNOLOGIES, INC. (A) 3 hits, 10-K filed 2025-12-22 [makes it]
  Checked: high and ultra-high vacuum pumps (diffusion, turbomolecular, ion getter, rotary vane, dry scroll)
  https://www.sec.gov/Archives/edgar/data/1090872/000109087225000087/a-20251031.htm

## Graphite or molybdenum hot zones and insulation

- HURCO COMPANIES INC (HURC) 3 hits, 10-K filed 2026-01-09 [only mentions it]
  > 11 ​ G Series Designed specifically for the machining of graphite or copper electrodes used in electrical discharge machining (EDM), G Series machines offer the same extremely rigid and thermally stable double-column design of the H Series with high-speed, direct-drive spindles, or built-in HSK spindles, that have up to 20,000rpm, but are also equipped with a graphite dust extraction system. The G Series product line consists of three models with X-axis travels of 22, 30, and 40 inches. ​ BC Series BC Series machines are double column, three-axis machining centers designed for heavy cutting an...
  https://www.sec.gov/Archives/edgar/data/315374/000110465926002512/hurc-20251031x10k.htm

Buyers (they say they purchase it): QuantumScape Corp (QS); Titan Mining Corp (TII)

## Custom vacuum and hydrogen furnace builders

No suppliers found.


## High-power (kW class) continuous-wave fibre/CO2 lasers and scanning optics

Core energy source for scribing.

- IPG PHOTONICS CORP (IPGP) 13 hits, 10-Q filed 2026-11-03 [makes it]
  Checked: high-performance industrial fiber lasers, vertically integrated from diodes to preforms
  https://www.sec.gov/Archives/edgar/data/1111928/000111192826000182/ipgp-20260930.htm

## Spin packs, spinnerets and melt-distribution beams

Core of uniform filament laydown; typically made in-house by line makers (hypothesis).

No suppliers found.


## Melt pumps and extruders for polyester

Needed for each line; makers are specialised (own knowledge: Oerlikon Barmag, Maag/Dover).

No suppliers found.


## Thermal calenders and winders for wide-width web

Bonding and winding stage after laydown; makers not verified.

No suppliers found.


## Clean, low-contamination kiln lining and heat-resistant alloy tubes

Lining must not contaminate the MgO. Not researched.

No suppliers found.


Buyers (they say they purchase it): CLOROX CO /DE/ (CLX); PNM RESOURCES INC (TXNM); Hyliion Holdings Corp. (HYLN); ACCURAY INC (ARAY); ARDELYX, INC. (ARDX); PLAINS GP HOLDINGS LP (PAGP); STEEL DYNAMICS INC (STLD); EDISON INTERNATIONAL (EIX)

## Cast-resin and porcelain insulators, bus supports and cable terminations

Hold busbars at voltage

- Tri-State Generation & Transmission Association, Inc. (reporting: current (10-Q 2026-11-06, 0001637880-26-000052); equity: not listed (no ticker in SEC company_tickers_exchange.json)) 1 hits, 10-Q filed 2025-05-09 [buys it]
  > Solar Projects Construction Construction of the 145 MW Axial Basin Solar project, located in northwestern Colorado near the Colowyo Mine, continues to progress with module installation and inverter cable terminations in process.
  https://www.sec.gov/Archives/edgar/data/1637880/000163788025000019/tris-20250331.htm

## High-power short-circuit, dielectric and arc-flash test laboratories

Type certification

- Capstone Green Energy Holdings, Inc. (CEPL) 1 hits, 10-K filed 2025-06-27 [buys it]
  > This offering will also provide a bridge during the rigorous process of grid interconnect certification from nationally recognized test laboratories.
  https://www.sec.gov/Archives/edgar/data/1009759/000155837025008930/cgeh-20250331x10k.htm

Buyers (they say they purchase it): Envoy Medical, Inc. (COCH, COCHW (warrant)); ioneer Ltd (IONR, GSCCF (type unknown)); i-80 Gold Corp. (IAUX, IAUX-WT (type unknown))

## CNC laser, punch, press-brake and powder-coat lines

Enclosure fabrication

- Securetech Innovations, Inc. (SCTH) 3 hits, 10-K/A filed 2026-09-23 [buys it]
  https://www.sec.gov/Archives/edgar/data/1703157/000101738626000142/scth_form10ka2-12312025.htm
- SunScout Holding Ltd (SNSC) 2 hits, 20-F filed 2026-11-16 [buys it]
  > The site houses CNC laser-cutting and folding systems, welding and machining stations, and product-assembly areas used for both our engineering-service contracts and pilot production of the SunScout Pro and SunScout ProMax models.
  https://www.sec.gov/Archives/edgar/data/2101240/000121390026119954/ea0311015-20f_sunscout.htm

## Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper

Insulation layers

- CEMENTOS PACASMAYO SAA (CPAC) 6 hits, 20-F filed 2026-04-28 [buys it]
  > The bags are made of Kraft paper to preserve the quality of the cement.
  https://www.sec.gov/Archives/edgar/data/1221029/000121390026048232/ea0285559-20f_cementos.htm
- Smurfit Westrock plc (SW) 5 hits, 10-K filed 2026-02-27 [unclear]
  > We also produce other grades of board, such as solidboard, kraft paper, and graphic board, as well as other packaging products such as solidboard packaging, paper sacks and bag-in-box.
  https://www.sec.gov/Archives/edgar/data/2005951/000162828026012555/smur-20251231.htm
- INTERNATIONAL PAPER CO /NEW/ (IP, INPAP (type unknown)) 4 hits, 10-Q filed 2026-11-04 [only mentions it]
  > (f) Includes charges related to the sale of our kraft paper bag business and the sale of the Company's box plant in Chile.
  https://www.sec.gov/Archives/edgar/data/51434/000005143426000154/ip-20260930.htm
- Millennium Group International Holdings Ltd (MGIH) 3 hits, 20-F filed 2026-10-29 [buys it]
  > Packaging Products Packaging products are paper-based inner packaging boxes for storage of merchandises which are produced by applying our Offset Printing technology or flexo printing technology to raw papers, kraft papers, cardboards, carton papers or corrugated paperboards.
  https://www.sec.gov/Archives/edgar/data/1903995/000121390026113787/ea0308332-20f_millennium.htm
- Ranpak Holdings Corp. (PACK) 1 hits, 10-K filed 2024-03-14 [buys it]
  > These risks include, but are not limited to: • our inability to secure a sufficient supply of paper to meet our production requirements; • the impact of rising prices on production inputs, including labor, energy, and freight on our results of operations; • the impact of the price of kraft paper on our results of operations; • our reliance on third party suppliers; • geopolitical conflicts and other social and political unrest or change; • the high degree of competition and continued consolidation in the markets in which we operate; • consumer sensitivity to increases in the prices of our prod...
  https://www.sec.gov/Archives/edgar/data/1712463/000095017024031390/pack-20231231.htm

Buyers (they say they purchase it): Forafric Global PLC (AFRI, AFRIW (type unknown)); Babcock & Wilcox Enterprises, Inc. (BW, BW-PA (preferred))

## Flat wire rolling/drawing, enamelling ovens and CTC transposing machines

Required to add capacity

- CHINA YUCHAI INTERNATIONAL LTD (CYD) 1 hits, 20-F filed 2026-04-29 [buys it]
  > (c) Full Electric Power Systems Pure electric box drive For commercial vehicle heavy-duty trucks and non-road mining truck box drives applications, Yuchai Simlan has developed high-speed flat wire motors, reducers and gearbox products.
  https://www.sec.gov/Archives/edgar/data/932695/000119312526191559/ck0000932695-20251231.htm
- XPENG INC. (XPEV, XPNGF (type unknown)) 1 hits, 20-F filed 2024-04-17 [buys it]
  https://www.sec.gov/Archives/edgar/data/1810997/000119312524098519/d650931d20f.htm

Buyers (they say they purchase it): ASIA PACIFIC WIRE & CABLE CORP LTD (APWC); Scage Future (SCAG, SCAGW (warrant))

## Copper and aluminium busbar, bar and sheet

[note kept private]

- Koppers Holdings Inc. (KOP) 24 hits, 10-Q filed 2026-11-06 [only mentions it]
  > The primary risks that we manage by using derivative instruments are commodity price risk associated with copper, fuel oil, foreign currency exchange risk and interest rate risk associated with variable rate borrowings.
  https://www.sec.gov/Archives/edgar/data/1315257/000131525726000058/kop-20260930.htm
- ITT INC. (ITT) 23 hits, 10-Q filed 2026-11-05 [only mentions it]
  > and its trading partners, political and social unrest, and the availability and fluctuations in prices of energy and commodities, including steel, oil, copper and tin; • the imposition of new or increased tariffs by the U.S.
  https://www.sec.gov/Archives/edgar/data/216228/000021622826000076/itt-20261003.htm
- Aptiv PLC (APTV) 21 hits, 10-Q filed 2026-11-03 [buys it]
  > ...icationOutOfAccumulatedOtherComprehensiveIncomeMember 2025-07-01 2025-09-30 0001521332 us-gaap:ReclassificationOutOfAccumulatedOtherComprehensiveIncomeMember 2026-01-01 2026-09-30 0001521332 us-gaap:ReclassificationOutOfAccumulatedOtherComprehensiveIncomeMember 2025-01-01 2025-09-30 0001521332 aptv:CopperMember us-gaap:CashFlowHedgingMember 2026-09-30 0001521332 us-gaap:GoldMember us-gaap:CashFlowHedgingMember 2026-09-30 0001521332 us-gaap:ForeignExchangeContractMember us-gaap:CashFlowHedgingMember currency:MXN 2026-09-30 0001521332 us-gaap:ForeignExchangeContractMember us-gaap:CashFlowHedging...
  https://www.sec.gov/Archives/edgar/data/1521332/000152133226000075/aptv-20260930.htm
- KAISER ALUMINUM CORP (KALU) 21 hits, 10-Q filed 2026-10-22 [only mentions it]
  > ...d EBITDA Earnings before interest, taxes, depreciation and amortization adjusted for non-run-rate items Aero/HS Products 2000, 7000 and certain 6000 series alloy products used in the Aerospace, Defense, Space and other end markets requiring high strength applications Alloy(s) Certain metals such as copper, zinc, magnesium, manganese and silicon added to primary aluminum to obtain certain attributes AOCI Accumulated other comprehensive income (loss) ASC Accounting Standards Codification ASU Accounting Standards Update Automotive Extrusions 6000 series extruded aluminum products used in automoti...
  https://www.sec.gov/Archives/edgar/data/811596/000119312526429090/kalu-20260930.htm
- Novelis Inc. (reporting: current (10-Q 2026-11-05, 0001304280-26-000042); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001193125-24-234460 (2024-10-08; a registration statement withdrawn), 8-A12B 0001193125-24-154119 (2024-06-04; a class registered for an exchange listing), 8-K 0001304280-22-000057 (2022-09-06; item 2.01)) 21 hits, 10-Q filed 2026-11-05 [only mentions it]
  > ...gnatedMember 2026-03-31 0001304280 us-gaap:NondesignatedMember nvl:AluminumFowardSalesContractsMember srt:MaximumMember 2026-09-30 0001304280 us-gaap:DesignatedAsHedgingInstrumentMember nvl:AluminumFowardSalesContractsMember srt:MaximumMember 2026-09-30 0001304280 us-gaap:NondesignatedMember nvl:LMECopperAndZincForwardContractsMember 2026-09-30 0001304280 us-gaap:NondesignatedMember nvl:LMECopperAndZincForwardContractsMember 2026-03-31 0001304280 us-gaap:NondesignatedMember nvl:MidwestPremiumMWPContractsMember 2026-09-30 0001304280 us-gaap:NondesignatedMember nvl:MidwestPremiumMWPContractsMemb...
  https://www.sec.gov/Archives/edgar/data/1304280/000130428026000042/nvl-20260930.htm
- Shoals Technologies Group, Inc. (SHLS) 20 hits, 10-Q filed 2026-11-04 [buys it]
  > Tariffs and other trade restrictions may increase the cost of raw materials and components used in our products, including copper, aluminum and other materials, and may also result in higher supplier prices, changes in sourcing arrangements or disruptions to our supply chain.
  https://www.sec.gov/Archives/edgar/data/1831651/000183165126000123/shls-20260930.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [buys it]
  > We are a large buyer of gold and other commodity materials, including substrates and copper.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- KADANT INC (KAI) 16 hits, 10-Q filed 2026-11-10 [only mentions it]
  > Department of Commerce has imposed tariffs of 50% on numerous categories of steel, aluminum, and copper products, under Section 232 of the Trade Expansion Act of 1962, and has expanded these tariffs to include certain derivative products subject to a 25% tariff.
  https://www.sec.gov/Archives/edgar/data/886346/000088634626000064/kai-20261003.htm

Buyers (they say they purchase it): Lucid Group, Inc. (LCID); RELIANCE, INC. (RS); Star Gold Corp. (SRGZ); AURA SYSTEMS INC (AUSI (type unknown); reporting: current (10-Q 2026-10-20, 0001213900-26-111064); equity security unresolved); Ryerson Holding Corp (RYZ); Greenwave Technology Solutions, Inc. (GWAV); STANDEX INTERNATIONAL CORP/DE/ (SXI); ZHEN DING RESOURCES INC. (RBTK)

## IGBT/SiC power modules and film capacitors for UPS

Reuse existing ai-chips node.

- AMTECH SYSTEMS INC (ASYS) 9 hits, 10-K filed 2024-12-12 [supplies inputs or tools]
  Checked: SiC substrate processing equipment used toward power modules
  > In the Semiconductor Fabrication Solutions segment, processing of SiC substrates is directly tied to the production of power modules used in electric vehicles and in other green technology applications such as wind and solar power.
  https://www.sec.gov/Archives/edgar/data/720500/000095017024135825/asys-20240930.htm
- ALPHA & OMEGA SEMICONDUCTOR Ltd (AOSL) 6 hits, 10-K filed 2026-08-27 [makes it]
  Checked: IGBTs and integrated power modules
  > We also developed new technologies and products designed to penetrate into markets beyond our MOSFET computing base, including the consumer, communications and industrial markets, Insulated Gate Bipolar Transistors, or IGBTs and integrated power modules for the home appliance market, as well as power integrated circuits (“ICs”) for personal computing (“PC”), advanced computing and gaming applications.
  https://www.sec.gov/Archives/edgar/data/1387467/000162828026059261/aosl-20260630.htm
- AMKOR TECHNOLOGY, INC. (AMKR) 6 hits, 10-K filed 2026-02-20 [supplies inputs or tools]
  Checked: packaging/assembly services for high-power SiC and GaN modules
  > We collaborate closely with leading semiconductor companies and OEMs to co-develop innovative solutions, including wafer-level fan-out (“WLFO”), Silicon Photonics (“SiPh”), Co-Packaged Optics (“CPO”) and high-power modules incorporating gallium nitride (“GaN”) and silicon carbide (“SiC”) devices.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000014/amkr-20251231.htm
- STMicroelectronics N.V. (STM, STMEF (type unknown)) 6 hits, 20-F filed 2026-02-26 [makes it]
  Checked: IGBTs, SiC MOSFETs and power modules
  > We combine a full range of packaging options with innovative die bonding technologies, utilizing both 36 silicon and wide bandgap materials Our portfolio includes silicon MOSFETs, SiC MOSFETs, IGBTs, thyristors, rectifiers, and power modules as well as a wide range of power bipolar transistors.
  https://www.sec.gov/Archives/edgar/data/932787/000093278726000009/stm-20251231.htm
- VICOR CORP (VICR) 6 hits, 10-K filed 2026-03-02 [only mentions it]
  > We believe our Advanced Products generally compete with power modules and power ICs developed and manufactured by IDMs and other fabless vendors of power semiconductors.
  https://www.sec.gov/Archives/edgar/data/751978/000119312526085102/vicr-20251231.htm
- VISHAY INTERTECHNOLOGY INC (VSH) 6 hits, 10-K filed 2026-02-13 [makes it]
  Checked: IGBT/MOSFET power modules
  > The products that comprise our Diodes business represent our broadest product line and include rectifiers, small signal diodes, protection diodes, thyristors/SCRs and power modules.
  https://www.sec.gov/Archives/edgar/data/103730/000010373026000019/form10k.htm
- WOLFSPEED, INC. (WOLF) 6 hits, 10-K filed 2026-08-20 [makes it]
  Checked: SiC power modules and devices
  > Power Devices Our power device products consist of silicon carbide Schottky diodes, metal oxide semiconductor field effect transistors ("MOSFETs") and power modules.
  https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm
- POWER INTEGRATIONS INC (POWI) 5 hits, 10-K filed 2026-02-06 [only mentions it]
  > Our motor-driver ICs compete with power modules from such companies as ON Semiconductor, Infineon, STMicroelectronics, Mitsubishi and Sanken as well as discrete designs from a wide range of other suppliers.
  https://www.sec.gov/Archives/edgar/data/833640/000083364026000037/powi-20251231x10k.htm
- Ads-Tec Energy Public Ltd Co (ADSE, ADSEW (warrant)) 4 hits, 20-F filed 2025-05-12 [buys it]
  > Raw Materials and Suppliers ADSE sources primarily in European Union and Asia a number of key raw materials, parts and supplies for the assembly of its products including but not limited to semiconductors, power modules, battery cells, HVAC components, mechanical systems, electrical components, and electronic components, such as conductors, switches, fuses and DC-meters.
  https://www.sec.gov/Archives/edgar/data/1879248/000121390025041631/ea0239649-20f_adstec.htm

Buyers (they say they purchase it): Ideal Power Inc. (IPWR); Enphase Energy, Inc. (ENPH); Venus Concept Inc. (reporting: terminated 2026-02-09 (15-12G 0001140361-26-004292); equity: delisted 2026-01-30 (25 0001140361-26-002892); former ticker VERO); GPODS, INC. (GPOD); ON SEMICONDUCTOR CORP (ON)

## Low-voltage circuit breakers and tap-off switches

Every PDU, RPP and busway tap box needs breakers; makers include Eaton, Schneider, ABB, Siemens, Littelfuse (fuses/protection).

- Eaton Corp plc (ETN) 4 hits, 10-K filed 2025-02-27 [makes it]
  Checked: low-voltage circuit breakers (via 50% stake in Huineng breaker business, China)
  > Acquisition of a 50 % stake in Jiangsu Huineng Electric Co., Ltd’s circuit breaker business On July 1, 2022, Eaton acquired a 50 % stake in Jiangsu Huineng Electric Co., Ltd’s circuit breaker business, which manufactures and markets low-voltage circuit breakers in China.
  https://www.sec.gov/Archives/edgar/data/1551182/000155118225000006/etn-20241231.htm

## UPS batteries (lithium-ion and VRLA)

Energy store for UPS; EnerSys, CBAK Energy (CBAT) and Asian cell makers.

- UNITED MICROELECTRONICS CORP (UMC) 6 hits, 20-F filed 2026-04-30 [buys it]
  > • Enhanced power distribution system’s reliability and early abnormality detection, such as gradually replace existing lead-acid UPS batteries with lithium-iron, install real-time leak current measurement of cable shielding conductors’ grounding system of HV distribution system, enlarge diesel generators installation rate to increase emergency power percentage and maintain diesel oil in a safety level, etc.
  https://www.sec.gov/Archives/edgar/data/1033767/000119312526193757/d91630d20f.htm
- CORPORACION AMERICA AIRPORTS S.A. (CAAP) 2 hits, 20-F filed 2025-03-27 [buys it]
  > In 2022, we spent U.S.$159 thousand on capital expenditures at the Natal Airport, primarily to purchase generators, UPS batteries and protective suits, for other general airport maintenance and operation matters.
  https://www.sec.gov/Archives/edgar/data/1717393/000141057825000513/caap-20241231x20f.htm

## Sheet-metal enclosures, laser cutting and busbar bending/plating equipment

Expansion needs laser/punch presses, busbar bending and silver/tin plating lines and high-current test labs; makers not verified (Trumpf, Amada hypothesis).

- Ultra Clean Holdings, Inc. (UCTT) 6 hits, 10-K filed 2026-02-23 [buys it]
  https://www.sec.gov/Archives/edgar/data/1275014/000162828026010744/uctt-20251226.htm

## Pressboard and board-forming machines (multi-cylinder formers, hot presses, calendars)

Needed to add board capacity (vendor names from general knowledge, hypothesis).

No suppliers found.


## Plate cutting, bending and robotic welding lines; shot blasting and paint lines; stress-relief furnaces

Needed to add tank/radiator capacity (Atlanta Electricals cites robotics).

No suppliers found.


## Planar-flow melt-spinning casting lines

Casting capacity is the choke point; the node exists in the cooling chain.

- USA Rare Earth, Inc. (USAR) 1 hits, 10-K filed 2026-03-30 [buys it]
  > This includes molten salt electrolysis cells and metallothermic reduction furnaces for converting REE oxides/fluorides into high-purity metals; vacuum induction melting systems for producing custom alloy compositions to precise customer specifications; strip-casting lines that produce thin alloy flakes with optimized grain-boundary microstructure for subsequent hydrogen decrepitation and jet milling in sintered magnet production; and a full analytical laboratory with inductively coupled plasma spectrometry, X-ray fluorescence, and other characterization instruments to ensure product consistenc...
  https://www.sec.gov/Archives/edgar/data/1970622/000197062226000021/usar-20251231.htm

## Magnetic-field annealing furnaces for amorphous cores

Cores need field annealing after winding.

No suppliers found.


## HTV/LSR silicone rubber for insulator sheds

Composite housing sheds; makers include Wacker, Dow, Shin-Etsu (hypothesis).

No suppliers found.


## Glass-fibre epoxy hollow tubes

Structural core of composite housings.

No suppliers found.


## High-voltage capacitors, resistors and measuring dividers for impulse generators

No suppliers found.


## Continuous copper rod casting and rolling lines (Southwire SCR, Contirod type)

No suppliers found.


## Naphthenic base oil (special crude and hydrotreating)

Feed for mineral transformer oil

- HF Sinclair Corp (DINO) 26 hits, 10-Q filed 2026-10-28 [unclear]
  > “ Base oil ” is a lubricant grade oil initially produced from refining crude oil or through chemical synthesis that is used in producing lubricant products such as lubricating greases, motor oil and metal processing fluids.
  https://www.sec.gov/Archives/edgar/data/1915657/000191565726000074/dino-20260930.htm
- CLEAN HARBORS INC (CLH) 6 hits, 10-K filed 2026-02-18 [unclear]
  > At these facilities, we manufacture base oil and vacuum gas oil, or VGO, and also formulate and package high quality lubricants which are returned to the marketplace to provide our customers with sustainable solutions to meet their oil and lubricant demands.
  https://www.sec.gov/Archives/edgar/data/822818/000082281826000009/clh-20251231.htm
- Calumet, Inc. /DE (CLMT) 6 hits, 10-Q filed 2026-11-06 [unclear]
  > With a significant portion of global Group III base oils supply trapped within the Persian gulf or having been removed from the market, we are experiencing increased demand as consumers substitute into Group I and Group II base oils where possible.
  https://www.sec.gov/Archives/edgar/data/2013745/000201374526000036/clmt-20260930.htm
- Cosan S.A. (CSANY (type unknown); reporting: current (20-F 2026-04-10, 0001554855-26-000590); equity: US ADS delisted 2026-09-08 (25 0000950103-26-013642); former ticker CSAN; home-exchange listing not checked) 6 hits, 20-F filed 2026-04-10 [buys it]
  > ...illion liters) 2.6 3.2 3.1 Volume of fuel sold (in million liters) 35,259.0 34,567.0 35,295.4 Volume loaded (Rumo) (in million tons) — — — Transported volume (Rumo) (in million RTK) 84,198.0 79,847.0 77,258.4 Natural gas (Compass) (in million m³) 5,277.3 5,104.0 4,926.7 Volume of finished goods and base oil sold (in million liters) 596.7 644.0 665.5 ( 1 ) Net Debt consists of current and non-current debt (including preferred shareholders payable in subsidiaries), net of cash and cash equivalents, current and non-current marketable securities and derivatives on debt recorded in our consolidated...
  https://www.sec.gov/Archives/edgar/data/1430162/000155485526000590/csan-20251231.htm
- [note kept private]
  > In addition to making premium lubricants for conventional vehicles, we also make Shell E-Fluids from base oils made from natural gas at the Pearl gas-to-liquids (GTL) plant in Qatar.
  https://www.sec.gov/Archives/edgar/data/1306965/000162828026017024/shel-20251231.htm
- NEWMARKET CORP (NEU) 5 hits, 10-K filed 2026-02-12 [buys it]
  > Engine oil additives are typically sold to lubricant manufacturers who combine them with a base oil fluid to meet internal, industry, and OEM specifications.
  https://www.sec.gov/Archives/edgar/data/1282637/000128263726000005/neu-20251231.htm
- Celanese Corp (CE) 4 hits, 10-K filed 2025-02-21 [only mentions it]
  > • HMD • Adipic acid • Formaldehyde • DMT • BDO • Ethylene • Fiberglass • Polypropylene • Acetic anhydride • Propylene • Ethylene propylene diene monomer • Base Oil • PA6 • PA66 • Para-dichlorobenzene • Diketene • TPEE • PTMEG • Flame Retardants • DDDA • PTA • Methyl acrylate • Precious metals • PET • Overview Our Engineered Materials segment includes our engineered materials business and certain strategic affiliates.
  https://www.sec.gov/Archives/edgar/data/1306830/000130683025000027/ce-20241231.htm
- EQUINOR ASA (EQNR, STOHF (type unknown)) 4 hits, 20-F filed 2026-03-19 [only mentions it]
  > The following highlights selected cases from 2025 that demonstrate how we managed these impacts 2025 case Overview Outcomes Repurposing drilling chemicals For oil-based drilling fluids we facilitate the reuse of the base oil and upcycle the remaining materials—primarily consisting of drill cuttings— into ingredients for our cement chemicals.
  https://www.sec.gov/Archives/edgar/data/1140625/000114062526000013/exhibit154equinor2025ann.htm
- Vertex Energy Inc. (reporting: terminated 2025-02-03 (15-12G 0001999371-25-001104); equity: delisted 2025-01-29 (25-NSE 0001354457-25-000050); former ticker VTNR) 4 hits, 10-Q filed 2024-08-08 [only mentions it]
  > • “Base oil” is a lubricant grade oil initially produced from refining crude oil or through chemical synthesis used in manufacturing lubricant products such as lubricating greases, motor oil, and metal processing fluids.
  https://www.sec.gov/Archives/edgar/data/890447/000162828024035766/vtnr-20240630.htm
- BP PLC (BP, BPAQF (type unknown), BPPFF (type unknown)) 3 hits, 20-F filed 2025-03-06 [only mentions it]
  > ...activity; the timing and volume of refinery additions and outages; the timing of bringing new fields onstream; the timing, quantum and nature of certain acquisitions and divestments; future levels of industry product supply, demand and pricing, including supply growth in North America and continued base oil and additive supply shortages; OPEC+ quota restrictions; PSA and TSC effects; operational and safety problems; potential lapses in product quality; economic and financial market conditions generally or in various countries and regions; political stability and economic growth in relevant are...
  https://www.sec.gov/Archives/edgar/data/313807/000031380725000007/bp-20241231.htm
- Phillips 66 (PSX) 3 hits, 10-K filed 2026-02-20 [unclear]
  > In addition, this segment includes the manufacturing and marketing of base oils and lubricants.
  https://www.sec.gov/Archives/edgar/data/1534701/000153470126000006/psx-20251231.htm
- ULTRAPAR HOLDINGS INC (UGP) 3 hits, 20-F filed 2026-04-29 [buys it]
  > It sources its raw materials (mainly base oils) from local refineries and imports to produce lubricants.
  https://www.sec.gov/Archives/edgar/data/1094972/000155485526000796/ugp-20251231.htm
- CHEVRON CORP (CVX) 2 hits, 10-K filed 2026-02-24 [unclear]
  > The company markets base oil globally under the Chevron and Nexbase brands and markets lubricant and coolant products under the Chevr on, Texaco and Caltex brands.
  https://www.sec.gov/Archives/edgar/data/93410/000009341026000078/cvx-20251231.htm
- Calumet Specialty Products Partners, L.P. (reporting: terminated 2024-08-01 (15-12G 0001193125-24-191642); equity: delisted 2024-07-10 (8-K 0001193125-24-177303); former ticker CLMT; now CIK 2013745, CLMT (verified: successor issuer: 8-K12B 0001193125-24-177313 (2024-07-10); equity: CLMT typed common on the cover page of 10-Q 0002013745-26-000036)) 2 hits, 10-K filed 2024-02-29 [makes it]
  Checked: specialty lubricating oils incl. base oils and transformer oils (naphthenic specialty refining)
  > ...eral oils, compressor lubricants and natural petroleum sulfonates Cotton Valley Louisiana 1995 4,743 Specialty solvents used principally in the manufacture of paints, cleaners, automotive products and drilling fluids Princeton Louisiana 1990 4,896 Specialty lubricating oils, including process oils, base oils, transformer oils, refrigeration oils, and asphalt Shreveport Louisiana 2001 42,400 Specialty lubricating oils and waxes, gasoline, diesel, jet fuel and asphalt Montana Refining Montana 2012 13,399 Specialty asphalt, gasoline, diesel, and jet fuel Montana Renewables Montana 2021 6,188 Rene...
  https://www.sec.gov/Archives/edgar/data/1340122/000134012224000015/clmt-20231231x10k.htm

Buyers (they say they purchase it): NORTHERN STATES POWER CO /WI/ (reporting: current (10-Q 2026-10-29, 0000072909-26-000013); equity: not listed (no ticker in SEC company_tickers_exchange.json)); PUBLIC SERVICE CO OF COLORADO (reporting: current (10-Q 2026-10-29, 0000081018-26-000012); equity: not listed (no ticker in SEC company_tickers_exchange.json)); SOUTHWESTERN PUBLIC SERVICE CO (reporting: current (10-Q 2026-10-29, 0000092521-26-000012); equity: not listed (no ticker in SEC company_tickers_exchange.json)); XCEL ENERGY INC (XEL, XELLL (type unknown)); NORTHERN STATES POWER CO (reporting: current (10-Q 2026-10-29, 0001123852-26-000013); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 25-NSE 0000876661-07-000670 (2007-08-07; a class removed from an exchange), 8-A12B 0000950134-02-008347 (2002-07-10; a class registered for an exchange listing)); Delixy Holdings Ltd (DLXY); VALVOLINE INC (VVV)

## Hydrotreating/hydrofinishing refinery units

Needed to expand naphthenic oil output

- HF Sinclair Corp (DINO) 20 hits, 10-K filed 2026-02-27 [buys it]
  > This includes replacement of, or rebuilding, refinery units and components that extend their useful lives.
  https://www.sec.gov/Archives/edgar/data/1915657/000191565726000016/dino-20251231.htm
- CVR ENERGY INC (CVI) 3 hits, 10-K filed 2026-02-18 [buys it]
  > Major planned turnaround activities for the Petroleum Segment vary in frequency dependent on refinery units, but generally occur every four to five years , with minor turnaround activities occurring more frequently, while the frequency of turnarounds in the Nitrogen Fertilizer Segment is generally every three years .
  https://www.sec.gov/Archives/edgar/data/1376139/000137613926000014/cvi-20251231.htm
- PBF Energy Inc. (PBF) 3 hits, 10-K filed 2026-02-12 [buys it]
  > Delaware City Refinery Units Nameplate Capacity Crude Distillation Unit 180,000 Vacuum Distillation Unit 105,000 Fluid Catalytic Cracking Unit 82,000 Hydrotreating Units 180,000 Hydrocracking Unit 24,000 Catalytic Reforming Unit 43,000 Benzene / Toluene Extraction Unit 15,000 Butane Isomerization Unit 6,000 Alkylation Unit 12,500 Polymerization Unit 16,000 Fluid Coking Unit 54,500 Paulsboro Refinery Units Nameplate Capacity Crude Distillation Units 155,000 Vacuum Distillation Units 86,000 Fluid Catalytic Cracking Unit Idled Hydrotreating Units 102,000 Catalytic Reforming Unit 29,000 Alkylation...
  https://www.sec.gov/Archives/edgar/data/1534504/000153450426000010/pbf-20251231.htm
- PBF Holding Co LLC (reporting: current (10-Q 2026-11-03, 0001566011-26-000012); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001140361-22-043682 (2022-11-30; item 2.01), 8-K 0001534504-20-000023 (2020-02-06; item 2.01), 8-K 0001534504-19-000024 (2019-06-04; item 2.01)) 3 hits, 10-K filed 2026-02-23 [buys it]
  > Delaware City Refinery Units Nameplate Capacity Crude Distillation Unit 180,000 Vacuum Distillation Unit 105,000 Fluid Catalytic Cracking Unit 82,000 Hydrotreating Units 180,000 Hydrocracking Unit 24,000 Catalytic Reforming Unit 43,000 Benzene / Toluene Extraction Unit 15,000 Butane Isomerization Unit 6,000 Alkylation Unit 12,500 Polymerization Unit 16,000 Fluid Coking Unit 54,500 12 Paulsboro Refinery Units Nameplate Capacity Crude Distillation Units 155,000 Vacuum Distillation Units 86,000 Fluid Catalytic Cracking Unit Idled Hydrotreating Units 102,000 Catalytic Reforming Unit 29,000 Alkylat...
  https://www.sec.gov/Archives/edgar/data/1566011/000156601126000003/pbfh-20251231.htm
- ICAHN ENTERPRISES L.P. (IEP) 2 hits, 10-K filed 2026-02-26 [buys it]
  > Major planned turnaround activities for the petroleum business vary in frequency dependent on refinery units, but generally occur every four to five years, with minor turnaround activities occurring more frequently, while the frequency of turnarounds in the Nitrogen Fertilizer business is generally every three years.
  https://www.sec.gov/Archives/edgar/data/813762/000110465926019821/tmb-20251231x10k.htm
- TotalEnergies SE (TTE) 2 hits, 20-F filed 2025-03-31 [only mentions it]
  > Last, decommissioned facilities operated by the Company (i.e., chemical plants, service stations, mud pits or lagoons resulting from hydrocarbon extraction operations, wasteland on the site of decommissioned refinery units, etc.) impact the landscape and may, despite all the precautions taken, be sources of chronic or accidental pollution.
  https://www.sec.gov/Archives/edgar/data/879764/000110465925029751/tot-20241231xex15d1.htm
- Vertex Energy Inc. (reporting: terminated 2025-02-03 (15-12G 0001999371-25-001104); equity: delisted 2025-01-29 (25-NSE 0001354457-25-000050); former ticker VTNR) 2 hits, 10-K filed 2024-03-07 [buys it]
  > Planned turnaround activities vary in frequency dependent on refinery units, and follow the deferral method of accounting.
  https://www.sec.gov/Archives/edgar/data/890447/000162828024009495/vtnr-20231231.htm

## Glass-fibre epoxy hard-fabric laminate tubes and boards

Material of insulating cylinders

No suppliers found.


## Copper-tungsten and silver-plated copper contact stock

Arcing contact material

- CPS TECHNOLOGIES CORP/DE/ (CPSH) 10 hits, 10-Q filed 2026-11-10 [only mentions it]
  > These housings and packages may include MMC components; they may include components made of more traditional materials such as aluminum, copper-tungsten, and others.
  https://www.sec.gov/Archives/edgar/data/814676/000143774926036016/cpsh20260926_10q.htm

Buyers (they say they purchase it): Desert Hawk Gold Corp. (reporting: terminated 2025-01-03 (15-15D 0001213900-25-000640); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001213900-19-004056 (2019-03-13; item 2.01)); Guardian Metal Resources PLC (GMTL); Mako Mining Corp. (MAKO)

## High-voltage impulse and AC dielectric test sources

Needed for dielectric type tests

No suppliers found.


## Thin austenitic stainless strip/foil (304/316L, 0.1-0.2 mm)

Raw material for the discs or tube.

No suppliers found.


## Edge-welding (plasma/laser/TIG) and hydroforming machines for bellows

Needed to add bellows capacity.

- BROADWIND, INC. (BWEN) 3 hits, 10-K filed 2026-03-11 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1120370/000143774926007742/bwen20251231_10k.htm

## High-vacuum pumps (turbo, dry and diffusion) and helium leak detectors

Every furnace and leak-test station needs them.

- AGILENT TECHNOLOGIES, INC. (A) 3 hits, 10-K filed 2025-12-22 [makes it]
  Checked: high-vacuum pumps (diffusion, turbo molecular, ion getter) and helium leak detectors
  https://www.sec.gov/Archives/edgar/data/1090872/000109087225000087/a-20251031.htm

## Graphite and molybdenum hot-zone insulation and heating elements

They are consumable parts of a vacuum furnace.

- CLEVELAND-CLIFFS INC. (CLF) 24 hits, 10-Q filed 2026-10-20 [buys it]
  > ...yalty disputes, or suits involving legacy operations and other matters; • supply chain disruptions or changes in the cost, quality or availability of energy sources, including electricity, natural gas and diesel fuel, water, critical raw materials and supplies, including iron ore, industrial gases, graphite electrodes, scrap metal, chrome, zinc, other alloys, coke and metallurgical coal, and critical manufacturing equipment and spare parts, including as a result of geopolitical conflicts; • problems or disruptions associated with transporting products to our customers, moving manufacturing inp...
  https://www.sec.gov/Archives/edgar/data/764065/000076406526000115/clf-20260930.htm
- GRAFTECH INTERNATIONAL LTD (EAF) 15 hits, 10-Q filed 2026-10-23 [only mentions it]
  > ...AdditionalPaidInCapitalMember 2025-07-01 2025-09-30 0000931148 us-gaap:CommonStockMember 2025-09-30 0000931148 us-gaap:AdditionalPaidInCapitalMember 2025-09-30 0000931148 us-gaap:AccumulatedOtherComprehensiveIncomeMember 2025-09-30 0000931148 us-gaap:RetainedEarningsMember 2025-09-30 0000931148 gti:GraphiteElectrodesMember 2026-07-01 2026-09-30 0000931148 gti:GraphiteElectrodesMember 2025-07-01 2025-09-30 0000931148 gti:GraphiteElectrodesMember 2026-01-01 2026-09-30 0000931148 gti:GraphiteElectrodesMember 2025-01-01 2025-09-30 0000931148 gti:ByProductsAndOtherMember 2026-07-01 2026-09-30 00009...
  https://www.sec.gov/Archives/edgar/data/931148/000093114826000087/gti-20260930.htm
- NATIONAL STEEL CO (SID) 8 hits, 20-F filed 2026-04-30 [buys it]
  > Graphite Electrodes In the smelting shop, which is an electric arc furnace, we use graphite electrodes with a diameter of 750mm.
  https://www.sec.gov/Archives/edgar/data/1049659/000129281426002714/sidform20f_2025.htm
- COMMERCIAL METALS Co (CMC) 6 hits, 10-K filed 2026-10-16 [buys it]
  > We depend on ferrous scrap, the primary raw material used by our steel mills, and other inputs such as graphite electrodes and alloys for our steel mill operations.
  https://www.sec.gov/Archives/edgar/data/22444/000002244426000065/cmc-20260831.htm
- ENTEGRIS INC (ENTG) 6 hits, 10-K filed 2026-02-11 [unclear]
  > AMM includes our POCO® premium graphite products for precision consumable electrodes for electrical discharge machining, hot glass contact materials for glass product manufacturing and forming and other consumable products for various industrial applications, including aerospace, optical, medical devices, air bearings and printing.
  https://www.sec.gov/Archives/edgar/data/1101302/000110130226000012/entg-20251231.htm
- Enpro Inc. (NPO) 6 hits, 10-K filed 2026-02-19 [buys it]
  > Our Sealing Technologies segment uses PTFE, aramid fibers, specialty elastomers, elastomeric compounds, graphite and carbon, common, exotic and precious metals, cold-rolled steel, leather, aluminum die castings, powdered metal components, electronic assemblies, various fibers, resins, chemicals and powders.
  https://www.sec.gov/Archives/edgar/data/1164863/000162828026009798/npo-20251231.htm

Buyers (they say they purchase it): BIOGEN INC. (BIIB); FORD MOTOR CO (F, F-PB (debt), F-PC (debt), F-PD (debt)); Greenwave Technology Solutions, Inc. (GWAV); Lucent, Inc. (LUCN (type unknown); reporting: terminated 2025-06-20 (15-12G 0001139020-25-000178); equity security unresolved); QuantumScape Corp (QS); Wheaton Precious Metals Corp. (WPM); AMERICAN BATTERY TECHNOLOGY Co (ABAT); Ace Green Recycling, Inc. (AGXIW (type unknown); reporting: terminated 2026-12-09 (15-15D 0001753926-26-002362); equity security unresolved)

## Anhydride hardeners and silica/alumina fillers

Needed for the three-part system

No suppliers found.


## Coil winding machines and VPD/vacuum drying autoclaves

Needed to add drying and winding lines; builders not identified in this pass.

No suppliers found.


Buyers (they say they purchase it): ICL Group Ltd. (ICL)

## Impulse generators and HV test equipment

Marx impulse generators and measuring systems for test halls; makers (e.g. Haefely, Hubbell/Hipotronics) from hypothesis only.

- AMKOR TECHNOLOGY, INC. (AMKR) 18 hits, 10-Q filed 2026-10-27 [buys it]
  > Our spending was primarily focused on investments in advanced packaging and test equipment and the Arizona Facility.
  https://www.sec.gov/Archives/edgar/data/1047127/000104712726000052/amkr-20260930.htm
- VICOR CORP (VICR) 15 hits, 10-Q filed 2026-10-26 [buys it]
  > We also serve applications in aerospace and aviation, defense electronics, satellites, factory automation, instrumentation, test equipment, transportation, telecommunications and networking infrastructure, and vehicles (notably in the autonomous driving, electric vehicle, and hybrid vehicle niches of the vehicle segment).
  https://www.sec.gov/Archives/edgar/data/751978/000119312526431231/vicr-20260930.htm

Buyers (they say they purchase it): CALIX, INC (CALX); Ballard Power Systems Inc. (BLDP); Distribution Solutions Group, Inc. (DSGR (common; delisted); reporting: terminated 2026-12-11 (15-12G 0001193125-26-494283); equity: delisted 2026-12-01 (25-NSE 0001354457-26-001120); former ticker DSGR); CCO HOLDINGS LLC (reporting: current (10-Q 2026-11-06, 0001271833-26-000018); equity: delisted 2009-03-31 (8-K 0001091667-09-000055)); CHARTER COMMUNICATIONS, INC. /MO/ (CHTR, CHTRP (preferred)); CHIPMOS TECHNOLOGIES INC (IMOS); COGNEX CORP (CGNX); MKS INSTRUMENTS INC (MKSI)

## Precision cutting knives, servo drives and stacking robots/controls

Components of the machines; makers unknown

No suppliers found.


Buyers (they say they purchase it): MSC INDUSTRIAL DIRECT CO INC (MSM)

## Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements

Needed to build any vacuum furnace

No suppliers found.


Buyers (they say they purchase it): SK TELECOM CO LTD (SKM)

## High-capacity vacuum pump trains

Needed for vacuum level

No suppliers found.


## Work rolls and backing rolls (tungsten carbide or forged alloy) for 20-high mills

Thin hard strip wears the small work rolls fast, so roll supply matters for output.

- Novelis Inc. (reporting: current (10-Q 2026-11-05, 0001304280-26-000042); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001193125-24-234460 (2024-10-08; a registration statement withdrawn), 8-A12B 0001193125-24-154119 (2024-06-04; a class registered for an exchange listing), 8-K 0001304280-22-000057 (2022-09-06; item 2.01)) 6 hits, 10-K filed 2026-05-19 [buys it]
  > Supporting machinery and equipment, including automation and work rolls, have useful lives of 2 to 15 years.
  https://www.sec.gov/Archives/edgar/data/1304280/000130428026000019/nvl-20260331.htm

Buyers (they say they purchase it): AMPCO PITTSBURGH CORP (AP)

## Automation, gauge and shape control systems

Needed for 0.18-0.35 mm accuracy; supplied mostly by the mill builders themselves.

- KADANT INC (KAI) 21 hits, 10-Q filed 2026-11-10 [only mentions it]
  > Parts and consumables bookings increased 21% in 2026 compared to 2025 and represented 72% of consolidated bookings, driven by demand in the core end markets we serve, as well as more recent demand supporting the defense industry and factory modernization and automation.
  https://www.sec.gov/Archives/edgar/data/886346/000088634626000064/kai-20261003.htm
- TELEDYNE TECHNOLOGIES INC (TDY) 19 hits, 10-Q filed 2026-10-23 [only mentions it]
  > These markets include aerospace and defense, factory automation, air and water quality environmental monitoring, electronics design and development, oceanographic research, deepwater oil and gas exploration and production, medical imaging, and pharmaceutical research.
  https://www.sec.gov/Archives/edgar/data/1094285/000109428526000059/tdy-20260927.htm
- LEGGETT & PLATT INC (reporting: terminated 2026-09-08 (15-12G 0001193125-26-384400); equity: delisted 2026-08-27 (25-NSE 0000876661-26-000712); former ticker LEG) 18 hits, 10-Q filed 2026-08-06 [buys it]
  > When we do compete on cost, we typically remain price competitive in most of our business units, even versus many foreign manufacturers, as a result of our efficient operations, automation, vertical integration in steel rod and wire, logistics and distribution efficiencies, and large-scale purchasing of raw materials and commodities.
  https://www.sec.gov/Archives/edgar/data/58492/000005849226000430/leg-20260630.htm
- LEAR CORP (LEA) 15 hits, 10-Q filed 2026-10-30 [buys it]
  > We continue to build on our reputation for operational excellence through organic and inorganic investments in automation and other advanced manufacturing technologies and the digital transformation of both our operations and administrative functions.
  https://www.sec.gov/Archives/edgar/data/842162/000084216226000092/lear-20261003.htm

Buyers (they say they purchase it): Alarm.com Holdings, Inc. (ALRM); CORPAY, INC. (CPAY); HUBSPOT INC (HUBS); TRANSACT TECHNOLOGIES INC (TACT); Quad/Graphics, Inc. (QUAD); CEMTREX INC (CETX, CETXP (type unknown)); ROKU, INC (reporting: terminated 2026-11-16 (15-12G 0001193125-26-463450); equity: delisted 2026-11-06 (25-NSE 0001354457-26-001058); former ticker ROKU); INTUIT INC. (INTU)

## Heavy steel castings and forgings for mill housings

One-piece housings of 20-high mills need heavy forging or casting capacity, which overlaps with the gas turbine chain.

- ArcelorMittal (MT, AMSYF (type unknown), ARCXF (type unknown)) 6 hits, 20-F filed 2026-03-06 [only mentions it]
  > DHS Group DHS - Dillinger Hütte Saarstahl AG (“DHS Group”), incorporated and located in Germany, is a leading producer of heavy steel plates, cast slag pots and semi-finished products, such as pressings, pressure vessel heads and shell sections in Europe.
  https://www.sec.gov/Archives/edgar/data/1243429/000124342926000020/mt-20251231.htm

## High-temperature slab reheat furnaces (induction or gas, >1,300 C)

Needed to dissolve inhibitors

- CLEVELAND-CLIFFS INC. (CLF) 8 hits, 10-K filed 2025-02-25 [buys it]
  https://www.sec.gov/Archives/edgar/data/764065/000076406525000058/clf-20241231.htm

## Slab casters and hot strip mills

- Vale S.A. (VALE) 2 hits, 20-F filed 2024-04-19 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/917851/000129281424001463/valeform20f_2023.htm

## Nickel electroless and electrolytic plating chemicals

- Element Solutions Inc (ESI) 6 hits, 10-K filed 2026-02-18 [makes it]
  Checked: electroless nickel plating chemistry
  > Products A selection of Specialties' product offerings is presented below: Industrial Solutions Electroless Nickel Electroless nickel is applied to a variety of metal and plastic surfaces to enhance corrosion resistance, wear resistance, solderability and to repair worn or over-machined surfaces in a variety of applications.
  https://www.sec.gov/Archives/edgar/data/1590714/000159071426000018/esi-20251231.htm

## Industrial vacuum pump systems for impregnation chambers

Every impregnation chamber needs vacuum pumping.

- Ingersoll Rand Inc. (IR) 4 hits, 10-K filed 2026-02-17 [makes it]
  Checked: industrial vacuum pumps
  > Vacuum Products Industrial vacuum products are integral to manufacturing processes in applications for packaging, pneumatic conveying, drying, holding / lifting, distillation, evacuation, forming / pressing, removal and coating.
  https://www.sec.gov/Archives/edgar/data/1699150/000162828026008617/iri-20251231.htm

## Yankee dryer cylinders and creping doctors

Core hardware for creping

No suppliers found.


Buyers (they say they purchase it): KIMBERLY CLARK CORP (KMB)

## Fine anatase titanium dioxide

Main additive named in separator patents.

- Tronox Holdings plc (TROX) 24 hits, 10-Q filed 2026-11-05 [unclear]
  > ...NDENSED CONSOLIDATED FINANCIAL STATEMENTS (Unaudited) (Millions of U.S. dollars, except share, per share and metric tons data or unless otherwise noted) 1. The Company Tronox Holdings plc (referred to herein as "Tronox", the "Company", "we", "us", or "our") operates titanium-bearing mineral sand mines and beneficiation operations in Australia and South Africa to produce feedstock materials that can be processed into TiO 2 for pigment, high purity titanium chemicals, including titanium tetrachloride, and Ultrafine© titanium dioxide used in certain specialty applications............................
  https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm
- Quanex Building Products CORP (NX) 20 hits, 10-Q filed 2026-09-04 [buys it]
  > Several commodities in our business are subject to pricing fluctuations, including polyvinyl resin (PVC), titanium dioxide (TiO2), petroleum products, stainless steel, zinc, aluminum and wood.
  https://www.sec.gov/Archives/edgar/data/1423221/000142322126000048/nx-20260731.htm
- Chemours Co (CC) 15 hits, 10-Q filed 2026-11-05 [unclear]
  > The Company’s principal products include refrigerants, titanium dioxide (“TiO 2 ”) pigment and industrial fluoropolymer resins.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- NL INDUSTRIES INC (NL) 12 hits, 10-Q filed 2026-11-05 [only mentions it]
  > Kronos is a leading global producer and marketer of value-added titanium dioxide pigments (“TiO 2 ”).
  https://www.sec.gov/Archives/edgar/data/72162/000110465926123356/nl-20260930x10q.htm
- VALHI INC /DE/ (VHI) 12 hits, 10-Q filed 2026-11-05 [unclear]
  > Kronos is a leading global producer and marketer of value-added titanium dioxide pigments (“TiO 2 ”).
  https://www.sec.gov/Archives/edgar/data/59255/000110465926123367/vhl-20260930x10q.htm
- ENERGY FUELS INC (UUUU) 11 hits, 10-Q filed 2026-05-06 [only mentions it]
  > 43 Tabl e of Con tent s Heavy Mineral Sands Market General HMS is typically categorized into titanium dioxide-bearing minerals such as ilmenite and rutile (but also including leucoxene and upgraded products such as slag and synthetic rutile), zircon, monazite and xenotime.
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000021/efr-20260331.htm
- Huntsman CORP (HUN) 8 hits, 10-K filed 2026-02-18 [only mentions it]
  > The decrease was primarily due to income recognized during the year ended December 31, 2024 for the resolution of certain matters related to the 2017 separation of our titanium dioxide and performance additives business.
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- MOSAIC CO (MOS) 7 hits, 10-K filed 2026-02-27 [only mentions it]
  > Since 1978, Titanium Dioxide (TiO 2 ) bearing material, mainly in the form of anatase, has been stockpiled, with more than 130,000 tonnes awaiting the implementation of an economical beneficiation method.
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/mos-20251231.htm
- GRAFTECH INTERNATIONAL LTD (EAF) 6 hits, 10-K filed 2026-02-13 [only mentions it]
  > Graphite electrodes are also used in steel refining ladle furnaces and in other processes, such as the production of titanium dioxide, stainless steel, silicon metals and other ferrous and non‑ferrous metals.
  https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm
- Largo Inc. (LGO) 6 hits, 40-F filed 2026-04-01 [only mentions it]
  > ...roducts, ilmenite and TiO 2 ; the timing and amount of estimated future production and sales; costs of future activities and operations; the extent of capital and operating expenditures; eventual production from the ilmenite plant and/or the titanium project; the Company's ability to sell ilmenite, titanium dioxide pigment, V 2 O 5 or other vanadium commodities on a profitable basis; the Company's ability to produce V 2 O 5 , FeV and V 2 O 3 according to customer specifications; expectations regarding the continuity of mineral deposits; future prices of V 2 O 5 , V 2 O 3 , TiO 2 , FeV, and ilm...
  https://www.sec.gov/Archives/edgar/data/1400438/000106299326001778/exhibit99-1.htm
- LyondellBasell Industries N.V. (LYB) 6 hits, 10-K filed 2026-02-20 [buys it]
  > Raw Materials —The principal materials used in the production of our products are polypropylene, polyethylene, polystyrene, nylon and titanium dioxide.
  https://www.sec.gov/Archives/edgar/data/1489393/000148939326000012/lyb-20251231.htm
- SOLESENCE, INC. (SLSN) 6 hits, 10-K filed 2026-03-31 [unclear]
  > We continue to manufacture and supply hundreds of metric tons of surface engineered zinc oxide and titanium dioxide ingredients to our customers annually, and these are used by major global consumer products companies for sunscreens and skin health-focused personal care products.
  https://www.sec.gov/Archives/edgar/data/883107/000199937126007345/slsn-10k_123125.htm

Buyers (they say they purchase it): SolarWindow Technologies, Inc. (WNDW); CUTERA INC (reporting: terminated 2025-03-31 (15-12G 0001628280-25-015611); equity: delisted 2025-07-16 (25-NSE 0001354457-25-000682); former ticker CUTR); Chilwa Minerals Ltd (CHWM); First Phosphate Corp. (PHOS (type unknown), FRSPF (type unknown); reporting: terminated 2025-04-30 (15F-12G 0001753926-25-000715); equity security unresolved); Haleon plc (HLN, HLNCF (type unknown))

## Rare-earth oxides (Ce, La, Y)

Rare-earth additive named in patents.

- MP Materials Corp. / DE (MP) 18 hits, 10-Q filed 2026-11-06 [makes it]
  Checked: refined rare earth oxides
  https://www.sec.gov/Archives/edgar/data/1801368/000180136826000057/mp-20260930.htm
- ENERGY FUELS INC (UUUU) 11 hits, 10-Q filed 2026-05-06 [makes it]
  Checked: separated rare earth oxides (NdPr, Dy pilot)
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000021/efr-20260331.htm
- Tronox Holdings plc (TROX) 8 hits, 10-Q filed 2026-11-05 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm
- Critical Metals Corp. (CRML, CRMLW (warrant), CRTMF (type unknown)) 5 hits, 20-F filed 2026-09-25 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1951089/000121390026103607/ea0302128-20f_critical.htm
- Chemours Co (CC) 4 hits, 10-K filed 2026-02-24 [supplies inputs or tools]
  Checked: monazite feed for rare earth oxide extraction
  https://www.sec.gov/Archives/edgar/data/1627223/000119312526065201/cc-20251231.htm
- USA Rare Earth, Inc. (USAR) 4 hits, 10-Q filed 2026-05-14 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1970622/000197062226000038/usar-20260331.htm
- NIOCORP DEVELOPMENTS LTD (NB, NIOBW (type unknown)) 3 hits, 10-K filed 2026-09-25 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1512228/000119312526402806/nb-20260630.htm
- REALLOYS INC. (ALOY) 3 hits, 10-Q filed 2026-11-13 [buys it]
  https://www.sec.gov/Archives/edgar/data/1567900/000162828026073547/aloy-20260930.htm
- ATLAS CRITICAL MINERALS Corp (ATCX) 1 hits, 20-F filed 2026-02-20 [only mentions it]
  > Surface Sampling We have carried out a soil sampling campaign, with 213 samples collected, and several strong results such as approximately 16,000 ppm of Total Rare-Earth Oxides (“TREO”) and 20% of TiO 2 in our mineral right 831.268/2021.
  https://www.sec.gov/Archives/edgar/data/1684688/000149315226007592/form20-f.htm
- Idaho Strategic Resources, Inc. (IDR) 1 hits, 10-K filed 2024-03-25 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1030192/000165495424003564/njmc_10k.htm
- Mag Magna Corp (MGNC) 1 hits, 10-K filed 2026-10-07 [only mentions it]
  https://www.sec.gov/Archives/edgar/data/1949864/000168316826007689/magmagna_i10k-043026.htm

Buyers (they say they purchase it): Evolution Metals & Technologies Corp. (EMAT); APEX CRITICAL METALS CORP. (APXC, APXCF (type unknown)); Chilwa Minerals Ltd (CHWM); LUXFER HOLDINGS PLC (reporting: terminated 2026-11-30 (15-12G 0002077096-26-000369); equity: delisted 2026-11-19 (25-NSE 0000876661-26-000936); former ticker LXFR); Tactical Resources Corp. (TREO)

## Aluminium and magnesium phosphate coating solutions

Insulating coat base.

No suppliers found.


Buyers (they say they purchase it): CENTURY ALUMINUM CO (CENX); DIAGEO PLC (DEO, DGEAF (type unknown)); Hafnia Ltd (HAFN); AMERICAN BATTERY TECHNOLOGY Co (ABAT); Allied Gold Corp (AAUC); Blue Moon Metals Inc. (BMM); CROWN HOLDINGS, INC. (CCK); Cadeler A/S (reporting: current (20-F 2026-03-24, 0001978867-26-000022); equity security unresolved: equity class delisted 2026-11-05 (25-NSE 0000876661-26-000891); former ticker CDLR; candidate successor CIK 2063345, CDLR (candidate, not verified: successor issuer: 8-K12B 0001104659-26-122941 (2026-11-05); no cover page types CDLR as its equity))

## Colloidal silica sol

Tension coat component. Same product as aero-engines node.

- ECOLAB INC. (ECL) 6 hits, 10-K filed 2026-02-23 [makes it]
  Checked: colloidal silica products
  > REVENUES ​ Revenue Recognition ​ Product and Sold Equipment ​ Product revenue is generated from sales of cleaning, sanitizing, water treatment, process treatment and colloidal silica products.
  https://www.sec.gov/Archives/edgar/data/31462/000110465926018357/ecl-20251231x10k.htm

## Strontium and antimony compounds

Sr and Sb additives.

- UNITED STATES ANTIMONY CORP (UAMY) 4 hits, 10-Q filed 2026-11-12 [makes it]
  Checked: antimony oxide, antimony metal ingots and trisulfide
  > Zeolite has shown a strong ability to selectively remove strontium, cesium, radium, uranium, and various other radioactive isotopes from solution.
  https://www.sec.gov/Archives/edgar/data/101538/000110465926126202/uamy-20260930x10q.htm

Buyers (they say they purchase it): CHIPMOS TECHNOLOGIES INC (IMOS); Lucent, Inc. (LUCN (type unknown); reporting: terminated 2025-06-20 (15-12G 0001139020-25-000178); equity security unresolved); RED METAL RESOURCES, LTD. (reporting: terminated 2026-05-14 (15F-12G 0001062993-26-002596); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-A12G 0001358654-06-000011 (2006-06-15; a class registered under section 12(g)); formerly RMESF (type unknown)); ioneer Ltd (IONR, GSCCF (type unknown)); ALBEMARLE CORP (ALB, ALB-PA (preferred)); ANFIELD ENERGY INC. (AEC); Blue Moon Metals Inc. (BMM); Lithium Argentina AG (LAR)

## Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces

Needed to calcine Mg(OH)2 or MgCO3 to controlled-reactivity MgO. No vendor was named by any source I could read. FLSmidth is already in the engine as a general kiln and mill vendor, but it was not shown to supply this.

- IPERIONX Ltd (IPX) 8 hits, 20-F filed 2026-09-29 [only mentions it]
  > Most global synthetic rutile production relies on the Becher process, which uses coal as a reductant and operates rotary kilns at temperatures above 1,100°C before removing metallic iron through an aerated salt-solution process.
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm
- UNITED STATES LIME & MINERALS INC (USLM) 7 hits, 10-K filed 2024-02-29 [buys it]
  > Clair Lime Company Built 1st Rotary Kiln (KVS) 1971 St.
  https://www.sec.gov/Archives/edgar/data/82020/000155837024002201/uslm-20231231xex96d4.htm

Buyers (they say they purchase it): StandardAero, Inc. (SARO); LOCKHEED MARTIN CORP (LMT); Kimbell Royalty Partners, LP (KRP); New Horizon Aircraft Ltd. (HOVR, HOVRW (warrant)); Frontier Group Holdings, Inc. (ULCC); L3HARRIS TECHNOLOGIES, INC. /DE/ (LHX); Linear Minerals Corp (LINMF); National Energy Services Reunited Corp. (NESR)

## Contamination-free fine mills and air classifiers for MgO

Sets particle-size distribution. Vendors are probably Hosokawa Micron, Netzsch, Sturtevant and Nara (hypothesis, not verified).

No suppliers found.


## High-power fibre-coupled pump diodes (915/976 nm)

Pump diodes supply the optical power for the fibre laser.

No suppliers found.


## Ytterbium-doped double-clad specialty fibre

The gain medium; made by IPG in-house and by others (Nufern/Coherent, Fibercore, YOFC).

No suppliers found.


## Galvanometer scanners, polygon scanners and f-theta lenses

Sweeps the beam across the strip.

No suppliers found.


## Fibre splicers and fibre-draw/preform equipment

Equipment needed to build fibre lasers.

No suppliers found.


## High-alumina and magnesia refractory bricks, castables and ceramic fibre

- [note kept private]
  https://www.sec.gov/Archives/edgar/data/863064/000162828025006642/rio-20241231.htm

## FeCrAl, SiC and MoSi2 heating elements and radiant tubes

No suppliers found.


## Turnkey GOES annealing furnace builders

No suppliers found.


## Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems

Key know-how content of a DCL; suppliers not identified

No suppliers found.


Buyers (they say they purchase it): ACCURAY INC (ARAY); GPODS, INC. (GPOD); Immunome Inc. (IMNM); Research Solutions, Inc. (RSSS); Surrozen, Inc./DE (SRZN); Biomea Fusion, Inc. (BMEA); CEMTREX INC (CETX, CETXP (type unknown)); CytomX Therapeutics, Inc. (CTMX)

## Anhydride hardener (hexahydrophthalic / methyl-hexahydrophthalic anhydride) and accelerator

Cures the epoxy.

No suppliers found.


## Vacuum resin mixing, degassing and impregnation plant

Used by bushing makers, not by the resin producer.

- TPI COMPOSITES, INC (reporting: terminated 2026-03-26 (15-12G 0001193125-26-126250); equity: delisted 2025-09-18 (25-NSE 0001354457-25-000923); former ticker TPICQ) 2 hits, 10-K filed 2026-03-25 [buys it]
  https://www.sec.gov/Archives/edgar/data/1455684/000119312526124194/tpicq-20251231.htm

## Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate)

Phosphate binder gives the film its insulation and tension.

No suppliers found.


Buyers (they say they purchase it): CENTURY ALUMINUM CO (CENX); DIAGEO PLC (DEO, DGEAF (type unknown)); Hafnia Ltd (HAFN); AMERICAN BATTERY TECHNOLOGY Co (ABAT); Allied Gold Corp (AAUC); Blue Moon Metals Inc. (BMM); CROWN HOLDINGS, INC. (CCK); Cadeler A/S (reporting: current (20-F 2026-03-24, 0001978867-26-000022); equity security unresolved: equity class delisted 2026-11-05 (25-NSE 0000876661-26-000891); former ticker CDLR; candidate successor CIK 2063345, CDLR (candidate, not verified: successor issuer: 8-K12B 0001104659-26-122941 (2026-11-05); no cover page types CDLR as its equity))

## Titanium dioxide, fine powder grade

- Tronox Holdings plc (TROX) 24 hits, 10-Q filed 2026-11-05 [makes it]
  Checked: TiO2 pigment and Ultrafine titanium dioxide
  > ...NDENSED CONSOLIDATED FINANCIAL STATEMENTS (Unaudited) (Millions of U.S. dollars, except share, per share and metric tons data or unless otherwise noted) 1. The Company Tronox Holdings plc (referred to herein as "Tronox", the "Company", "we", "us", or "our") operates titanium-bearing mineral sand mines and beneficiation operations in Australia and South Africa to produce feedstock materials that can be processed into TiO 2 for pigment, high purity titanium chemicals, including titanium tetrachloride, and Ultrafine© titanium dioxide used in certain specialty applications............................
  https://www.sec.gov/Archives/edgar/data/1530804/000153080426000018/trox-20260930.htm
- Quanex Building Products CORP (NX) 20 hits, 10-Q filed 2026-09-04 [buys it]
  > Several commodities in our business are subject to pricing fluctuations, including polyvinyl resin (PVC), titanium dioxide (TiO2), petroleum products, stainless steel, zinc, aluminum and wood.
  https://www.sec.gov/Archives/edgar/data/1423221/000142322126000048/nx-20260731.htm
- Chemours Co (CC) 15 hits, 10-Q filed 2026-11-05 [makes it]
  Checked: TiO2 pigment (Ti-Pure)
  > The Company’s principal products include refrigerants, titanium dioxide (“TiO 2 ”) pigment and industrial fluoropolymer resins.
  https://www.sec.gov/Archives/edgar/data/1627223/000162722326000035/cc-20260930.htm
- NL INDUSTRIES INC (NL) 12 hits, 10-Q filed 2026-11-05 [only mentions it]
  > Kronos is a leading global producer and marketer of value-added titanium dioxide pigments (“TiO 2 ”).
  https://www.sec.gov/Archives/edgar/data/72162/000110465926123356/nl-20260930x10q.htm
- VALHI INC /DE/ (VHI) 12 hits, 10-Q filed 2026-11-05 [makes it]
  Checked: TiO2 pigment via its Kronos subsidiary
  > Kronos is a leading global producer and marketer of value-added titanium dioxide pigments (“TiO 2 ”).
  https://www.sec.gov/Archives/edgar/data/59255/000110465926123367/vhl-20260930x10q.htm
- ENERGY FUELS INC (UUUU) 11 hits, 10-Q filed 2026-05-06 [only mentions it]
  > 43 Tabl e of Con tent s Heavy Mineral Sands Market General HMS is typically categorized into titanium dioxide-bearing minerals such as ilmenite and rutile (but also including leucoxene and upgraded products such as slag and synthetic rutile), zircon, monazite and xenotime.
  https://www.sec.gov/Archives/edgar/data/1385849/000138584926000021/efr-20260331.htm
- Huntsman CORP (HUN) 8 hits, 10-K filed 2026-02-18 [only mentions it]
  > The decrease was primarily due to income recognized during the year ended December 31, 2024 for the resolution of certain matters related to the 2017 separation of our titanium dioxide and performance additives business.
  https://www.sec.gov/Archives/edgar/data/1307954/000143774926004524/hun20251231_10k.htm
- IPERIONX Ltd (IPX) 8 hits, 20-F filed 2026-09-29 [only mentions it]
  > ...es TBOC Texas Business Organizations Code Technologies IperionX's collection of patents to certain titanium and metal alloy production technologies THM Total heavy mineral(s) THRM TM IperionX patented technology for Thermo-Hydrogen Refinement of Microstructure TM TiCl 4 Titanium tetrachloride TiO 2 Titanium dioxide TiH 2 Titanium hydride Ti-6Al-4V Grade 5 titanium alloy Titan Project Titan Critical Minerals Project in Tennessee tpa Metric tons per annum tph Metric tons per hour TPF Titanium Production Facility TREO Total rare earth oxides Treaty the Convention between the Government of the Uni...
  https://www.sec.gov/Archives/edgar/data/1898601/000189860126000030/ipx-20260630.htm
- MOSAIC CO (MOS) 7 hits, 10-K filed 2026-02-27 [only mentions it]
  > Since 1978, Titanium Dioxide (TiO 2 ) bearing material, mainly in the form of anatase, has been stockpiled, with more than 130,000 tonnes awaiting the implementation of an economical beneficiation method.
  https://www.sec.gov/Archives/edgar/data/1285785/000128578526000017/mos-20251231.htm
- ASPEN AEROGELS INC (ASPN) 6 hits, 10-K filed 2026-03-13 [only mentions it]
  > These substances include titanium dioxide, ethanol, methanol and ammonia, each of which has been determined, in certain forms, with certain contaminants and at certain levels, to be hazardous, possibly carcinogenic, or otherwise harmful to humans.
  https://www.sec.gov/Archives/edgar/data/1145986/000119312526106453/aspn-20251231.htm
- GRAFTECH INTERNATIONAL LTD (EAF) 6 hits, 10-K filed 2026-02-13 [only mentions it]
  > Graphite electrodes are also used in steel refining ladle furnaces and in other processes, such as the production of titanium dioxide, stainless steel, silicon metals and other ferrous and non‑ferrous metals.
  https://www.sec.gov/Archives/edgar/data/931148/000093114826000017/gti-20251231.htm
- Largo Inc. (LGO) 6 hits, 40-F filed 2026-04-01 [only mentions it]
  > ...roducts, ilmenite and TiO 2 ; the timing and amount of estimated future production and sales; costs of future activities and operations; the extent of capital and operating expenditures; eventual production from the ilmenite plant and/or the titanium project; the Company's ability to sell ilmenite, titanium dioxide pigment, V 2 O 5 or other vanadium commodities on a profitable basis; the Company's ability to produce V 2 O 5 , FeV and V 2 O 3 according to customer specifications; expectations regarding the continuity of mineral deposits; future prices of V 2 O 5 , V 2 O 3 , TiO 2 , FeV, and ilm...
  https://www.sec.gov/Archives/edgar/data/1400438/000106299326001778/exhibit99-1.htm
- LyondellBasell Industries N.V. (LYB) 6 hits, 10-K filed 2026-02-20 [buys it]
  > Raw Materials —The principal materials used in the production of our products are polypropylene, polyethylene, polystyrene, nylon and titanium dioxide.
  https://www.sec.gov/Archives/edgar/data/1489393/000148939326000012/lyb-20251231.htm
- SOLESENCE, INC. (SLSN) 6 hits, 10-K filed 2026-03-31 [makes it]
  Checked: surface-engineered fine titanium dioxide for sunscreens
  > We continue to manufacture and supply hundreds of metric tons of surface engineered zinc oxide and titanium dioxide ingredients to our customers annually, and these are used by major global consumer products companies for sunscreens and skin health-focused personal care products.
  https://www.sec.gov/Archives/edgar/data/883107/000199937126007345/slsn-10k_123125.htm

Buyers (they say they purchase it): SolarWindow Technologies, Inc. (WNDW); CUTERA INC (reporting: terminated 2025-03-31 (15-12G 0001628280-25-015611); equity: delisted 2025-07-16 (25-NSE 0001354457-25-000682); former ticker CUTR); Chilwa Minerals Ltd (CHWM); First Phosphate Corp. (PHOS (type unknown), FRSPF (type unknown); reporting: terminated 2025-04-30 (15F-12G 0001753926-25-000715); equity security unresolved); Haleon plc (HLN, HLNCF (type unknown))

## Antimony sulfate and oxychloride

No suppliers found.


## Gas sensing elements (NDIR, photo-acoustic, GC columns, hydrogen sensors)

- INTERLINK ELECTRONICS INC (LINK) 15 hits, 10-Q filed 2026-11-12 [makes it]
  Checked: electrochemical gas and environmental sensors
  https://www.sec.gov/Archives/edgar/data/828146/000110465926126198/link-20260930x10q.htm
- MAGNA INTERNATIONAL INC (MGA) 8 hits, 40-F filed 2025-03-28 [only mentions it]
  > The integrated solution combines key elements of the interior sensing system, which utilizes camera technology to detect driver distraction, drowsiness and intoxication through pupillary signals, with infrared sensor technology developed by Senseair, a leader in air and gas sensing.
  https://www.sec.gov/Archives/edgar/data/749098/000119312525066935/d939990dex1.htm
- LIGHTPATH TECHNOLOGIES INC (LPTH) 2 hits, 10-K filed 2024-09-19 [supplies inputs or tools]
  Checked: infrared optics used in gas sensing devices
  > Infrared systems, which include thermal imaging cameras, temperature sensing, gas sensing devices, spectrometers, night vision systems, automotive driver awareness systems, such as blind spot detection, thermal weapon sights, and infrared counter measure systems, is an area that is growing rapidly and we are selling products that are utilized in a number of these applications.
  https://www.sec.gov/Archives/edgar/data/889971/000165495424012103/lpth_10k.htm

## HTV silicone rubber compound and glass-fibre epoxy core rods/tubes

Composite housing sheds and core

- Quanex Building Products CORP (NX) 8 hits, 10-K filed 2025-12-12 [buys it]
  > Raw Materials and Supplies We purchase a diverse range of raw materials, which include PVC resin, epoxy resin, butyl, titanium dioxide (TiO2) desiccant powder, silicone and EPDM rubber compounds, polypropylene, coated and uncoated aluminum sheet, steel, stainless steel, zinc and wood (both hardwood and softwood).
  https://www.sec.gov/Archives/edgar/data/1423221/000142322125000100/nx-20251031.htm
- PARK OHIO HOLDINGS CORP (PKOH) 2 hits, 10-K filed 2024-03-06 [only mentions it]
  > Our largest exposures to commodity prices relate to metal, rubber compound and natural gas prices, which have fluctuated widely in recent years.
  https://www.sec.gov/Archives/edgar/data/76282/000007628224000013/pkoh-20231231.htm
- PARK OHIO INDUSTRIES INC/OH (reporting: current (10-Q 2026-11-05, 0001068148-26-000014); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001193125-12-134501 (2012-03-27; item 2.01), 8-K 0001299933-10-003624 (2010-10-06; item 2.01), 8-K 0001299933-10-003292 (2010-09-03; item 2.01)) 2 hits, 10-K filed 2024-03-06 [only mentions it]
  > Our largest exposures to commodity prices relate to metal, rubber compound and natural gas prices, which have fluctuated widely in recent years.
  https://www.sec.gov/Archives/edgar/data/1068148/000106814824000003/pkoh-20231231.htm

## Fluoronitrile (C4-FN) and fluoroketone (C5-FK) additive chemicals

Key active ingredient of g3/AirPlus blends

No suppliers found.


## Gas mixing, filling and leak-test equipment

Needed to blend and fill switchgear tanks; makers unknown

- VEECO INSTRUMENTS INC (VECO) 6 hits, 10-K filed 2026-02-25 [unclear]
  https://www.sec.gov/Archives/edgar/data/103145/000110465926019711/veco-20251231x10k.htm
- HUHUTECH International Group Inc. (HUHU) 2 hits, 20-F filed 2026-04-28 [unclear]
  > ...automatic control system for pipe insulation Effective ZL202120097085.5 2021.01.14 2021.09.10 2031.01.13 A kind of positioning sensing module for engineering installation Effective 65 Patent Number File Date Issue Date Expiration Date Title Status ZL202120096838.0 2021.01.14 2021.10.01 2031.01.13 A gas mixing device for semiconductor process Effective ZL202120097382.X 2021.01.14 2021.10.22 2031.01.13 An electrochemical sensor for semiconductor gas detection Effective ZL202010032952.7 2020.01.13 2022.2.22 2042.02.21 A control method of cleaning equipment for semiconductor manufacturing piping E...
  https://www.sec.gov/Archives/edgar/data/1945415/000121390026048296/ea0287116-20f_huhutech.htm

Buyers (they say they purchase it): NextDecade Corp (NEXT)

## Companies ranked by number of parts supplied, then size

| Company | Ticker | Parts | Confirmed parts | Hits | Revenue | [note kept private] | New to engine |
|---|---|---|---|---|---|---|---|
| Hitachi Energy | parent TSE:6501 | 13 | 0 | 0 | n/a | n/a | no |
| Cleveland-Cliffs Inc. | CLF | 9 | 2 | 120 | $18.6B | n/a | no |
| GE Vernova Inc. | GEV | 7 | 1 | 8 | $38.1B | n/a | no |
| Huntsman CORP | HUN | 7 | 1 | 30 | $5.7B | n/a | no |
| Quanex Building Products CORP | NX | 7 | 0 | 94 | $1.8B | n/a | yes |
| Eaton Corporation plc (Cooper Power Systems) | ETN | 5 | 2 | 8 | $27.4B | n/a | no |
| Hubbell Inc (Systems Control) | HUBB | 5 | 0 | 0 | $5.8B | n/a | no |
| Chemours Co | CC | 5 | 3 | 49 | $5.8B | n/a | no |
| Tronox Holdings plc | TROX | 5 | 2 | 80 | $2.9B | n/a | no |
| Forgent Power Solutions, Inc. | FPS | 5 | 3 | 34 | $1.4B | n/a | no |
| ABB | SIX:ABBN; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists ABB LTD (CIK 1091587); not verified as this company) | 5 | 0 | 0 | n/a | n/a | no |
| Andritz (Andritz Metals) | Vienna:ANDR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 5 | 0 | 0 | n/a | n/a | no |
| CG Power and Industrial Solutions | NSE:CGPOWER; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 5 | 0 | 0 | n/a | n/a | no |
| Hyosung Heavy Industries | KRX:298040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 5 | 0 | 0 | n/a | n/a | no |
| Meidensha | TSE:6508; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 5 | 0 | 0 | n/a | n/a | no |
| POSCO HOLDINGS INC. | PKX, KRX:005490 | 5 | 1 | 6 | n/a | n/a | no |
| SECO/WARWICK S.A. | WSE:SWG, Warsaw:SWG, Warsaw Stock Exchange:SWG; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 5 | 0 | 0 | n/a | n/a | no |
| AMKOR TECHNOLOGY, INC. | AMKR | 4 | 1 | 60 | $6.7B | n/a | no |
| KADANT INC | KAI | 4 | 1 | 59 | $1.1B | n/a | no |
| ENERGY FUELS INC | UUUU | 4 | 1 | 44 | $65.9M | n/a | yes |
| Fives Group (Fives Stein / Fives Pillard) | - | 4 | 0 | 0 | n/a | n/a | no |
| HD Hyundai Electric | KRX:267260; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Kyocera Corp | [note kept private] | 4 | 0 | 0 | n/a | n/a | no |
| Maschinenfabrik Reinhausen (MR) | - | 4 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Electric | TSE:6503; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| PVA TePla AG | Frankfurt:TPE, Xetra:TPE, XETRA:TPE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Plansee Group (Plansee SE) | - | 4 | 0 | 0 | n/a | n/a | no |
| Siemens Energy | XETRA:ENR; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company) | 4 | 0 | 0 | n/a | n/a | no |
| Sieyuan Electric | SZSE:002028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Tateho Chemical Industries Co., Ltd. | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 4 | 0 | 0 | n/a | n/a | no |
| Virginia Transformer | - | 4 | 0 | 0 | n/a | n/a | no |
| ArcelorMittal | MT, AMSYF (type unknown), ARCXF (type unknown) | 3 | 0 | 18 | $68.7B | n/a | yes |
| Rio Tinto (US Borax) | RIO, RTPPF (type unknown) | 3 | 0 | 2 | $57.6B | n/a | no |
| LyondellBasell Industries N.V. | LYB | 3 | 0 | 18 | $30.2B | n/a | yes |
| EVERSOURCE ENERGY | ES | 3 | 0 | 18 | $13.5B | n/a | yes |
| MOSAIC CO | MOS | 3 | 0 | 21 | $12.1B | n/a | yes |
| ICL Group Ltd. | ICL | 3 | 0 | 0 | $7.2B | n/a | no |
| KAISER ALUMINUM CORP | KALU | 3 | 0 | 47 | $3.4B | n/a | yes |
| TTM TECHNOLOGIES INC | TTMI | 3 | 0 | 18 | $2.9B | n/a | no |
| VALHI INC /DE/ | VHI | 3 | 2 | 36 | $2.1B | n/a | yes |
| Park-Ohio Holdings (Ajax Tocco / Ajax Magnethermic induction heating) | PKOH | 3 | 0 | 2 | $1.6B | n/a | no |
| ESCO TECHNOLOGIES INC | ESE | 3 | 1 | 12 | $1.3B | n/a | no |
| Powell Industries | POWL | 3 | 1 | 3 | $1.3B | n/a | no |
| GRAFTECH INTERNATIONAL LTD | EAF | 3 | 0 | 27 | $504.1M | n/a | yes |
| AMERICAN SUPERCONDUCTOR CORP /DE/ | AMSC | 3 | 2 | 14 | $299.2M | n/a | no |
| NL INDUSTRIES INC | NL | 3 | 0 | 36 | $158.3M | n/a | yes |
| XINXU COPPER INDUSTRY TECHNOLOGY Ltd | reporting: current (20-F 2025-11-18, 0001213900-25-111691); annual report overdue (no 20-F for the fiscal year ended 2026-06-30 on file; due by 2026-10-31); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001213900-26-052849 (2026-05-06; a registration statement withdrawn), RW 0001213900-26-007637 (2026-01-26; a registration statement withdrawn), 8-A12B 0001213900-25-093513 (2025-09-30; a class registered for an exchange listing); formerly XXC (type unknown) | 3 | 2 | 2 | $113.3M | n/a | no |
| Largo Inc. | LGO | 3 | 0 | 18 | $109.9M | n/a | yes |
| SOLESENCE, INC. | SLSN | 3 | 1 | 18 | $62.1M | n/a | yes |
| Baoshan Iron & Steel (Baosteel, China Baowu) | SSE:600019; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Bharat Heavy Electricals | NSE:BHEL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Chengdu Xuguang Electronics (旭光电子) | SSE:600353; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| CoorsTek | - | 3 | 0 | 0 | n/a | n/a | no |
| Doduco (Germany) | - | 3 | 0 | 0 | n/a | n/a | no |
| IPERIONX Ltd | IPX | 3 | 0 | 17 | n/a | n/a | yes |
| LS Electric | KRX:010120; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Morgan Advanced Materials (Wesgo/Technical Ceramics) | LSE:MGAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Nippon Steel Corporation | TSE:5401; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Primetals Technologies | parent TSE:7011 | 3 | 0 | 0 | n/a | n/a | no |
| Schneider Electric | Euronext Paris:SU; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Shaanxi Baoguang Vacuum Electric Device Co. (宝光股份) | SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Shaanxi Sirui Advanced Materials (斯瑞新材) | SSE STAR:688102; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 3 | 0 | 0 | n/a | n/a | no |
| Weidmann Electrical Technology (Weidmann Holding AG) | - | 3 | 0 | 0 | n/a | n/a | no |
| Vale S.A. | VALE | 2 | 0 | 6 | $48.8B | n/a | yes |
| QUANTA SERVICES, INC. | PWR | 2 | 1 | 10 | $28.5B | n/a | no |
| FLEX LTD. | FLEX | 2 | 2 | 6 | $27.9B | n/a | no |
| HF Sinclair Corp | DINO | 2 | 0 | 46 | $26.9B | n/a | yes |
| Novelis Inc. | reporting: current (10-Q 2026-11-05, 0001304280-26-000042); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: RW 0001193125-24-234460 (2024-10-08; a registration statement withdrawn), 8-A12B 0001193125-24-154119 (2024-06-04; a class registered for an exchange listing), 8-K 0001304280-22-000057 (2022-09-06; item 2.01) | 2 | 0 | 27 | $18.4B | n/a | yes |
| Steel Dynamics | STLD | 2 | 0 | 3 | $18.2B | n/a | no |
| Ecolab (Nalco Water / Colloidal Technologies Group) | ECL | 2 | 1 | 6 | $16.1B | n/a | no |
| Southern Copper | SCCO | 2 | 0 | 3 | $13.4B | n/a | no |
| WESTLAKE CORP | WLK | 2 | 2 | 28 | $11.2B | n/a | no |
| Vertiv Holdings Co | VRT | 2 | 2 | 10 | $10.2B | n/a | no |
| COMMERCIAL METALS Co | CMC | 2 | 0 | 10 | $9.4B | n/a | yes |
| AGILENT TECHNOLOGIES, INC. | A | 2 | 2 | 6 | $6.9B | n/a | yes |
| OLIN Corp | OLN | 2 | 2 | 30 | $6.8B | n/a | no |
| Martin Marietta Materials (Magnesia Specialties; Premier Magnesia) | MLM | 2 | 0 | 0 | $6.2B | n/a | no |
| Calumet, Inc. | CLMT | 2 | 0 | 6 | $4.1B | n/a | no |
| ITT INC. | ITT | 2 | 0 | 46 | $3.9B | n/a | yes |
| nVent Electric (Electrical Products Group) | NVT | 2 | 0 | 0 | $3.9B | n/a | no |
| MODINE MANUFACTURING CO | MOD | 2 | 1 | 21 | $3.2B | n/a | no |
| Vertex Energy Inc. | reporting: terminated 2025-02-03 (15-12G 0001999371-25-001104); equity: delisted 2025-01-29 (25-NSE 0001354457-25-000050); former ticker VTNR | 2 | 0 | 6 | $3.2B | n/a | yes |
| SPX Technologies, Inc. | SPXC | 2 | 0 | 8 | $2.3B | n/a | yes |
| Koppers Holdings Inc. | KOP | 2 | 0 | 48 | $1.9B | n/a | yes |
| Enpro Inc. (Technetics Group) | NPO | 2 | 0 | 6 | $1.1B | n/a | no |
| ReNew Energy Global plc | RNW | 2 | 0 | 8 | $1.1B | n/a | yes |
| IPG Photonics | IPGP | 2 | 1 | 13 | $1.0B | n/a | no |
| ICHOR HOLDINGS, LTD. | ICHR | 2 | 0 | 6 | $947.7M | n/a | yes |
| Kenon Holdings Ltd. | KEN | 2 | 0 | 4 | $871.9M | n/a | yes |
| VEECO INSTRUMENTS INC | VECO | 2 | 0 | 13 | $664.3M | n/a | yes |
| Riot Platforms (ESS Metron) | RIOT | 2 | 0 | 0 | $647.4M | n/a | no |
| Shoals Technologies Group, Inc. | SHLS | 2 | 0 | 40 | $475.3M | n/a | yes |
| VICOR CORP | VICR | 2 | 0 | 21 | $452.7M | n/a | no |
| UNITED STATES LIME & MINERALS INC | USLM | 2 | 0 | 12 | $372.7M | n/a | yes |
| United States Antimony Corp | UAMY | 2 | 1 | 4 | $39.3M | n/a | no |
| PIONEER POWER SOLUTIONS, INC. | PPSI | 2 | 1 | 2 | $27.6M | n/a | no |
| USA Rare Earth, Inc. | USAR | 2 | 0 | 5 | $1.6M | n/a | yes |
| ALD Vacuum Technologies GmbH | parent Euronext Amsterdam:AMG | 2 | 0 | 0 | n/a | n/a | no |
| Ahlstrom (electrotechnical papers) | - | 2 | 0 | 0 | n/a | n/a | no |
| Centorr Vacuum Industries | - | 2 | 0 | 0 | n/a | n/a | no |
| CeramTec | - | 2 | 0 | 0 | n/a | n/a | no |
| China XD Electric | SSE:601179; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Chugai Ro | TSE:1964, Tokyo Stock Exchange:1964; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Enel Chile S.A. | ENIC | 2 | 0 | 4 | n/a | n/a | yes |
| Fuji Electric | TSE:6504; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Hunan Valin Steel (Hunan Hualing) | SZSE:000932; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Iljin Electric | KRX:103590; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Ipsen | - | 2 | 0 | 0 | n/a | n/a | no |
| Ishihara Sangyo Kaisha | TSE:4028; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| JFE Steel (JFE Holdings) | TSE:5411; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Megger Group | - | 2 | 0 | 0 | n/a | n/a | no |
| NATIONAL STEEL CO | SID | 2 | 0 | 16 | n/a | n/a | yes |
| NGK Insulators (NGK Corporation) | TSE:5333; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Nan Ya Plastics | TWSE:1303; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Nippon Chemical Industrial Co., Ltd. | TSE:4092; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Nippon Steel Chemical & Material | parent TSE:5401 | 2 | 0 | 0 | n/a | n/a | no |
| Proterial, Ltd. (Metglas Inc., Conway SC) | - | 2 | 0 | 0 | n/a | n/a | no |
| Prysmian (Essex/Encore) | PRYMF (type unknown), Borsa Italiana:PRY; not registered for SEC periodic reports (F-6EF 0001104659-25-119950 2025-12-10); no verified US equity line | 2 | 0 | 0 | n/a | n/a | no |
| SMS group | - | 2 | 0 | 0 | n/a | n/a | no |
| SOLV Energy, Inc. | MWH | 2 | 0 | 4 | n/a | n/a | yes |
| Seves Group (Sediver, Lapp-related) | - | 2 | 0 | 0 | n/a | n/a | no |
| Shanxi Yinsheng Technology | - | 2 | 0 | 0 | n/a | n/a | no |
| Shimadzu Corporation | Tokyo Stock Exchange:7701, TSE:7701; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Shimadzu Corporation/ADR (CIK 1648512); not verified as this company) | 2 | 0 | 0 | n/a | n/a | no |
| Shougang Co., Ltd (Shougang Zhixin / Qian'an) | SZSE:000959; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Siemens AG | XETRA:SIE; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Siemens Healthineers AG/ADR (CIK 1738519); lists Siemens Energy AG/ADR (CIK 1830056); not verified as this company) | 2 | 0 | 0 | n/a | n/a | no |
| Southwire | - | 2 | 0 | 0 | n/a | n/a | no |
| TAV Vacuum Furnaces | - | 2 | 0 | 0 | n/a | n/a | no |
| Tenova (Techint Group) | - | 2 | 0 | 0 | n/a | n/a | no |
| Toshiba (private) | - | 2 | 0 | 0 | n/a | n/a | no |
| Tuboly-Astronic AG | - | 2 | 0 | 0 | n/a | n/a | no |
| WEG S.A. | B3:WEGE3; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 2 | 0 | 0 | n/a | n/a | no |
| Xiamen Innovacera Advanced Materials | - | 2 | 0 | 0 | n/a | n/a | no |
| Yash Highvoltage | BSE:544310 | 2 | 0 | 0 | n/a | n/a | no |
| thyssenkrupp Electrical Steel (Gelsenkirchen, Isbergues) | parent XETRA:TKA | 2 | 0 | 0 | n/a | n/a | no |
| Shell plc | SHEL, RYDAF (type unknown) | 1 | 0 | 6 | $266.9B | n/a | yes |
| BP PLC | BP, BPAQF (type unknown), BPPFF (type unknown) | 1 | 0 | 3 | $192.5B | n/a | yes |
| CHEVRON CORP | CVX | 1 | 0 | 2 | $189.0B | n/a | yes |
| TotalEnergies SE | TTE | 1 | 0 | 2 | $149.1B | n/a | yes |
| Phillips 66 | PSX | 1 | 0 | 3 | $132.4B | n/a | yes |
| EQUINOR ASA | EQNR, STOHF (type unknown) | 1 | 0 | 4 | $106.5B | n/a | yes |
| GENERAL ELECTRIC CO | GE | 1 | 1 | 4 | $45.9B | n/a | yes |
| MAGNA INTERNATIONAL INC | MGA | 1 | 0 | 8 | $42.0B | n/a | yes |
| Linde plc | LIN | 1 | 0 | 0 | $34.0B | n/a | no |
| Smurfit Westrock plc | SW | 1 | 0 | 5 | $31.2B | n/a | yes |
| PBF Energy Inc. | PBF | 1 | 0 | 3 | $29.3B | n/a | yes |
| PBF Holding Co LLC | reporting: current (10-Q 2026-11-03, 0001566011-26-000012); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001140361-22-043682 (2022-11-30; item 2.01), 8-K 0001534504-20-000023 (2020-02-06; item 2.01), 8-K 0001534504-19-000024 (2019-06-04; item 2.01) | 1 | 0 | 3 | $29.3B | n/a | yes |
| Freeport-McMoRan | FCX | 1 | 0 | 0 | $25.9B | n/a | no |
| INTERNATIONAL PAPER CO /NEW/ | IP, INPAP (type unknown) | 1 | 0 | 4 | $23.6B | n/a | yes |
| LEAR CORP | LEA | 1 | 0 | 15 | $23.3B | n/a | yes |
| Aptiv PLC | APTV | 1 | 0 | 21 | $20.4B | n/a | yes |
| Ternium S.A. | TX | 1 | 0 | 6 | $15.6B | n/a | yes |
| Sanmina Corporation | SANM | 1 | 0 | 0 | $14.5B | n/a | no |
| PUBLIC SERVICE ENTERPRISE GROUP INC | [note kept private] | 1 | 0 | 1 | $12.2B | n/a | yes |
| TENARIS SA | TS, TNRSF (type unknown) | 1 | 0 | 6 | $12.0B | n/a | yes |
| STMicroelectronics N.V. | STM, STMEF (type unknown) | 1 | 1 | 6 | $11.8B | n/a | yes |
| ICAHN ENTERPRISES L.P. | IEP | 1 | 0 | 2 | $9.7B | n/a | yes |
| Celanese Corp | CE | 1 | 0 | 4 | $9.5B | n/a | yes |
| CONSTELLIUM SE | CSTM | 1 | 0 | 6 | $8.4B | n/a | yes |
| Ingersoll Rand Inc. | IR | 1 | 1 | 4 | $7.7B | n/a | yes |
| AMETEK INC/ | AME | 1 | 1 | 6 | $7.4B | n/a | no |
| CVR ENERGY INC | CVI | 1 | 0 | 3 | $7.2B | n/a | yes |
| Coherent Corp. | COHR | 1 | 0 | 0 | $7.1B | n/a | no |
| UNITED MICROELECTRONICS CORP | UMC | 1 | 0 | 6 | $7.1B | n/a | yes |
| DuPont (Nomex aramid paper; substitute, not cellulose) | DD | 1 | 0 | 0 | $6.8B | n/a | no |
| O-I Glass, Inc. /DE/ | OI | 1 | 0 | 4 | $6.4B | n/a | yes |
| TELEDYNE TECHNOLOGIES INC | TDY | 1 | 0 | 19 | $6.1B | n/a | yes |
| CLEAN HARBORS INC | CLH | 1 | 0 | 6 | $6.0B | n/a | yes |
| Regal Rexnord (Thomson Power Systems) | RRX | 1 | 0 | 0 | $5.9B | n/a | no |
| SQM (Sociedad Quimica y Minera) | SQM | 1 | 0 | 0 | $4.5B | n/a | no |
| IES Holdings (custom engineered solutions) | IESC | 1 | 0 | 0 | $4.5B | n/a | no |
| Calumet Specialty Products Partners, L.P. | reporting: terminated 2024-08-01 (15-12G 0001193125-24-191642); equity: delisted 2024-07-10 (8-K 0001193125-24-177303); former ticker CLMT; now CIK 2013745, CLMT (verified: successor issuer: 8-K12B 0001193125-24-177313 (2024-07-10); equity: CLMT typed common on the cover page of 10-Q 0002013745-26-000036) | 1 | 1 | 2 | $4.2B | n/a | yes |
| Mueller Industries | MLI | 1 | 0 | 0 | $4.2B | n/a | no |
| LEGGETT & PLATT INC | reporting: terminated 2026-09-08 (15-12G 0001193125-26-384400); equity: delisted 2026-08-27 (25-NSE 0000876661-26-000712); former ticker LEG | 1 | 0 | 18 | $4.1B | n/a | yes |
| MKS Instruments (Spectra-Physics) | MKSI | 1 | 0 | 0 | $3.9B | n/a | no |
| EnerSys | ENS | 1 | 1 | 10 | $3.8B | n/a | no |
| Worthington Steel, Inc. | WS | 1 | 1 | 6 | $3.4B | n/a | no |
| ENTEGRIS INC | ENTG | 1 | 0 | 6 | $3.2B | n/a | no |
| CARPENTER TECHNOLOGY CORP | CRS | 1 | 1 | 12 | $3.1B | n/a | yes |
| VISHAY INTERTECHNOLOGY INC | VSH | 1 | 1 | 6 | $3.1B | n/a | no |
| MRC GLOBAL INC. | reporting: terminated 2025-11-17 (15-12G 0001193125-25-283903); equity: delisted 2025-11-06 (25-NSE 0000876661-25-000846); former ticker MRC | 1 | 0 | 10 | $3.0B | n/a | yes |
| Nordson (fiber/melt blown and spunbond dies, hypothesis) | NDSN | 1 | 0 | 0 | $2.8B | n/a | no |
| NEWMARKET CORP | NEU | 1 | 0 | 5 | $2.7B | n/a | yes |
| CHINA YUCHAI INTERNATIONAL LTD | CYD | 1 | 0 | 1 | $2.7B | n/a | yes |
| Element Solutions Inc | ESI | 1 | 1 | 6 | $2.6B | n/a | yes |
| WATTS WATER TECHNOLOGIES INC | WTS | 1 | 0 | 24 | $2.4B | n/a | yes |
| FRANKLIN ELECTRIC CO INC | FELE | 1 | 0 | 3 | $2.1B | n/a | yes |
| Minerals Technologies Inc (Minteq refractories) | MTX | 1 | 0 | 0 | $2.1B | n/a | no |
| Ultra Clean Holdings, Inc. | UCTT | 1 | 0 | 6 | $2.1B | n/a | yes |
| CORPORACION AMERICA AIRPORTS S.A. | CAAP | 1 | 0 | 2 | $2.0B | n/a | yes |
| HEXCEL CORP /DE/ | HXL | 1 | 0 | 3 | $1.9B | n/a | yes |
| Kronos Worldwide | KRO | 1 | 0 | 0 | $1.9B | n/a | no |
| AZZ Inc | AZZ | 1 | 0 | 0 | $1.7B | n/a | no |
| Tri-State Generation & Transmission Association, Inc. | reporting: current (10-Q 2026-11-06, 0001637880-26-000052); equity: not listed (no ticker in SEC company_tickers_exchange.json) | 1 | 0 | 1 | $1.6B | n/a | yes |
| PARK OHIO INDUSTRIES INC/OH | reporting: current (10-Q 2026-11-05, 0001068148-26-000014); equity: not listed (no ticker in SEC company_tickers_exchange.json); listing filings on file: 8-K 0001193125-12-134501 (2012-03-27; item 2.01), 8-K 0001299933-10-003624 (2010-10-06; item 2.01), 8-K 0001299933-10-003292 (2010-09-03; item 2.01) | 1 | 0 | 2 | $1.6B | n/a | yes |
| U.S. SILICA HOLDINGS, INC. | reporting: terminated 2024-08-12 (15-12G 0001193125-24-198944); equity: delisted 2024-08-01 (25-NSE 0000876661-24-000615); former ticker SLCA | 1 | 0 | 1 | $1.6B | n/a | yes |
| AAON, INC. | AAON | 1 | 0 | 14 | $1.4B | n/a | yes |
| Snap One Holdings Corp. | reporting: terminated 2024-06-24 (15-12G 0001104659-24-074070); equity: delisted 2024-06-14 (25-NSE 0001354457-24-000406); former ticker SNPO | 1 | 0 | 2 | $1.1B | n/a | yes |
| FORTUNA SILVER MINES INC | FSM | 1 | 0 | 1 | $947.1M | n/a | yes |
| TPI COMPOSITES, INC | reporting: terminated 2026-03-26 (15-12G 0001193125-26-126250); equity: delisted 2025-09-18 (25-NSE 0001354457-25-000923); former ticker TPICQ | 1 | 0 | 2 | $918.5M | n/a | yes |
| XPENG INC. | XPEV, XPNGF (type unknown) | 1 | 0 | 1 | $895.7M | n/a | yes |
| BKV Corp | BKV | 1 | 0 | 1 | $893.8M | n/a | yes |
| Standex International (Grid Technologies) | SXI | 1 | 0 | 0 | $891.6M | n/a | no |
| WOLFSPEED, INC. | WOLF | 1 | 1 | 6 | $757.6M | n/a | no |
| Martin Midstream Partners | MMLP | 1 | 0 | 0 | $716.1M | n/a | no |
| ALPHA & OMEGA SEMICONDUCTOR Ltd | AOSL | 1 | 1 | 6 | $678.9M | n/a | yes |
| PREFORMED LINE PRODUCTS CO | PLPC | 1 | 0 | 0 | $669.3M | n/a | no |
| TRIMAS CORP | TRS | 1 | 0 | 10 | $645.7M | n/a | yes |
| POWER INTEGRATIONS INC | POWI | 1 | 0 | 5 | $443.5M | n/a | yes |
| Ranpak Holdings Corp. | PACK | 1 | 0 | 1 | $395.0M | n/a | yes |
| ASPEN AEROGELS INC | ASPN | 1 | 0 | 6 | $271.1M | n/a | yes |
| nLIGHT | LASR | 1 | 0 | 0 | $261.3M | n/a | no |
| MP Materials Corp. / DE | MP | 1 | 1 | 18 | $224.4M | n/a | no |
| HURCO COMPANIES INC | HURC | 1 | 0 | 3 | $178.6M | n/a | yes |
| BROADWIND, INC. | BWEN | 1 | 0 | 3 | $158.1M | n/a | yes |
| Energy Recovery, Inc. | ERII | 1 | 0 | 3 | $135.0M | n/a | yes |
| Sigma Lithium Corp | SGML | 1 | 0 | 1 | $110.0M | n/a | yes |
| Capstone Green Energy Holdings, Inc. | CEPL | 1 | 0 | 1 | $106.0M | n/a | yes |
| Omega Flex, Inc. | OFLX | 1 | 0 | 12 | $98.3M | n/a | yes |
| AMTECH SYSTEMS INC | ASYS | 1 | 1 | 9 | $85.7M | n/a | yes |
| LIGHTPATH TECHNOLOGIES INC | LPTH | 1 | 1 | 2 | $71.7M | n/a | yes |
| Idaho Strategic Resources, Inc. | IDR | 1 | 0 | 1 | $42.4M | n/a | yes |
| CPS TECHNOLOGIES CORP/DE/ | CPSH | 1 | 0 | 10 | $32.6M | n/a | yes |
| HUHUTECH International Group Inc. | HUHU | 1 | 0 | 2 | $21.4M | n/a | yes |
| Millennium Group International Holdings Ltd | MGIH | 1 | 0 | 3 | $20.3M | n/a | yes |
| SCI Engineered Materials, Inc. | SCIA | 1 | 0 | 14 | $19.6M | n/a | yes |
| INTERLINK ELECTRONICS INC | LINK | 1 | 1 | 15 | $11.9M | n/a | yes |
| Securetech Innovations, Inc. | SCTH | 1 | 0 | 3 | $7.7M | n/a | yes |
| Polar Power, Inc. | POLA | 1 | 0 | 6 | $6.3M | n/a | yes |
| SunScout Holding Ltd | SNSC | 1 | 0 | 2 | $4.0M | n/a | yes |
| REALLOYS INC. | ALOY | 1 | 0 | 3 | $2.4M | n/a | yes |
| LIQUIDMETAL TECHNOLOGIES INC | LQMT | 1 | 0 | 13 | $784,000 | n/a | yes |
| ATLAS CRITICAL MINERALS Corp | ATCX | 1 | 0 | 1 | $92,491 | n/a | yes |
| M2i Global, Inc. | MTWO | 1 | 0 | 1 | $3,400 | n/a | yes |
| A.L.M.T. Corp. | parent TSE:5802 | 1 | 0 | 0 | n/a | n/a | no |
| A.T.E. Enterprises | - | 1 | 0 | 0 | n/a | n/a | no |
| ACTOM Power Transformers | - | 1 | 0 | 0 | n/a | n/a | no |
| ALD Vacuum Technologies (AMG Critical Materials) | - | 1 | 0 | 0 | n/a | n/a | no |
| Accelevation Holdings Corp. | ACCV | 1 | 1 | 1 | n/a | n/a | no |
| Ads-Tec Energy Public Ltd Co | ADSE, ADSEW (warrant) | 1 | 0 | 4 | n/a | n/a | yes |
| Advanced Technology & Materials Co. (AT&M, Antai Technology) | Shenzhen:000969; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Air Liquide | Euronext Paris:AI; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Air Products and Chemicals | APD | 1 | 0 | 0 | n/a | n/a | no |
| AirJoule Technologies Corp. | AIRJ, AIRJW (warrant) | 1 | 1 | 1 | n/a | n/a | no |
| Algoma Steel Group Inc. | ASTL | 1 | 0 | 6 | n/a | n/a | yes |
| Almatis | - | 1 | 0 | 0 | n/a | n/a | no |
| American Isostatic Presses | - | 1 | 0 | 0 | n/a | n/a | no |
| Apar Industries | APARINDS (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Aperam (Timoteo, Brazil) | Euronext Amsterdam:APAM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Ares Group | - | 1 | 0 | 0 | n/a | n/a | no |
| Atlanta Electricals Ltd | ATLANTA (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Atul Ltd | NSE:ATUL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Aurubis | Xetra:NDA; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| BHEL | - | 1 | 0 | 0 | n/a | n/a | no |
| Baikowski (Polaris Capital) | - | 1 | 0 | 0 | n/a | n/a | no |
| Baoding Huazheng Electric (and other Chinese OLTC tester vendors) | - | 1 | 0 | 0 | n/a | n/a | no |
| Baoding Tianwei Baobian Electric | SSE:600550; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Baotou Steel Weifeng; Acciai Speciali Terni; Wuhan iron and steel (WISCO) | - | 1 | 0 | 0 | n/a | n/a | no |
| Beijing Creative Distribution Automation (Kelin) | SZSE:002350; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| CEMENTOS PACASMAYO SAA | CPAC | 1 | 0 | 6 | n/a | n/a | yes |
| CENTRAL PUERTO S.A. | CEPU | 1 | 0 | 2 | n/a | n/a | yes |
| CERDA (EDF-related lab, France) | - | 1 | 0 | 0 | n/a | n/a | no |
| CESI (KEMA Labs) | - | 1 | 0 | 0 | n/a | n/a | no |
| CITIC Heavy Industries Co. | SSE:601608; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| CL Nonwoven | - | 1 | 0 | 0 | n/a | n/a | no |
| COL Group (to be acquired by Eaton) | - | 1 | 0 | 0 | n/a | n/a | no |
| Candidates for later verification (not confirmed) | - | 1 | 0 | 0 | n/a | n/a | no |
| Carborundum Universal Ltd (CUMI) - Murugappa Group | NSE:CARBORUNIV; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Cargill (FR3 natural ester) | - | 1 | 0 | 0 | n/a | n/a | no |
| CeramTec GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Chengdu Xuguang | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese mill makers (CERI, Taiyuan Heavy Industry SSE:600169, China First Heavy / Erzhong, others) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese porcelain makers (Pingxiang/Luxi Jiangxi, Dalian Insulator Group) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese pressboard makers (names unresolved) | - | 1 | 0 | 0 | n/a | n/a | no |
| Chinese vacuum furnace builders (e.g. Shanghai Chenhua Science Technology) | - | 1 | 0 | 0 | n/a | n/a | no |
| Consarc (Inductotherm Group) | - | 1 | 0 | 0 | n/a | n/a | no |
| Cosan S.A. | CSANY (type unknown); reporting: current (20-F 2026-04-10, 0001554855-26-000590); equity: US ADS delisted 2026-09-08 (25 0000950103-26-013642); former ticker CSAN; home-exchange listing not checked | 1 | 0 | 6 | n/a | n/a | yes |
| Cottrell Paper Company | - | 1 | 0 | 0 | n/a | n/a | no |
| Critical Metals Corp. | CRML, CRMLW (warrant), CRTMF (type unknown) | 1 | 0 | 5 | n/a | n/a | yes |
| DIC Corporation | TSE:4631; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Daicel Corporation (Celloxide cycloaliphatic epoxy) | TSE:4202; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Dakumar Machinery | - | 1 | 0 | 0 | n/a | n/a | no |
| Dalian Insulator Group | SZSE:002606; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Danieli | Borsa Italiana:DAN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Danieli & C. | Borsa Italiana:DAN; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Delachaux (Cometal) | - | 1 | 0 | 0 | n/a | n/a | no |
| Delfort Group (Pucaro legacy brand, unverified) | - | 1 | 0 | 0 | n/a | n/a | no |
| Doble Engineering (ESCO Technologies) | parent NYSE:ESE | 1 | 0 | 0 | n/a | n/a | no |
| Ebner Industrieofenbau (Austria, private) | - | 1 | 0 | 0 | n/a | n/a | no |
| Elektrisola | - | 1 | 0 | 0 | n/a | n/a | no |
| Elmet Group Co. | ELMT | 1 | 1 | 2 | n/a | n/a | no |
| Elprom Heavy Industries | - | 1 | 0 | 0 | n/a | n/a | no |
| Elsewedy Electric | EGX:ELSE; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Ergon Refining / Ergon, Inc. | - | 1 | 0 | 0 | n/a | n/a | no |
| Eti Maden | - | 1 | 0 | 0 | n/a | n/a | no |
| FLSmidth & Co. | FLS, Nasdaq Copenhagen:FLS | 1 | 0 | 0 | $0 | n/a | no |
| Fraunhofer IWS Dresden (Laser Magnetic Domain Refinement, LMDR, test system) | - | 1 | 0 | 0 | n/a | n/a | no |
| Freudenberg Performance Materials (Freudenberg SE) | - | 1 | 0 | 0 | n/a | n/a | no |
| Fuji Dempa Kogyo | - | 1 | 0 | 0 | n/a | n/a | no |
| Furukawa Electric (owner of Essex Furukawa Magnet Wire) | TSE:5801; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Fuso Chemical Co. | TSE:4368; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| GAS TRANSPORTER OF THE SOUTH INC | TGS | 1 | 0 | 2 | n/a | n/a | yes |
| GERDAU S.A. | GGB (preferred); reporting: current (20-F 2026-03-13, 0001104659-26-027678); equity security unresolved | 1 | 0 | 4 | n/a | n/a | yes |
| GRUPO SIMEC, S.A.B. de C.V. | SIM | 1 | 0 | 6 | n/a | n/a | yes |
| Grasim Industries (Aditya Birla Insulators) | NSE:GRASIM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| HH Nonwovens Machinery | - | 1 | 0 | 0 | n/a | n/a | no |
| Haefely Test AG | - | 1 | 0 | 0 | n/a | n/a | no |
| Hammond Power Solutions | TSX:HPS.A; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Han's Laser Technology | SZSE:002008; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Han's Laser Technology Industry Group | SZSE:002008; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hebei Mgshen Technology (Hebei Magnesia God) | - | 1 | 0 | 0 | n/a | n/a | no |
| Heinrich Georg Maschinenbau (GEORG) | - | 1 | 0 | 0 | n/a | n/a | no |
| Hexion Inc. | - | 1 | 0 | 0 | n/a | n/a | no |
| Hi-Tech Radiators | - | 1 | 0 | 0 | n/a | n/a | no |
| Hills, Inc. | - | 1 | 0 | 0 | n/a | n/a | no |
| Hitachi Energy / Siemens Energy / GE Vernova-Prolec / Hyosung Heavy / HD Hyundai Electric / LS Electric | - | 1 | 0 | 0 | n/a | n/a | no |
| Hitachi Energy India | parent NSE:POWERINDIA | 1 | 0 | 0 | n/a | n/a | no |
| Hosokawa Micron Corp. (including Hosokawa Alpine AG, Germany) | TSE:6277; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Huazheng Electric (Wuhan) | - | 1 | 0 | 0 | n/a | n/a | no |
| Hubbell, ABB, Siemens, Mitsubishi Electric (6503.T), Fuji Electric (6504.T), Delta Electronics (2308.TW), LS Electric (010120.KS), Mersen (MRN.PA), Kehua Data (002335.SZ), Shenzhen Kstar (002518.SZ), Toshiba, Socomec/Riello/Piller (private), HD Hyundai Electric | - | 1 | 0 | 0 | n/a | n/a | no |
| Hunan Gold Corp | SZSE:002155; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Hyosung HICO | parent KRX:298040 | 1 | 0 | 0 | n/a | n/a | no |
| IPG Photonics, Coherent, TRUMPF, Han's Laser (generic industrial laser suppliers) | - | 1 | 0 | 0 | n/a | n/a | no |
| Ilijin Electric | KRX:103590; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Innophos (American Securities) | - | 1 | 0 | 0 | n/a | n/a | no |
| Ipsen International | - | 1 | 0 | 0 | n/a | n/a | no |
| JFE Holdings (JFE Steel) | TSE:5411; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| JSW JFE Electrical Steel (India JV) | parent NSE:JSWSTEEL | 1 | 0 | 0 | n/a | n/a | no |
| JSW Steel (JSW Electrical Steel JV with JFE) | JSWSTEEL (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| JTEKT Thermo Systems (JTEKT Corp) | parent TSE:6473 | 1 | 0 | 0 | n/a | n/a | no |
| Jeryong Electric | KRX:033100; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Jiangsu Shemar Electric | SSE:603530; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Jinbei Electric (金杯电工) | Shenzhen:002533; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Jinduicheng Molybdenum Group | SSE:601958; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| John Cockerill (India Limited) | - | 1 | 0 | 0 | n/a | n/a | no |
| Jwell Extrusion Machinery (Shanghai) | - | 1 | 0 | 0 | n/a | n/a | no |
| KGHM Polska Miedz | WSE:KGH; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| KOREA ELECTRIC POWER CORP | KEP | 1 | 0 | 3 | n/a | n/a | yes |
| Kingboard Holdings / Kingboard Chemical | HKEX:0148 | 1 | 0 | 0 | n/a | n/a | no |
| Kobe Steel (Kobelco isostatic presses) | TSE:5406; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Konoshima Chemical Co., Ltd. | listing not verified (research names TSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Krosaki Harima Corp. | TSE:5352; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Kukdo Chemical | KRX:007690; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Kurimoto, Ltd. | TSE:5602; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Kuroda Precision Industries | - | 1 | 0 | 0 | n/a | n/a | no |
| Kwangmyung Electric | KRX:017040; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| L.A.E. | - | 1 | 0 | 0 | n/a | n/a | no |
| LB Group (Lomon Billions) | SZSE:002601; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Lapp Insulators | - | 1 | 0 | 0 | n/a | n/a | no |
| Larsen & Toubro (Electrical and Automation) | NSE:LT; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Laserline, Lumentum, JPT, Lumibird, Jenoptik, Novanta (scanners) | - | 1 | 0 | 0 | n/a | n/a | no |
| Legrand (Starline busway, Raritan PDUs, UPS) | Euronext Paris:LR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Luvata (copper components for vacuum interrupters) | parent TSE:5711 | 1 | 0 | 0 | n/a | n/a | no |
| MS Bellows | - | 1 | 0 | 0 | n/a | n/a | no |
| MW Components (Servometer, Ameriflex, BellowsTech) | - | 1 | 0 | 0 | n/a | n/a | no |
| Mag Magna Corp | MGNC | 1 | 0 | 1 | $0 | n/a | yes |
| Mangal Electrical Industries | - | 1 | 0 | 0 | n/a | n/a | no |
| Maruwa Co | TSE:5344; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Maruwa Co., Ltd./ADR (CIK 2093667); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Maschinenfabrik Reinhausen GmbH (MR) | - | 1 | 0 | 0 | n/a | n/a | no |
| Maxphotonics | - | 1 | 0 | 0 | n/a | n/a | no |
| Metal-Flex Welded Bellows Inc | - | 1 | 0 | 0 | n/a | n/a | no |
| Metso Corporation | Nasdaq Helsinki:METSO; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mission Critical Group; Toshiba; Ormazabal (Velatia); Lucy Electric; Alfanar; Terasaki; Tavrida | - | 1 | 0 | 0 | n/a | n/a | no |
| Mitsubishi Chemical Group (Mitsubishi Chemical, jER epoxy) | TSE:4188; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Modison Metals Limited | listing not verified (research names BSE / NSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Mosizolyator (Moscow insulator maker) | - | 1 | 0 | 0 | n/a | n/a | no |
| NIOCORP DEVELOPMENTS LTD | NB, NIOBW (type unknown) | 1 | 0 | 3 | n/a | n/a | yes |
| NLMK (VIZ-Stal, Lipetsk) | MOEX:NLMK; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| NLMK / VIZ-Stal; Aperam South America (Timoteo); Acciai Speciali Terni; Tata Steel; Jiugang; Baotou Weifeng; Puyang | - | 1 | 0 | 0 | n/a | n/a | no |
| Nabertherm | - | 1 | 0 | 0 | n/a | n/a | no |
| Nabertherm / Carbolite Gero | - | 1 | 0 | 0 | n/a | n/a | no |
| Nagase & Co (Nagase ChemteX, Denacol) | TSE:8012; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists Nagase & Co., Ltd./ADR (CIK 2092248); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Nara Machinery Co. | - | 1 | 0 | 0 | n/a | n/a | no |
| Neo Performance Materials | TSX:NEO; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Netzsch Group | - | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Kodoshi Corporation | TSE:3891; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Light Metal Holdings | TSE:5703; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Pillar Packing | TSE:6490; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Pneumatic Mfg. (NPK) | - | 1 | 0 | 0 | n/a | n/a | no |
| Nippon Steel, JFE Steel, POSCO, Baosteel (in-house scribing lines) | - | 1 | 0 | 0 | n/a | n/a | no |
| Nissan Chemical Corporation | TSE:4021; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nisshin Engineering | - | 1 | 0 | 0 | n/a | n/a | no |
| Nissin Electric Co., Ltd. (UHV test products) | TSE:6641; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nordic Paper Holding AB | - | 1 | 0 | 0 | n/a | n/a | no |
| Noritake Co | TSE:5331; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Nynas AB | - | 1 | 0 | 0 | n/a | n/a | no |
| Oerlikon (Oerlikon Barmag / Nonwoven) | SIX:OERL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Omicron electronics | - | 1 | 0 | 0 | n/a | n/a | no |
| Other GOES mills (Hualing/Valin 000932, Jiugang 600307, Shougang, thyssenkrupp Electrical Steel, Aperam Imphy, Tata/Cogent, JSW JFE) | - | 1 | 0 | 0 | n/a | n/a | no |
| PPC Insulators | - | 1 | 0 | 0 | n/a | n/a | no |
| PTTX | - | 1 | 0 | 0 | n/a | n/a | no |
| Petro-Canada Lubricants (HF Sinclair) | - | 1 | 0 | 0 | n/a | n/a | no |
| Pfiffner Group (Moser Glaser) | - | 1 | 0 | 0 | n/a | n/a | no |
| Pfisterer Holding SE | listing not verified (research names XETRA); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Pinggao Electric | SSE:600312; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Polynt, Lonza, New Japan Chemical, Dixie Chemical (anhydride hardener makers) | - | 1 | 0 | 0 | n/a | n/a | no |
| Precision Wires India | PRECWIRE (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Prolec GE (GE Vernova) | - | 1 | 0 | 0 | n/a | n/a | no |
| Puyang Refractories Group | SZSE:002225; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Qingdao Yunlu Advanced Materials Technology Co. | Shanghai STAR:688190; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Qualitrol (Fortive; possibly now Ralliant) | - | 1 | 0 | 0 | n/a | n/a | no |
| Quintus Technologies | - | 1 | 0 | 0 | n/a | n/a | no |
| RHI Magnesita N.V. | LSE:RHIM; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Ram Ratna Wires | RAMRAT (listings unpaired: NSE / BSE); not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Reifenhauser Group (Reicofil) | - | 1 | 0 | 0 | n/a | n/a | no |
| SASOL LTD | SSL, SASOF (type unknown) | 1 | 0 | 0 | n/a | n/a | no |
| SGB-SMIT, Efacec, Tamini (Terna), Pennsylvania Transformer, JSHP | - | 1 | 0 | 0 | n/a | n/a | no |
| SMS group GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Sakai Chemical Industry Co. | TSE:4078; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Schunk Technical Ceramics | - | 1 | 0 | 0 | n/a | n/a | no |
| Schweitzer Engineering Laboratories (SEL), Camlin, Beckwith, Basler, Siemens, ABB, Eaton, Littelfuse (relays) | - | 1 | 0 | 0 | n/a | n/a | no |
| Sendzimir (Sendzimir Inc., licensor of the 20-high design) | - | 1 | 0 | 0 | n/a | n/a | no |
| Senior plc (Senior Flexonics) | LSE:SNR; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Shaanxi Baoguang | SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Shandong/Jiangsu Huaming Power Equipment (华明装备) | SZSE:002270; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Shanghai Chenhua Science Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Shanghai Gehang Vacuum | - | 1 | 0 | 0 | n/a | n/a | no |
| Shanghai Huaming Power Equipment (Huaming) | SZSE:002270; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Shell, Idemitsu, ENEOS, Sinopec, PetroChina Kunlun, Apar Industries, Gandhar Oil, Savita Oil | - | 1 | 0 | 0 | n/a | n/a | no |
| Shenyang Hengjin Vacuum Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| Shenzhen Great Precision Ceramic | - | 1 | 0 | 0 | n/a | n/a | no |
| Shin-Etsu Chemical | SHECF (type unknown), TSE:4063; not registered for SEC periodic reports (F-6EF 0001193805-26-000568 2026-05-05); no verified US equity line | 1 | 0 | 0 | n/a | n/a | no |
| Shinagawa Refractories | TSE:5351; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Sigmanetics | - | 1 | 0 | 0 | n/a | n/a | no |
| Soenen | - | 1 | 0 | 0 | n/a | n/a | no |
| Sryeo Electronic Paste | - | 1 | 0 | 0 | n/a | n/a | no |
| Stalprodukt S.A. | WSE:STP; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo Chemical | TSE:4005; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo Electric Industries | TSE:5802; SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-14, lists SUMITOMO ELECTRIC INDUSTRIES LTD/ADR/ (CIK 95227); not verified as this company) | 1 | 0 | 0 | n/a | n/a | no |
| Sumitomo/other: Tokuyama, Tosoh, Resonac, Hindalco, Nabaltec, Alteo, Sinocera, Chalco (not verified) | - | 1 | 0 | 0 | n/a | n/a | no |
| Suzhou Silver Technology | - | 1 | 0 | 0 | n/a | n/a | no |
| TARIL (Transformers and Rectifiers India) | - | 1 | 0 | 0 | n/a | n/a | no |
| TBEA Co. | SSE:600089; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| TRUMPF | - | 1 | 0 | 0 | n/a | n/a | no |
| Taimei Chemicals | - | 1 | 0 | 0 | n/a | n/a | no |
| Taiyo Nippon Sanso (Nippon Sanso Holdings) | TSE:4091; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Tayca Corp | TSE:4027; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Telesat Corp | TSAT | 1 | 0 | 1 | n/a | n/a | yes |
| Tenova LOI Thermprocess (Techint Group, private) | - | 1 | 0 | 0 | n/a | n/a | no |
| Third-party surface-treatment chemical houses (Henkel Bonderite, Chemetall/BASF-origin, Nihon Parkerizing TSE:4095, Nippon Paint Surf Chemicals) as possible coating-liquid suppliers | - | 1 | 0 | 0 | n/a | n/a | no |
| Titan America SA | TTAM | 1 | 0 | 4 | n/a | n/a | yes |
| Titan Kogyo | TSE:4098; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Titan Kogyo K.K. | TSE:4098; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Transformers and Rectifiers (India) | NSE:TARIL; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Trench Group (incl. HSP US, Hochspannungsgeraete Porz) | - | 1 | 0 | 0 | n/a | n/a | no |
| Tsukishima Kikai Co. | TSE:6332; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| ULTRAPAR HOLDINGS INC | UGP | 1 | 0 | 3 | n/a | n/a | yes |
| ULVAC, Inc. | Tokyo Stock Exchange:6728; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Unnamed vendor of a 'Laser Scribing System' (Google Sites page) | - | 1 | 0 | 0 | n/a | n/a | no |
| Vaisala | Nasdaq Helsinki:VAIAS; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Valmet Oyj | Nasdaq Helsinki:VALMT; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Vesuvius plc | LSE:VSVS; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Voith GmbH (including Toscotec and BTG) | - | 1 | 0 | 0 | n/a | n/a | no |
| WEG | B3:WEGE3; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Wieland-Werke | - | 1 | 0 | 0 | n/a | n/a | no |
| Witzenmann GmbH | - | 1 | 0 | 0 | n/a | n/a | no |
| Wuhan Feite | - | 1 | 0 | 0 | n/a | n/a | no |
| Wuhan Raycus Fiber Laser Technologies | SZSE:300747; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Wukai Electric / ZMD (Chinese OLTC makers) | - | 1 | 0 | 0 | n/a | n/a | no |
| Xiamen Tungsten | SSE:600549; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| YIBO Machinery (China) | - | 1 | 0 | 0 | n/a | n/a | no |
| Zhejiang Baoguang (宝光股份, Baoguang Co.) | SSE:600379; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Zhejiang Chint Electrics | SSE:601877; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Zhejiang Hongyuan (Hongyuan Co., 宏远股份) | Beijing Stock Exchange:920018; not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-14) | 1 | 0 | 0 | n/a | n/a | no |
| Zhongneng Xingong Power Technology (Wuhan) | - | 1 | 0 | 0 | n/a | n/a | no |
| thyssenkrupp Polysius (thyssenkrupp Industrial Solutions) | - | 1 | 0 | 0 | n/a | n/a | no |
| von Roll / Isovolta | - | 1 | 0 | 0 | n/a | n/a | no |

## Judged unrelated

365 filings used the part's words with another meaning and are left out above:

- NVIDIA CORP, AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Quote is XBRL cover-page boilerplate, not electrical distribution.
- Arista Networks, Inc., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Quote is the Rule 405 cover-page checkbox; networking vendor, no electrical distribution.
- Ambiq Micro, Inc., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate; low-power chip company.
- Bloom Energy Corp, AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only; fuel-cell maker, not this demand node.
- GRAHAM CORP, AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- NETGEAR, INC., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- Snowflake Inc., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate; software company.
- Alternus Clean Energy, Inc., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- ESS Tech, Inc., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- ANALOG DEVICES INC, AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- ASE Technology Holding Co., Ltd., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- QUANTUM CORP /DE/, AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- ZenaTech, Inc., AI data center electrical distribution demand (grid interconnection, on-site substations, white-space power): Cover-page boilerplate quote only.
- ESPEY MFG & ELECTRONICS CORP, Large power transformers and generator step-up units (>=100 MVA, 115-765 kV): Makes small power-supply-type transformers, not 100 MVA+ grid units.
- BEL FUSE INC /NJ, Large power transformers and generator step-up units (>=100 MVA, 115-765 kV): Its power transformers are small board-level magnetics, not grid units.
- D-MARKET Electronic Services & Trading, Large power transformers and generator step-up units (>=100 MVA, 115-765 kV): E-commerce company; quote is an executive biography.
- LEAR CORP, Busway, bus duct, UPS, static switches and PDUs (white-space power): Automotive vehicle electronics PDUs, not data center power distribution.
- Piedmont Lithium Inc., Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- Almonty Industries Inc., Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- Elevra Lithium Ltd, Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- FURY GOLD MINES LTD, Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- HARMONY GOLD MINING CO LTD, Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- MAC Copper Ltd, Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- Sibanye Stillwater Ltd, Laminated transformer cores (cut, stacked, step-lap): Geological drill core cutting.
- LENSAR, Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes' in ophthalmic laser company text.
- PELOTON INTERACTIVE, INC., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; fitness company.
- Tecnoglass Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes' in a swap rate sentence.
- ACCURAY INC, Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; radiation therapy company.
- Novelis Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; aluminum rolling, not electrical steel.
- Compass Diversified Holdings, Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes' in bankruptcy stay text.
- Fortinet, Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the word 'goes' in risk text; cybersecurity.
- Evolv Technologies Holdings, Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'.
- Ameritek Ventures, Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'.
- CAMECO CORP, Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; uranium miner.
- ENERGY FUELS INC, Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; uranium/REE mill.
- EvoAir Holdings Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; climate text.
- RxSight, Inc., Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the verb 'goes'; medical device.
- BIO KEY INTERNATIONAL INC, Grain-oriented electrical steel (GOES), especially high-permeability domain-refined grades: Matches the word 'goes' in boilerplate; biometrics.
- LIQUIDMETAL TECHNOLOGIES INC, Amorphous metal ribbon (iron-based, e.g. Metglas): Makes bulk amorphous alloy parts (not iron-based transformer ribbon); different product.
- CapsoVision, Inc, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC means CT colonography (virtual colonoscopy), a medical test.
- Sidus Space Inc., Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC is a related-party sublandlord entity, not a cable.
- OPAL Fuels Inc., Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): ArcLight CTC Holdings is an investor entity name.
- Cytosorbents Corp, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC Registry is a clinical registry for CytoSorb.
- IOVANCE BIOTHERAPEUTICS, INC., Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): iCTC is the Iovance Cell Therapy Center.
- Protagenic Therapeutics, Inc.\new, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC North GmbH is a contract research organization in XBRL tags.
- BioXcel Therapeutics, Inc., Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC means circulating tumor cells.
- Check-Cap Ltd, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC is CT colonography in a CRC screening comparison.
- HUTCHMED (China) Ltd, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC is a toxicity grading term (Common Terminology Criteria).
- Restaurant Brands International Inc., Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC is Canadian Tire Corporation in an executive biography.
- Restaurant Brands International Limited Partnership, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC is Canadian Tire Corporation in an executive biography.
- SASOL LTD, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC means contributed tax capital.
- CNBX Pharmaceuticals Inc., Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC means circulating tumor cells.
- Nikola Corp, Windings: copper magnet wire, paper-insulated wire and continuously transposed cable (CTC): CTC is the California Transportation Commission.
- Installed Building Products, Inc., Transformer board, pressboard and insulation paper (cellulose): Installs fiberglass and cellulose building insulation; not transformer board or paper.
- Element Solutions Inc, High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: Circuit-board chemistry; generic 'insulating materials' phrase.
- TOWER SEMICONDUCTOR LTD, High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: Semiconductor wafer layers of insulating materials.
- LAM RESEARCH CORP, High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: Semiconductor dielectric etch equipment.
- Advanced Biomed Inc., High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: MEMS and biomedical microstructure materials.
- BETTERWARE DE MEXICO, S.A.P.I. DE C.V, High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: Building insulation mention in a sustainability section.
- PV Nano Cell, Ltd., High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: Printed electronics inks.
- Qnity Electronics, Inc., High-voltage transformer bushings (oil-impregnated paper, resin-impregnated paper and synthetic) and their insulating materials: Semiconductor packaging dielectrics.
- ESPEY MFG & ELECTRONICS CORP, On-load tap changers and de-energized tap changers for power transformers: Makes small electronic power transformers and supplies; no tap changers.
- BEL FUSE INC /NJ, On-load tap changers and de-energized tap changers for power transformers: Small signal and power magnetics, not grid power transformers.
- D-MARKET Electronic Services & Trading, On-load tap changers and de-energized tap changers for power transformers: Executive biography mentions a GE power transformers product line.
- BROADWIND, INC., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Phrase is only a subsidiary name (Broadwind Heavy Fabrications, now discontinued); no transformer tank or radiator product shown.
- STANDARD MOTOR PRODUCTS, INC., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Automotive engine-cooling radiators, not transformer radiators.
- WESTINGHOUSE AIR BRAKE TECHNOLOGIES CORP, Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): L&M Radiator makes heavy-duty mining equipment radiators, not transformer radiators.
- INNEOVA Holdings Ltd, Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Automotive aftermarket radiators distributor.
- Driven Brands Holdings Inc., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Automotive radiator retail/distribution.
- Novelis Inc., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Aluminum sheet for automotive radiators and HVAC, not transformer radiators.
- ADVANCE AUTO PARTS INC, Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Automotive parts retailer.
- Liberty Energy Inc., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Wartsila supply contract for gas-engine power generation radiators, not transformer radiators.
- Polestar Automotive Holding UK PLC, Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Car design commentary about radiators in combustion engines.
- FORUM ENERGY TECHNOLOGIES, INC., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Oilfield stimulation equipment radiators, not transformer cooling.
- ProFrac Holding Corp., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Frac fleet diesel-engine radiators.
- TEREX CORP, Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Steelweld makes heavy fabrications for Terex machinery products, not transformer tanks.
- ADVENT TECHNOLOGIES HOLDINGS, INC., Tanks, radiators and heavy steel fabrication (transformer tanks, covers, conservators): Fuel cell vehicle radiators.
- Emergent BioSolutions Inc., Insulating oil: naphthenic mineral oil, natural esters and synthetic esters: Credit agreement hazardous-materials boilerplate.
- GOLAR LNG LTD, Insulating oil: naphthenic mineral oil, natural esters and synthetic esters: Hazardous-substances definition boilerplate in a contract.
- NeoVolta Inc., Insulating oil: naphthenic mineral oil, natural esters and synthetic esters: Hazardous-substances definition boilerplate in a lease exhibit.
- New Fortress Energy Inc., Insulating oil: naphthenic mineral oil, natural esters and synthetic esters: Hazardous-substances definition boilerplate in an asset purchase agreement.
- Element Solutions Inc, Copper and aluminum conductor (bar, rod, busbar stock): Sells copper interconnect plating chemistry for semiconductors, not conductor rod or bar.
- Aptiv PLC, Copper and aluminum conductor (bar, rod, busbar stock): Hit is XBRL hedging member tags (CopperMember); Aptiv is a buyer of copper, not a maker.
- MSC INCOME FUND, INC., Copper and aluminum conductor (bar, rod, busbar stock): Hit is a portfolio company name (Copper Trail Fund) in a BDC schedule of investments.
- Novelis Inc., Copper and aluminum conductor (bar, rod, busbar stock): Hit is XBRL tags for copper and zinc forward contracts; Novelis makes rolled aluminum sheet, not conductor stock.
- LSB INDUSTRIES, INC., Copper and aluminum conductor (bar, rod, busbar stock): Sells ammonium nitrate (ANS) to a copper mining customer; no copper conductor product.
- PREFORMED LINE PRODUCTS CO, Copper and aluminum conductor (bar, rod, busbar stock): Copper refers to copper splice closures for communication lines, not conductor stock.
- OPTICAL CABLE CORP, Copper and aluminum conductor (bar, rod, busbar stock): Sells copper data communication cabling, which is a different product from conductor rod or bar.
- METHODE ELECTRONICS INC, Copper and aluminum conductor (bar, rod, busbar stock): Copper media refers to high-speed data networking interfaces, not conductor stock.
- Main Street Capital CORP, Copper and aluminum conductor (bar, rod, busbar stock): Hit is a portfolio company name (Copper Trail Fund) in XBRL listings of a BDC's investments.
- Energy Recovery, Inc., High-voltage porcelain, alumina ceramic and silicone-rubber housings: Makes alumina ceramic parts in-house for its own pressure exchanger, not high-voltage insulators or housings.
- Alcoa Corp, Core cutting and stacking lines and slitting/annealing lines: Slitting lines are aluminum rolling operations that went to Kaiser; not electrical steel core lines.
- PROKIDNEY CORP., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Vapor phase liquid nitrogen shipping for cell therapy, not transformer drying.
- Tronox Holdings plc, Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Vapor-phase oxidation of TiCl4 in titanium dioxide pigment production, not transformer drying.
- Allogene Therapeutics, Inc., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Vapor phase of liquid nitrogen for cell storage, not transformer drying.
- BRAINSTORM CELL THERAPEUTICS INC., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Vapor phase of liquid nitrogen for cell storage, not transformer drying.
- Austin Gold Corp., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Vapor phase soil geochemistry in gold exploration, not transformer drying.
- Inmune Bio, Inc., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Vapor phase nitrogen storage of a cell therapy, not transformer drying.
- Cryoport, Inc., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Cryogenic vapor-phase shipping logistics for life sciences; no quote and no link to transformer drying.
- DAQO NEW ENERGY CORP., Coil winding and vapor-phase drying / vacuum drying ovens, test labs (impulse, short-circuit): Polysilicon producer; the single hit has no quote and is unrelated to transformer drying or test labs.
- Tronox Holdings plc, High-purity, controlled-reactivity MgO annealing separator: 'High-purity' refers to rare earth oxides and TiO2; no MgO annealing separator.
- Ultra Clean Holdings, Inc., High-purity, controlled-reactivity MgO annealing separator: Semiconductor equipment subsystems; 'high-purity' is gas/fluid delivery boilerplate.
- LSB INDUSTRIES, INC., High-purity, controlled-reactivity MgO annealing separator: Nitrogen chemicals maker; 'high-purity' is unrelated to MgO.
- ENTEGRIS INC, High-purity, controlled-reactivity MgO annealing separator: Semiconductor materials; high-purity packaging and CMP products, not MgO.
- CF Industries Holdings, Inc., High-purity, controlled-reactivity MgO annealing separator: High-purity urea/DEF, a fertilizer product, not MgO.
- AXT INC, High-purity, controlled-reactivity MgO annealing separator: Compound semiconductor substrates; 'high-purity' materials, not MgO.
- OFS Capital Corp, High-purity, controlled-reactivity MgO annealing separator: BDC; quote is about a portfolio company making pharmaceutical ingredients.
- FREEPORT-MCMORAN INC, High-purity, controlled-reactivity MgO annealing separator: High-purity molybdenum concentrate; not MgO.
- SOLESENCE, INC., High-purity, controlled-reactivity MgO annealing separator: Nanoparticle coatings for personal care; generic 'high-purity' wording.
- UNITED THERAPEUTICS Corp, High-purity, controlled-reactivity MgO annealing separator: Pharma; generic 'high-purity' wording.
- AdvanSix Inc., High-purity, controlled-reactivity MgO annealing separator: Nylon/caprolactam chemicals; high-purity applications, not MgO.
- Bon Natural Life Ltd, High-purity, controlled-reactivity MgO annealing separator: Natural ingredients maker; generic 'high-purity' wording.
- GREENWAY TECHNOLOGIES INC, High-purity, controlled-reactivity MgO annealing separator: Gas-to-liquids technology; generic 'high-purity' wording.
- RAYONIER ADVANCED MATERIALS INC., High-purity, controlled-reactivity MgO annealing separator: High-purity cellulose, not MgO; no magnesium oxide hits in filing.
- Avantor, Inc., High-purity, controlled-reactivity MgO annealing separator: Lab/biopharma supplier; high-purity reagents, no MgO separator.
- RADIUS RECYCLING, INC., Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel: Scrap recycler running its own rolling mill for rebar; utilization stat, not a mill builder.
- Alcoa Corp, Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel: Aluminum producer; quote is about sale of the Warrick Rolling Mill.
- GULF ISLAND FABRICATION INC, Reversing cold rolling mills (Sendzimir 20-high, SMS, Primetals) for thin silicon steel: Fabricator rolling steel plate into tubular sections in its own small rolling mill.
- U.S. Lighting Group, Inc., Porcelain and silicone-composite housings for bushings: Fiberglass RV/marine/composite housing products, not high-voltage bushing housings.
- INNOVATE Corp., Precision contact, insulating-cylinder and drive components (insulation laminates, silver-plated contacts): 'Precision contact cooling' is a skin-treatment device at a subsidiary, nothing to do with OLTC contacts.
- EVERSPIN TECHNOLOGIES INC., Endurance, dielectric and mechanical test rigs for OLTCs: Memory endurance of MRAM chips, not test rigs.
- EQUINOR ASA, Endurance, dielectric and mechanical test rigs for OLTCs: Northern Endurance Partnership is a CO2 storage project.
- Motorsport Games Inc., Endurance, dielectric and mechanical test rigs for OLTCs: Endurance race (Le Mans) video game licensing.
- Stardust Power Inc., Endurance, dielectric and mechanical test rigs for OLTCs: XBRL entity name 'Endurance Antarctica Partners' boilerplate.
- ARES CAPITAL CORP, Endurance, dielectric and mechanical test rigs for OLTCs: Portfolio company named Endurance PT Technology in a loan schedule.
- HEALTHY EXTRACTS INC., Endurance, dielectric and mechanical test rigs for OLTCs: Sports endurance supplement, unrelated.
- ASE Technology Holding Co., Ltd., Endurance, dielectric and mechanical test rigs for OLTCs: Semiconductor endurance testing of chips; not OLTC test rigs.
- Better Choice Co Inc., Endurance, dielectric and mechanical test rigs for OLTCs: Former company name 'Sports Endurance'.
- EHang Holdings Ltd, Endurance, dielectric and mechanical test rigs for OLTCs: UAV flight endurance time.
- EKSO BIONICS HOLDINGS, INC., Endurance, dielectric and mechanical test rigs for OLTCs: Exoskeletons augmenting human endurance.
- Ferrari N.V., Endurance, dielectric and mechanical test rigs for OLTCs: Endurance racing championship.
- Penguin Solutions, Inc., Endurance, dielectric and mechanical test rigs for OLTCs: Stratus ztC Endurance is a server product trademark.
- SOLAREDGE TECHNOLOGIES, INC., Endurance, dielectric and mechanical test rigs for OLTCs: High Temperature Endurance test of its own inverters; not a rig maker for OLTCs.
- ZenaTech, Inc., Endurance, dielectric and mechanical test rigs for OLTCs: Drone flight endurance.
- Amprius Technologies, Inc., Endurance, dielectric and mechanical test rigs for OLTCs: Battery-enabled flight range endurance.
- KEWAUNEE SCIENTIFIC CORP /DE/, Bushing-grade epoxy resin, hardener and filler casting systems: Lab furniture with epoxy resin work surfaces; not a resin system supplier.
- VIRCO MFG CORPORATION, Bushing-grade epoxy resin, hardener and filler casting systems: School furniture with epoxy resin table tops.
- HEXCEL CORP /DE/, Bushing-grade epoxy resin, hardener and filler casting systems: Epoxy resin systems for aerospace prepregs, a different grade and use than bushing casting systems.
- Fenbo Holdings Ltd, Condenser-core winding machines, vacuum impregnation and curing autoclaves: Lists heater winding machines among its own production equipment (buyer of generic machinery); not condenser-core winding or impregnation equipment.
- IPERIONX Ltd, Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals: Glossary abbreviation list of a titanium metal developer.
- ASPEN AEROGELS INC, Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals: Hazardous-substances regulatory boilerplate.
- Compass Diversified Holdings, Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals: Consumer-brand marketing comparing ingredients.
- GRAFTECH INTERNATIONAL LTD, Separator additives (TiO2, Sb/Sr/B compounds, rare-earth compounds) and phosphate/colloidal-silica coating chemicals: Graphite electrode maker listing TiO2 production as an end use, not a separator-additive link.
- COMPX INTERNATIONAL INC, Stainless steel welded or hydroformed metal bellows: Stainless marine exhaust systems, not bellows.
- NL INDUSTRIES INC, Stainless steel welded or hydroformed metal bellows: Repeats CompX marine stainless exhaust description.
- TOMI Environmental Solutions, Inc., Stainless steel welded or hydroformed metal bellows: Stainless steel disinfectant applicator.
- VALHI INC /DE/, Stainless steel welded or hydroformed metal bellows: CompX marine stainless exhaust description.
- TREX CO INC, Stainless steel welded or hydroformed metal bellows: Decking railing infill.
- TENARIS SA, Phosphate/colloidal-silica tension insulation coating chemistry: Pipe coating for oil and gas (anticorrosion, thermal insulation coatings), not electrical steel tension coating.
- ENCISION INC, Phosphate/colloidal-silica tension insulation coating chemistry: Surgical electrode insulation coating, nothing to do with grain-oriented electrical steel.
- CRISPR Therapeutics AG, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Biological low oxygen (hemoglobin) context.
- INTENSITY THERAPEUTICS, INC., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Tumor hypoxia, not chromium powder.
- BioRestorative Therapies, Inc., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Hypoxic stem cell culture, not chromium.
- IPERIONX Ltd, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Low-oxygen titanium powder process, not chromium powder.
- Adicet Bio, Inc., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Tumor hypoxia in T cell therapy.
- Beam Therapeutics Inc., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Sickle cell disease low-oxygen context.
- Fulcrum Therapeutics, Inc., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Sickle cell disease low-oxygen context.
- JinkoSolar Holding Co., Ltd., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Low-oxygen silicon wafers, not chromium powder.
- CYANOTECH CORP, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Microalgae nutrition producer; low oxygen is a cultivation term, no chromium powder.
- Genenta Science S.p.A., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Tumor hypoxia in cell therapy.
- Sibanye Stillwater Ltd, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: PGM/gold miner; checked filing, no chromium powder or low oxygen passages found.
- VAPOTHERM INC, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Medical high-flow oxygen therapy.
- VERTEX PHARMACEUTICALS INC / MA, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Sickle cell disease low-oxygen context.
- Zhong Yuan Bio-Technology Holdings Ltd, High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Nervonic acid and hypoxia in rats.
- CervoMed Inc., High-purity chromium powder/metal (low-oxygen, low-gas) for CuCr: Hypoxia-related drug candidate, not chromium.
- KEWAUNEE SCIENTIFIC CORP /DE/, Filled epoxy resin and anhydride hardener for vacuum impregnation: Lab furniture maker using epoxy resin work surfaces; it has no role in electrical insulation resin.
- VIRCO MFG CORPORATION, Filled epoxy resin and anhydride hardener for vacuum impregnation: Furniture maker with epoxy resin table tops; unrelated to bushing insulation resin.
- CEMEX SAB DE CV, Separator additives (TiO2, boron, Sr, Sb and sulfur compounds): Sulfur compounds are cement-plant emissions, not a steel separator additive.
- Orion S.A., Separator additives (TiO2, boron, Sr, Sb and sulfur compounds): Sulfur compounds are carbon-black exhaust pollutants, unrelated to MgO additives.
- TECOGEN INC., Separator additives (TiO2, boron, Sr, Sb and sulfur compounds): Sulfur compounds are catalyst poisons in engine exhaust treatment.
- EnLink Midstream, LLC, Separator additives (TiO2, boron, Sr, Sb and sulfur compounds): Sulfur compounds are contaminants in natural gas streams.
- Paragon 28, Inc., Vacuum-grade aluminothermic or electrolytic chromium metal: Cobalt chromium alloy used in 3D-printed orthopedic implants, not chromium metal feedstock.
- Clean Energy Fuels Corp., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Natural gas fuel seller mentioning hydrogen vehicles; nothing on de-gassing furnaces.
- GLOBAL PARTNERS LP, Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Motor fuel risk factor mentioning hydrogen-powered vehicles.
- Ballard Power Systems Inc., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Hydrogen fuel cell maker; forward-looking boilerplate, not furnaces.
- Acrivon Therapeutics, Inc., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Drug exclusivity boilerplate about hydrogen bonds in an active moiety.
- Bloom Energy Corp, Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Makes fuel cells and electrolyzers producing hydrogen, not de-gassing furnaces or powder lines.
- C4 Therapeutics, Inc., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Drug exclusivity boilerplate about hydrogen bonds.
- FUELCELL ENERGY INC, Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Fuel cell power and hydrogen producer; not furnace equipment.
- HF Sinclair Corp, Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Glossary definition of catalytic reforming producing hydrogen in a refinery.
- Marathon Petroleum Corp, Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Risk factor on hydrogen or ammonia fuels reducing demand for liquid fuels.
- UroGen Pharma Ltd., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Drug exclusivity boilerplate about hydrogen bonds.
- NewAmsterdam Pharma Co N.V., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Drug exclusivity boilerplate about hydrogen bonds.
- Vistagen Therapeutics, Inc., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Drug exclusivity boilerplate about hydrogen bonds.
- EMBRAER S.A., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Aircraft maker analysing hydrogen or dual-fuel turbines; not furnaces.
- INNIO N.V., Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Makes hydrogen-ready engines; unrelated to de-gassing furnaces or atomising lines.
- PPL Corp, Hydrogen or vacuum de-gassing furnaces and crushing, atomising and sieving lines: Utility rate-case text about future hydrogen use in a gas system.
- Dragonfly Energy Holdings Corp., Graphite or molybdenum hot zones and insulation: Battery maker; graphite appears only as an anode material in a cell description.
- GRAPHJET TECHNOLOGY, Graphite or molybdenum hot zones and insulation: Proposed graphene/graphite from biomass for batteries, pre-revenue; not furnace hot zones or insulation.
- NOVONIX Ltd, Graphite or molybdenum hot zones and insulation: Makes synthetic graphite anode material for batteries; quote is a tax-credit risk factor, not furnace hot zone graphite.
- WESTWATER RESOURCES, INC., Graphite or molybdenum hot zones and insulation: Battery-grade graphite development plus exploration risk language; no hot-zone product.
- J-Star Holding Co., Ltd., Graphite or molybdenum hot zones and insulation: Graphite or wood composite processing for rackets, sporting goods.
- Nouveau Monde Graphite Inc., Graphite or molybdenum hot zones and insulation: Match is the company name on an annual information form cover; it develops battery anode graphite, not hot zones.
- SES AI Corp, Graphite or molybdenum hot zones and insulation: Battery developer; graphite anodes mentioned as conventional Li-ion chemistry.
- Graphite Bio, Inc., Graphite or molybdenum hot zones and insulation: Gene-editing biotech; match is the company name and XBRL boilerplate.
- BWX Technologies, Inc., Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean-room refers to nuclear component assembly, not kiln lining.
- ILLINOIS TOOL WORKS INC, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Generic segment list with clean room contamination-control products; no kiln lining.
- Ultra Clean Holdings, Inc., Clean, low-contamination kiln lining and heat-resistant alloy tubes: Match is the company name on the cover page; it makes semiconductor gas delivery subsystems.
- Constellation Energy Corp, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean Energy Center name in a glossary; power generator.
- Element Solutions Inc, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean-up costs for site remediation.
- GENERAC HOLDINGS INC., Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean energy product warranty provision.
- VALERO ENERGY CORP/TX, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Refinery kept in a clean idled condition.
- Village Farms International, Inc., Clean, low-contamination kiln lining and heat-resistant alloy tubes: VF Clean Energy subsidiary name.
- HF Sinclair Corp, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean Air Act and Clean Air Agency references.
- DOVER Corp, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean Energy Fueling segment XBRL tags.
- CF Industries Holdings, Inc., Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean energy mission statement; ammonia producer.
- Energy Vault Holdings, Inc., Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean-energy tax credit risk language.
- GRAHAM CORP, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean energy market commentary; makes heat transfer and vacuum equipment, not kiln linings.
- ARES CAPITAL CORP, Clean, low-contamination kiln lining and heat-resistant alloy tubes: Portfolio company names in XBRL (AMCP Clean Acquisition).
- Nextracker Inc., Clean, low-contamination kiln lining and heat-resistant alloy tubes: Clean energy 45X tax credit discussion; solar trackers.
- CASTLE BIOSCIENCES INC, High-power short-circuit, dielectric and arc-flash test laboratories: Diagnostics company; 'test laboratories' means clinical labs.
- Guardant Health, Inc., High-power short-circuit, dielectric and arc-flash test laboratories: Cancer diagnostics; clinical test laboratories.
- RBC Bearings INC, High-power short-circuit, dielectric and arc-flash test laboratories: Bearing maker with internal materials test labs, not switchgear certification.
- UNIVERSAL DISPLAY CORP \PA\, High-power short-circuit, dielectric and arc-flash test laboratories: OLED opto-electronic test labs, not high-power switchgear testing.
- Heart Test Laboratories, Inc., High-power short-circuit, dielectric and arc-flash test laboratories: Company name match only; medical heart-testing device company.
- ALBEMARLE CORP, High-power short-circuit, dielectric and arc-flash test laboratories: Mining technical report table of contents; analytical labs for ore samples.
- Atlas Lithium Corp, High-power short-circuit, dielectric and arc-flash test laboratories: Mining technical report table of contents; sample analysis labs.
- AVITA Medical, Inc., High-power short-circuit, dielectric and arc-flash test laboratories: Medical device; third-party quality test laboratories.
- HARMONY GOLD MINING CO LTD, High-power short-circuit, dielectric and arc-flash test laboratories: Mining technical report table of contents; metallurgical test labs.
- Sigma Lithium Corp, High-power short-circuit, dielectric and arc-flash test laboratories: Mining technical report table of contents; sample analysis labs.
- NORTHERN TECHNOLOGIES INTERNATIONAL CORP, Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper: Corrosion-inhibiting (VCI) packaging compounds; kraft paper here is packaging, not transformer insulation.
- Ingevity Corp, Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper: Crude tall oil chemicals derived from kraft pulp mill co-product; not insulation paper.
- INTER PARFUMS INC, Wire enamel varnish (polyesterimide, polyamide-imide) and thermally upgraded kraft paper: Perfume company wrapping promotional items in kraft paper.
- Element Solutions Inc, Copper and aluminium busbar, bar and sheet: Copper interconnect plating chemistry for semiconductors, not busbar.
- MSC INCOME FUND, INC., Copper and aluminium busbar, bar and sheet: BDC schedule of investments; 'Copper Trail' is a fund name.
- LSB INDUSTRIES, INC., Copper and aluminium busbar, bar and sheet: Sells ammonium nitrate to a copper mining customer.
- PREFORMED LINE PRODUCTS CO, Copper and aluminium busbar, bar and sheet: Copper splice closures for telecom; not busbar.
- OPTICAL CABLE CORP, Copper and aluminium busbar, bar and sheet: Copper data communication cabling, not busbar.
- METHODE ELECTRONICS INC, Copper and aluminium busbar, bar and sheet: Copper-media networking interface products, not busbar.
- Main Street Capital CORP, Copper and aluminium busbar, bar and sheet: BDC investment schedule; 'Copper Trail' is a fund name.
- Ballard Power Systems Inc., IGBT/SiC power modules and film capacitors for UPS: Fuel cell power modules, not IGBT/SiC.
- Eaton Corp plc, IGBT/SiC power modules and film capacitors for UPS: Hit is a stake in a firm assembling data-center e-house power modules, not semiconductor modules.
- Nikola Corp, IGBT/SiC power modules and film capacitors for UPS: Fuel cell power modules in risk-factor boilerplate.
- HEICO CORP, IGBT/SiC power modules and film capacitors for UPS: Microwave power modules for aerospace/defense.
- Wallbox N.V., IGBT/SiC power modules and film capacitors for UPS: EV charger with internal charging power modules, not semiconductor modules.
- Capstone Green Energy Holdings, Inc., IGBT/SiC power modules and film capacitors for UPS: Microturbine power modules, not semiconductors.
- Mingteng International Corp Inc., Plate cutting, bending and robotic welding lines; shot blasting and paint lines; stress-relief furnaces: Mold maker; the quote is a patent-list entry for a steel plate cutting device used in its own mold manufacturing, not a plate-cutting or welding line it sells.
- Integer Holdings Corp, High-voltage capacitors, resistors and measuring dividers for impulse generators: Its high voltage capacitors are components for implantable cardiac devices, not impulse-generator capacitors or dividers.
- HARMONY GOLD MINING CO LTD, Continuous copper rod casting and rolling lines (Southwire SCR, Contirod type): 'Continuous copper production' refers to the CSA copper mine, not casting-line equipment.
- GRAPHJET TECHNOLOGY, Naphthenic base oil (special crude and hydrotreating): Match is a director's biography mentioning another company.
- HONEYWELL INTERNATIONAL INC, Copper-tungsten and silver-plated copper contact stock: Copper and tungsten salts appear only as raw-material cost inputs in its Process Automation and Technology segment, not as contact stock.
- CIRRUS LOGIC, INC., High-voltage impulse and AC dielectric test sources: 'Assembly and test sources' means semiconductor back-end suppliers, not high-voltage test equipment.
- Amprius Technologies, Inc., Graphite and molybdenum hot-zone insulation and heating elements: Battery maker comparing to graphite lithium-ion anodes; not furnace hot-zone.
- CARLISLE COMPANIES INC, Graphite and molybdenum hot-zone insulation and heating elements: Graphite polystyrene insulation foam for buildings, unrelated to furnace hot zones.
- ESS Tech, Inc., Graphite and molybdenum hot-zone insulation and heating elements: Flow battery maker using graphite as a raw material in its own product.
- Enovix Corp, Graphite and molybdenum hot-zone insulation and heating elements: Battery maker; graphite is an anode material in its cells.
- Dragonfly Energy Holdings Corp., Graphite and molybdenum hot-zone insulation and heating elements: Battery maker; graphite anode comment only.
- Energy Vault Holdings, Inc., Graphite and molybdenum hot-zone insulation and heating elements: Risk factor on China graphite export controls for batteries.
- MAGNA INTERNATIONAL INC, Graphite and molybdenum hot-zone insulation and heating elements: Auto supplier exhibit PDF with empty quote and no graphite hot-zone product found.
- Solidion Technology Inc., Graphite and molybdenum hot-zone insulation and heating elements: Battery anode material discussion, not furnace hot-zone.
- Brookfield Business Partners L.P., Graphite and molybdenum hot-zone insulation and heating elements: XBRL member tags for GrafTech holding, no product statement.
- HIGHWAY HOLDINGS LTD, Coil winding machines and VPD/vacuum drying autoclaves: Makes stepping motors with its own coil winding process; does not sell winding machines.
- INTEST CORP, Impulse generators and HV test equipment: Semiconductor ATE thermal and test equipment, not HV impulse generators.
- BUTLER NATIONAL CORP, Impulse generators and HV test equipment: Avionics maker listing generic test equipment among products; not HV.
- CareView Communications Inc, Impulse generators and HV test equipment: Balance sheet line item for test equipment.
- AEHR TEST SYSTEMS, Impulse generators and HV test equipment: Quote is a PP&E table; its product is semiconductor burn-in test, not HV impulse.
- MCGRATH RENTCORP, Impulse generators and HV test equipment: Rents electronic test equipment; rental asset line only, no impulse generators.
- Pure Storage, Inc., Impulse generators and HV test equipment: Lease of engineering test equipment.
- TEL INSTRUMENT ELECTRONICS CORP, Impulse generators and HV test equipment: Makes avionics IFF flight-line test equipment, not HV impulse or transformer test.
- TRIO-TECH INTERNATIONAL, Impulse generators and HV test equipment: Semiconductor reliability test services and equipment, not HV.
- Ultra Clean Holdings, Inc., Impulse generators and HV test equipment: R&D expense text on test fixtures for semi equipment.
- INTEVAC INC, Impulse generators and HV test equipment: Capex for lab test equipment.
- ONE STOP SYSTEMS, INC., Impulse generators and HV test equipment: Capex for test equipment.
- PHINIA INC., Impulse generators and HV test equipment: Automotive diagnostics and test equipment, not HV impulse.
- COHU INC, Impulse generators and HV test equipment: Semiconductor test handlers and equipment, not HV impulse generators.
- LEAR CORP, Precision cutting knives, servo drives and stacking robots/controls: Precision cutting of seat cover fabric.
- Adamas One Corp., Precision cutting knives, servo drives and stacking robots/controls: Lab-grown diamond maker mentioning precision cutting as an application market; no core-cutting knives found.
- Latham Group, Inc., Precision cutting knives, servo drives and stacking robots/controls: Pool maker using precision cutting in its own fabrication.
- NANOVIRICIDES, INC., Vacuum furnace hot zones, pumps and graphite or molybdenum heating elements: 'Hot zones' refers to Mpox outbreak regions, not furnace hardware.
- UFP INDUSTRIES INC, Automation, gauge and shape control systems: Wood products maker investing in its own plant automation, not selling mill gauge or shape control.
- ARES CAPITAL CORP, Automation, gauge and shape control systems: Loan schedule line for a payment automation software borrower, unrelated to mill automation.
- NOVANTA INC, Automation, gauge and shape control systems: Hit is an XBRL segment tag (AutomationEnablingTechnologiesMember); no sign of rolling-mill gauge or shape control.
- BELDEN INC., Automation, gauge and shape control systems: Hit is XBRL segment tags for its Automation Solutions cabling segment, not mill gauge or shape control.
- Commercial Vehicle Group, Inc., Automation, gauge and shape control systems: Hit is an XBRL tag for a discontinued industrial automation business, not mill gauge or shape control.
- HONEYWELL INTERNATIONAL INC, Automation, gauge and shape control systems: Hit is XBRL tags for the Building Automation segment, which is not rolling-mill gauge or shape control.
- VICOR CORP, Automation, gauge and shape control systems: Power modules; 'industrial automation' is only a 24V voltage standard application, not mill control.
- ALLEGRO MICROSYSTEMS, INC., Automation, gauge and shape control systems: Semiconductor company; 'automation' appears only in its mission statement.
- RICHTECH ROBOTICS INC., Automation, gauge and shape control systems: Service robot company; the hit is a forward-looking risk list on robot regulation.
- SmartRent, Inc., Automation, gauge and shape control systems: Property-management software and smart-home automation, unrelated to mill automation.
- ILLINOIS TOOL WORKS INC, Automation, gauge and shape control systems: Segment makes packaging line automation for food and beverage, not rolling-mill gauge or shape control.
- INNOVATE Corp., Heavy steel castings and forgings for mill housings: Subsidiaries fabricate and erect structural steel and heavy plate for construction, not castings or forgings for mill housings.
- NOV Inc., Heavy steel castings and forgings for mill housings: 'Heavy steel' is part of a glossary definition of a drilling kelly, not a mill casting or forging.
- FEDERAL SIGNAL CORP /DE/, Industrial vacuum pump systems for impregnation chambers: Its vacuum products are vacuum trucks and industrial vacuum loaders (sewer cleaning, excavation), not vacuum pump systems for process chambers.
- ALAMO GROUP INC, Industrial vacuum pump systems for impregnation chambers: Its industrial vacuum is vacuum excavation trucks (hydro excavation, sewer jetting), a different product from chamber vacuum pumps.
- IPERIONX Ltd, Fine anatase titanium dioxide: Glossary abbreviation hit; it is a titanium metal company, not TiO2 pigment.
- ASPEN AEROGELS INC, Fine anatase titanium dioxide: Hazardous-substances regulatory boilerplate.
- Compass Diversified Holdings, Fine anatase titanium dioxide: Consumer brand marketing copy listing ingredients of competitors' products.
- IPERIONX Ltd, Rare-earth oxides (Ce, La, Y): Only XBRL/cover boilerplate matched; titanium metal developer.
- Novelis Inc., Aluminium and magnesium phosphate coating solutions: Aluminium metal and XBRL tags; no phosphate coating solution.
- Optex Systems Holdings Inc, Aluminium and magnesium phosphate coating solutions: Counterparty name RUB Aluminium s.r.o.; unrelated.
- FREEPORT-MCMORAN INC, Aluminium and magnesium phosphate coating solutions: Exhibit list entry naming PT Indonesia Asahan Aluminium.
- MAGNA INTERNATIONAL INC, Aluminium and magnesium phosphate coating solutions: Auto parts supplier; aluminium is a generic word, no usable quote.
- CONSTELLIUM SE, Aluminium and magnesium phosphate coating solutions: Aluminium products maker; hit is an exhibit title naming Alcan Aluminium Valais.
- Tungray Technologies Inc, Aluminium and magnesium phosphate coating solutions: Buys aluminium metal as a raw material, not phosphate solutions.
- BLACKBOXSTOCKS INC., Aluminium and magnesium phosphate coating solutions: Gain on settlement with Evtec Aluminium Limited; unrelated.
- Alcoa Corp, Aluminium and magnesium phosphate coating solutions: XBRL tags; aluminium metal producer, not phosphate coating.
- BHP Group Ltd, Aluminium and magnesium phosphate coating solutions: Mining history mention of aluminium assets.
- GSK plc, Aluminium and magnesium phosphate coating solutions: Pharma materials list including aluminium.
- Polestar Automotive Holding UK PLC, Aluminium and magnesium phosphate coating solutions: Car platform described as bonded aluminium.
- SASOL LTD, Aluminium and magnesium phosphate coating solutions: Tariff commentary on steel and aluminium.
- STMicroelectronics N.V., Aluminium and magnesium phosphate coating solutions: Trade investigation risk factor mentioning aluminium.
- Valneva SE, Aluminium and magnesium phosphate coating solutions: Vaccine adjuvant alum (aluminium hydroxide).
- RIO TINTO PLC, Aluminium and magnesium phosphate coating solutions: XBRL segment tags for aluminium and lithium.
- Ivanhoe Electric Inc., Colloidal silica sol: Mine water inflow mitigation with colloidal silica grouting; a user, not a maker of binders.
- Alpha Tau Medical Ltd., Strontium and antimony compounds: Medical radioisotope Strontium-89 in cancer therapy commentary, not an additive.
- RIO TINTO PLC, Strontium and antimony compounds: Strontium carbonate is a lab check-standard spike in assay procedure.
- Lantheus Holdings, Inc., Strontium and antimony compounds: Sr-90 radioisotope made by a tenant, medical/nuclear, not an alloy additive.
- MP Materials Corp. / DE, Strontium and antimony compounds: Geology description of strontium content in sovite ore, no strontium product.
- Telix Pharmaceuticals Ltd, Strontium and antimony compounds: Competitor radioisotope list in pharma; medical Sr-89.
- 5E Advanced Materials, Inc., Strontium and antimony compounds: Brine assay table row for strontium concentration in an exhibit.
- Aktis Oncology, Inc., Strontium and antimony compounds: Radiopharma competitor isotope list, Sr-89.
- Deep Isolation Nuclear, Inc., Strontium and antimony compounds: Nuclear waste disposal, cesium-strontium capsules.
- Fusion Pharmaceuticals Inc., Strontium and antimony compounds: Radiopharma competitor isotope list, Sr-89.
- QSAM Biosciences, Inc., Strontium and antimony compounds: Radiopharma competitor isotope list, Sr-89.
- DUCOMMUN INC /DE/, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary-wing aircraft, not rotary kilns.
- KADANT INC, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary sealing devices for paper machines, not calcining kilns.
- PRO DEX INC, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary air motors, unrelated to kilns.
- HALLIBURTON CO, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary steerable drilling systems.
- HURCO COMPANIES INC, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary table of machining centers.
- MAGNA INTERNATIONAL INC, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Automotive supplier; no quote, 'rotary' not a kiln context.
- ZenaTech, Inc., Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary-wing drone.
- Ingersoll Rand Inc., Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary screw compressors.
- CPI AEROSTRUCTURES INC, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary-wing aircraft market.
- MOSAIC CO, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary drilling in a mining technical report.
- EASTERN CO, Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary latches (hardware).
- 5E Advanced Materials, Inc., Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary drilling in a geology report.
- ICL Group Ltd., Rotary and multi-hearth calcining kilns and controlled-atmosphere furnaces: Rotary cutting head of a potash mining machine.
- Critical Metals Corp., High-alumina and magnesia refractory bricks, castables and ceramic fibre: 'High alumina' appears only in a geological glossary definition of laterite.
- AMERICAN SUPERCONDUCTOR CORP /DE/, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Wind turbine power electronics and controls, not furnace atmosphere.
- ILLINOIS TOOL WORKS INC, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Food equipment pollution control systems.
- LEGGETT & PLATT INC, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Cyber-risk boilerplate on industrial control systems.
- TELEDYNE TECHNOLOGIES INC, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- GrowGeneration Corp., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Hydroponic environmental control systems retailer.
- ALLIENT INC, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Motion control systems, not furnace atmosphere or dew-point control.
- INTEST CORP, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- B&G Foods, Inc., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- BUTLER NATIONAL CORP, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Aircraft/vehicle electronics control systems.
- CADENCE DESIGN SYSTEMS INC, Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- Intrepid Potash, Inc., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- ROCKWELL MEDICAL, INC., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- ADOBE INC., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- ARTIVION, INC., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- AVIAT NETWORKS, INC., Wet hydrogen/nitrogen furnace atmosphere, dew-point and strip-tension control systems: Internal-control boilerplate.
- CORE MOLDING TECHNOLOGIES INC, Vacuum resin mixing, degassing and impregnation plant: Vacuum RTM is a molding process it runs, not vacuum resin mixing/impregnation plant it sells.
- Novelis Inc., Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Quote is XBRL boilerplate; Novelis rolls aluminium metal, not phosphate solutions.
- Optex Systems Holdings Inc, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Match is the name RUB Aluminium s.r.o., a counterparty for optical sights.
- FREEPORT-MCMORAN INC, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Match is the name of PT Indonesia Asahan Aluminium in an exhibit list.
- MAGNA INTERNATIONAL INC, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Auto parts maker mentioning aluminium metal; no phosphate solutions.
- CONSTELLIUM SE, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Match is the name Alcan Aluminium Valais in an exhibit list.
- Tungray Technologies Inc, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Aluminium is just a raw material it buys, not phosphate solutions.
- BLACKBOXSTOCKS INC., Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Match is Evtec Aluminium Limited, a lender in a gain on settlement.
- Alcoa Corp, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Quote is XBRL boilerplate; Alcoa makes alumina and aluminium metal, not metal phosphate solutions.
- BHP Group Ltd, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): History of the South32 demerger; aluminium assets, not phosphate solutions.
- GSK plc, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Sustainability table listing aluminium as a packaging material.
- Polestar Automotive Holding UK PLC, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Car platform made of bonded aluminium.
- SASOL LTD, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Tariff commentary about steel and aluminium duties.
- STMicroelectronics N.V., Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Risk-factor text on trade investigations into aluminium and other metals.
- Valneva SE, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Vaccine adjuvant aluminium hydroxide, not an insulation binder.
- RIO TINTO PLC, Aluminium / magnesium / calcium phosphate solutions (mono-aluminium phosphate): Quote is XBRL boilerplate; Rio Tinto mines and smelts aluminium metal, not phosphate solutions.
- Compass Diversified Holdings, Titanium dioxide, fine powder grade: Marketing text about competitor personal-care products containing TiO2.
- Nautilus Biotechnology, Inc., Gas sensing elements (NDIR, photo-acoustic, GC columns, hydrogen sensors): Biography of an executive who once worked at LumaSense; Nautilus is a proteomics company.
- Rubber Leaf Inc, HTV silicone rubber compound and glass-fibre epoxy core rods/tubes: Makes generic synthetic rubber compound and auto window seals; no silicone or HTV housing material for insulators found.
- CIVITAS RESOURCES, INC., Fluoronitrile (C4-FN) and fluoroketone (C5-FK) additive chemicals: Hydraulic fracturing additive chemicals in oil and gas; nothing to do with C4-FN or C5-FK.
- NuStar Energy L.P., Fluoronitrile (C4-FN) and fluoroketone (C5-FK) additive chemicals: Pipeline fuel blending and additive chemicals inventory; not fluoronitrile.
- METHANEX CORP, Gas mixing, filling and leak-test equipment: Methanol producer; the only hit is the methanol process mixing natural gas with steam.
