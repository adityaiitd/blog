# Hard-Tech Atlas: the global hard-engineering economy, mapped

As of December 2026. All figures are rounded estimates for orientation, not investment advice. Budget trees mix fiscal years and use analyst splits where governments do not publish them; check primary filings before acting.

Sources: Built from public source families: SIPRI military expenditure (2025 world total $2,887B, published Apr 2026), NATO defense expenditure estimates, US FY26 budget request and 2025 reconciliation (Golden Dome $25.6B, shipbuilding $30.6B+), Space Foundation (2025 space economy $686B, government ~$141B) and Novaspace, SEMI WFE and materials forecasts, SIA/WSTS chip revenue, IEA grid and power reports, and company filings and investor decks through mid-2026.

Open `index.html` (served over http) for the clickable version. Every section below is generated from `hard_tech_atlas.json`.

## Summary: what to remember

- **Giant machines like submarines, rockets and power stations are built from thousands of parts. The whole line waits for the slowest one, like a class waiting for the last kid to tie their shoes.** Across ~$5.5T of hard-engineering demand, delivery is gated by a few Tier-3/Tier-0 nodes (castings, forgings, GOES, SRMs, ABF film, tap changers) with 1-4 qualified suppliers and 50-200 week waits.
- **Countries are spending more on defense than ever, about $3 trillion a year, and more of it is going to buying real machines.** Global defense ~$2.9-3.1T; US ~$1T FY26 incl. reconciliation; European NATO ~$560B (+14% YoY); Golden Dome $25.6B start and $30.6B shipbuilding boost tilt spend to procurement and RDT&E.
- **The hold-ups are often not the fancy parts. A missile can wait on a special salt, and a power line can wait on a special steel.** Single US sources: ammonium perchlorate (AMPAC), GOES (Cleveland-Cliffs); SRM duopoly (Northrop, L3Harris Aerojet); EUV optics (Zeiss); large OLTCs (Reinhausen near-monopoly).
- **The biggest companies have more orders than they can finish. Some already have about five years of work waiting.** Western prime backlog ~$960B; grid backlog ~$330B; Caterpillar $78B; backlog-to-revenue of 3-6x at grid, turbine and naval leaders signals capacity, not demand, is the limit.
- **Small factories often must pay for metal today but get paid many months later. That money gap stops them from growing.** Tier-2/3 shops buy titanium, carbon-carbon preforms, GOES and germanium cash-up-front, then wait 150-420 days; progress payments (80% large / 90% small) rarely flow below Tier-1.
- **If a bank lends against the big customer's order, and an insurer promises a spare if something breaks, a small factory can be trusted like a giant one.** Bankruptcy-remote material SPVs at 60-80% LTV, LD/warranty/breakdown wraps and hot-swap pools substitute for a $10B balance sheet on approved-vendor lists.
- **Friendly countries like Korea, Japan, Mexico and Poland have factories that can help, but some secret military parts must be made only in the US.** ITAR, DFARS specialty-metals melt rules and SUBSAFE lock defense nodes to the US; grid, sub-fab and test gear are attackable across USMCA, NATO and Indo-Pacific allies with Section 232 and FEOC planning.
- **The best first move is to sell something people are waiting years for and can buy quickly: ready-made power boxes for data centers.** Power skids, spare-equipment pools and burn-in test-as-a-service rank highest on time to $100M, insurability and SPV synergy; cleared Div B wedges take longer but carry deeper moats.
- **Later, buy the small companies that make the one part everyone needs. Those parts earn a lot of money for a long time.** The TransDigm/HEICO playbook: sole-source aftermarket and Tier-3 components earn 45-60% EBITDA; entry at 10-14x EBITDA using our own bottleneck telemetry.
- **AI chips are so powerful they get very hot, and every one must be tested in a special oven first. There are not enough ovens.** 1-3.5 kW accelerators need liquid-cooled burn-in/SLT, 50,000-pin probe cards and high-current sockets; ABF substrates run ~56-week lead times.

## Module 1. Titan and gatekeeper census

196 companies: 76 titans ($30B+), 108 gatekeepers ($1B to $30B), 12 specialists.

### Engines, planes and heavy machines (33)

| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |
|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| GE Aerospace | GE | US | Titan | Tier 1 | $320B | $46B | $210B | 4.6 | 15% | 36% | 25% | ITAR_DFARS_US |
| Caterpillar | CAT | US | Titan | Tier 1 | $260B | $68B | $78B | 1.15 | 2% | 33% | 23% | Commercial_Global |
| Airbus | AIR.PA | FR | Titan | Tier 1 | $190B | $83B | $720B | 8.7 | 8% | 15% | 13% | AUKUS_NATO_Allied |
| Boeing | BA | US | Titan | Tier 1 | $165B | $95B | $640B | 6.7 | 9% | 6% | 4% | ITAR_DFARS_US |
| Safran | SAF.PA | FR | Titan | Tier 1 | $150B | $35B | n/a | n/a | 13% | n/a | 20% | AUKUS_NATO_Allied |
| Honeywell (Aerospace Technologies) | HON | US | Titan | Tier 2 | $130B | $41B | $36B | 0.9 | 5% | 38% | 26% | ITAR_DFARS_US |
| Rolls-Royce Holdings | RR.L | GB | Titan | Tier 1 | $120B | $25B | n/a | n/a | 10% | 24% | 21% | AUKUS_NATO_Allied |
| Mitsubishi Heavy Industries | 7011.T | JP | Titan | Tier 1 | $100B | $34B | $70B | 2.1 | 8% | 20% | 12% | AUKUS_NATO_Allied |
| Parker-Hannifin | PH | US | Titan | Tier 2 | $95B | $20B | $11B | 0.55 | 4% | 37% | 27% | Commercial_Global |
| Howmet Aerospace | HWM | US | Titan | Tier 3 | $82B | $9.0B | n/a | n/a | 12% | 32% | 29% | ITAR_DFARS_US |
| TransDigm Group | TDG | US | Titan | Tier 3 | $78B | $9.8B | n/a | n/a | 15% | 60% | 53% | ITAR_DFARS_US |
| Larsen & Toubro | LT.NS | IN | Titan | Tier 1 | $63B | $32B | $77B | 2.4 | 14% | n/a | 10% | AUKUS_NATO_Allied |
| Cummins | CMI | US | Titan | Tier 1 | $60B | $34B | n/a | n/a | 4% | 25% | 16% | Commercial_Global |
| HEICO | HEI | US | Titan | Tier 3 | $42B | $4.9B | n/a | n/a | 22% | 39% | 27% | ITAR_DFARS_US |
| Garmin | GRMN | CH | Titan | Tier 2 | $40B | $7.0B | n/a | n/a | 13% | 59% | 29% | Commercial_Global |
| Doosan Enerbility | 034020.KS | KR | Titan | Tier 2 | $40B | $12B | $16B | 1.4 | 3% | 18% | 10% | AUKUS_NATO_Allied |
| Precision Castparts Corp. |  | US | Titan | Tier 3 | $37B | $10B | n/a | n/a | n/a | n/a | 25% | ITAR_DFARS_US |
| Komatsu | 6301.T | JP | Titan | Tier 1 | $32B | $26B | n/a | n/a | 5% | 30% | 20% | Commercial_Global |
| Dassault Aviation | AM.PA | FR | Gatekeeper | Tier 1 | $27B | $7.3B | $49B | 6.7 | 15% | n/a | 13% | AUKUS_NATO_Allied |
| MTU Aero Engines | MTX.DE | DE | Gatekeeper | Tier 2 | $23B | $9.7B | n/a | n/a | 15% | n/a | 15% | AUKUS_NATO_Allied |
| Woodward | WWD | US | Gatekeeper | Tier 2 | $17B | $3.7B | n/a | n/a | 11% | 27% | 19% | ITAR_DFARS_US |
| Carpenter Technology | CRS | US | Gatekeeper | Tier 3 | $15B | $3.0B | n/a | n/a | 12% | 29% | 26% | ITAR_DFARS_US |
| Wärtsilä | WRT1V.HE | FI | Gatekeeper | Tier 1 | $15B | $7.2B | $9.5B | 1.3 | 6% | n/a | 15% | AUKUS_NATO_Allied |
| Textron | TXT | US | Gatekeeper | Tier 1 | $15B | $15B | $18B | 1.2 | 5% | 18% | 13% | ITAR_DFARS_US |
| ATI Inc. | ATI | US | Gatekeeper | Tier 3 | $13B | $4.6B | n/a | n/a | 8% | 22% | 19% | ITAR_DFARS_US |
| Samsung Heavy Industries | 010140.KS | KR | Gatekeeper | Tier 1 | $12B | $7.5B | $30B | 4.0 | 15% | 10% | 9% | Commercial_Global |
| Consolidated Precision Products (CPP) |  | US | Gatekeeper | Tier 3 | $12B | $1.9B | n/a | n/a | 15% | n/a | 22% | ITAR_DFARS_US |
| Embraer | ERJ | BR | Gatekeeper | Tier 1 | $11B | $7.5B | $31B | 4.1 | 13% | 18% | 12% | Commercial_Global |
| Bharat Forge | BHARATFORG.NS | IN | Gatekeeper | Tier 2 | $7.0B | $1.9B | n/a | n/a | 8% | 55% | 18% | Commercial_Global |
| Japan Steel Works | 5631.T | JP | Gatekeeper | Tier 3 | $4.0B | $1.8B | n/a | n/a | 7% | 23% | 13% | AUKUS_NATO_Allied |
| Everllence (formerly MAN Energy Solutions) |  | DE | Gatekeeper | Tier 2 | n/a | $4.7B | $6.5B | 1.4 | 6% | n/a | n/a | Commercial_Global |
| WinGD (Winterthur Gas & Diesel) |  | CH | Specialist | Tier 2 | n/a | $300M | n/a | n/a | n/a | n/a | n/a | Commercial_Global |
| Spirit AeroSystems (now Boeing) |  | US | Gatekeeper | Tier 2 | n/a | $6.5B | n/a | n/a | 3% | -8% | -5% | ITAR_DFARS_US |

**GE Aerospace**. Makes the engines on most new airplanes, and has so many orders that it is buying a casting company just to get enough turbine blades. Factories: United States; France; Italy; Poland; India; Mexico; Czechia. Programs: CFM LEAP-1A/1B/1C (H1 2026 deliveries +41%); GE9X and GEnx; CFM RISE open-fan demonstrator; F404/F414 (India HAL co-production), T901, XA102 adaptive engine; Acquisition of Consolidated Precision Products castings (close H2 2027). Funded by: Investment-grade bonds; CFM International 50/50 JV with Safran; Airline and lessor engine deposits; spare-engine sale-leasebacks; New debt plus $7B cash for CPP acquisition ($11.75B, announced Sep 2026). Chokepoints upstream: Single-crystal turbine blade castings; Large rotating-part forgings; Ceramic matrix composite fiber; Nickel superalloy melt and rhenium; MRO shop capacity (LEAP installed base doubling 2025–2030). Buyers: Boeing; Airbus; COMAC; Airlines and lessors (services); US Air Force, Navy, Army; HAL. _reported, Q2 2026_

**Caterpillar**. The yellow-bulldozer company now sells so many engines and generators to power data centers that it has a $78 billion waiting list. Factories: United States; United Kingdom; Germany; Mexico; CN; India; Japan; BR; BE. Programs: Solar Turbines Titan gas turbines for data centers and gas compression; 3500-series reciprocating gensets for data-center prime and backup power; ~$725M Lafayette, IN large-engine capacity expansion; Mining trucks and autonomous haulage. Funded by: Cat Financial (captive lender); Investment-grade bonds (A rating); Dealer network inventory financing. Chokepoints upstream: Large gray-iron engine block castings; Crankshaft forgings; Turbochargers and aftertreatment; Solar Turbines hot-section castings. Buyers: Hyperscalers and colocation developers; Mining (BHP, Rio Tinto); Oil and gas compression; Construction contractors. _estimate, 2026 (brief)_

**Airbus**. Europe's airplane giant, which has almost ten years of plane orders waiting and is limited mostly by how fast engines and parts arrive. Factories: France; Germany; ES; United Kingdom; United States; CN; Canada. Programs: A320neo family (target 75/month in 2027); A350 and A220; Eurofighter and A400M; Airbus Defence and Space (Tesat laser terminals, OneWeb satellites); Space merger with Thales and Leonardo (Project Bromo, announced 2025); Spirit AeroSystems work packages taken over Dec 2025. Funded by: French, German and Spanish states (~26% via SOGEPA, GZBV, SEPI); Investment-grade bonds and syndicated revolver; Airline pre-delivery payments; Export credit agencies for buyers (Bpifrance, Euler Hermes, UKEF). Chokepoints upstream: CFM LEAP and Pratt GTF engines (GTF powder-metal inspections); Cabin interiors and seats; Aerostructures from Spirit sites; Titanium and forgings; Castings for engines and landing gear. Buyers: IndiGo, Air India, Turkish, easyJet, Wizz Air; Lessors; European air forces; ESA. _estimate, FY2025_

**Boeing**. America's big airplane and military jet maker, with years of orders waiting but trouble building planes fast and safely enough. Factories: United States; Canada; Australia; United Kingdom. Programs: 737 MAX (FAA cap raised to 42/month, 2025); 787 Dreamliner; 777X (certification delayed to 2027); F-47 sixth-generation fighter; KC-46, T-7A, MQ-25; Millennium Space Systems (SDA and missile-tracking satellites); Spectrolab space solar cells; SLS core stage. Funded by: ~$24B equity and mandatory convertible raise (Oct 2024); $10B delayed-draw term loan (BofA, Citi, Goldman, JPMorgan); Investment-grade bonds (BBB-); Airline pre-delivery payments and customer advances; Spirit AeroSystems acquisition (~$4.7B stock, closed Dec 2025). Chokepoints upstream: Fuselages and wings (Spirit, now in-house); CFM LEAP-1B engines; Titanium forgings after Russian VSMPO exit; Castings and fasteners (Howmet, PCC); Seats and cabin interiors; FAA production cap and union labor. Buyers: Airlines (United, Southwest, Ryanair, Air India, Emirates); Lessors (AerCap, SMBC); US Air Force and Navy; NASA; Space Development Agency. _estimate, 2026 est._

**Safran**. France's engine and landing-gear giant, half-owner of the LEAP engine on most new single-aisle planes. Factories: France; United States; Mexico; MA; Poland; India; CN. Programs: CFM LEAP (with GE); M88 engine for Rafale; Landing gear and carbon brakes; Seats and cabin interiors; Actuation and flight controls bought from Collins (2025); AASM Hammer guided bombs (ramped for Ukraine). Funded by: French state (~11%); Investment-grade bonds and convertibles; CFM International 50/50 JV with GE; Co-owner of Aubert & Duval forgings (with Airbus and Tikehau). Chokepoints upstream: 3D-woven RTM composite fan blades (Albany International JV); Ceramic matrix composites; Titanium and nickel forgings; Single-crystal castings; Seat certification backlog. Buyers: Airbus; Boeing; COMAC; Dassault; Airlines MRO; French DGA. _estimate, FY2025_

**Honeywell (Aerospace Technologies)**. Makes airplane brains and small engines, plus the motion sensors that tell missiles and planes where they are. Factories: United States; Mexico; Czechia; India; CN. Programs: Anthem and Primus Epic flight decks; Auxiliary power units (131-9, 331); HTF7000 business jet engines; T55 and HTS900 for helicopters; HG-series inertial measurement units for munitions; Rad-hard ASICs from its Plymouth, MN trusted fab; Space reaction wheels and guidance. Funded by: Investment-grade bonds; Aerospace separation as its own company planned for H2 2026; Solstice Advanced Materials spun off (Oct 2025). Chokepoints upstream: Turbine castings for APUs and engines; Rad-hard wafer capacity; Rare-earth magnets for motors and sensors; Gyro and accelerometer sensor yields. Buyers: Boeing; Airbus; Gulfstream; Embraer; Lockheed Martin (missiles); US Army and Air Force; NASA. _estimate, FY2025_

**Rolls-Royce Holdings**. Britain's engine maker for big jets and nuclear submarine reactors, and a supplier of backup generators for data centers. Factories: United Kingdom; Germany; United States; SG. Programs: Trent XWB, Trent 1000, Trent 7000 widebody engines; PWR3 reactors for AUKUS and Dreadnought submarines; Rolls-Royce SMR (selected by Great British Energy Nuclear, 2025); mtu Series 4000 gensets for data centers (Power Systems); F130 engines for B-52 re-engining. Funded by: Investment-grade rating restored 2024–25; UK MoD Unity contract (~£9B, 8 years) for submarine reactors; Bank revolver; Airline power-by-the-hour service payments. Chokepoints upstream: Single-crystal blade castings (Rotherham); Nuclear-grade forgings (Sheffield Forgemasters); Titanium and nickel alloy supply; Durability fixes and MRO slots. Buyers: Airbus; Boeing (787); UK MoD and Royal Navy; US Air Force (B-52); Hyperscale data centers (mtu gensets). _estimate, FY2025_

**Mitsubishi Heavy Industries**. Japan's giant engineering firm: it builds huge gas turbines for power plants, submarines, warships and rockets. Factories: Japan; United States; Germany; India. Programs: M501J/JAC gas turbines (GTCC order surge); Upgraded Mogami frigates for Australia (SEA 3000); Taigei submarines; Type 12 standoff missile; PAC-3 license production; GCAP (Edgewing JV); H3 rocket; F-35 FACO Nagoya; Advanced nuclear (SRZ-1200). Funded by: Japanese megabanks (MUFG keiretsu); JBIC for exports; Japan MoD advances under 2023 defense-production act; Utility GTCC reservation deposits. Chokepoints upstream: Single-crystal turbine blades; Large forgings (JSW); Shipyard labor; Rare earths. Buyers: Japan MoD; JAXA; Utilities and data-center power developers; Royal Australian Navy; US (PAC-3 re-export). _estimate, FY2025_

**Parker-Hannifin**. Makes the hydraulic muscles, valves and filters that move airplane parts and factory machines. Factories: United States; United Kingdom; Germany; Mexico; CN; India. Programs: Aerospace hydraulic, fuel and flight-control systems; Meggitt wheels, brakes, fire protection and sensors; Industrial motion control and filtration; Curtis Instruments (2025). Funded by: Investment-grade bonds and commercial paper; Debt-funded deals: Meggitt (2022), Filtration Group (agreed 2025). Chokepoints upstream: Castings and forgings; Seals and elastomers; Electronics. Buyers: Boeing; Airbus; GE Aerospace; Embraer; Industrial OEMs (Caterpillar, Deere); Defense primes. _estimate, FY2025_

**Howmet Aerospace**. Casts the glowing-hot turbine blades inside jet engines and power turbines, a skill only a handful of factories in the world have. Factories: United States; France; United Kingdom; HU; Mexico; Japan; Canada. Programs: Single-crystal and equiaxed turbine airfoils (LEAP, GTF, F135); In-house ceramic cores (Whitehall MI, Hampton VA); Aerospace fasteners; Titanium structures; Forged aluminum truck wheels; Industrial gas turbine blades for power plants. Funded by: Investment-grade bonds (BBB+); Long-term agreements with engine OEMs including price escalators; Share buybacks from free cash flow. Chokepoints upstream: Nickel superalloy master melt; Rhenium and hafnium; Ceramic core and shell capacity; Skilled casting workforce. Buyers: GE / CFM; Pratt & Whitney; Rolls-Royce; Safran; Boeing; Airbus; GE Vernova and Siemens Energy (power turbines). _estimate, 2026 est._

**TransDigm Group**. Owns many tiny one-of-a-kind airplane parts that nobody else is approved to make, so it can charge high prices for decades. Factories: United States; United Kingdom; France; Mexico; CN. Programs: ~90% proprietary, mostly sole-source aircraft parts; AmSafe seatbelts, Breeze-Eastern rescue hoists, AdelWiggins, Adams Rite, Kirkhill elastomers; Simmonds Precision acquired from RTX (~$765M, 2025); High-margin commercial aftermarket. Funded by: ~$25B of term loans and high-yield notes (net leverage ~5.5–6x EBITDA); Debt-funded special dividends ($90/share in 2025); Bank syndicate led by UBS, Morgan Stanley, Goldman Sachs, JPMorgan. Chokepoints upstream: Small castings, forgings and elastomers; Electronic components; DoD Inspector General pricing audits. Buyers: Airlines and MRO shops (aftermarket); Boeing and Airbus; Defense Logistics Agency; Defense primes. _estimate, FY2026 guide_

**Larsen & Toubro**. India's biggest engineering company: it builds submarine hulls, nuclear parts, power lines and giant factories. Factories: India; SA; AE. Programs: Arihant-class SSBN hull work (Ship Building Centre); K9 Vajra (with Hanwha); Missile airframes and launchers; Nuclear and heavy forgings (Hazira); HV transmission and substation EPC; Middle East hydrocarbon EPC; L&T Semiconductor. Funded by: Widely held (LIC, employee trust); SBI-led bank lines; JBIC and ECA cover on Gulf EPC; Customer mobilization advances. Chokepoints upstream: Heavy forgings; Transformers and switchgear; Skilled welders; Imported defense electronics. Buyers: Indian MoD and DRDO; NPCIL; POWERGRID and state utilities; Saudi Aramco and Gulf NOCs. _estimate, FY2026 est._

**Cummins**. Builds big diesel and gas engines, and its giant backup generators for data centers are sold out well ahead. Factories: United States; United Kingdom; India; CN; Mexico; BR. Programs: QSK95 / QSK78 high-horsepower gensets for data centers; Power Systems capacity doubling plan; Truck engines for PACCAR, Daimler, Stellantis; Accelera electrolyzer business wound down (2025). Funded by: Investment-grade bonds; Customer deposits on data-center gensets. Chokepoints upstream: Large engine block castings; Crankshaft forgings; Alternators; Skilled assembly labor. Buyers: Hyperscalers and data-center EPCs; PACCAR; Daimler Truck; Stellantis (Ram); Mining and rail. _estimate, FY2025_

**HEICO**. Makes FAA-approved copies of airplane spare parts that cost airlines less than the original maker's, like a trusted store-brand. Factories: United States; France; United Kingdom; India. Programs: FAA PMA replacement parts (Flight Support Group); Wencor parts and repair; Electronic Technologies Group: defense and space components (Exxelia, Ethertronics); Frequent bolt-on acquisitions. Funded by: Mendelson family (founders and management); Lufthansa Technik (20% partner in HEICO Aerospace); ~$2B revolving credit facility; Wencor acquisition (~$2B, 2023) debt-funded. Chokepoints upstream: Reverse-engineering and FAA PMA approval time; Castings and specialty materials; Airline engineering acceptance. Buyers: Airlines (major US and international carriers); MRO shops and Lufthansa Technik; Defense primes; NASA and space companies. _estimate, FY2026 est._

**Garmin**. The GPS watch company also makes the screens and autopilots in thousands of small planes, even a button that lands the plane by itself. Factories: Taiwan; United States. Programs: G1000 NXi, G3000 and G5000 integrated flight decks; Autonomí Autoland emergency landing system; GTN navigators and TSO avionics retrofits; Military trainer and MOSA-style display decks; inReach satellite messengers (Iridium network). Funded by: No debt; ~$4B cash, self-funded; Kao family founders. Chokepoints upstream: Display glass and LCD panels; Chips from Taiwanese foundries; FAA TSO / STC certification time; Taiwan concentration of factories. Buyers: Textron Aviation; Embraer; Pilatus; Cirrus; Honda Aircraft; Daher; Aircraft owners (retrofit); Military trainer fleets. _estimate, FY2025_

**Doosan Enerbility**. A Korean giant that forges the huge steel pots for nuclear reactors and now sells gas turbines to power American data centers. Factories: South Korea; VN; India. Programs: Reactor vessels and steam generators (Westinghouse AP1000, NuScale, X-energy, TerraPower); Czech Dukovany nuclear plant with KHNP (2025); 380 MW H-class gas turbines (US data-center orders, 2025); Large forgings and castings (17,000-ton press, Changwon). Funded by: Korea Development Bank and Korea Eximbank (2020 rescue package ~₩3T); KEXIM and K-Sure export finance; Doosan Group (controlling holder). Chokepoints upstream: Nuclear-grade forging ingots; Certified nuclear welders; Gas turbine hot-section castings. Buyers: KHNP; Westinghouse; NuScale and X-energy; US data-center developers; Saudi and Middle East utilities. _estimate, 2026 est._

**Precision Castparts Corp.**. Berkshire Hathaway's hidden giant that melts special metals and squeezes them in house-sized presses into engine and airplane parts. Factories: United States; United Kingdom; France; Mexico. Programs: Wyman-Gordon closed-die forgings (50,000-ton presses, Grafton MA and Houston); PCC Structurals large titanium and nickel castings; PCC Airfoils turbine blades; Special Metals (Inconel) superalloy melt; TIMET titanium (US sponge plant closed 2020); SPS fasteners. Funded by: Berkshire Hathaway (owner since 2016, ~$37B purchase). Chokepoints upstream: Imported titanium sponge (Japan, Kazakhstan); Nickel, cobalt, molybdenum, rhenium; Press and furnace capacity; Skilled labor. Buyers: GE Aerospace; Pratt & Whitney; Rolls-Royce; Safran; Boeing; Airbus; Power turbine makers. _estimate, 2025 est._

**Komatsu**. Japan's version of Caterpillar, making giant mining trucks that can drive themselves. Factories: Japan; United States; CN; ID; BR; CL; India; Germany. Programs: Autonomous haulage mining trucks; Excavators and wheel loaders; Komatsu Mining (ex-Joy Global) underground equipment. Funded by: Komatsu captive finance; Japanese megabanks. Chokepoints upstream: Large castings and forgings; Off-the-road mining tires; Engines and hydraulics. Buyers: Rio Tinto, BHP, Codelco; Construction contractors; Quarry operators. _estimate, FY2025_

**Dassault Aviation**. France's fighter-jet maker, with about seven years of Rafale orders waiting from many countries. Factories: France; India. Programs: Rafale F4/F5 (France, India, UAE, Indonesia, Egypt, Greece, Serbia); Falcon 6X and 10X business jets; FCAS / SCAF next-generation fighter (with Airbus, contested). Funded by: Dassault family holding GIMD (~66%); Airbus (~10% stake); Export customer down payments; Bpifrance export credit for Rafale buyers. Chokepoints upstream: Safran M88 engines; Thales RBE2 radar and Spectra suite; Titanium forgings (Aubert & Duval); Rafale rate ramp to ~5/month. Buyers: French DGA; Indian Air Force and Navy; UAE; Indonesia; Egypt. _estimate, FY2025_

**MTU Aero Engines**. A German company that builds key hot spinning sections inside other companies' jet engines and repairs engines for airlines. Factories: Germany; Poland; United States; CN; MY. Programs: Pratt & Whitney GTF (~18% share: turbines and compressor); GE9X and GEnx modules; EJ200 for Eurofighter; FCAS next-generation fighter engine; Engine MRO (largest independent provider). Funded by: Investment-grade bonds and convertibles; Bank revolver; Risk-and-revenue-sharing partnerships with Pratt & Whitney and GE. Chokepoints upstream: Powder-metal disk inspections on GTF; Nickel castings and forgings; MRO shop capacity and spare parts. Buyers: Pratt & Whitney / RTX; GE Aerospace; Airlines (MRO); German Bundeswehr. _estimate, FY2025_

**Woodward**. Makes the precise valves that feed fuel into jet engines and power-plant turbines, and the movers that steer guided bombs. Factories: United States; Germany; Poland; CN; Japan. Programs: Fuel metering systems for LEAP and GTF engines; Flight-control actuation (incl. Safran electromechanical business acquired); JDAM tail-kit actuation (munitions ramp); Fuel systems for industrial gas turbines (GE Vernova, Siemens Energy); Large-engine fuel injection for marine and gensets. Funded by: Investment-grade notes and bank revolver. Chokepoints upstream: Precision valve-body castings and machining; Electronic controls; Skilled machinists. Buyers: GE / CFM; Pratt & Whitney; Boeing (JDAM); Airbus; GE Vernova; Siemens Energy. _estimate, FY2025_

**Carpenter Technology**. A Pennsylvania mill that melts the purest super-alloys in vacuum furnaces, and its furnaces are booked solid for years. Factories: United States. Programs: Premium VIM / VAR superalloy melt (Reading PA, Athens AL); Specialty titanium and powder (Carpenter Additive); Athens AL brownfield melt expansion; Defense and medical alloys. Funded by: Senior notes and bank revolver; Long-term agreements with engine OEMs and casting houses. Chokepoints upstream: Nickel, cobalt and molybdenum; VIM/VAR furnace build times (3–4 years); Skilled melt-shop labor. Buyers: PCC; Howmet; GE Aerospace; Pratt & Whitney; Safran; Medical device makers. _estimate, FY2025_

**Wärtsilä**. A Finnish company making large ship engines and engine power plants that can start in minutes to back up wind, solar and data centers. Factories: FI; Italy; CN; India. Programs: Medium-speed engines (31, 46TS, 50DF) for ships; Engine power plants for US data centers (2025 orders); Energy storage systems; Marine and power services. Funded by: Investor AB (largest shareholder); Nordic banks and bonds; Finnvera export credit. Chokepoints upstream: Engine block castings and crankshaft forgings; Turbochargers; Fuel injection components. Buyers: Cruise lines (Carnival, MSC); Shipowners and navies; Power developers and data centers. _estimate, FY2025_

**Textron**. Makes Cessna planes, Bell helicopters and the Army's new tiltrotor that flies like a plane and lands like a helicopter. Factories: United States; Canada; Mexico. Programs: Bell MV-75 tiltrotor (Army FLRAA); Cessna Citation and Beechcraft King Air (Garmin avionics); Textron Systems: Ship-to-Shore Connector, uncrewed systems; Thermal protection and reentry heritage (Wilmington MA). Funded by: Investment-grade bonds; Textron Financial (captive); Army FLRAA development funding. Chokepoints upstream: Pratt & Whitney Canada PT6 turboprops; Avionics (Garmin); Castings and forgings; Carbon fiber and composite structures; Union labor (2024 Textron Aviation strike). Buyers: US Army, Marine Corps and Navy; NetJets and fractional fleets; Charter operators; Foreign militaries. _estimate, FY2025_

**ATI Inc.**. Melts titanium and super-strong nickel metals that become jet engine and airplane parts, a job only a few US mills can do. Factories: United States; Poland. Programs: Titanium alloys and mill products (Richland WA melt); Nickel superalloys and powder (ATI Powder Metals); Isothermal and closed-die forgings for engines; Armor plate for defense. Funded by: Senior notes and asset-based revolver; Long-term titanium supply agreements with Airbus and Boeing (post-Russia). Chokepoints upstream: Titanium sponge imports (US sponge capacity gone); Nickel and cobalt; Vacuum arc and electron-beam remelt furnace capacity; Union labor. Buyers: GE Aerospace; Pratt & Whitney; Rolls-Royce; Safran; Airbus; Boeing; Howmet and PCC. _estimate, FY2025_

**Samsung Heavy Industries**. A Korean shipyard that builds giant gas-carrying ships and has about four years of orders lined up. Factories: South Korea; CN. Programs: LNG carriers and floating LNG plants; Large container ships; US Navy maintenance and MASGA US shipbuilding cooperation; Coral Norte FLNG. Funded by: Advance refund guarantees from KEXIM, K-Sure and Korean banks; Samsung Electronics (affiliate shareholder); Shipowner milestone installments (heavy tail at delivery). Chokepoints upstream: Thick steel plate (POSCO); GTT membrane cargo-tank licence; Two-stroke engines from licensees; Welder shortage (foreign workers). Buyers: QatarEnergy LNG fleet; MSC, Maersk; Eni, Golar; US Navy (MRO). _estimate, 2026 est._

**Consolidated Precision Products (CPP)**. A casting company so important to jet engines that GE agreed to pay about $12 billion, roughly 26 years of its profit, to own it. Factories: United States. Programs: Nickel and titanium investment castings for LEAP, GEnx and other GE engines; Aluminum and magnesium sand castings; 20+ US facilities, ~6,600 employees. Funded by: Warburg Pincus and Berkshire Partners (co-majority owners); Being acquired by GE Aerospace for $11.75B (announced Sep 8, 2026; ~26x 2027E EBITDA before synergies; close H2 2027). Chokepoints upstream: Superalloy ingot; Ceramic shell and core materials; Vacuum furnace capacity; Foundry labor. Buyers: GE Aerospace; Pratt & Whitney; Rolls-Royce; Defense engine programs. _reported, Sep 2026_

**Embraer**. Brazil's plane maker, building smaller airliners, business jets and a military cargo plane that several NATO countries are now buying. Factories: BR; PT; United States. Programs: E175 and E2 regional jets; Phenom and Praetor business jets (Garmin flight decks); C-390 Millennium airlifter (NATO buyers: Netherlands, Austria, Portugal, Czechia, Sweden); A-29 Super Tucano; Eve eVTOL. Funded by: BNDES export financing for buyers; Brazilian government golden share; Bond issues and bank revolver; Eve Air Mobility partners (BNDES, strategic investors). Chokepoints upstream: Pratt & Whitney GTF engines for E2; Avionics (Garmin, Honeywell, Collins); Castings and forgings; Interiors. Buyers: US regional airlines (SkyWest, Republic); Porter, LOT, KLM Cityhopper; European and Latin American air forces; Business jet owners and fractional fleets. _estimate, FY2025_

**Bharat Forge**. India's big forging company, shaping hot metal into truck parts, jet engine rings and artillery shells. Factories: India; Germany; Sweden (Nordics); United States; France. Programs: Aero-engine rings and forgings for Rolls-Royce, Safran and Pratt; Kalyani Strategic Systems: ATAGS howitzer and 155 mm shells; Artillery shell exports to US and European integrators; Truck crankshafts and axle beams. Funded by: Kalyani family (promoters); Indian banks (SBI and others); Indian MoD advances for artillery. Chokepoints upstream: Imported titanium and nickel ingot; Energetics supply; Aerospace qualification (NADCAP, OEM approvals). Buyers: Indian Army; Rolls-Royce; Safran; Pratt & Whitney; Daimler Truck and PACCAR; Western ammunition integrators. _estimate, FY2025_

**Japan Steel Works**. One of very few places on Earth that can forge a whole nuclear reactor vessel from one giant piece of steel. Factories: Japan. Programs: Single-piece reactor pressure vessel forgings (Muroran, ingots up to ~670 t); Turbine rotor shafts; Artillery barrels and gun mounts for Japan; Hydrogen storage vessels; Plastics machinery. Funded by: Japanese megabanks (Mizuho, MUFG); Japan MoD contracts. Chokepoints upstream: Ultra-large ingot casting capacity; Specialty steel scrap and alloys; Aging forge-master workforce. Buyers: Westinghouse; Framatome; Mitsubishi Heavy; Japan MoD; Power turbine makers. _estimate, FY2025_

**Everllence (formerly MAN Energy Solutions)**. Designs the giant engines that push container ships, then lets Korean and Chinese factories build them for a fee. Factories: Germany; DK; CN. Programs: MAN B&W two-stroke engine designs (ME-GI, ME-LGIM methanol, ammonia); Licensed builds at HD Hyundai, Hanwha Engine, CSSC yards; Four-stroke engines, compressors and gas turbines; Renamed Everllence in 2025. Funded by: Volkswagen AG (parent); Licence fees from engine builders. Chokepoints upstream: Licensee engine build slots; Two-stroke crankshafts (very few makers); Turbochargers. Buyers: Shipyards (HD Hyundai, Hanwha Ocean, Samsung Heavy, CSSC); Shipowners (Maersk, MSC); LNG carrier owners. _estimate, 2025 est._

**WinGD (Winterthur Gas & Diesel)**. A Swiss engine designer owned by China's state shipbuilder, whose ship engines are built under licence around Asia. Factories: CH; CN. Programs: X-DF dual-fuel two-stroke engines for LNG carriers; Ammonia and methanol two-stroke engines; Licensed builds at CSSC, Hanwha Engine and others. Funded by: China State Shipbuilding Corporation (owner); Licence fees. Chokepoints upstream: Licensee build slots; Crankshafts; Chinese state ownership limits some Western buyers. Buyers: Shipyards in Korea, China and Japan; LNG carrier and container ship owners. _estimate, 2025 est._

**Spirit AeroSystems (now Boeing)**. The Kansas factory that builds Boeing 737 bodies, now bought back by Boeing after quality problems. Factories: United States; United Kingdom; MY; France; MA. Programs: 737 fuselages (Wichita); 787 forward fuselage sections; B-21 and CH-53K defense work packages; Hypersonic and thermal-protection R&D. Funded by: Boeing (acquired Dec 2025, ~$8.3B enterprise value); Boeing advance payments before the deal; Airbus took Airbus-related sites (Kinston, Saint-Nazaire, Belfast wings, Casablanca). Chokepoints upstream: Autoclave capacity; Titanium and aluminum extrusions; Fasteners; Machinist labor (IAM Wichita). Buyers: Boeing; Airbus (transition); Northrop Grumman (B-21); Sikorsky. _estimate, 2025_

### Defense and hypersonics (50)

| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |
|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | RTX | US | Titan | Tier 1 | $230B | $88B | $268B | 3.0 | 8% | 20% | 17% | ITAR_DFARS_US |
| Lockheed Martin | LMT | US | Titan | Tier 1 | $110B | $75B | $194B | 2.6 | 4% | 10% | 12% | ITAR_DFARS_US |
| General Dynamics (Electric Boat, Bath Iron Works, NASSCO) | GD | US | Titan | Tier 1 | $90B | $51B | $110B | 2.2 | 8% | 16% | 13% | ITAR_DFARS_US |
| Northrop Grumman | NOC | US | Titan | Tier 1 | $85B | $42B | $95B | 2.3 | 4% | 20% | 15% | ITAR_DFARS_US |
| Rheinmetall | RHM.DE | DE | Titan | Tier 1 | $85B | $15B | $90B | 6.0 | 30% | n/a | 20% | AUKUS_NATO_Allied |
| BAE Systems | BA.L | GB | Titan | Tier 1 | $75B | $40B | $100B | 2.5 | 8% | n/a | 13% | AUKUS_NATO_Allied |
| Anduril Industries |  | US | Titan | Tier 1 | $61B | $2.2B | n/a | n/a | 100% | n/a | n/a | ITAR_DFARS_US |
| Thales | HO.PA | FR | Titan | Tier 1 | $60B | $25B | $60B | 2.4 | 7% | 25% | 16% | AUKUS_NATO_Allied |
| L3Harris Technologies (incl. Aerojet Rocketdyne) | LHX | US | Titan | Tier 1 | $55B | $22B | $37B | 1.7 | 4% | 26% | 19% | ITAR_DFARS_US |
| Hanwha Aerospace | 012450.KS | KR | Titan | Tier 1 | $52B | $18B | $27B | 1.5 | 35% | n/a | 14% | AUKUS_NATO_Allied |
| Hindustan Aeronautics (HAL) | HAL.NS | IN | Titan | Tier 1 | $36B | $3.8B | $27B | 7.1 | 10% | n/a | 30% | AUKUS_NATO_Allied |
| Leonardo | LDO.MI | IT | Titan | Tier 1 | $35B | $22B | $55B | 2.5 | 6% | n/a | 13% | AUKUS_NATO_Allied |
| Bharat Electronics (BEL) | BEL.NS | IN | Titan | Tier 1 | $34B | $3.1B | $9.0B | 2.9 | 15% | n/a | 28% | AUKUS_NATO_Allied |
| Czechoslovak Group (CSG) | CSG.AS | CZ | Titan | Tier 1 | $32B | $7.7B | $17B | 2.2 | 50% | n/a | 25% | AUKUS_NATO_Allied |
| HD Hyundai Heavy Industries | 329180.KS | KR | Titan | Tier 1 | $32B | $15B | $50B | 3.3 | 15% | n/a | 10% | AUKUS_NATO_Allied |
| Saab | SAAB-B.ST | SE | Titan | Tier 1 | $30B | $7.8B | $20B | 2.6 | 18% | 22% | 13% | AUKUS_NATO_Allied |
| Kongsberg Gruppen | KOG.OL | NO | Gatekeeper | Tier 1 | $28B | $5.5B | $13B | 2.4 | 20% | n/a | 16% | AUKUS_NATO_Allied |
| Elbit Systems | ESLT | IL | Gatekeeper | Tier 1 | $25B | $8.4B | $27B | 3.2 | 12% | 24% | 12% | AUKUS_NATO_Allied |
| Teledyne Technologies (incl. Teledyne FLIR, e2v) | TDY | US | Gatekeeper | Tier 3 | $25B | $6.0B | $4.5B | 0.75 | 5% | 43% | 26% | ITAR_DFARS_US |
| Hanwha Ocean | 042660.KS | KR | Gatekeeper | Tier 1 | $24B | $8.7B | $30B | 3.4 | 25% | n/a | 8% | AUKUS_NATO_Allied |
| KNDS (KMW + Nexter) |  | NL | Gatekeeper | Tier 1 | $22B | $5.2B | $30B | 5.8 | 15% | n/a | 14% | AUKUS_NATO_Allied |
| Aselsan | ASELS.IS | TR | Gatekeeper | Tier 1 | $22B | $3.8B | $18B | 4.7 | 20% | n/a | 25% | AUKUS_NATO_Allied |
| Curtiss-Wright | CW | US | Gatekeeper | Tier 3 | $20B | $3.3B | $3.8B | 1.2 | 9% | 38% | 23% | ITAR_DFARS_US |
| Kawasaki Heavy Industries | 7012.T | JP | Gatekeeper | Tier 1 | $17B | $14B | $22B | 1.6 | 8% | 18% | 9% | AUKUS_NATO_Allied |
| BWX Technologies | BWXT | US | Gatekeeper | Tier 2 | $17B | $3.1B | $6.5B | 2.1 | 10% | 25% | 18% | ITAR_DFARS_US |
| Mazagon Dock Shipbuilders | MAZDOCK.NS | IN | Gatekeeper | Tier 1 | $13B | $1.4B | $3.7B | 2.6 | 20% | n/a | 25% | AUKUS_NATO_Allied |
| Hensoldt | HAG.DE | DE | Gatekeeper | Tier 2 | $12B | $2.9B | $8.1B | 2.8 | 15% | n/a | 18% | AUKUS_NATO_Allied |
| HII (Huntington Ingalls: Newport News, Ingalls) | HII | US | Gatekeeper | Tier 1 | $12B | $12B | $56B | 4.7 | 5% | n/a | 9% | ITAR_DFARS_US |
| Toray Industries | 3402.T | JP | Gatekeeper | Tier 3 | $11B | $17B | n/a | n/a | 3% | 20% | 10% | Commercial_Global |
| Leonardo DRS | DRS | US | Gatekeeper | Tier 2 | $10B | $3.6B | $8.5B | 2.4 | 8% | 23% | 13% | ITAR_DFARS_US |
| LIG Nex1 | 079550.KS | KR | Gatekeeper | Tier 1 | $8.0B | $3.0B | $16B | 5.3 | 20% | n/a | 12% | AUKUS_NATO_Allied |
| Fincantieri | FCT.MI | IT | Gatekeeper | Tier 1 | $8.0B | $10B | $46B | 4.4 | 8% | n/a | 8% | AUKUS_NATO_Allied |
| Korea Aerospace Industries (KAI) | 047810.KS | KR | Gatekeeper | Tier 1 | $7.0B | $2.6B | $17B | 6.5 | 12% | n/a | 10% | AUKUS_NATO_Allied |
| Kratos Defense & Security Solutions | KTOS | US | Gatekeeper | Tier 2 | $7.0B | $1.8B | $2.6B | 1.5 | 20% | 23% | 10% | ITAR_DFARS_US |
| Karman Space & Defense | KRMN | US | Gatekeeper | Tier 2 | $7.0B | $760M | $1.7B | 2.2 | 35% | 40% | 31% | ITAR_DFARS_US |
| Moog | MOG.A | US | Gatekeeper | Tier 2 | $6.5B | $3.9B | $2.9B | 0.7 | 8% | 28% | 15% | ITAR_DFARS_US |
| TKMS (thyssenkrupp Marine Systems) | TKMS.DE | DE | Gatekeeper | Tier 1 | $6.2B | $2.9B | $24B | 8.3 | 10% | n/a | 7% | AUKUS_NATO_Allied |
| Hexcel | HXL | US | Gatekeeper | Tier 3 | $6.0B | $1.9B | n/a | n/a | 6% | 25% | 19% | ITAR_DFARS_US |
| Mercury Systems | MRCY | US | Gatekeeper | Tier 2 | $4.5B | $950M | $1.4B | 1.5 | 3% | 27% | 13% | ITAR_DFARS_US |
| Chemring Group | CHG.L | GB | Gatekeeper | Tier 0 | $2.1B | $750M | $1.7B | 2.3 | 10% | n/a | 20% | AUKUS_NATO_Allied |
| Austal (incl. Austal USA) | ASB.AX | AU | Gatekeeper | Tier 2 | $2.0B | $1.2B | $8.0B | 6.7 | 10% | n/a | 7% | ITAR_DFARS_US |
| General Atomics (GA-ASI, GA-EMS) |  | US | Gatekeeper | Tier 1 | n/a | $5.0B | n/a | n/a | 10% | n/a | n/a | ITAR_DFARS_US |
| Naval Group |  | FR | Gatekeeper | Tier 1 | n/a | $5.2B | $20B | 3.8 | 6% | n/a | 9% | AUKUS_NATO_Allied |
| Ursa Major |  | US | Specialist | Tier 2 | n/a | $50M | n/a | n/a | n/a | n/a | n/a | ITAR_DFARS_US |
| Stratolaunch |  | US | Specialist | Tier 2 | n/a | $50M | n/a | n/a | n/a | n/a | n/a | ITAR_DFARS_US |
| Castelion |  | US | Specialist | Tier 2 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | ITAR_DFARS_US |
| Materials Sciences LLC |  | US | Specialist | Tier 3 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | ITAR_DFARS_US |
| American Pacific Corp (AMPAC, NewMarket subsidiary) |  | US | Specialist | Tier 0 | n/a | $200M | n/a | n/a | n/a | n/a | n/a | ITAR_DFARS_US |
| Nammo |  | NO | Gatekeeper | Tier 2 | n/a | $1.3B | $4.0B | 3.1 | 20% | n/a | 13% | AUKUS_NATO_Allied |
| Eurenco |  | FR | Specialist | Tier 0 | n/a | $600M | n/a | n/a | 25% | n/a | n/a | AUKUS_NATO_Allied |

**RTX (Raytheon, Pratt & Whitney, Collins Aerospace)**. Makes the missiles that shoot down other missiles, plus jet engines and cockpit electronics for both airliners and fighters. Factories: United States; Canada; Poland; United Kingdom; India; Mexico. Programs: Patriot GEM-T and LTAMDS radar; SM-3 / SM-6; AMRAAM; Coyote counter-drone; HACM hypersonic cruise missile (with Northrop scramjet); SPY-6; GTF and F135 engines (Pratt); Collins avionics and actuation. Funded by: Investment-grade bonds (BBB+/Baa1); $5B bank revolver; DoD multiyear procurement (SM-6, AMRAAM, Patriot); FMS prepayments (Germany, Poland, Gulf); Airline/airframer engine deposits. Chokepoints upstream: Solid rocket motors; GaN MMICs and T/R modules; Powder-metal and single-crystal turbine parts; Large castings (Howmet, PCC); Rare-earth magnets; Energetics. Buyers: US Army; US Navy; MDA; US Air Force; FMS allies; Airbus; Boeing; Airlines. _estimate, FY2025_

**Lockheed Martin**. America's biggest weapons maker: it builds F-35 fighter jets, Patriot interceptor missiles and satellites for the US and its friends. Factories: United States; Italy; Japan; United Kingdom; Poland. Programs: F-35 Lots 18-19; PAC-3 MSE ramp toward 2,000/yr framework; THAAD; GMLRS / PrSM; Trident II D5; Next Generation Interceptor; Golden Dome C2 and space layer bids; SDA Tranche satellites; CH-53K / Black Hawk (Sikorsky). Funded by: Investment-grade bonds (A- area); Bank revolver (BofA, Citi-led syndicate); DoD progress and performance-based payments; FMS customer trust-fund deposits; PAC-3 multiyear framework funding. Chokepoints upstream: Solid rocket motors (Northrop, L3Harris/Aerojet); PAC-3 seekers; Titanium forgings; F135 engine deliveries; Rare-earth magnets; Energetics. Buyers: US Air Force; US Army; US Navy; MDA; Space Force / SDA; FMS: Poland, Japan, Germany, Saudi Arabia, Australia. _estimate, FY2025 / 2026 est._

**General Dynamics (Electric Boat, Bath Iron Works, NASSCO)**. Builds America's nuclear submarines and many of its tanks and destroyers, plus fancy Gulfstream business jets. Factories: United States; Canada; United Kingdom; ES; AT; CH. Programs: Columbia-class SSBN; Virginia-class SSN Block V/VI; DDG-51 Flight III (Bath); Gulfstream G700/G800; Abrams and Stryker; 155mm shell plants (Scranton, Wilkes-Barre, Mesquite TX); Ajax (UK). Funded by: Investment-grade bonds (A-/A3); Navy advance procurement and Submarine Industrial Base (SIB) funds; DoD progress payments; Business-jet customer deposits (Gulfstream); FY2025 reconciliation shipbuilding money. Chokepoints upstream: Submarine supplier base (castings, valves, pumps); HY-80/HY-100 hull steel plate; Certified nuclear welders; BWXT reactor cores; Shipyard labor; TNT/energetics for shells. Buyers: US Navy; US Army; Allied armies; Business-jet buyers. _estimate, FY2025_

**Northrop Grumman**. Builds stealth bombers and space parts, and is one of only two American companies that can make big solid rocket motors. Factories: United States; United Kingdom; Australia. Programs: B-21 Raider; Sentinel ICBM (restructured); GEM 63/63XL and tactical SRMs; Glide Phase Interceptor (MDA); HACM scramjet propulsion; SDA Tranche 1/2 tracking satellites; E-130J TACAMO; Golden Dome space-based interceptor bids. Funded by: Investment-grade bonds; $2.5B bank revolver; Self-funded SRM capacity at Elkton MD and Promontory UT (~$1B+); Cost-plus development (Sentinel, B-21 EMD); MDA and SDA milestone payments. Chokepoints upstream: Ammonium perchlorate (AMPAC sole US source); HTPB binder; Carbon fiber and motor cases; Stealth composites; Rad-hard electronics; Cleared labor. Buyers: US Air Force; US Navy; MDA; Space Force / SDA; NASA (SLS boosters); Lockheed Martin; RTX. _estimate, FY2025_

**Rheinmetall**. Europe's biggest maker of artillery shells and tanks; its order book is so big it would take six years to deliver. Factories: Germany; ES; HU; Italy; LT; Australia; ZA; United Kingdom; United States; UA. Programs: 155mm shells (Unterluess plant, ~350k/yr); Lynx, Boxer, Panther KF51; Skyranger air defense; F-35 center fuselage (Weeze); Expal propellants and energetics (Spain); Naval shipbuilding (NVL acquisition). Funded by: Bundeswehr framework contracts with advance payments (155mm up to ~EUR 8.5B); German EUR 100B special fund and debt-brake exemption; Syndicated revolver (German banks); EU ASAP ammunition grants; Customer prepayments. Chokepoints upstream: Nitrocellulose and propellant powder; TNT/RDX; Forged steel shell bodies; Engines and transmissions; Project delays cut 2026 sales guide to ~EUR 13.2B. Buyers: Bundeswehr; Ukraine; Netherlands; Hungary; Italy; Lithuania; UK. _reported, Q3 2026_

**BAE Systems**. Britain's biggest defense company: it builds submarines and warships, runs America's main explosives factories and makes armored vehicles. Factories: United Kingdom; United States; Sweden (Nordics); Australia; SA. Programs: Dreadnought SSBN and SSN-AUKUS (Barrow); Type 26 / Hunter frigates; GCAP Tempest; F-35 rear fuselage; Bradley, AMPV, M109 (US); Holston and Radford Army Ammunition Plants (RDX/HMX, nitrocellulose); APKWS guided rockets; BAE Space & Mission Systems (ex-Ball). Funded by: Investment-grade bonds; UK MoD and US DoD progress payments; Saudi government-to-government contracts; Bond financing for Ball Aerospace purchase ($5.55B, 2024). Chokepoints upstream: Nuclear-qualified welders and Barrow capacity; Energetics; Armor steel; Large castings; Rad-hard electronics. Buyers: UK MoD; US Army and Navy; Royal Australian Navy; Saudi Arabia; Sweden. _estimate, FY2025_

**Anduril Industries**. A young defense startup building robot jets, drones and missiles like a tech company, now worth more than many old giants. Factories: United States; Australia; United Kingdom. Programs: YFQ-44A Fury CCA Increment 1; Arsenal-1 hyperscale weapons factory (Ohio); Anduril Rocket Motor Systems (ex-Adranos); Barracuda cruise missiles; Roadrunner interceptor; Lattice C2; Ghost Shark XL-AUV (Australia); Army SBMC (ex-IVAS). Funded by: $5B Series H at $61B (May 2026), led by Thrive Capital and Andreessen Horowitz; Founders Fund, 8VC, General Catalyst, Valor; Ohio incentives for Arsenal-1 (Pickaway County); Mississippi SRM plant incentives. Chokepoints upstream: Ammonium perchlorate; Small turbojets; Carbon fiber; Energetics qualification time. Buyers: US Air Force; US Army; SOCOM; USMC; Australia; UK; Taiwan. _reported, May 2026 (valuation); 2025 revenue_

**Thales**. France's electronics giant for war and space: radars, sonars, secure radios and satellites. Factories: France; United Kingdom; Australia; NL; Italy; United States; India. Programs: Ground Master GM200/GM400 radars; SAMP/T NG (Eurosam); Thales Alenia Space (67%) and planned Airbus-Thales-Leonardo space merger; Captas sonar; Rafale electronics; 70mm rockets. Funded by: French state ~26% (APE); Dassault Aviation ~25%; Investment-grade bonds; DGA progress payments; Bpifrance export cover. Chokepoints upstream: GaN and rad-hard chips; Space solar cells; Sonar ceramics; Skilled engineers. Buyers: French DGA; NATO allies; Gulf states; India; ESA and satellite operators. _estimate, FY2025_

**L3Harris Technologies (incl. Aerojet Rocketdyne)**. Makes radios, space sensors and, since buying Aerojet, the rocket motors inside most American missiles. Factories: United States; United Kingdom; Canada; Australia. Programs: Aerojet SRMs: Javelin, Stinger, GMLRS, PAC-3, SM-3, SM-6, THAAD; RS-25 (SLS) and RL10 engines; SDA tracking satellites (HBTSS heritage); Tactical radios; Missile-warning payloads. Funded by: Investment-grade bonds; DoD $1B direct equity in Missile Solutions unit (announced Jan 2026, IPO planned); DoD industrial-base funds for Camden AR SRM expansion (~$216M, 2023); Customer-funded SRM facilitization (Lockheed, RTX). Chokepoints upstream: Ammonium perchlorate; HTPB and nitrocellulose; Igniters and motor cases; Copper and refractory metals; Rad-hard FPGAs. Buyers: US Army; Lockheed Martin (PAC-3, GMLRS, Javelin JV); RTX; NASA; ULA; Space Force / SDA. _estimate, FY2025 / Jan 2026_

**Hanwha Aerospace**. South Korea's artillery champion: it sells self-driving cannons and rocket launchers to Poland, Australia and others faster than anyone else. Factories: South Korea; Poland; Australia; India; RO; United States. Programs: K9 howitzer (Poland, India, Australia, Romania, Finland, Estonia, Vietnam); Chunmoo / Homar-K rocket artillery; Redback IFV (Australia); GE F414 license engines; Modular charges and propellant; Consolidates Hanwha Ocean. Funded by: Hanwha Group; ~KRW 2.9T rights offering and group placement (2025); KEXIM and K-Sure export finance for Poland and Romania deals; S&P A- issuer rating (2026). Chokepoints upstream: Propellant and nitrocellulose; Engine/powerpack supply; Armor steel; Local-content factories abroad. Buyers: ROK DAPA; Poland; Australia; India; Romania; Norway; Finland. _estimate, Q2 2026 (land-systems backlog)_

**Hindustan Aeronautics (HAL)**. India's state aircraft builder; it has seven years of orders but waits on imported American jet engines. Factories: India. Programs: Tejas Mk1A (97 more ordered 2025); LCH Prachand (156); ALH Dhruv; Su-30MKI upgrade; GE F414 co-production for Tejas Mk2 / AMCA; HTT-40 trainer. Funded by: Government of India ~71.6%; Large interest-free customer advances from MoD; No debt. Chokepoints upstream: GE F404 engine delivery delays; Titanium and forgings; Avionics imports. Buyers: Indian Air Force; Indian Army; Indian Navy; Coast Guard. _estimate, FY2026 est._

**Leonardo**. Italy's big defense maker: helicopters, fighter-jet parts, satellites and, through a US arm, ship and sensor electronics. Factories: Italy; United Kingdom; United States; Poland. Programs: AW149 / AW101 helicopters; Eurofighter and GCAP; M-346; Leonardo DRS (~72%); Thales Alenia Space (33%) / Telespazio (67%); Leonardo Rheinmetall Military Vehicles JV; Michelangelo air-defense dome. Funded by: Italian Ministry of Economy ~30%; Investment-grade bonds; Cassa Depositi e Prestiti; Bank term loans for Iveco Defence purchase (~EUR 1.7B). Chokepoints upstream: Helicopter gearboxes and castings; Titanium; Electronics; Engines. Buyers: Italian MoD; UK MoD; Poland; US (via DRS); NATO. _estimate, FY2025_

**Bharat Electronics (BEL)**. India's state electronics maker: radars, air-defense systems and military radios. Factories: India. Programs: Akash SAM; QRSAM; Project Kusha long-range SAM; Ashwini and other radars; EW suites; Battlefield management systems. Funded by: Government of India ~51%; Customer advances; No debt. Chokepoints upstream: Imported RF chips and GaN; PCBs; Test equipment. Buyers: Indian Army; Indian Air Force; Indian Navy; DRDO. _estimate, FY2026 est._

**Czechoslovak Group (CSG)**. A Czech company that grew huge by finding and making artillery shells for Ukraine and Europe. Factories: Czechia; SK; Italy; ES; United States; United Kingdom. Programs: Large-caliber and 155mm ammunition (MSM Group); Czech ammunition initiative for Ukraine; Tatra trucks; Excalibur Army; Fiocchi; The Kinetic Group (Federal, Remington, CCI) in the US. Funded by: Michal Strnad (majority owner); EUR 3.8B Euronext Amsterdam IPO (Jan 2026, largest defense IPO ever); Eurobonds; Government-to-government ammunition deals (Czech initiative for Ukraine). Chokepoints upstream: Nitrocellulose and cotton linters; TNT; Forged steel shell bodies; Propellant capacity. Buyers: Ukraine (via Czech government); European NATO armies; US commercial and law-enforcement ammo. _estimate, Jan 2026 IPO / FY2025_

**HD Hyundai Heavy Industries**. The world's biggest shipbuilder; it builds giant cargo ships and warships, and wants to help America build ships again. Factories: South Korea; PH; United States. Programs: KDDX destroyer; Aegis destroyers; FFX frigates; Philippine Navy frigates and corvettes; US Navy MRO and HII partnership; Merged with HD Hyundai Mipo (2025); HiMSEN and licensed 2-stroke marine engines. Funded by: HD Korea Shipbuilding & Offshore Engineering (parent ~69%); KEXIM; Korean bank refund guarantees; Owner prepayments on newbuilds. Chokepoints upstream: Steel plate; Crankshafts and forgings; Welder shortage; LNG cargo systems. Buyers: ROK Navy; Philippine Navy; Global shipowners (MSC, Maersk, QatarEnergy); US Navy (repair). _estimate, 2026 est._

**Saab**. Sweden's defense company: small fighter jets, shoulder-fired weapons soldiers love, radars and submarines. Factories: Sweden (Nordics); United States; BR; India; Australia; United Kingdom. Programs: Gripen E/F (Sweden, Brazil, Thailand, Colombia, Ukraine LOI); GlobalEye AEW; Carl-Gustaf, AT4, NLAW; RBS 70 and Giraffe radars; A26 submarines (Kockums); T-7A trainer (with Boeing). Funded by: Investor AB (~20% capital, ~40% votes); EKN Swedish export credits for Gripen deals; Swedish FMV advance payments; Bank revolver. Chokepoints upstream: GE F414 engines; Energetics; Titanium; Radar GaN modules. Buyers: Swedish FMV; Brazil; US Army; Ukraine; Poland; Thailand. _estimate, FY2025_

**Kongsberg Gruppen**. Norway's missile maker: its ship-killing missiles and air-defense launchers are now bought by the US Navy and Marines. Factories: NO; United States; Australia; Poland. Programs: NASAMS (with RTX); Naval Strike Missile / Joint Strike Missile; NMESIS (USMC); Protector remote weapon stations; Maritime division spin-off (planned 2026); NSM plant in Virginia. Funded by: Norwegian state ~50%; NOK bonds; Eksfin export credit; Owns ~50% of Patria (co-owner of Nammo). Chokepoints upstream: Solid rocket motors (Nammo); Small turbojets; Seekers; Energetics. Buyers: Norway; US Navy and USMC; Australia; Poland; Lithuania; Ukraine. _estimate, FY2025_

**Elbit Systems**. Israel's largest defense firm: drones, rocket launchers, laser air defense and the helmet that F-35 pilots wear. Factories: IL; United States; RO; United Kingdom; BR. Programs: PULS rocket artillery (Netherlands, Germany, Denmark, Spain); Iron Beam laser (with Rafael); Hermes UAVs; Artillery shells (IMI Systems); F-35 helmet display (Collins-Elbit JV); Night vision (Elbit America). Funded by: Federmann family ~44%; Tel Aviv bond market; Israeli MoD advances; US FMF-funded buys via Elbit America. Chokepoints upstream: Energetics; RF and IR components; Rare earths; Shell forgings. Buyers: Israeli MoD; European NATO; US Army (Elbit America); Asia-Pacific. _estimate, FY2025 / 2026 est._

**Teledyne Technologies (incl. Teledyne FLIR, e2v)**. Makes the heat-seeing eyes for missiles, drones and space telescopes. Factories: United States; United Kingdom; France; Canada; NO. Programs: IR seeker focal-plane arrays (HgCdTe, InSb); Teledyne FLIR thermal cameras and IR domes; Black Hornet nano drones; e2v space image sensors and rad-hard data converters. Funded by: Investment-grade bonds; Bank revolver; Serial acquisitions (FLIR 2021, Excelitas aerospace 2025). Chokepoints upstream: Germanium for IR optics; CdZnTe substrates; Cryocoolers; Rad-hard silicon. Buyers: DoD; NASA; Lockheed Martin; RTX; Commercial and industrial buyers. _estimate, FY2025_

**Hanwha Ocean**. A Korean shipyard that builds submarines and gas tankers and bought a Philadelphia yard to build ships in America. Factories: South Korea; United States. Programs: KSS-III Batch-II submarines; Canada submarine bid; Philly Shipyard (bought Dec 2024; MASGA US build-out); US Navy ship repair (MRO); LNG carriers; Austal stake (up to 19.9%). Funded by: Hanwha Aerospace and group (~43%); Korea Development Bank (~19.5%); KEXIM; K-Sure refund guarantees; KRW 2T rights issue (2024). Chokepoints upstream: Steel plate (POSCO); LNG containment license (GTT); Welders; Chinese sanctions on US units (Oct 2025). Buyers: ROK Navy; Global shipowners; US Navy (repair); Canada (bid). _estimate, FY2025 est._

**KNDS (KMW + Nexter)**. The Franco-German company that builds Leopard tanks and CAESAR truck-mounted cannons. Factories: Germany; France; BE; United Kingdom; BR. Programs: Leopard 2A8 (Germany, Netherlands, Czechia, Lithuania, Norway, Sweden); CAESAR howitzer; RCH 155; Boxer (ARTEC, with Rheinmetall); Leclerc XLR; 155mm ammunition (KNDS Ammo). Funded by: Wegmann family holding and French state (50/50); German federal stake under negotiation ahead of planned IPO; Bank syndicate; Customer advance payments. Chokepoints upstream: MTU powerpacks; Renk transmissions; Armor steel; Large castings; Optics. Buyers: Bundeswehr; French DGA; Netherlands; Czechia; Ukraine; Belgium. _estimate, 2025 est.; valuation is IPO talk, not a market price_

**Aselsan**. Turkey's main military electronics company, building the country's own 'Steel Dome' air shield. Factories: Turkey; KZ; AZ. Programs: Steel Dome (Hisar, Siper, Korkut); Radars and EW; KAAN fighter avionics; ASELFLIR; Own GaN line. Funded by: Turkish Armed Forces Foundation ~74%; SSB (Defence Industry Agency) advances; Turkish banks; Eurobonds. Chokepoints upstream: Imported FPGAs and RF chips (US/EU licenses); Rare earths; Export-license denials. Buyers: Turkish SSB; Turkish Armed Forces; Gulf states; Azerbaijan; Pakistan. _estimate, FY2025 / 2026 est._

**Curtiss-Wright**. Makes the special pumps and valves that keep a submarine's nuclear reactor cool; nobody else is approved to make them. Factories: United States; United Kingdom; Canada; CH. Programs: Reactor coolant pumps and valves for Virginia, Columbia, Ford (sole source); AP1000 reactor coolant pumps; Rugged MOSA defense computers; Aircraft actuation and sensors. Funded by: Investment-grade bonds; Bank revolver; Navy cost-plus and fixed-price production awards. Chokepoints upstream: Nuclear-grade castings and forgings; Rare-earth magnets for canned motors; FPGAs; Qualified machinists. Buyers: Bechtel Plant Machinery / Naval Reactors; Electric Boat; HII; Westinghouse; Lockheed Martin; Boeing. _estimate, FY2025_

**Kawasaki Heavy Industries**. Builds half of Japan's submarines, military planes and big chunks of Boeing jets. Factories: Japan; United States; TH. Programs: Taigei-class submarines (with MHI); P-1 patrol and C-2 transport aircraft; PW1100G-JM engine partner (JAEC); Boeing 787 fuselage sections; Liquid hydrogen carriers. Funded by: Japanese megabanks (MUFG, Mizuho, SMBC); JBIC; Japan MoD progress payments. Chokepoints upstream: Submarine-grade steel and batteries; Aero castings; Skilled labor. Buyers: JMSDF; JASDF; Boeing; Pratt & Whitney; Japan Coast Guard. _estimate, FY2025_

**BWX Technologies**. The only company that makes the nuclear reactors that power US submarines and aircraft carriers. Factories: United States; Canada. Programs: Naval reactor cores and NSSS components (sole source) for Virginia, Columbia, Ford; Defense uranium enrichment and tritium; Project Pele microreactor; TRISO fuel; CANDU steam generators; BWXT Medical. Funded by: Naval Reactors cost-plus contracts with progress payments; Bonds and bank revolver; Kinectrics acquisition (~$525M, 2025); DOE/NNSA contracts. Chokepoints upstream: Nuclear-grade forgings; Zirconium; NQA-1 qualified suppliers and welders; Government-furnished HEU. Buyers: US Navy Naval Reactors; DOE/NNSA; Electric Boat and HII (via NR); Canadian utilities (OPG, Bruce Power). _estimate, FY2025 / 2026 est._

**Mazagon Dock Shipbuilders**. India's main submarine and destroyer yard in Mumbai. Factories: India. Programs: P75 Scorpene (Kalvari class) and 3 more; P15B destroyers; P17A frigates; P75I submarines with TKMS (in negotiation). Funded by: Government of India ~81%; Indian Navy stage payments and advances. Chokepoints upstream: Imported submarine steel; Foreign design licenses; MTU engines. Buyers: Indian Navy. _estimate, FY2026 est._

**Hensoldt**. A German company that makes the radar 'eyes' for air-defense systems and fighter jets. Factories: Germany; ZA; United Kingdom; France. Programs: TRML-4D radar (IRIS-T SLM, Ukraine); Eurofighter ECRS Mk1 radar; Optronics and periscopes; PEGASUS SIGINT. Funded by: German state via KfW 25.1%; Leonardo ~22.8%; Bank term loans; 2024 rights issue (ESG acquisition). Chokepoints upstream: GaN MMICs and T/R modules; PCBs; Rare earths; Test capacity. Buyers: Bundeswehr; Diehl Defence; Airbus; NATO allies. _estimate, FY2025_

**HII (Huntington Ingalls: Newport News, Ingalls)**. The only company in America that can build aircraft carriers; it also helps build nuclear submarines. Factories: United States. Programs: Ford-class carriers CVN 79/80/81; Virginia-class SSN (teamed with Electric Boat); Columbia modules; DDG-51 Flight III (Ingalls); LPD/LHA amphibs; REMUS unmanned (Mission Technologies); HD Hyundai partnership (2025 MOU). Funded by: Investment-grade bonds (BBB-); Bank revolver; Navy SIB funds for wages, workforce and supplier development; FY2025 reconciliation shipbuilding ($30.6B mandatory boost); Progress payments. Chokepoints upstream: Shipyard welders and retention; HY-80/HY-100 steel plate; Large castings and forgings; Valves and pumps (Curtiss-Wright); BWXT reactor components. Buyers: US Navy; US Coast Guard. _estimate, FY2025 / 2026 est._

**Toray Industries**. The world's biggest carbon-fiber maker; Boeing's 787 is built from its black thread. Factories: Japan; United States; France; Mexico; HU; South Korea. Programs: Torayca T800/T1100 carbon fiber (787 qualified); Zoltek large-tow fiber (Mexico, Hungary); Toray Advanced Composites (ex-TenCate); Spartanburg SC and Decatur AL US plants. Funded by: Japanese megabanks; JBIC; Long-term Boeing supply contract. Chokepoints upstream: PAN precursor; Line capacity; Energy. Buyers: Boeing; Airbus; Launch vehicle makers; Wind-blade makers; Defense primes. _estimate, FY2025_

**Leonardo DRS**. Builds the giant electric motor and power system that silently drives America's newest nuclear missile submarines. Factories: United States. Programs: Columbia-class integrated power and electric propulsion (sole source); Virginia-class power systems; M-LIDS counter-drone; IR sensors and thermal sights; Tactical network computing. Funded by: Leonardo ~72% (US proxy board); Bonds and revolver; Navy production contracts. Chokepoints upstream: Permanent-magnet motors (rare earths); Power electronics; IR detector materials (HgCdTe, InSb); FPGAs. Buyers: US Navy; US Army; Electric Boat. _estimate, FY2025_

**LIG Nex1**. South Korea's missile maker; its air-defense missiles sell to Gulf countries as a cheaper Patriot alternative. Factories: South Korea. Programs: Cheongung KM-SAM II (Saudi ~$3.2B, UAE ~$3.5B, Iraq ~$2.8B); L-SAM; Haegung naval SAM; Guided rockets. Funded by: LIG Corp (Koo family) ~46%; KEXIM and K-Sure export finance; Customer advances (Saudi, UAE, Iraq). Chokepoints upstream: Seekers; Solid rocket motors and propellant; RF electronics. Buyers: ROK DAPA; Saudi Arabia; UAE; Iraq. _estimate, FY2025 / 2026 est._

**Fincantieri**. Italy's shipbuilder: mostly giant cruise ships, plus warships for Italy and a frigate yard in Wisconsin. Factories: Italy; United States; NO; RO; VN. Programs: Constellation-class frigate (Marinette, cut back to 2 ships); Cruise ships (Carnival, MSC, NCLH, Viking); FREMM and PPA; U212NFS submarines; WASS underwater weapons. Funded by: CDP (Italian state) ~71%; EUR 400M capital increase (2024, WASS purchase); Intesa, UniCredit bank lines; SACE export cover; Cruise-line deposits. Chokepoints upstream: Steel plate; US Marinette workforce; Propulsion (Wartsila, MAN); Outfitting labor. Buyers: Italian Navy; US Navy; Cruise lines; Qatar; Indonesia. _estimate, FY2025_

**Korea Aerospace Industries (KAI)**. South Korea's plane maker: light fighter jets sold to Poland and Asia, plus parts for Airbus and Boeing. Factories: South Korea. Programs: KF-21 Boramae; FA-50 (Poland, Malaysia, Philippines); T-50; Surion helicopter; Airbus and Boeing aerostructures; Satellite buses (CAS500). Funded by: KEXIM (largest shareholder ~26%); Hanwha Aerospace minority stake; Export credit for FA-50 sales. Chokepoints upstream: GE F414 engines (Hanwha license); AESA radar; Titanium. Buyers: ROK Air Force; Poland; Malaysia; Philippines; Airbus; Boeing. _estimate, FY2025 est._

**Kratos Defense & Security Solutions**. Builds low-cost test rockets and robot jets so the military can practise very fast flight without spending a fortune. Factories: United States; IL. Programs: MACH-TB 2.0 hypersonic test ($1.45B); XQ-58 Valkyrie (USMC); Erinyes and Dark Fury hypersonic flyers; Zeus solid rocket motors; GEK800/GEK1500 small turbofans (with GE); Prometheus energetics JV (with Rafael); Satellite ground systems. Funded by: Repeated equity follow-ons (2024-25); Bank revolver (KeyBank-led); OSD TRMC / DIU funding for MACH-TB; GE Aerospace co-investment in small engines; State incentives for new plants. Chokepoints upstream: Solid rocket motor energetics; Small turbojet hot-section castings; Test-range time; Carbon composites. Buyers: MDA; US Air Force; US Navy; USMC; US Army; OSD TRMC; DIU. _reported, Q3 2026 (backlog $2.65B, 2026 revenue guide $1.78-1.81B)_

**Karman Space & Defense**. Makes the heat-proof noses and outer shells of missiles and rockets, like oven mitts for things that fly through fire. Factories: United States. Programs: Hypersonic carbon-carbon and ablative nosecones and TPS; Missile defense structures (SM-3, SM-6, PAC-3, THAAD); GMLRS and tactical missile structures; Trident II D5 deployable systems; Launch payload fairings and interstages; Energetic separation systems. Funded by: Trive Capital (PE sponsor, pre-IPO majority); NYSE IPO Feb 2025 and follow-on secondaries; Refinanced term loan and revolver; Customer-funded tooling from primes. Chokepoints upstream: Carbon fiber and rayon precursor for C-C; Phenolic resins; Energetics; Autoclave and furnace capacity. Buyers: RTX; Lockheed Martin; Northrop Grumman; L3Harris; MDA; Launch providers. _reported, Q3 2026 (backlog $1.7B vs $1.3B in brief; 2026 revenue guide $755-760M)_

**Moog**. Makes the tiny motors that move a missile's fins and a jet's wing flaps, so they steer exactly where told. Factories: United States; United Kingdom; PH; India; Germany. Programs: Missile fin actuation systems; F-35 flight-control actuators; Boeing 787 primary flight controls; Spacecraft thrusters and components; Army turret systems. Funded by: Bank revolver; Bonds; Prime-funded tooling. Chokepoints upstream: Rare-earth magnets; Precision castings; Servo-valve machining capacity. Buyers: Lockheed Martin; RTX; Boeing; Airbus; US Army; NASA. _estimate, FY2025_

**TKMS (thyssenkrupp Marine Systems)**. Germany's submarine builder; it has eight years of orders and can only build so many hulls at once. Factories: Germany; BR. Programs: Type 212CD submarines (Germany, Norway); Type 214; MEKO frigates; Canada patrol submarine bid; Atlas Elektronik sonar; Wismar yard expansion. Funded by: thyssenkrupp retains 51% after Oct 2025 spin-off; Large customer advance payments; German bank lines; German federal interest in a stake. Chokepoints upstream: Pressure-hull steel; Fuel-cell AIP modules; Lithium battery qualification; Yard capacity; MTU diesels. Buyers: German BAAINBw; Norway; Singapore; Israel; Egypt; Brazil. _estimate, Mar 2026 (EUR 20.6B; later reports ~EUR 24.6B)_

**Hexcel**. Makes the special carbon thread that becomes the light, strong skin of fighter jets, airliners and missiles. Factories: United States; France; ES; United Kingdom; MA. Programs: HexTow IM7 carbon fiber (qualified on F-35, missiles, space); In-house PAN precursor (Decatur AL); Prepregs and honeycomb; A350, A320neo, 787 content; LEAP fan-blade materials. Funded by: Bonds and bank revolver; Long-term supply agreements with Airbus and Safran. Chokepoints upstream: Acrylonitrile and PAN precursor; New fiber lines take 18-24 months; Energy cost. Buyers: Airbus; Safran; Boeing; Lockheed Martin; Northrop Grumman; RTX. _estimate, FY2025_

**Mercury Systems**. Builds the tough computer boards and radio parts that sit inside missiles, radars and fighter jets. Factories: United States. Programs: Rugged processing subsystems; RF and microwave modules; SEWIP and LTAMDS content; Secure processing for space and SDA. Funded by: Bank revolver; Activist investor Jana Partners (2022-23); Fixed-price production contracts from primes. Chokepoints upstream: FPGAs (AMD, Altera); GaN/GaAs MMICs; Trusted domestic PCBs. Buyers: RTX; Lockheed Martin; Northrop Grumman; L3Harris; Boeing. _estimate, FY2026 est._

**Chemring Group**. Makes high explosives and the small explosive devices that fire missiles and eject pilots, a part few companies can make. Factories: United Kingdom; NO; United States; Australia. Programs: Chemring Nobel RDX/HMX and octol (one of few Western sources); Aircraft countermeasures (flares); Energetic devices for missiles and ejection seats; Roke (cyber and sensors). Funded by: Bank revolving credit facility; Multi-year customer offtakes funding RDX/HMX expansion; Norwegian government support for Saetre capacity. Chokepoints upstream: Hexamine and nitric acid; Plant safety licensing; Long build times for energetics lines. Buyers: Nammo; Rheinmetall; Saab; US DoD; UK MoD. _estimate, FY2025_

**Austal (incl. Austal USA)**. An Australian shipbuilder whose Alabama yard now builds big chunks of US submarines to help the main yards keep up. Factories: Australia; United States; PH; VN. Programs: Submarine modules for Virginia/Columbia (for Electric Boat); Offshore Patrol Cutter (USCG); T-AGOS and LCU; Landing Craft Heavy and Evolved Cape patrol boats (Australia). Funded by: Hanwha (approved up to 19.9%); US Navy SIB-funded steel and submarine-module facility in Mobile AL; Australian Strategic Shipbuilding Agreement (Henderson); Bank facilities. Chokepoints upstream: Welders in Mobile; Steel and aluminum plate; Module quality certification. Buyers: General Dynamics Electric Boat; US Navy; US Coast Guard; Royal Australian Navy. _estimate, FY2025 est._

**General Atomics (GA-ASI, GA-EMS)**. A family-owned company that makes the Reaper drone family and the electric catapults that launch jets off new aircraft carriers. Factories: United States. Programs: MQ-9B SkyGuardian / SeaGuardian; YFQ-42A CCA Increment 1; EMALS and Advanced Arresting Gear (sole source, Ford-class); Lynx radar; GA-EMS satellites (WSF-M); TRISO nuclear fuel. Funded by: Privately held by Neal and Linden Blue; Customer progress payments; FMS (India, Poland, Japan, Taiwan). Chokepoints upstream: Turboprop engines; Composites; Power electronics; Satcom terminals. Buyers: US Air Force; US Navy; CBP; UK; India; Poland; Japan. _estimate, 2025 est._

**Naval Group**. France's state shipyard: it builds the country's nuclear submarines and its next nuclear aircraft carrier. Factories: France; India; BR. Programs: Suffren-class SSN; SNLE 3G SSBN; PANG nuclear carrier (2038); FDI frigates (France, Greece); Scorpene (India, Brazil, Indonesia); Orka submarines (Netherlands). Funded by: French state 62.25%; Thales 35%; DGA progress payments; Bpifrance export guarantees. Chokepoints upstream: TechnicAtome reactors; HLES submarine steel; Le Creusot heavy forgings; Cherbourg labor. Buyers: French Navy; India; Brazil; Netherlands; Greece; Indonesia. _estimate, 2025 est._

**Ursa Major**. A young company 3D-printing rocket engines and solid rocket motors so the military is not stuck with only two suppliers. Factories: United States. Programs: Hadley LOX/kerosene engine (powers Stratolaunch Talon-A); Draper storable liquid engine; Additively made solid rocket motors (Lynx process); Navy Mk 104 SRM second source (SM-2/SM-6 family); HAVOC hypersonic propulsion. Funded by: Venture: XN, BlackRock, Explorer Fund and others; US Navy and AFRL development contracts; Colorado state support. Chokepoints upstream: Ammonium perchlorate; Copper-alloy powder for printed chambers; Qualification test stands. Buyers: US Navy; Stratolaunch; AFRL; US Army. _estimate, 2025 est._

**Stratolaunch**. Drops a reusable robot rocket-plane from the world's widest airplane so it can fly five times the speed of sound and land again. Factories: United States. Programs: Talon-A reusable hypersonic testbed (Mach 5+ flights 2024-25); Roc carrier aircraft (world's largest wingspan); MACH-TB flights with Kratos. Funded by: Cerberus Capital Management (owner since 2019); OSD TRMC and MDA test contracts (MACH-TB team). Chokepoints upstream: Hadley engines (Ursa Major); TPS tiles; Range and telemetry assets. Buyers: OSD TRMC; MDA; US Navy; AFRL. _estimate, 2025 est._

**Castelion**. A startup trying to make hypersonic missiles cheap enough to build by the thousand, by testing often and fast. Factories: United States. Programs: Blackbeard low-cost hypersonic strike weapon (HIMARS-compatible); Rapid flight-test cadence. Funded by: Venture: Lightspeed, Andreessen Horowitz and others; US Army and Air Force development contracts. Chokepoints upstream: Solid rocket motors; High-temperature materials; Test ranges. Buyers: US Army; US Air Force; US Navy. _estimate, 2025 est._

**Materials Sciences LLC**. A small engineering shop that designs the heat shields and composite skins hypersonic vehicles need to survive. Factories: United States. Programs: Hypersonic TPS and aeroshell design and analysis; Composite missile structures; Composite armor. Funded by: Private ownership; SBIR/STTR and MDA/Navy R&D contracts. Chokepoints upstream: Specialty fibers and resins; High-temperature test time (arc-jets). Buyers: MDA; US Navy; Primes (RTX, Lockheed). _estimate, 2025 est._

**American Pacific Corp (AMPAC, NewMarket subsidiary)**. The only factory in America that makes the oxidizer powder inside almost every US solid rocket motor. Factories: United States. Programs: Ammonium perchlorate (only US producer); Sodium perchlorate; Halotron fire suppressant. Funded by: Parent NewMarket Corp balance sheet (acquired 2022, ~$700M); Multi-year offtakes from SRM primes; DoD interest in capacity expansion. Chokepoints upstream: Single plant at Cedar City, Utah; Electrolytic cell capacity and power; Sodium chlorate feed. Buyers: Northrop Grumman; L3Harris / Aerojet; Anduril; Ursa Major; X-Bow; NASA (via SLS boosters). _estimate, 2025 est._

**Nammo**. A Nordic maker of shells and the rocket motors that push many Western missiles. Factories: NO; FI; Sweden (Nordics); United States; Germany; CH; ES. Programs: 155mm shells (Raufoss); Rocket motors for AMRAAM, ESSM, IRIS-T, NSM; Meteor ramjet propulsion; M72 LAW; Nammo Defense Systems (Mesa AZ). Funded by: Norwegian state 50%; Patria 50% (Finnish state and Kongsberg); EU ASAP ammunition grants; NATO NSPA framework contracts. Chokepoints upstream: Nitrocellulose and propellant; RDX/HMX (Chemring Nobel); TNT; Steel shell bodies. Buyers: Norway; Finland; US Army and Navy; RTX; Diehl; MBDA; NATO NSPA. _estimate, FY2025 est._

**Eurenco**. A French maker of the gunpowder and explosives that fill European artillery shells. Factories: France; BE; Sweden (Nordics). Programs: Bergerac propellant powder and modular charges for 155mm; RDX and explosives (Sorgues); Eurenco Bofors (Karlskoga). Funded by: Private-equity owner (reported Edmond de Rothschild fund) since sale by state-owned SNPE; French state support to restart Bergerac powder plant; EU ASAP grants. Chokepoints upstream: Nitrocellulose from cotton linters or wood pulp; Nitric acid; Environmental permits. Buyers: KNDS France; MBDA; ArianeGroup; European ammunition makers. _estimate, 2025 est._

### Space (16)

| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |
|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| Amazon (Amazon Leo / Project Kuiper) | AMZN | US | Titan | Tier 1 | $2.3T | $715B | n/a | n/a | 11% | 50% | 22% | Commercial_Global |
| SpaceX | SPCX (reported June 2026 Nasdaq IPO; verify) | US | Titan | Tier 1 | $1.8T | $22B | n/a | n/a | 35% | n/a | 45% | ITAR_DFARS_US |
| Rocket Lab | RKLB | US | Titan | Tier 1 | $40B | $1.0B | $3.6B | 3.6 | 50% | 35% | -5% | ITAR_DFARS_US |
| Microchip Technology | MCHP | US | Titan | Tier 3 | $35B | $4.5B | n/a | n/a | -15% | 57% | 30% | ITAR_DFARS_US |
| Firefly Aerospace | FLY | US | Gatekeeper | Tier 1 | $3.7B | $445M | $1.7B | 3.8 | 100% | 23% | -60% | ITAR_DFARS_US |
| OHB SE | OHB.DE | DE | Gatekeeper | Tier 1 | $3.5B | $1.2B | $2.6B | 2.2 | 8% | n/a | 9% | AUKUS_NATO_Allied |
| York Space Systems | YSS | US | Gatekeeper | Tier 1 | $3.3B | $450M | $1.2B | 2.7 | 40% | 20% | 8% | ITAR_DFARS_US |
| Iridium Communications | IRDM | US | Gatekeeper | Tier 1 | $2.5B | $880M | n/a | n/a | 4% | 70% | 56% | Commercial_Global |
| 5N Plus (incl. AZUR SPACE) | VNP.TO | CA | Gatekeeper | Tier 3 | $1.8B | $380M | $350M | 0.9 | 12% | 30% | 19% | AUKUS_NATO_Allied |
| Redwire | RDW | US | Gatekeeper | Tier 2 | $1.5B | $500M | $400M | 0.8 | 25% | 22% | 5% | ITAR_DFARS_US |
| United Launch Alliance |  | US | Gatekeeper | Tier 1 | n/a | $3.0B | $12B | 4.0 | 5% | n/a | n/a | ITAR_DFARS_US |
| Blue Origin |  | US | Titan | Tier 1 | n/a | $1.5B | $8.0B | 5.3 | n/a | n/a | n/a | ITAR_DFARS_US |
| Relativity Space |  | US | Gatekeeper | Tier 1 | n/a | n/a | $2.9B | n/a | n/a | n/a | n/a | ITAR_DFARS_US |
| ArianeGroup |  | FR | Gatekeeper | Tier 1 | n/a | $3.2B | $9.0B | 2.8 | 5% | n/a | n/a | AUKUS_NATO_Allied |
| Mynaric |  | DE | Specialist | Tier 3 | n/a | $30M | n/a | n/a | n/a | n/a | n/a | AUKUS_NATO_Allied |
| Lanteris Space Systems (ex-Maxar Space Systems) |  | US | Specialist | Tier 1 | n/a | $600M | $900M | 1.5 | n/a | n/a | n/a | ITAR_DFARS_US |

**Amazon (Amazon Leo / Project Kuiper)**. The online store giant is building thousands of internet satellites to compete with Starlink, and is the biggest commercial buyer of rocket launches. Factories: United States. Programs: Amazon Leo constellation (~3,236 satellites authorized); Kirkland, WA satellite factory; Largest commercial launch buy ever (ULA, Arianespace, Blue Origin, SpaceX); Leo for government and enterprise. Funded by: Self-funded from operating cash flow (>$10B committed to Leo); Investment-grade bonds. Chokepoints upstream: Launch slots on Vulcan, Ariane 6 and New Glenn; FCC half-deployment deadline (July 2026); Phased-array antenna and chip supply; Satellite factory throughput. Buyers: Consumers and enterprises; Airlines (JetBlue); Telecom partners (Vodafone, Verizon, NBN Co); Governments and DoD. _estimate, FY2025_

**SpaceX**. Builds reusable rockets and runs Starlink, so it launches most of the world's satellites, like a delivery truck company that also owns the shop. Factories: United States. Programs: Falcon 9 / Falcon Heavy; Starship (fully reusable super-heavy); Starlink V2/V3 (~9,000+ satellites in orbit); Starshield proliferated NRO constellation; NSSL Phase 3 Lane 2 (~$5.9B, 28 missions); SDA Tranche 1/2 Tracking & Transport satellites; Golden Dome space-layer bids (reported). Funded by: Reported June 2026 IPO raising roughly $75–86B at ~$1.78T (single-source, verify); Dec 2025 insider tender at ~$800B; Founders Fund, Valor, Fidelity, Baillie Gifford, a16z, Google (early); NASA HLS milestone payments (~$4B Starship lunar lander); NRO / Space Force fixed-price task orders (Starshield). Chokepoints upstream: Raptor turbopump nickel superalloy and copper-alloy chamber parts; Helium and liquid-oxygen supply at Starbase and the Cape; Stainless and aluminum-lithium plate; Range and FAA launch licensing cadence; Rad-tolerant electronics and phased-array RF chips. Buyers: Starlink consumers and enterprises; NASA; NRO; US Space Force / SDA; Commercial satellite operators; Airlines and maritime (Starlink). _estimate, Q4 2026 est._

**Rocket Lab**. Builds small and medium rockets plus whole satellites, so it sells both the delivery truck and the package to the Space Force. Factories: United States; NZ. Programs: Electron small launcher; HASTE hypersonic suborbital testbed (MDA, DIU, MACH-TB with Kratos); Neutron medium-lift reusable rocket (~$70M base price, 8 launches booked Q3 2026); SDA Tranche 2 Transport Layer Beta (~$515M, 18 satellites); SDA tracking-layer satellite award (reported); Space Systems: SolAero solar, Sinclair reaction wheels and star trackers, Geost EO/IR payloads; Pending Iridium acquisition (shareholders approved, regulators pending). Funded by: At-the-market equity programs (fully funded the pending Iridium acquisition); 4.25% convertible notes due 2029 (~$355M, 2024); CHIPS Act preliminary award (~$24M) for SolAero space solar cells; Vector Acquisition SPAC (2021); Khosla Ventures, DCVC early; Government milestone payments (SDA, NASA, MDA/DIU HASTE). Chokepoints upstream: Germanium wafers for multi-junction solar cells; Reaction-wheel precision bearings; Rad-hard FPGAs and processors; Carbon-composite autoclave and fiber placement capacity for Neutron; Archimedes engine turbopump and 3D-printed copper parts; Wallops / Mahia range slots. Buyers: Space Development Agency; NASA; US Space Force; Missile Defense Agency; DIU; Commercial constellations (BlackSky, Synspective, iQPS, Kinéis); Iridium. _reported, Q3 2026_

**Microchip Technology**. Makes the tough computer chips that keep working inside satellites even when space radiation would scramble ordinary chips. Factories: United States; TH; PH; MY. Programs: RT PolarFire and RTG4 radiation-tolerant FPGAs; PIC64-HPSC spaceflight processor for NASA; SAMRH71 rad-hard microcontrollers; Space-grade power and timing parts. Funded by: CHIPS Act preliminary award (~$162M) for Colorado Springs and Gresham fabs; Investment-grade bonds and bank revolver; NASA HPSC development funding. Chokepoints upstream: Foundry wafers for rad-tolerant FPGAs made at UMC in Taiwan; Hermetic ceramic packages; Radiation test beam time (TAMU, LBNL, NSRL); QML-V qualification cycles (12–24 months). Buyers: NASA; Lockheed Martin; Northrop Grumman; L3Harris; Rocket Lab; York Space; ESA primes. _estimate, FY2026 (Mar)_

**Firefly Aerospace**. A Texas company that flies small rockets and landed a robot on the Moon, now growing fast but still losing money on each sale. Factories: United States. Programs: Alpha small launcher; Eclipse medium launcher (with Northrop Grumman); Blue Ghost lunar lander (landed March 2025); Elytra orbital vehicle; VICTUS tactically responsive space missions; SciTec missile-warning software (acquired 2025); AST SpaceMobile and Lockheed multi-launch deals. Funded by: AE Industrial Partners (majority owner pre-IPO); Aug 2025 Nasdaq IPO (~$868M raised at $45); Northrop Grumman strategic investment (Eclipse partner); NASA CLPS and Space Force milestone payments. Chokepoints upstream: Carbon-composite tank fiber placement; Reaver and Miranda engine turbopumps; Test-stand availability after 2025 Alpha stage failure; Launch site slots at Vandenberg and Wallops. Buyers: NASA; US Space Force; Lockheed Martin; AST SpaceMobile; L3Harris; Synspective. _reported, Q3 2026_

**OHB SE**. Germany's biggest home-grown satellite builder, making navigation and spy satellites for Europe. Factories: Germany; Italy; Sweden (Nordics); LU. Programs: Galileo navigation satellites (first and second generation); SARah radar reconnaissance for the Bundeswehr; Meteosat Third Generation; European defense constellation bids; Rocket Factory Augsburg (small launcher, majority owned). Funded by: Fuchs family (controlling); KKR (minority stake via 2023 tender); Schuldschein loans with German banks; ESA and Bundeswehr milestone prepayments. Chokepoints upstream: Space solar cells (Azur Space); Rad-hard components under ITAR (seeks ITAR-free parts); Clean-room integration capacity; Launch slots on Ariane 6 / Vega-C. Buyers: ESA; EU Commission (Galileo); German Bundeswehr / BAAINBw; EUMETSAT. _estimate, 2025 est._

**York Space Systems**. Builds standard satellites quickly on an assembly line, the way a car factory builds the same model over and over, mainly for the Space Force. Factories: United States. Programs: SDA Tranche 1 Transport Layer (42 satellites, ~$382M); SDA Tranche 2 Transport Layer; LX and S-CLASS standard satellite buses; Space Force and NASA missions. Funded by: AE Industrial Partners (majority owner since 2022); Jan 2026 NYSE IPO ($629M raised at $34, ~$4.3B fully diluted); SDA firm-fixed-price tranche milestones. Chokepoints upstream: Optical inter-satellite link terminals; Rad-hard flight computers; Space solar arrays and germanium cells; Launch slots on SpaceX rideshares. Buyers: Space Development Agency; US Space Force; NASA; US Army. _estimate, Feb 2026_

**Iridium Communications**. Runs 66 satellites that let phones and trackers work anywhere on Earth, even at the North Pole, and Rocket Lab is buying it. Factories: United States. Programs: Iridium NEXT 66-satellite cross-linked constellation; Iridium PNT (GPS backup timing); Iridium Certus broadband; DoD Enhanced Mobile Satellite Services; Garmin inReach messaging network. Funded by: Term Loan B (~$1.5B; lenders agreed to keep it after the Rocket Lab deal); Original Iridium NEXT Coface-backed export credit facility (~$1.8B); US DoD EMSS gateway contract (7-year, ~$739M); Pending acquisition by Rocket Lab (per brief; regulatory approvals pending). Chokepoints upstream: Replacement satellite builds; Launch slots; Ground gateway and spectrum rights. Buyers: US Department of Defense; Maritime and aviation operators; Garmin (inReach); IoT and asset-tracking firms. _estimate, 2025 / Q3 2026_

**5N Plus (incl. AZUR SPACE)**. Makes the special germanium wafers and solar cells that power satellites, a part China controls most of the raw metal for. Factories: Canada; United States; Germany. Programs: AZUR SPACE multi-junction space solar cells (Heilbronn); Germanium wafers for space solar; Semiconductor compounds for First Solar thin-film panels; Specialty bismuth and tellurium. Funded by: US DoD Defense Production Act award (~$14M) to expand germanium substrate output in St. George, Utah; Canadian bank revolving credit; Long-term supply contracts with First Solar and space primes. Chokepoints upstream: Germanium feedstock after China's 2023 export licensing and 2024 US ban; Gallium; Epitaxy reactor capacity. Buyers: Airbus; Thales Alenia Space; OHB; US satellite primes and constellations; First Solar. _estimate, 2025 est._

**Redwire**. Makes the fold-out solar panels and star-reading cameras that satellites use, plus small military drones. Factories: United States; BE; Germany. Programs: Roll-out solar arrays (ROSA, iROSA for ISS); Star trackers and sun sensors; Deployable booms and structures; Lunar Gateway power element arrays; Edge Autonomy Penguin and Stalker drones; Phantom very-low-Earth-orbit spacecraft. Funded by: AE Industrial Partners (largest holder); Bain Capital convertible preferred; Genesis Park SPAC (2021); Edge Autonomy acquisition (~$925M, 2025) part-funded with stock. Chokepoints upstream: III-V multi-junction solar cells (SolAero, Spectrolab, Azur); Germanium substrates; Space-qualified composite booms; Thin working capital on fixed-price programs. Buyers: NASA; Lanteris / Intuitive Machines; Boeing; Airbus; DARPA; US Army and allies (drones). _estimate, 2025 est._

**United Launch Alliance**. Launches the most sensitive US spy and military satellites on Vulcan rockets, but depends on a rival, Blue Origin, for its main engines. Factories: United States. Programs: Vulcan Centaur (certified for national security missions 2025); NSSL Phase 3 Lane 2 (~19 missions); Amazon Leo / Kuiper launches; Atlas V retirement manifest; Dream Chaser launches. Funded by: 50/50 joint venture of Boeing and Lockheed Martin; Air Force Launch Service Agreement (~$967M for Vulcan development, 2018); NSSL mission-order progress payments; Amazon Leo launch deposits (38 Vulcan launches). Chokepoints upstream: Blue Origin BE-4 engines (sole source for Vulcan first stage); Northrop Grumman GEM 63XL solid boosters; L3Harris/Aerojet RL10 upper-stage engines; Vertical integration facility and pad turnaround at Cape Canaveral. Buyers: US Space Force; NRO; NASA; Amazon; Sierra Space. _estimate, 2026 est._

**Blue Origin**. Jeff Bezos's rocket company, building the giant New Glenn rocket and the engines its competitor ULA needs to fly. Factories: United States. Programs: New Glenn heavy launcher (booster landing achieved 2025); BE-4 engines (also sold to ULA); Blue Moon MK1/MK2 lunar landers (NASA Artemis V); Blue Ring orbital platform; NSSL Phase 3 Lane 2; Amazon Leo launches. Funded by: Jeff Bezos personal funding (tens of billions cumulative); NASA HLS Blue Moon contract (~$3.4B milestones); NSSL Phase 3 Lane 2 task orders; ULA BE-4 engine purchase payments; Amazon Leo launch deposits. Chokepoints upstream: Oxidizer-rich staged-combustion turbopump alloys and castings; BE-4 engine production rate (feeds both New Glenn and Vulcan); Large composite fairings; Launch Complex 36 cadence. Buyers: ULA; NASA; US Space Force; Amazon; Commercial GEO operators. _estimate, 2026 est._

**Relativity Space**. A rocket startup that switched from 3D-printing whole rockets to building a big reusable one, with billions in orders but no launches yet. Factories: United States. Programs: Terran R medium-lift reusable rocket (first flight targeted 2026); Aeon R engine; Stennis Space Center test complex. Funded by: Eric Schmidt (controlling owner and CEO since 2025); Earlier rounds: Fidelity, BlackRock, Tiger Global, Baillie Gifford ($4.2B valuation, 2021); Customer launch deposits. Chokepoints upstream: Aeon R turbopump and combustion chamber qualification; Large aluminum barrel tooling; Test stand time at Stennis; Cash runway before first revenue flight. Buyers: Intelsat; Eutelsat OneWeb; SES; Impulse Space; Commercial constellations. _estimate, 2026 est._

**ArianeGroup**. Europe's own rocket maker, building the Ariane 6 rocket and France's submarine nuclear missile so Europe does not have to rely on others. Factories: France; Germany. Programs: Ariane 6 (first flight 2024; Amazon Leo launches); M51 submarine-launched ballistic missile for France; Vulcain 2.1 and Vinci engines; Prometheus reusable engine and Themis demonstrator; Sodern star trackers (subsidiary). Funded by: 50/50 joint venture of Airbus and Safran; ESA and CNES institutional funding and Ariane 6 operating support; French DGA (M51 ballistic missile); EU space and defense programmes. Chokepoints upstream: Vulcain turbopump castings; P120C solid boosters (Avio / Europropulsion); Ammonium perchlorate (Regulus, French Guiana); Kourou launch cadence. Buyers: ESA; French DGA and Navy; Amazon; Eutelsat; EU Galileo. _estimate, 2025 est._

**Mynaric**. Makes laser 'phones' that let satellites talk to each other with light, but struggled to build them fast enough and nearly ran out of money. Factories: Germany; United States. Programs: CONDOR Mk3 optical inter-satellite link terminals; SDA Tranche 1/2 Transport Layer terminals via Northrop Grumman; DARPA Space-BACN. Funded by: Financial restructuring under German StaRUG (2025) with lender debt conversion; Acquisition by Rocket Lab agreed 2025 (closing status: verify); Earlier Nasdaq ADS listing (2021). Chokepoints upstream: Laser diodes and fiber amplifiers; Precision optics and fine-steering mirrors; Production yield at serial volumes. Buyers: Northrop Grumman; Rocket Lab; Space Development Agency programs. _estimate, 2025 est._

**Lanteris Space Systems (ex-Maxar Space Systems)**. A Silicon Valley factory that builds big communication satellites and NASA's Moon-station power module, now owned by Intuitive Machines. Factories: United States. Programs: 1300-class GEO satellite bus; NASA Lunar Gateway Power and Propulsion Element; NASA Psyche spacecraft bus; Robotic arms for DARPA and NASA; Golden Dome and SDA bids with Intuitive Machines. Funded by: Acquired by Intuitive Machines (closed Jan 13, 2026; $800M: $450M cash + $350M stock); Prior owner Advent International via Maxar take-private (2023). Chokepoints upstream: Hall-effect thrusters and xenon; Large solar arrays; Rad-hard electronics; Fixed-price GEO contract losses in past years. Buyers: Commercial GEO operators (SiriusXM, Intelsat); NASA; NRO; Intuitive Machines. _reported, Q1 2026_

### Power grid (26)

| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |
|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| Siemens AG (Smart Infrastructure) | SIE.DE | DE | Titan | Tier 1 | $200B | $87B | $135B | 1.6 | 4% | 39% | 19% | Commercial_Global |
| GE Vernova | GEV | US | Titan | Tier 1 | $180B | $40B | $197B | 4.9 | 10% | 20% | 11% | Commercial_Global |
| Schneider Electric | SU.PA | FR | Titan | Tier 1 | $160B | $44B | n/a | n/a | 9% | 42% | 21% | Commercial_Global |
| Eaton | ETN | IE | Titan | Tier 1 | $150B | $31B | $20B | 0.7 | 10% | 38% | 24% | Commercial_Global |
| Siemens Energy | ENR.DE | DE | Titan | Tier 1 | $140B | $50B | $190B | 3.8 | 15% | 18% | 13% | Commercial_Global |
| ABB | ABBN.SW | CH | Titan | Tier 1 | $130B | $34B | $24B | 0.7 | 6% | 39% | 21% | Commercial_Global |
| Hitachi Ltd. (Hitachi Energy, Zurich) | 6501.T | JP | Titan | Tier 1 | $125B | $18B | $50B | 2.9 | 18% | 30% | 15% | Commercial_Global |
| Vertiv Holdings | VRT | US | Titan | Tier 1 | $70B | $15B | $15B | 1 | 25% | 36% | 22% | Commercial_Global |
| Quanta Services | PWR | US | Titan | Tier 1 | $65B | $28B | $44B | 1.6 | 15% | 15% | 10% | Commercial_Global |
| Infineon Technologies | IFX.DE | DE | Titan | Tier 3 | $55B | $17B | n/a | n/a | 3% | 40% | 30% | Commercial_Global |
| Mitsubishi Electric | 6503.T | JP | Titan | Tier 3 | $55B | $37B | n/a | n/a | 4% | 31% | 12% | Commercial_Global |
| Sumitomo Electric Industries | 5802.T | JP | Titan | Tier 1 | $32B | $30B | n/a | n/a | 6% | 19% | 11% | Commercial_Global |
| Prysmian | PRY.MI | IT | Gatekeeper | Tier 1 | $28B | $20B | $20B | 1 | 12% | 35% | 12% | Commercial_Global |
| WEG | WEGE3 | BR | Gatekeeper | Tier 1 | $28B | $7.5B | n/a | n/a | 10% | 33% | 21% | Commercial_Global |
| Nippon Steel (incl. U.S. Steel) | 5401.T | JP | Gatekeeper | Tier 0 | $22B | $60B | n/a | n/a | 5% | 15% | 12% | Commercial_Global |
| HD Hyundai Electric | 267260.KS | KR | Gatekeeper | Tier 1 | $18B | $3.3B | $7.0B | 2.1 | 20% | 30% | 24% | Commercial_Global |
| POSCO Holdings | 005490.KS | KR | Gatekeeper | Tier 0 | $18B | $52B | n/a | n/a | -2% | 8% | 9% | Commercial_Global |
| Hyosung Heavy Industries | 298040.KS | KR | Gatekeeper | Tier 1 | $10B | $4.6B | $8.0B | 1.7 | 12% | 18% | 11% | Commercial_Global |
| Trench Group |  | DE | Gatekeeper | Tier 3 | $9.0B | $1.2B | n/a | n/a | 12% | n/a | 25% | Commercial_Global |
| LS Electric | 010120.KS | KR | Gatekeeper | Tier 1 | $6.5B | $3.3B | $3.0B | 0.9 | 12% | 20% | 10% | Commercial_Global |
| Nexans | NEX.PA | FR | Gatekeeper | Tier 1 | $6.5B | $9.0B | $9.0B | 1 | 8% | 20% | 12% | Commercial_Global |
| Cleveland-Cliffs | CLF | US | Gatekeeper | Tier 0 | $6.0B | $19B | n/a | n/a | -5% | 2% | 5% | Commercial_Global |
| Powell Industries | POWL | US | Gatekeeper | Tier 2 | $5.0B | $1.3B | $2.7B | 2.1 | 15% | 30% | 20% | Commercial_Global |
| Hammond Power Solutions | HPS.A | CA | Gatekeeper | Tier 2 | $1.6B | $900M | n/a | n/a | 18% | 31% | 16% | Commercial_Global |
| Reinhausen GmbH (Maschinenfabrik Reinhausen) |  | DE | Gatekeeper | Tier 3 | n/a | $1.5B | n/a | n/a | 10% | n/a | 25% | Commercial_Global |
| Virginia Transformer Corp |  | US | Gatekeeper | Tier 1 | n/a | $1.0B | n/a | n/a | 20% | n/a | n/a | Commercial_Global |

**Siemens AG (Smart Infrastructure)**. A German giant whose switch cabinets and factory controls sit inside many data centers and plants. Factories: Germany; United States; CN; India; Czechia; AT; Mexico. Programs: Smart Infrastructure: MV switchgear, vacuum interrupters, electrification for data centers; Digital Industries automation; Mobility (rail). Funded by: AA-rated bonds; Holds a stake of about 15–17% in Siemens Energy; Sell-down of Siemens Healthineers. Chokepoints upstream: Vacuum interrupter capacity; Copper; Electronics components. Buyers: Data centers; Utilities; Factories; Rail operators. _estimate, FY2025 / 2026 est._

**GE Vernova**. Builds giant turbines and grid gear that make and move electricity; customers now pay deposits just to get in line. Factories: United States; Mexico; France; Germany; United Kingdom; CH; India; CN; BR. Programs: 7HA heavy-duty gas turbines; Electrification equipment backlog $42.2B (+60% YoY) incl. Prolec GE; HVDC, GIS, synchronous condensers; BWRX-300 small modular reactor. Funded by: Gas turbine slot-reservation agreements with customer deposits for 2028–30 slots; Net-cash investment-grade balance sheet; Bought Xignux's 50% of Prolec GE for $5.3B (2025); Agreed to buy Trench Group for $9.0B (close expected late 2027). Chokepoints upstream: Single-crystal hot-section blades (Howmet, PCC); Large forgings; GOES steel; Bushings and OLTCs. Buyers: US utilities and IPPs; Hyperscale data centers; TSOs in Europe; Middle East utilities. _reported, Q3 2026_

**Schneider Electric**. A French company whose switch cabinets, backup batteries and cooling sit inside data centers all over the world. Factories: France; United States; Mexico; India; CN; ES; Germany. Programs: MV/LV switchgear incl. SF6-free AirSeT; Data-center prefab power modules, UPS; Motivair liquid cooling (majority stake); AVEVA industrial software. Funded by: A-rated euro bonds; Hyperscaler multi-year framework orders; $700M+ US manufacturing expansion. Chokepoints upstream: Vacuum interrupters; Copper; Power electronics. Buyers: Hyperscalers; Utilities; Industrial plants; Buildings. _estimate, FY2025 / 2026 est._

**Eaton**. Makes the switches, breakers and backup power boxes that keep data centers and buildings running safely. Factories: United States; Mexico; IE; United Kingdom; India; CN; Poland; Czechia; DO. Programs: Electrical Americas backlog $16.0B (+33%), segment margin 29.8%; Data-center power chain: MV switchgear, UPS, busway, Boyd liquid cooling; Fibrebond modular power enclosures; Aerospace fuel and hydraulics. Funded by: Investment-grade bonds; Hyperscaler capacity reservations; Bought Boyd Thermal ($9.5B) and Fibrebond ($1.4B) in 2025. Chokepoints upstream: Vacuum interrupters (in-house partly); Copper and GOES; Skilled assembly labor. Buyers: Hyperscalers; Colocation developers; Utilities; Boeing/Airbus (aerospace). _reported, Q3 2026 (electrical backlog)_

**Siemens Energy**. A German maker of power-plant turbines and grid equipment with a record pile of orders: about four years of work waiting. Factories: Germany; United States; Sweden (Nordics); AT; United Kingdom; CN; India; BR; Mexico. Programs: Grid Technologies: FY2026 orders €24.0B, revenue €14.1B; HVDC links (Amprion Korridor B, TenneT 2 GW); HL-class gas turbines for data centers; Siemens Gamesa wind turnaround. Funded by: €15B bank guarantee facility with €7.5B German federal counter-guarantee (2023, exited early); Siemens AG and Siemens Pension Trust stakes; Large customer down-payments on HVDC and gas turbines. Chokepoints upstream: GOES steel; Large forgings and single-crystal turbine blades; Press-pack IGBTs; Bushings and tap changers. Buyers: TenneT; Amprion; 50Hertz; US utilities; Hyperscalers; IPPs. _reported, FY2026 (group backlog €164B)_

**ABB**. A Swiss engineering company making breakers, motors and power gear used in factories and data centers. Factories: CH; Sweden (Nordics); Germany; Italy; United States; India; CN; FI; Poland. Programs: Electrification: switchgear, breakers, data-center power; Motion: motors and drives; Gamesa Electric power conversion (2024). Funded by: A-rated bonds; Robotics sold to SoftBank ($5.4B, 2025) to refocus on electrification; Self-funded US plant expansions. Chokepoints upstream: Vacuum interrupters; Copper; Power semiconductors. Buyers: Data centers; Utilities; Industry; Rail. _estimate, FY2025 / 2026 est._

**Hitachi Ltd. (Hitachi Energy, Zurich)**. One of the few companies that builds the giant transformers and power converters that carry electricity across whole countries, booked years ahead. Factories: Sweden (Nordics); CH; Germany; FI; Poland; United States; Canada; CN; India; BR; ES. Programs: HVDC converter stations (HVDC Light/Classic) incl. TenneT 2 GW offshore programme; Large power transformers to 765 kV; South Boston, Virginia plant expansion; Over $4.5B global capacity build-out through 2027; Bushings (Micafil), GIS and modular substations. Funded by: Parent Hitachi balance sheet (bought ABB's last 19.9% for about $1.7B in 2022); HVDC customer milestone advances (TenneT 2 GW framework, Amprion, SSEN); Multi-year capacity reservation frameworks with TSOs and hyperscalers; Revenue and backlog figures are for the Hitachi Energy segment. Chokepoints upstream: GOES electrical steel; Press-pack IGBTs and thyristors; On-load tap changers (Reinhausen); Transformer test-bay hours and skilled winders. Buyers: TenneT; Amprion; National Grid; US utilities; Hyperscale data centers. _estimate, 2026 (backlog above $50B per CEO)_

**Vertiv Holdings**. Makes the plumbing and backup power that keep hot AI computers cool and switched on. Factories: United States; Mexico; Italy; India; CN; HR; PH. Programs: Liquid-cooling CDUs for AI racks (NVIDIA reference designs); UPS, switchgear and prefab power modules; Q3 2026 sales $4.3B (+61%), organic orders +100%. Funded by: Term loan B and senior notes; Hyperscaler capacity agreements (not counted in backlog); Bolt-on acquisitions (CoolTera, Great Lakes, Purge Rite). Chokepoints upstream: Pumps, cold plates and heat exchangers; Power electronics; Switchgear components. Buyers: Hyperscalers; Colocation providers; NVIDIA-based AI factories. _estimate, Q3 2026 (backlog estimated)_

**Quanta Services**. America's biggest builder of power lines and substations, the crew that actually installs the grid. Factories: United States; Canada; Australia. Programs: Transmission and substation EPC; Data-center electrical and mechanical build-outs; Procures and reserves transformer capacity for utility clients. Funded by: Investment-grade bonds; Utility master service agreements (multi-year); Bought Cupertino Electric (2024) and Dynamic Systems (2025). Chokepoints upstream: Linemen and electricians; LPTs, breakers and switchgear lead times; Permitting. Buyers: US investor-owned utilities; Hyperscalers; Renewables developers. _estimate, 2026 est._

**Infineon Technologies**. Makes the heavy-duty electronic switches that turn power on and off thousands of times a second inside converters and trains. Factories: Germany; AT; MY; HU; CN. Programs: High-power IGBT modules and press-pack devices; HVDC thyristors (Infineon Bipolar); SiC MOSFETs (Kulim 200mm fab). Funded by: EU Chips Act / IPCEI aid for Dresden Smart Power Fab; Euro bonds; Customer prepayments for SiC capacity (Kulim, Malaysia). Chokepoints upstream: SiC substrates; Power-device fab capacity; Packaging for press-pack modules. Buyers: Hitachi Energy; Siemens Energy; GE Vernova; Rail and drives makers; EV makers. _estimate, FY2025 / 2026 est._

**Mitsubishi Electric**. A Japanese giant whose high-voltage chip switches are one of only a few kinds strong enough for long-distance power links. Factories: Japan; United States; TH; CN; India; United Kingdom. Programs: HVIGBT and press-pack modules for HVDC and rail; HVDC Diamond converters; Gas-insulated switchgear and transformers; Space systems (satellites). Funded by: Net-cash balance sheet; Japanese bank lines. Chokepoints upstream: Power-device fab capacity; Packaging and ceramic substrates. Buyers: Hitachi Energy; HVDC integrators; Rail OEMs; Japanese utilities. _estimate, FY2025 / 2026 est._

**Sumitomo Electric Industries**. A Japanese maker of power cables, car wiring and glass fiber for internet links. Factories: Japan; United States; United Kingdom; CN; Mexico; VN; TH. Programs: DC-XLPE HVDC cables (Scotland cable plant); Automotive wiring harnesses; Optical fiber and AI data-center connectivity. Funded by: Japanese megabank loans; Yen bonds. Chokepoints upstream: HVDC cable test and extrusion capacity; Copper; Specialty polymers. Buyers: National Grid / SSEN; TSOs; Automakers; Hyperscalers. _estimate, FY2025 / 2026 est._

**Prysmian**. Makes the thick power cables laid under the sea and across land to carry electricity from wind farms and between countries. Factories: Italy; FI; France; NL; Germany; United States; United Kingdom; ES; BR. Programs: 525 kV XLPE HVDC land and submarine cables; Cable-laying vessels (Leonardo da Vinci, Monna Lisa); Encore Wire US building wire; Planned US HVDC submarine cable plant (Massachusetts). Funded by: Multi-GW capacity-reservation frameworks with TenneT, Amprion, 50Hertz; European Investment Bank loans; Sustainability-linked bonds; Encore Wire deal debt ($4.2B, 2024). Chokepoints upstream: Vertical extrusion towers for HVDC; Cable-laying vessel time; Copper and aluminium rod; XLPE compound (Borealis, Dow). Buyers: TenneT; Amprion; 50Hertz; National Grid; Offshore wind developers. _estimate, FY2025 / 2026 est._

**WEG**. A Brazilian company famous for electric motors that is now building more transformers to sell to North America. Factories: BR; Mexico; United States; CO; CN; India; PT; ZA. Programs: Power and distribution transformers (Brazil, Mexico, Colombia, US); Electric motors and drives; Transformer plant expansions for US demand. Funded by: Founding families control; low debt; Self-funded transformer expansions in Mexico and the US. Chokepoints upstream: GOES; OLTCs and bushings; Copper. Buyers: US and Latin American utilities; Industry; Renewables developers. _estimate, FY2025 / 2026 est._

**Nippon Steel (incl. U.S. Steel)**. Japan's biggest steelmaker, maker of top-grade transformer steel, and now the owner of U.S. Steel. Factories: Japan; United States; India; TH; BR. Programs: High-grade laser-scribed GOES (HiB); U.S. Steel acquisition and about $11B US investment pledge by 2028; Big River 2 electrical steel (non-oriented). Funded by: Japanese megabank bridge and subordinated loans for the $14.9B U.S. Steel deal (June 2025); US government golden share in U.S. Steel; Hybrid bonds. Chokepoints upstream: GOES line capacity; Iron ore and coking coal; Decarburising anneal lines. Buyers: Hitachi Energy; Mitsubishi Electric; Korean and Japanese transformer makers; US transformer OEMs. _estimate, FY2025 / 2026 est._

**HD Hyundai Electric**. A Korean factory group that ships huge transformers to American power companies, which badly need them. Factories: South Korea; United States; BG. Programs: 765 kV and 500 kV LPTs for US utilities; Montgomery, Alabama transformer plant expansion; Gas-insulated switchgear; Bulgaria plant for Europe. Funded by: HD Hyundai group backing; Korean bank loans; US utility advance payments on 765 kV orders. Chokepoints upstream: GOES (POSCO, Nippon Steel); OLTCs and bushings; Section 232 and AD/CVD tariff exposure on Korean imports. Buyers: US investor-owned utilities; ERCOT-region transmission builders; Data centers. _estimate, 2026 est._

**POSCO Holdings**. Korea's big steelmaker, one of the few able to make the special electrical steel that big transformers need. Factories: South Korea; India; CN; ID; Mexico. Programs: Grain-oriented electrical steel (Pohang); Non-oriented EV motor steel; Louisiana steel mill JV with Hyundai Steel. Funded by: Korean bank loans and global bonds; National Pension Service major shareholder. Chokepoints upstream: GOES line capacity; Iron ore; Power prices. Buyers: HD Hyundai Electric; Hyosung; LS Electric; US and Asian transformer makers. _estimate, FY2025 / 2026 est._

**Hyosung Heavy Industries**. A Korean maker of big transformers that owns a Memphis factory, one of the few in America able to build the largest sizes. Factories: South Korea; United States; CN; India. Programs: Memphis, Tennessee 765 kV-capable transformer plant (bought from Mitsubishi Electric 2020); STATCOM and HVDC components; GIS and circuit breakers. Funded by: Korean bank loans; Utility progress payments; Memphis plant expansion capex. Chokepoints upstream: GOES; Bushings and OLTCs; Test-bay capacity. Buyers: US utilities; Korea KEPCO; Middle East utilities. _estimate, 2026 est._

**Trench Group**. Makes the tall insulated plugs that let electricity enter and leave a giant transformer safely; GE Vernova is buying it for about $9 billion. Factories: Germany; Canada; France; Italy; CN; India; BR. Programs: HV condenser bushings (RIP/RIS); Instrument transformers; Air-core reactors and coils. Funded by: Owned by Triton (bought from Siemens Energy, 2024); GE Vernova agreed to buy it for $9.0B (Q3 2026, close expected late 2027); Acquisition leverage from Triton deal. Chokepoints upstream: Resin-impregnated paper winding capacity; Porcelain and composite insulators; Copper. Buyers: Siemens Energy; Hitachi Energy; GE Vernova; Utilities. _estimate, Q3 2026_

**LS Electric**. A Korean company making switch cabinets and transformers, growing fast by selling to American data centers. Factories: South Korea; United States; CN; VN. Programs: Switchgear and distribution transformers for US data centers; Bastrop, Texas manufacturing campus; Ultra-high-voltage transformers (Busan). Funded by: LS Group backing; Korean bank loans; US expansion capex. Chokepoints upstream: Vacuum interrupters; GOES; Copper. Buyers: US data-center builders; Battery plants; KEPCO. _estimate, 2026 est._

**Nexans**. A French cable maker that builds and lays the long power cables under the sea between countries. Factories: France; NO; United States; BE; Germany; MA; Canada. Programs: Halden, Norway HVDC submarine cable plant; Aurora cable-laying vessel; Great Sea Interconnector, Celtic Interconnector. Funded by: Euro bonds; TSO capacity reservations; Customer advances on submarine cable projects. Chokepoints upstream: HVDC extrusion capacity; Vessel availability; Copper. Buyers: TSOs; Offshore wind developers; Utilities. _estimate, FY2025 / 2026 est._

**Cleveland-Cliffs**. The only American steelmaker that makes the special steel inside transformers, so the US grid leans on a couple of its mills. Factories: United States; Canada. Programs: Grain-oriented electrical steel (Butler, PA; Zanesville, OH), the only US GOES maker; Weirton, WV plan to build distribution transformers; Section 232 steel tariffs protect pricing. Funded by: Asset-based revolving credit facility (about $4.75B); High-yield senior notes; DOE decarbonisation grants (later scaled back). Chokepoints upstream: Silicon steel melt and decarburising anneal lines; Old mill reliability; Limited high-permeability grades. Buyers: US transformer makers (Virginia Transformer, Howard, ERMCO, Prolec GE); Distribution transformer OEMs. _estimate, FY2025 / 2026 est._

**Powell Industries**. Builds custom steel rooms full of switches that control power at gas plants and data centers, with two years of orders waiting. Factories: United States; Canada. Programs: Custom 5–38 kV metal-clad switchgear; E-houses (prefabricated power control rooms); LNG terminals, data centers, utilities; FY2026 bookings $2.6B, book-to-bill 2.0. Funded by: Net cash, no debt; Customer milestone and progress billings on E-house projects. Chokepoints upstream: Vacuum interrupters and breakers from larger OEMs; Copper bus; Skilled craft labor (flagged risk for FY27–28). Buyers: LNG exporters; Petrochemical plants; Utilities; Data centers. _reported, FY2026 (Sep 2026)_

**Hammond Power Solutions**. A Canadian maker of smaller transformers that power the rooms inside data centers, with orders roughly doubled in a year. Factories: Canada; United States; Mexico; India. Programs: Dry-type and small liquid-filled transformers; Data centers now over 30% of revenue; Q2 2026 sales C$325M; backlog about double a year earlier. Funded by: Bank credit facility used for AEG acquisition (closed June 2026); Customer deposits on large data-center orders. Chokepoints upstream: GOES and copper; Winding labor; Cast-resin capacity. Buyers: Data-center builders; Electrical distributors; Industrial plants. _estimate, Q2–Q3 2026_

**Reinhausen GmbH (Maschinenfabrik Reinhausen)**. A family company in Germany that makes the gear-shifter inside most of the world's big transformers; almost everyone buys from it. Factories: Germany; United States; CN; India; BR; MY. Programs: OILTAP and VACUTAP on-load tap changers (dominant global share outside China); MSENSE/ETOS transformer monitoring; New 7,200 m2 VACUTAP production hall (2025). Funded by: Family-owned (Scheubeck family), self-funded; No public debt. Chokepoints upstream: Vacuum interrupters for VACUTAP; Precision copper and brass contacts; Insulating pressboard and resin. Buyers: Hitachi Energy; Siemens Energy; GE Vernova / Prolec GE; HD Hyundai Electric; Hyosung; Virginia Transformer; WEG. _estimate, 2024 revenue €1.2B; 2025–26 est._

**Virginia Transformer Corp**. The biggest American-owned maker of power transformers, adding factories because customers wait years. Factories: United States; Mexico. Programs: Largest US-owned power transformer maker (Roanoke VA, Pocatello ID, Rincon GA, Mexico); Expansion into larger power transformers; Data-center substation transformers. Funded by: Family-owned (Pratap family); Utility and data-center deposits and reservations; State incentives for new US plants (incl. Georgia). Chokepoints upstream: GOES (Cleveland-Cliffs and imports); OLTCs (Reinhausen) and bushings; Test-bay and winding labor. Buyers: US utilities; Data-center developers; Renewables developers. _estimate, 2025 est._

### Chips and chip testing (47)

| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |
|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| NVIDIA | NVDA | US | Titan | Tier 1 | $4.3T | $213B | $500B | 2.3 | 99% | 71% | 64% | Commercial_Global |
| Taiwan Semiconductor Manufacturing Co. (TSMC) | 2330.TW / TSM | TW | Titan | Tier 1 | $1.8T | $122B | n/a | n/a | 17% | 60% | 71% | Copy_Exact_Fab |
| SK hynix | 000660.KS | KR | Titan | Tier 1 | $1.4T | $170B | n/a | n/a | 95% | 75% | 82% | Copy_Exact_Fab |
| Samsung Electronics (Memory + Foundry) | 005930.KS | KR | Titan | Tier 1 | $1.3T | $330B | n/a | n/a | 22% | 50% | 45% | Copy_Exact_Fab |
| Micron Technology | MU | US | Titan | Tier 1 | $1.0T | $133B | n/a | n/a | 105% | 78% | 85% | Copy_Exact_Fab |
| ASML Holding | ASML | NL | Titan | Tier 2 | $500B | $37B | $44B | 1.2 | 15% | 53% | 38% | Commercial_Global |
| Applied Materials | AMAT | US | Titan | Tier 2 | $300B | $28B | n/a | n/a | 6% | 48% | 31% | Commercial_Global |
| Lam Research | LRCX | US | Titan | Tier 2 | $280B | $21B | n/a | n/a | 7% | 49% | 35% | Commercial_Global |
| Intel | INTC | US | Titan | Tier 1 | $200B | $53B | n/a | n/a | -6% | 36% | 22% | Copy_Exact_Fab |
| KLA Corporation | KLAC | US | Titan | Tier 2 | $200B | $14B | n/a | n/a | 7% | 61% | 44% | Commercial_Global |
| Tokyo Electron (TEL) | 8035.T | JP | Titan | Tier 2 | $140B | $16B | n/a | n/a | 15% | 47% | 31% | Commercial_Global |
| Advantest | 6857.T | JP | Titan | Tier 2 | $120B | $7.1B | n/a | n/a | 30% | 58% | 40% | Commercial_Global |
| Semiconductor Manufacturing International Corp. (SMIC) | 0981.HK / 688981.SS | CN | Titan | Tier 1 | $90B | $9.3B | n/a | n/a | 10% | 21% | 55% | Copy_Exact_Fab |
| Atlas Copco (Edwards Vacuum) | ATCO-A.ST | SE | Titan | Tier 3 | $80B | $16B | n/a | n/a | 6% | 43% | 25% | Copy_Exact_Fab |
| ASE Technology Holding (incl. SPIL) | 3711.TW / ASX | TW | Titan | Tier 2 | $60B | $20B | n/a | n/a | 2% | 18% | 23% | Commercial_Global |
| ASM International | ASM.AS | NL | Titan | Tier 2 | $45B | $3.7B | n/a | n/a | 13% | 51% | 33% | Commercial_Global |
| DISCO Corporation | 6146.T | JP | Titan | Tier 2 | $40B | $2.9B | n/a | n/a | 18% | 70% | 45% | Commercial_Global |
| Carl Zeiss AG (ZEISS SMT) | Private (Carl Zeiss Foundation) | DE | Titan | Tier 3 | $40B | $12B | n/a | n/a | 8% | 55% | 20% | Copy_Exact_Fab |
| Teradyne | TER | US | Titan | Tier 2 | $32B | $3.1B | n/a | n/a | 2% | 58% | 25% | Commercial_Global |
| GlobalFoundries | GFS | US | Gatekeeper | Tier 1 | $22B | $6.8B | n/a | n/a | -1% | 25% | 35% | Copy_Exact_Fab |
| Kyocera | 6971.T | JP | Gatekeeper | Tier 3 | $18B | $13B | n/a | n/a | 1% | 26% | 12% | Copy_Exact_Fab |
| VAT Group | VACN.SW | CH | Gatekeeper | Tier 3 | $15B | $1.2B | n/a | n/a | 6% | 63% | 32% | Copy_Exact_Fab |
| Ibiden | 4062.T | JP | Gatekeeper | Tier 3 | $15B | $2.7B | n/a | n/a | 2% | 25% | 25% | Commercial_Global |
| Lasertec | 6920.T | JP | Gatekeeper | Tier 3 | $12B | $1.7B | $2.0B | 1.2 | 20% | 60% | 45% | Commercial_Global |
| Amkor Technology | AMKR | US | Gatekeeper | Tier 2 | $12B | $6.7B | n/a | n/a | 0% | 14% | 17% | Commercial_Global |
| Chroma ATE | 2360.TW | TW | Gatekeeper | Tier 3 | $12B | $950M | n/a | n/a | 15% | 60% | 30% | Commercial_Global |
| MKS Inc. | MKSI | US | Gatekeeper | Tier 3 | $11B | $3.8B | n/a | n/a | 3% | 47% | 24% | Copy_Exact_Fab |
| King Yuan Electronics (KYEC) | 2449.TW | TW | Gatekeeper | Tier 2 | $10B | $1.6B | n/a | n/a | 20% | 37% | 55% | Commercial_Global |
| Technoprobe | TPRO.MI | IT | Gatekeeper | Tier 3 | $10B | $710M | n/a | n/a | 25% | 44% | 32% | Commercial_Global |
| Unimicron Technology | 3037.TW | TW | Gatekeeper | Tier 3 | $10B | $4.3B | n/a | n/a | 0% | 15% | 22% | Commercial_Global |
| Advanced Energy Industries | AEIS | US | Gatekeeper | Tier 3 | $9.0B | $1.8B | n/a | n/a | 0% | 38% | 18% | Copy_Exact_Fab |
| JCET Group | 600584.SS | CN | Gatekeeper | Tier 2 | $9.0B | $5.4B | n/a | n/a | 5% | 13% | 18% | Commercial_Global |
| TRUMPF | Private (Leibinger family) | DE | Gatekeeper | Tier 3 | $8.0B | $4.8B | n/a | n/a | -3% | 40% | 10% | Copy_Exact_Fab |
| FormFactor | FORM | US | Gatekeeper | Tier 3 | $6.0B | $790M | n/a | n/a | 2% | 41% | 18% | Commercial_Global |
| Shinko Electric Industries | Private (JIC consortium) | JP | Gatekeeper | Tier 3 | $4.5B | $1.6B | n/a | n/a | 0% | 18% | 20% | Commercial_Global |
| SKC / Absolics (glass-core substrates) | 011790.KS (SKC) | KR | Gatekeeper | Tier 3 | $4.0B | $1.4B | n/a | n/a | -5% | 10% | 5% | Commercial_Global |
| Rorze Corporation | 6323.T | JP | Gatekeeper | Tier 3 | $3.0B | $900M | n/a | n/a | 18% | 45% | 33% | Copy_Exact_Fab |
| WinWay Technology | 6515.TW | TW | Gatekeeper | Tier 3 | $3.0B | $250M | n/a | n/a | 30% | 50% | 35% | Commercial_Global |
| LEENO Industrial | 058470.KQ | KR | Gatekeeper | Tier 3 | $2.5B | $220M | n/a | n/a | 12% | 55% | 45% | Commercial_Global |
| Micronics Japan Co. (MJC) | 6871.T | JP | Gatekeeper | Tier 3 | $2.0B | $450M | n/a | n/a | 25% | 45% | 28% | Commercial_Global |
| Smiths Interconnect (sold by Smiths Group to Molex/Koch, Apr 2026) | Private (Molex, a Koch company) | US | Gatekeeper | Tier 3 | $1.8B | $530M | n/a | n/a | 5% | 37% | 21% | Commercial_Global |
| Cohu | COHU | US | Gatekeeper | Tier 3 | $1.3B | $440M | n/a | n/a | -15% | 43% | 7% | Commercial_Global |
| AT&S Austria Technologie & Systemtechnik | ATS.VI | AT | Gatekeeper | Tier 3 | $1.3B | $1.9B | n/a | n/a | 2% | 15% | 25% | Commercial_Global |
| Ferrotec Holdings | 6890.T | JP | Gatekeeper | Tier 3 | $1.2B | $1.6B | n/a | n/a | 8% | 32% | 20% | Copy_Exact_Fab |
| Aehr Test Systems | AEHR | US | Gatekeeper | Tier 3 | $1.0B | $60M | n/a | n/a | -5% | 40% | 0% | Commercial_Global |
| LPKF Laser & Electronics | LPK.DE | DE | Specialist | Tier 3 | $250M | $140M | n/a | n/a | -5% | 40% | 5% | Commercial_Global |
| CoorsTek | Private (Coors family) | US | Gatekeeper | Tier 3 | n/a | $1.5B | n/a | n/a | 5% | 35% | 18% | Copy_Exact_Fab |

**NVIDIA**. Designs the AI chips everyone wants, then pays other factories to build them; the biggest buyer of chip-making capacity. Factories: Taiwan; United States; Mexico. Programs: Blackwell Ultra GB300 NVL72; Vera Rubin NVL144 (2026); CoWoS-L capacity reservations at TSMC; Spectrum-X and NVLink networking. Funded by: Hyperscaler and sovereign capex budgets (customers pay on delivery); Investment-grade balance sheet; funds its own supply chain via $50B+ purchase obligations and capacity prepayments; Equity stakes it places into customers and suppliers (OpenAI, Intel $5B, CoreWeave). Chokepoints upstream: TSMC CoWoS capacity; HBM supply; ABF substrates and T-glass; Burn-in and system-level test capacity; Customer data-center power. Buyers: Microsoft; Meta; Google; Amazon; Oracle; xAI and OpenAI; Sovereign AI programs. _estimate, FY2026 (Jan-26) rev; $500B Blackwell+Rubin bookings through CY2026; Apr-2026 mkt cap_

**Taiwan Semiconductor Manufacturing Co. (TSMC)**. The world's biggest chip bakery: almost every top AI and phone chip is printed in its factories, mostly in Taiwan. Factories: Taiwan; United States; Japan; Germany; CN. Programs: N2 (2nm GAA) ramp 2025-26, A16 backside power 2026-27; CoWoS-L and SoIC advanced packaging for NVIDIA Blackwell and Rubin; Arizona Fab 21 phases under a $165B US commitment; Kumamoto (JP) and Dresden (DE) fabs. Funded by: US CHIPS Act $6.6B grant + up to $5B loans (Arizona); Japan METI subsidies up to ~JPY1.2T (JASM Kumamoto); German state aid ~EUR5B (ESMC Dresden JV with Bosch, Infineon, NXP); Customer capacity prepayments (NVIDIA, Apple, AMD), NT$/US$ bonds; Taiwan National Development Fund ~6% holder. Chokepoints upstream: ASML EUV and High-NA tool slots; CoWoS interposer and ABF substrate capacity; HBM supply; Taiwan grid power and water; Arizona skilled labor. Buyers: NVIDIA; Apple; AMD; Broadcom; Qualcomm; MediaTek; Hyperscaler ASIC teams. _estimate, FY2025 rev; mid-2026 mkt cap_

**SK hynix**. Makes the super-fast memory stacked next to AI chips, like the short-term memory of an AI brain, and leads the world at it. Factories: South Korea; CN; United States. Programs: HBM3E 12-high and HBM4 for NVIDIA Rubin (~57% HBM share Q4-2025); M15X Cheongju fab; Yongin semiconductor cluster; West Lafayette, Indiana advanced packaging. Funded by: US CHIPS Act up to $458M grant + $500M loans (Indiana HBM packaging plant); Korean policy finance and K-Chips tax credits; NVIDIA HBM long-term supply commitments with prepayments; SK Square ~20% anchor holder. Chokepoints upstream: TC bonders and hybrid bonding (Hanmi, ASMPT); EUV for 1c DRAM; TSV etch and HBM probe cards; HBM4 base-die logic from TSMC. Buyers: NVIDIA; AMD; Google; AWS; Microsoft. _estimate, 2026e rev; Jun-2026 mkt cap_

**Samsung Electronics (Memory + Foundry)**. Korea's giant that makes memory chips, phone chips and phones, and runs the second-biggest contract chip factories after TSMC. Factories: South Korea; United States; CN; VN. Programs: HBM3E 12-high and HBM4 for NVIDIA and AMD; SF2 2nm GAA foundry; Taylor, TX fab (2026 start); Pyeongtaek P4/P5 and Yongin mega-cluster. Funded by: US CHIPS Act $4.745B award (Taylor, TX); Tesla $16.5B AI6 foundry contract (2025-2033); Korea K-Chips Act tax credits and KDB policy loans (Yongin cluster); HBM supply agreements with customer prepayments. Chokepoints upstream: EUV tool slots; HBM TSV and hybrid-bonding yield; Japanese photoresists and fluorinated gases; Korean grid power for Yongin. Buyers: NVIDIA; Apple; Tesla; Google; Qualcomm; Hyperscalers. _estimate, 2026e rev; Jun-2026 mkt cap_

**Micron Technology**. The only big American memory-chip maker; its sales more than tripled in one year because AI needs so much memory. Factories: United States; Taiwan; Japan; SG; MY; India. Programs: HBM3E and HBM4 for NVIDIA; 1-gamma EUV DRAM; Boise ID1/ID2 fabs and Clay, NY megafab; Singapore HBM packaging; Sanand, India ATMP. Funded by: US CHIPS Act up to ~$6.4B grants (Idaho, New York, Virginia); 35% advanced manufacturing investment tax credit; Customer long-term agreements with prepayments locking ~35% of revenue through 2030; New York and Idaho state incentives. Chokepoints upstream: Cleanroom construction speed; EUV tools; HBM packaging capacity; Specialty gases and wet chemicals. Buyers: NVIDIA; Hyperscalers; Dell, HP, Lenovo; Apple; Automotive. _reported, FY2026 (Aug) rev reported; mid-2026 mkt cap_

**ASML Holding**. The only company on Earth that makes the giant light machines needed to print the smallest chips, each costing hundreds of millions. Factories: NL; United States; Germany; Taiwan; South Korea. Programs: NXE:3800E low-NA EUV; EXE:5200 High-NA EUV (~EUR350M+ each); DUV immersion NXT:2100i; Installed-base service (EUR8.2B in 2025). Funded by: Customer down payments on EUV and High-NA orders; 2012 Customer Co-Investment Program (Intel, TSMC, Samsung); Euro bonds; EUR12B buyback through 2028. Chokepoints upstream: Zeiss SMT EUV optics (sole source); Trumpf CO2 drive lasers (sole source); VDL and precision mechatronics suppliers; Dutch and US export licenses. Buyers: TSMC; Samsung; Intel; SK hynix; Micron; Chinese fabs (DUV only). _reported, FY2025 reported (EUR32.7B sales, EUR38.8B backlog); mid-2026 mkt cap_

**Applied Materials**. Makes many of the machines that lay down and shape the thin layers inside chips, like the biggest appliance maker for chip bakeries. Factories: United States; SG; IL; South Korea; Taiwan; CN. Programs: Endura PVD, Producer CVD, Centura epi for GAA; Sculpta pattern shaping; eBeam metrology (VeritySEM, PROVision); Kinex hybrid bonding with Besi (~9% stake). Funded by: Investment-grade bonds; Self-funded ~$5B EPIC R&D center (Silicon Valley); Customer deposits on large orders. Chokepoints upstream: RF power (MKS, Advanced Energy); Vacuum valves (VAT); Ceramic heaters and chucks (Kyocera, NGK, CoorsTek); Gas delivery modules (Ultra Clean, Ichor). Buyers: TSMC; Samsung; Intel; Micron; SK hynix; Chinese fabs (~30% of sales). _estimate, FY2025 (Oct) rev; mid-2026 mkt cap_

**Lam Research**. Makes the machines that carve tiny deep holes and trenches into chips, especially memory chips stacked hundreds of layers tall. Factories: United States; MY; South Korea; AT. Programs: Vantex and Akara high-aspect-ratio etch for 3D NAND and GAA; ALTUS Halo molybdenum ALD; SABRE 3D plating for HBM TSVs; Aether dry photoresist. Funded by: Investment-grade bonds; Self-funded Malaysia (Batu Kawan) and Korea manufacturing. Chokepoints upstream: RF generators (Advanced Energy, Comet); Ceramic chucks and chamber parts; Gas boxes (Ichor, Ultra Clean); Silicon electrodes (Silfex, in-house). Buyers: Samsung; SK hynix; Micron; TSMC; YMTC and CXMT (China). _estimate, FY2026 (Jun) est.; mid-2026 mkt cap_

**Intel**. America's home-grown chipmaker, trying to win back the lead in making chips, and now partly owned by the US government. Factories: United States; IE; IL; MY; VN. Programs: Intel 18A (Panther Lake) and 14A with High-NA EUV; Intel Foundry external customers; Secure Enclave for DoD; Ohio fab (pushed to ~2030). Funded by: US government ~10% equity stake (converted $8.9B CHIPS grants, Aug 2025); NVIDIA $5B and SoftBank $2B equity (2025); Brookfield 49% of Arizona fab JV; Apollo 49% of Ireland Fab 34 JV; $3B Secure Enclave program (DoD trusted chips). Chokepoints upstream: Foundry customer commitments; High-NA EUV learning curve; Foveros/EMIB packaging capacity; Capital. Buyers: Dell; HP; Lenovo; Microsoft (18A); US DoD; Hyperscalers. _estimate, FY2025 rev; mid-2026 mkt cap_

**KLA Corporation**. Makes the super-microscopes that check every chip layer for tiny mistakes, like a teacher who spots every spelling error. Factories: United States; SG; IL; United Kingdom. Programs: Gen5 broadband plasma optical wafer inspection; eSL10 e-beam inspection; Archer overlay metrology; Teron reticle inspection; SPTS etch and PVD for advanced packaging. Funded by: Investment-grade bonds; Self-funded; very high free cash flow. Chokepoints upstream: DUV laser light sources; Precision stages and optics; Image-computing processors; Specialist optical engineers. Buyers: TSMC; Samsung; Intel; Micron; Chinese fabs. _estimate, FY2026 (Jun) est.; mid-2026 mkt cap_

**Tokyo Electron (TEL)**. Japan's biggest chip-machine maker; its machines spread and develop the light-sensitive coating used in every chip printing step. Factories: Japan; South Korea; Taiwan; United States. Programs: CLEAN TRACK LITHIUS Pro Z coater/developer (~90% of EUV tracks); Tactras etch; cryogenic etch for 3D NAND; Ulucus wafer bonding and laser lift-off; Episode ALD. Funded by: Debt-free balance sheet; Japanese megabank lines (MUFG, SMBC). Chokepoints upstream: Japanese precision machining subcontractors; RF power and vacuum components; Rorze wafer robots and EFEMs. Buyers: TSMC; Samsung; Chinese fabs (~40%); Intel; Micron. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Advantest**. Makes the testing robots that quiz every AI chip before it ships, and does most of that work for AI chips. Factories: Japan; MY; South Korea; Germany; United States. Programs: V93000 EXA Scale SoC test (dominant on AI GPUs); T5800/T5830 memory and HBM testers; System-level test (Advantest SLT); ACS cloud test analytics. Funded by: Japanese megabanks; Self-funded; buybacks. Chokepoints upstream: Pin-electronics ASICs; Probe cards (FormFactor, Technoprobe); Sockets and load boards; Active thermal control handlers. Buyers: TSMC; KYEC; ASE; SK hynix; Samsung; NVIDIA test flow. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Semiconductor Manufacturing International Corp. (SMIC)**. China's biggest chipmaker, making advanced chips with older machines because it is not allowed to buy the newest ones. Factories: CN. Programs: 7nm-class (N+2/N+3) via DUV multi-patterning for Huawei; 28nm mature-node expansion; Domestic AI accelerator supply. Funded by: China Big Fund I/II/III (National IC Industry Investment Fund); Datang Telecom and local-government JV funds (Beijing, Shanghai Lingang); Chinese state banks. Chokepoints upstream: No EUV (export controls); Restricted DUV immersion tools and spare parts; US Entity List; Multi-patterning yield. Buyers: Huawei/HiSilicon; Chinese fabless; Chinese automotive. _estimate, FY2025; mid-2026 mkt cap (A+H)_

**Atlas Copco (Edwards Vacuum)**. Through its Edwards unit, makes the pumps that suck the air out of chip machines and clean the toxic gases left over. Factories: Sweden (Nordics); United Kingdom; South Korea; Czechia; United States; CN. Programs: Edwards dry vacuum pumps and abatement (leading semi share); Leybold vacuum; New York and Korea pump plants. Funded by: Investor AB (Wallenberg) ~17% anchor; Investment-grade bonds; CHIPS Act ~$18M incentive for Edwards dry-pump plant, Genesee County, NY. Chokepoints upstream: Castings and rotors; Motors and rare-earth magnets; Abatement burner components. Buyers: Samsung; TSMC; Intel; Micron; WFE OEMs. _estimate, FY2025 (Vacuum Technique ~ $4.5B of group); mid-2026 mkt cap_

**ASE Technology Holding (incl. SPIL)**. The world's largest chip packager and tester: it wraps finished chips in their protective case and checks they work. Factories: Taiwan; CN; MY; South Korea; Japan; SG; Mexico. Programs: VIPack and FOCoS 2.5D/3D packaging; SPIL CoWoS-S back-end for TSMC; Leading-edge AI test (~$1.6B+ in 2025); Kaohsiung K28 expansion. Funded by: Taiwanese bank syndicates; Corporate bonds; Customer-committed capacity for leading-edge test. Chokepoints upstream: ABF substrates; Test sockets and probe cards; Burn-in and SLT capacity; Gold and copper wire; Taiwan power. Buyers: NVIDIA (via TSMC); Apple; Qualcomm; AMD; Broadcom. _estimate, FY2025; mid-2026 mkt cap_

**ASM International**. Makes machines that paint chip layers one atom at a time, which the newest 2nm chips cannot be made without. Factories: SG; South Korea; United States. Programs: ALD leader (~55% share) for GAA gate stacks; Intrepid epitaxy; PE-ALD and Synergis platforms; Arizona and Korea R&D expansions. Funded by: Net cash; ~25% stake in ASMPT (Hong Kong) held as a liquidity reserve. Chokepoints upstream: ALD precursors (Merck, Air Liquide, Entegris); Vacuum valves and ceramic heaters; Singapore manufacturing capacity. Buyers: TSMC; Samsung; Intel; Chinese fabs. _estimate, FY2025; mid-2026 mkt cap_

**DISCO Corporation**. Makes the saws and grinders that cut wafers into chips and shave them thinner than paper, and sells the blades again and again. Factories: Japan. Programs: Dicing saws and laser saws (~70%+ share); DGP grinders for ultra-thin HBM wafers; KABRA SiC ingot slicing; Dicing blades and grinding wheels (recurring consumables). Funded by: Debt-free; self-funded; Japanese regional and megabank lines. Chokepoints upstream: Diamond abrasives (in-house blade making); Japanese precision castings; Hiroshima factory capacity. Buyers: SK hynix; TSMC (CoWoS); ASE; Amkor; Micron; SiC makers. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Carl Zeiss AG (ZEISS SMT)**. Polishes the mirrors inside ASML's machines so smooth that, scaled to the size of Germany, the biggest bump would be under a millimetre. Factories: Germany; United States; CN. Programs: EUV projection and illumination optics for NXE and EXE (High-NA anamorphic mirrors); Hyper-NA R&D; AIMS EUV mask review and MeRiT mask repair. Funded by: Carl Zeiss Foundation (sole owner); ASML 24.9% of Carl Zeiss SMT (EUR1B, 2016) plus ~EUR760M R&D and capex support; German and EU R&D grants. Chokepoints upstream: Ultra-low-expansion glass-ceramics (Schott Zerodur, Corning ULE); Ion-beam figuring capacity; Mo/Si multilayer coating; Oberkochen cleanroom space. Buyers: ASML (sole); Mask shops; Fabs (mask metrology). _estimate, FY2024/25 group est.; valuation is an estimate_

**Teradyne**. America's main chip-tester maker, number two after Advantest, checking chips for phones and custom AI processors. Factories: United States; MY; PH; DK. Programs: UltraFLEXplus SoC test for AI ASICs; Magnum EPIC memory and HBM test; Titan HP system-level test; Universal Robots and MiR (robotics). Funded by: Net cash; ~10% stake in Technoprobe ($415M, 2024). Chokepoints upstream: Probe cards (Technoprobe); Contract manufacturing in Malaysia and Philippines; Sockets and thermal hardware. Buyers: TSMC; Apple supply chain; Broadcom and Google TPU; SK hynix; KYEC. _estimate, FY2025; mid-2026 mkt cap_

**GlobalFoundries**. Makes simpler, sturdy chips for cars, phones and the military in America and Europe, rather than the tiniest AI chips. Factories: United States; Germany; SG. Programs: 22FDX and 12LP+ specialty nodes; GaN-on-silicon in Vermont; Silicon photonics for AI optics; $16B US investment pledge (2025). Funded by: Mubadala (Abu Dhabi) ~80% owner; US CHIPS Act $1.5B + $75M (Malta, NY; Vermont GaN); DoD Trusted Foundry $3.1B 10-year supply deal; Customer LTA prepayments; New York State support. Chokepoints upstream: Mature-node tool lead times; GaN epitaxy wafers; Skilled technicians in upstate New York. Buyers: Qualcomm; AMD; Automotive (GM, Bosch); US DoD; Apple. _estimate, FY2025; mid-2026 mkt cap_

**Kyocera**. Bakes super-pure ceramic parts, like the table that holds the wafer still with static electricity inside chip machines. Factories: Japan; VN; CN; United States; TH; MY. Programs: Ceramic electrostatic chucks and heaters; Fine-ceramic chamber parts (new Isahaya, Nagasaki plant); Ceramic packages and organic substrates; KYOCERA AVX capacitors. Funded by: Monetizing its ~14% KDDI stake; Japanese megabanks. Chokepoints upstream: High-purity alumina and aluminum nitride powders; Sintering furnace capacity; Skilled ceramic engineers. Buyers: Applied Materials; Lam Research; Tokyo Electron; Apple; Automotive. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**VAT Group**. Makes the special doors that seal chip machines so no air gets in; most chip machines in the world use its doors. Factories: CH; MY; RO. Programs: Transfer and isolation gate valves (~65-70% of semi vacuum valves); Series 65 pendulum control valves for etch and deposition; Global Service spares and repairs; Bellows and motion modules. Funded by: Public equity (SIX); Swiss bank revolver; Capacity built on OEM forecasts, no prepayments. Chokepoints upstream: Stainless and aluminum precision machining; FFKM elastomer seals (DuPont Kalrez); Penang capacity ramp. Buyers: Applied Materials; Lam Research; Tokyo Electron; ASML; ASM International. _estimate, FY2025; mid-2026 mkt cap_

**Ibiden**. Makes the many-layered mini circuit boards that AI chips sit on; waits for them have stretched past a year. Factories: Japan; MY; PH; CN. Programs: ABF substrates for NVIDIA AI GPUs (leading share); Gama (Gifu) substrate plant; Glass-core substrate R&D. Funded by: Customer-funded capacity (NVIDIA, Intel); Japanese megabanks; capital raised for Gama plant. Chokepoints upstream: Ajinomoto ABF film; Nittobo T-glass cloth; Core laminates (Mitsubishi Gas Chemical, Resonac); Laser drills. Buyers: NVIDIA; Intel; AMD; Broadcom. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Lasertec**. The only company that checks EUV chip stencils with the same light used to print them, so one speck never spoils millions of chips. Factories: Japan. Programs: ACTIS actinic EUV patterned-mask inspection (sole source); ABICS EUV mask-blank inspection; MATRICS and SiC wafer inspection. Funded by: Customer advance payments (large contract liabilities); Self-funded; Japanese banks. Chokepoints upstream: EUV light sources for inspection; Precision optics; Single Yokohama site. Buyers: TSMC; Samsung; Intel; Mask-blank makers (Hoya, AGC); Mask shops (Toppan, DNP). _estimate, FY6/2025; mid-2026 mkt cap_

**Amkor Technology**. Packages and tests chips; it is building America's biggest chip-packaging plant in Arizona so US-made chips can be finished at home. Factories: South Korea; PH; MY; VN; CN; Japan; Taiwan; PT; United States. Programs: ~$7B Peoria, Arizona advanced packaging campus (CoWoS/InFO for TSMC Arizona); S-SWIFT and SLIM 2.5D packaging; Bac Ninh, Vietnam plant. Funded by: US CHIPS Act $407M grant + $200M loans (Peoria, AZ); Apple as anchor customer for Arizona; Kim family control; Arizona state incentives. Chokepoints upstream: ABF substrates; TSMC Arizona wafer flow; US skilled packaging labor. Buyers: Apple; NVIDIA (via TSMC Arizona); Qualcomm; Automotive. _estimate, FY2025; mid-2026 mkt cap_

**Chroma ATE**. A Taiwanese maker of test racks that run AI chips the way they will run in a real computer before they ship. Factories: Taiwan; CN; United States. Programs: System-level test (SLT) racks for AI GPUs and ASICs; Thermal test systems; Power-electronics and EV battery test. Funded by: Taiwanese banks; self-funded. Chokepoints upstream: Thermal heads and liquid cooling; Sockets; Power supplies. Buyers: TSMC; KYEC; ASE; NVIDIA test flow; EV makers. _estimate, FY2025 (record year); mid-2026 mkt cap_

**MKS Inc.**. Makes the power boxes and gas meters that control the glowing plasma inside chip machines, plus chemicals for chip boards. Factories: United States; Mexico; MY; CN; Germany; IL. Programs: RF generators and matching networks; Mass flow controllers and Baratron pressure gauges; Atotech plating chemistry for substrates and HDI; ESI laser via-drilling for substrates. Funded by: ~$4.5B term loan B from the 2022 Atotech buyout (JPMorgan, Barclays-led); Convertible notes. Chokepoints upstream: Power semiconductors and magnetics; Precision sensors; Mexico and Malaysia assembly labor. Buyers: Applied Materials; Lam Research; Tokyo Electron; Substrate makers (Ibiden, Unimicron). _estimate, FY2025; mid-2026 mkt cap_

**King Yuan Electronics (KYEC)**. Taiwan's biggest independent chip-testing house; it runs huge rooms of testers that check most of NVIDIA's AI chips. Factories: Taiwan. Programs: Final test, burn-in and SLT for NVIDIA Blackwell and Rubin; Wafer probing for TSMC; Tongluo (Miaoli) expansion. Funded by: Taiwanese banks; Customer-dedicated capacity commitments (NVIDIA). Chokepoints upstream: Advantest testers; High-power sockets (WinWay); Burn-in boards and thermal handlers; Taiwan grid power. Buyers: NVIDIA; MediaTek; TSMC; Broadcom. _estimate, FY2025; mid-2026 mkt cap_

**Technoprobe**. An Italian family firm that makes the needle-bed testers for many of the world's top AI chips. Factories: Italy; Taiwan; South Korea; France; United States. Programs: Probe cards for AI GPUs and ASICs; DIS Tech (ex-Teradyne) device interface boards; 2026 guidance raised to ~EUR1B+ revenue. Funded by: Crippa founding family (majority); Teradyne ~10% (2024); Italian banks. Chokepoints upstream: MEMS probe fab capacity; Ceramic space transformers; Skilled assembly labor in Italy. Buyers: TSMC; AMD; NVIDIA (via TSMC); Intel; Apple supply chain. _reported, FY2025 reported (EUR628M rev, 32.1% EBITDA); mid-2026 mkt cap_

**Unimicron Technology**. Taiwan's biggest maker of the mini circuit boards under chips, the bridge between a chip and the computer's main board. Factories: Taiwan; CN; Japan; Germany. Programs: ABF substrates for GPUs and CPUs (largest by volume); Glass-core substrate pilot line; HDI boards. Funded by: UMC group affiliate; Customer prepayments (Intel, NVIDIA); Taiwanese bank syndicates. Chokepoints upstream: Ajinomoto ABF film; T-glass cloth; Copper foil. Buyers: NVIDIA; Intel; AMD; Apple. _estimate, FY2025; mid-2026 mkt cap_

**Advanced Energy Industries**. Makes the precise electric power that lights the plasma inside chip machines, and power boxes for AI servers. Factories: MY; PH; Mexico; CN; United States. Programs: eVoS and Everest RF and pulsed plasma power; AI data-center server power supplies; Penang and Manila capacity. Funded by: Convertible notes and bank revolver; Self-funded factory moves out of China. Chokepoints upstream: Power MOSFETs and magnetics; Asian component supply; Long plasma-power qualification cycles. Buyers: Lam Research; Applied Materials; Tokyo Electron; Hyperscalers via server ODMs. _estimate, FY2025; mid-2026 mkt cap_

**JCET Group**. China's largest chip packager, finishing chips mainly for Chinese customers and limited by US trade rules. Factories: CN; South Korea; SG. Programs: XDFOI chiplet packaging; 2.5D/3D packaging for Chinese AI chips; Automotive packaging. Funded by: China Resources Group (largest holder since 2024); China Big Fund; Chinese state banks. Chokepoints upstream: US export controls; Substrates; Advanced packaging tools. Buyers: Chinese fabless; Qualcomm; Automotive. _estimate, FY2025; mid-2026 mkt cap_

**TRUMPF**. Builds the giant laser that zaps tiny tin droplets 50,000 times a second to make the special light for EUV chip printing. Factories: Germany; United States; CN; Czechia; CH; AT. Programs: CO2 laser amplifier for EUV light sources (sole source to ASML); High-NA EUV drive lasers; Machine tools and industrial lasers. Funded by: Leibinger family ownership; Schuldschein loans and bank syndicate. Chokepoints upstream: Diamond windows and optics; RF power electronics; Precision machining; Weak machine-tool demand squeezing cash. Buyers: ASML/Cymer (sole); Sheet-metal and auto factories. _estimate, FY2024/25 est.; valuation is an estimate_

**FormFactor**. Makes probe cards, beds of thousands of microscopic needles that touch each chip on a wafer to test it before it is cut. Factories: United States; Germany; Japan. Programs: MEMS probe cards (#1 globally); HBM DRAM probe cards (record 2025); Engineering and cryogenic probe systems. Funded by: Net cash, no debt; Self-funded Farmers Branch, Texas probe-card plant (online late 2026). Chokepoints upstream: Ceramic space transformers (MLC substrates); MEMS probe fab capacity; Palladium and tungsten alloys. Buyers: SK hynix; Micron; Samsung; Intel; TSMC. _reported, FY2025 reported ($785M rev, 40.8% non-GAAP GM); mid-2026 mkt cap_

**Shinko Electric Industries**. A Japanese maker of chip boards and wafer-holding chucks that a Japanese government fund bought to keep it at home. Factories: Japan; MY. Programs: Flip-chip ABF substrates; Electrostatic chucks for etch tools; i-THOP interposer substrates; Lead frames. Funded by: Japan Investment Corp (state-backed) buyout with DBJ, Mitsui Chemicals and Dai Nippon Printing (~JPY685B, 2025); Japanese policy banks. Chokepoints upstream: ABF film; T-glass cloth; Nagano capacity. Buyers: Intel; AMD; Lam Research and Applied Materials (chucks). _estimate, FY3/2025; buyout value 2025_

**SKC / Absolics (glass-core substrates)**. Building the first factory, in Georgia, to make chip boards from glass instead of plastic so bigger AI chips stay flat. Factories: United States; South Korea. Programs: Covington, Georgia glass-core substrate plant (12,000 m2/yr phase 1); Customer qualification (reported AMD, AWS); mass production targeted end-2026. Funded by: US CHIPS Act up to $75M (Covington, GA) plus ~$100M R&D award; Applied Materials minority stake in Absolics; SK Group; Georgia state incentives. Chokepoints upstream: Through-glass-via drilling yield; Glass handling and cracking; Customer qualification time. Buyers: AMD (reported); AWS (reported); AI ASIC makers. _estimate, SKC FY2025 figures; Absolics status mid-2026_

**Rorze Corporation**. Makes the robot arms that carry fragile wafers in and out of chip machines without a scratch. Factories: VN; Japan; South Korea; Taiwan; CN; SG. Programs: Wafer-transfer robots and EFEMs; Wafer sorters and stockers; Haiphong, Vietnam high-volume plant. Funded by: Founder-family control; Japanese and Vietnamese bank lines. Chokepoints upstream: Servo motors and harmonic drives; Precision bearings; Vietnam labor. Buyers: Tokyo Electron; Lam Research; TSMC; Samsung. _estimate, FY2/2026 est.; mid-2026 mkt cap_

**WinWay Technology**. Makes the plug-in seats that hold AI chips during testing and carry huge amounts of power without melting. Factories: Taiwan. Programs: High-power test and burn-in sockets for AI GPUs; Coaxial high-speed sockets; Thermal heads. Funded by: Taiwanese banks; self-funded. Chokepoints upstream: Pogo pins and springs; Precision plastics; Kaohsiung capacity. Buyers: KYEC; NVIDIA test flow; ASE; Broadcom and Marvell ASICs. _estimate, FY2025; mid-2026 mkt cap_

**LEENO Industrial**. Makes tiny spring-loaded pins, thinner than a hair, that touch chips during testing and wear out, so customers keep buying. Factories: South Korea. Programs: LEENO pogo pins; IC test sockets; PCB test probes. Funded by: Founder control; net cash. Chokepoints upstream: Precision wire and springs; Gold plating. Buyers: Apple supply chain; Qualcomm; Samsung; OSATs. _estimate, FY2025; mid-2026 mkt cap_

**Micronics Japan Co. (MJC)**. A Japanese maker of needle-bed testers for memory chips, riding the AI memory boom. Factories: Japan; South Korea; Taiwan. Programs: MEMS probe cards for DRAM and HBM; Probers and test systems. Funded by: Japanese banks; Self-funded Aomori expansion. Chokepoints upstream: MEMS needle capacity; Ceramic substrates. Buyers: SK hynix; Micron; Samsung. _estimate, 2025 est.; mid-2026 mkt cap_

**Smiths Interconnect (sold by Smiths Group to Molex/Koch, Apr 2026)**. Makes chip test sockets and rugged connectors; it was just bought by Molex, part of the Koch family company. Factories: United States; United Kingdom; France; Italy; CN. Programs: DaVinci high-speed test sockets; Volta burn-in sockets; Hypertac space and defense connectors. Funded by: Koch Industries via Molex (owner since 1 Apr 2026); Deal value ~GBP1.3B (~15x FY2025 EBITDA of GBP86M). Chokepoints upstream: Spring probes and precision plating; Space-grade qualification. Buyers: OSATs; Chip makers; Defense and space primes. _reported, FY2025; Apr-2026 deal close_

**Cohu**. Makes the robot handlers that hold chips at exact hot or cold temperatures during testing, plus the contacts that wear out. Factories: PH; MY; Germany; United States; SG. Programs: Eclipse handlers with T-Core active thermal control; Contactors (recurring consumables); Neon HBM inspection; Tignis AI process control. Funded by: Net cash; public equity; No major debt. Chokepoints upstream: Thermal control units; Precision machining; Contact-pin supply. Buyers: OSATs; Infineon, NXP, TI (automotive); HBM makers. _estimate, FY2025; mid-2026 mkt cap_

**AT&S Austria Technologie & Systemtechnik**. An Austrian maker of chip boards building Europe's only high-end line, with plenty of borrowed money. Factories: AT; CN; MY; India. Programs: Kulim, Malaysia ABF substrate plant for AMD; Leoben, Austria: Europe's only high-end substrate line; Glass-core R&D. Funded by: AMD-backed capacity for Kulim (customer contributions); EUR bonds, hybrid bond and Schuldschein loans; Austrian IPCEI grant for the Leoben substrate line. Chokepoints upstream: ABF film; Heavy debt load; Ramp yields. Buyers: AMD; Intel; Apple; Automotive. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Ferrotec Holdings**. Makes quartz and ceramic parts that wear out inside chip machines, mostly in China, and is moving some work to Malaysia. Factories: CN; MY; Japan. Programs: Quartzware and silicon parts; Ceramic parts and ESCs; Precision parts cleaning; Thermoelectric modules; New Kulim, Malaysia plant to reduce China exposure. Funded by: Chinese subsidiary listings and local-government funds (Hangzhou, Shanghai); Japanese banks. Chokepoints upstream: High-purity quartz; China exposure (FEOC rules and tariffs). Buyers: Tokyo Electron; Applied Materials; Lam Research; Chinese fabs. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Aehr Test Systems**. A small California company that bakes chips hot for hours to weed out weak ones before they go into cars and AI servers. Factories: United States. Programs: FOX-XP wafer-level burn-in; Sonoma high-power package burn-in (ex-Incal) for AI processors; WaferPak contactors (consumables). Funded by: At-the-market equity; no debt. Chokepoints upstream: Long customer qualification cycles; Single Fremont factory. Buyers: Onsemi (SiC); Hyperscaler AI ASIC supplier; Silicon photonics makers. _estimate, FY5/2025; mid-2026 mkt cap_

**LPKF Laser & Electronics**. A small German company whose lasers drill millions of tiny holes in glass so electricity can pass through glass chip boards. Factories: Germany; SI. Programs: LIDE laser-induced deep etching for through-glass vias; Vitrion glass micro-structuring; Laser plastic welding and PCB lasers. Funded by: Small-cap public equity (Frankfurt); German bank lines. Chokepoints upstream: Timing of glass-substrate adoption; Small balance sheet. Buyers: Glass-core substrate makers; Sensor and MEMS makers; Advanced-packaging R&D labs. _estimate, FY2025; mid-2026 mkt cap_

**CoorsTek**. A family-owned American maker of tough, super-clean ceramic parts used inside chip machines. Factories: United States; Mexico; Japan; Germany; United Kingdom; CN. Programs: Silicon carbide and alumina chamber components; High-purity quartz (CoorsTek KK, ex-Toshiba Ceramics); Ceramic ESC components. Funded by: Coors family ownership; Bank revolver. Chokepoints upstream: High-purity ceramic powders; Sintering and CVD SiC capacity. Buyers: Applied Materials; Lam Research; KLA; Fabs (spares). _estimate, 2025 est._

### Gases and special materials (24)

| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |
|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| Linde plc | LIN | GB | Titan | Tier 2 | $215B | $34B | $10B | 0.3 | 2% | 48% | 38% | Copy_Exact_Fab |
| Air Liquide | AI.PA | FR | Titan | Tier 2 | $115B | $30B | $5.0B | 0.2 | 2% | 55% | 30% | Copy_Exact_Fab |
| Corning | GLW | US | Titan | Tier 0 | $90B | $16B | n/a | n/a | 2% | 38% | 27% | Commercial_Global |
| Shin-Etsu Chemical | 4063.T | JP | Titan | Tier 3 | $68B | $17B | n/a | n/a | 2% | 35% | 38% | Copy_Exact_Fab |
| Air Products and Chemicals | APD | US | Titan | Tier 2 | $60B | $12B | $15B | 1.3 | 0% | 32% | 40% | Copy_Exact_Fab |
| Merck KGaA (Electronics / EMD Electronics, incl. Versum) | MRK.DE | DE | Titan | Tier 3 | $60B | $23B | n/a | n/a | 2% | 60% | 29% | Copy_Exact_Fab |
| Fujifilm Holdings (Electronic Materials) | 4901.T | JP | Gatekeeper | Tier 3 | $28B | $21B | n/a | n/a | 4% | 40% | 18% | Copy_Exact_Fab |
| Ajinomoto (Ajinomoto Fine-Techno, ABF) | 2802.T | JP | Gatekeeper | Tier 3 | $25B | $10B | n/a | n/a | 4% | 36% | 15% | Commercial_Global |
| Entegris | ENTG | US | Gatekeeper | Tier 3 | $15B | $3.2B | n/a | n/a | 3% | 44% | 28% | Copy_Exact_Fab |
| Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson) | 4091.T | JP | Gatekeeper | Tier 2 | $14B | $8.7B | n/a | n/a | 5% | 40% | 22% | Copy_Exact_Fab |
| AGC Inc. | 5201.T | JP | Gatekeeper | Tier 3 | $7.5B | $14B | n/a | n/a | -2% | 23% | 15% | Commercial_Global |
| Resonac Holdings (ex-Showa Denko / Hitachi Chemical) | 4004.T | JP | Gatekeeper | Tier 3 | $6.7B | $9.0B | n/a | n/a | 2% | 22% | 14% | Copy_Exact_Fab |
| JSR Corporation |  | JP | Gatekeeper | Tier 3 | $6.4B | $2.8B | n/a | n/a | 5% | 35% | 20% | Copy_Exact_Fab |
| Tokyo Ohka Kogyo (TOK) | 4186.T | JP | Gatekeeper | Tier 3 | $4.5B | $1.5B | n/a | n/a | 10% | 41% | 25% | Copy_Exact_Fab |
| Nitto Boseki (Nittobo) | 3110.T | JP | Gatekeeper | Tier 3 | $3.0B | $780M | n/a | n/a | 8% | 30% | 25% | Commercial_Global |
| SK Specialty (ex-SK Materials) |  | KR | Gatekeeper | Tier 0 | $3.0B | $650M | n/a | n/a | 4% | 40% | 35% | Copy_Exact_Fab |
| SUMCO | 3436.T | JP | Gatekeeper | Tier 0 | $3.0B | $2.6B | n/a | n/a | -3% | 22% | 30% | Copy_Exact_Fab |
| Ultra Clean Holdings (UCT) | UCTT | US | Gatekeeper | Tier 2 | $1.8B | $2.1B | n/a | n/a | 6% | 17% | 11% | Copy_Exact_Fab |
| Ichor Holdings | ICHR | US | Gatekeeper | Tier 2 | $1.2B | $950M | n/a | n/a | 5% | 13% | 7% | Copy_Exact_Fab |
| Central Glass | 4044.T | JP | Specialist | Tier 0 | $550M | $1.0B | n/a | n/a | 0% | 24% | 13% | Copy_Exact_Fab |
| Kanto Denka Kogyo | 4047.T | JP | Specialist | Tier 0 | $400M | $450M | n/a | n/a | 3% | 25% | 15% | Copy_Exact_Fab |
| SCHOTT AG | Private (Carl Zeiss Foundation) | DE | Gatekeeper | Tier 0 | n/a | $3.1B | n/a | n/a | 3% | 40% | 18% | Commercial_Global |
| Exyte (M+W Group) |  | DE | Gatekeeper | Tier 1 | n/a | $8.5B | $11B | 1.3 | 8% | 10% | 6% | Copy_Exact_Fab |
| Kinetics Group |  | US | Gatekeeper | Tier 2 | n/a | $1.2B | n/a | n/a | 8% | 15% | 8% | Copy_Exact_Fab |

**Linde plc**. Makes the super-clean gases like nitrogen and argon that chip factories breathe, often from a plant built right next door. Factories: United States; Germany; United Kingdom; CN; South Korea; Taiwan; India; BR; SG. Programs: On-site air separation and nitrogen plants beside leading-edge fabs; Electronic specialty gases (NF3, rare gases, dopant mixes); Helium and neon/xenon/krypton sourcing and repackaging; Linde Engineering ASU and hydrogen plant backlog. Funded by: A-rated USD/EUR bond programme; 15–20 year take-or-pay on-site supply contracts with fab owners (cash-flow backed); Self-funded capex from ~$9B operating cash flow. Chokepoints upstream: Helium supply (Qatar, US, Russia Amur); Neon/xenon/krypton recovered from steel-mill ASUs; Cold-box, compressor and cryogenic pump fabrication slots; Power price for air separation units. Buyers: TSMC; Samsung; Intel; Micron; SK hynix; Steel and chemical plants; Hospitals. _estimate, FY2025 / 2026 est._

**Air Liquide**. A French gas company that pipes ultra-pure gases into chip factories and cooks special chemicals used to build chips one atom layer at a time. Factories: France; United States; Germany; Japan; South Korea; Taiwan; CN; SG. Programs: Electronics carrier gases (UHP nitrogen, hydrogen, oxygen) for Taiwan, Korea, Japan, US fabs; Advanced Materials: ALD/CVD precursors (ALOHA, Voltaix silicon precursors); Build-own-operate gas plant for Micron Boise; Helium global logistics. Funded by: A-rated euro bonds and green bonds; Long-term on-site take-or-pay contracts; Broad retail shareholder base (about a third of capital). Chokepoints upstream: Helium; Precursor synthesis and purification capacity; ASU power costs; Cryogenic equipment lead times. Buyers: TSMC; Samsung; Micron; Kioxia; Sony; Intel. _estimate, FY2025 / 2026 est._

**Corning**. Makes ultra-pure glass for chip-making lenses and the glass fibers that link AI computers together with light. Factories: United States; South Korea; Taiwan; Japan; CN; Mexico; France. Programs: ULE and HPFS glass for EUV/DUV optics and photomasks; Optical fiber and connectivity for AI data centers; Glass-core substrate development; Gorilla Glass. Funded by: Apple $2.5B US manufacturing commitment (Harrodsburg, KY, 2025); CHIPS Act ~$32M (HPFS and ULE glass, Canton, NY); Investment-grade bonds; hyperscaler fiber agreements. Chokepoints upstream: Fused-silica furnace capacity; Fiber draw-tower capacity; Precious metals for glass tanks. Buyers: Apple; Hyperscalers (fiber); Zeiss and ASML; Mask-blank makers; Samsung Display. _estimate, FY2025; mid-2026 mkt cap_

**Shin-Etsu Chemical**. The world's top maker of the shiny silicon discs every chip is built on, plus the ink and glass blanks used to draw on them. Factories: Japan; United States; Taiwan; MY; South Korea; NL. Programs: 300mm prime and epi silicon wafers (global #1); ArF and EUV photoresists; EUV photomask blanks; Rare-earth magnets; Shintech PVC (US). Funded by: Net cash of roughly ¥1.5T, almost no debt; Self-funded capex. Chokepoints upstream: Electronic-grade polysilicon; High-purity quartz crucibles; Rare-earth oxide supply for magnets. Buyers: TSMC; Samsung; Intel; SK hynix; Micron; Mask shops. _estimate, FY2025 / 2026 est._

**Air Products and Chemicals**. An American gas maker that supplies huge chip plants in Korea and sells a big share of the world's helium. Factories: United States; South Korea; Taiwan; CN; SA; NL; United Kingdom. Programs: Bulk electronics gases on-site at Samsung Pyeongtaek and Asian fabs; Helium (one of the largest global sellers); NEOM green hydrogen JV; Clean-energy megaprojects cut back in 2025 to refocus on core gases. Funded by: Investment-grade bonds; Saudi JV equity (NEOM green hydrogen); Long-term on-site contracts with fab owners. Chokepoints upstream: Helium sources; Large compressor and cold-box fabrication; Project execution capital tied up in megaprojects. Buyers: Samsung; SK hynix; TSMC; Refiners; Steel mills. _estimate, FY2025 / 2026 est._

**Merck KGaA (Electronics / EMD Electronics, incl. Versum)**. A 350-year-old German family company that makes the special chemicals and gas boxes that chip machines use to lay down atom-thin layers. Factories: Germany; United States; South Korea; Taiwan; Japan; CN. Programs: ALD/CVD precursors and specialty gases from Versum (acquired 2019, $6.5B); Delivery Systems & Services: gas and chemical cabinets, bulk delivery; Patterning: EUV underlayers, DSA, rinses; Unity-SC metrology. Funded by: Merck family controls about 70% through E. Merck KG; Euro bonds and hybrid notes; Self-funded multi-billion euro electronics capacity programme (Korea, Taiwan, Arizona). Chokepoints upstream: High-purity organometallic synthesis; Fluorochemical feedstocks; Qualification queue at each fab (12+ month copy-exact lock). Buyers: TSMC; Samsung; SK hynix; Intel; Micron. _estimate, FY2025 / 2026 est._

**Fujifilm Holdings (Electronic Materials)**. The old camera-film company now makes chip-polishing pastes and light-sensitive coatings for chip factories. Factories: Japan; United States; South Korea; Taiwan; BE; CN. Programs: Photoresists incl. EUV and negative-tone develop; CMP slurries; Ultra-pure process chemicals and developers; Polyimides and image-sensor colour filter materials. Funded by: Investment-grade yen bonds; Self-funded electronics materials expansion (Kumamoto, Korea, Arizona). Chokepoints upstream: Specialty monomers; Ultra-pure chemical blending; Fab qualification queues. Buyers: TSMC; Samsung; Sony; Micron; Intel. _estimate, FY2025 / 2026 est._

**Ajinomoto (Ajinomoto Fine-Techno, ABF)**. The company behind the MSG seasoning also makes almost all of the special insulating film inside chip boards. Factories: Japan; TH; United States; BR; France. Programs: Ajinomoto Build-up Film (>95% share); GL-series ABF for AI substrates; Food and seasoning core business. Funded by: Self-funded; investment-grade; ~JPY25B ABF capacity investment to lift output ~50% by FY2030. Chokepoints upstream: Epoxy and silica-filler chemistry; Gunma coating-line capacity. Buyers: Ibiden; Unimicron; Shinko; AT&S; Samsung Electro-Mechanics; Nan Ya PCB. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**Entegris**. Makes the filters, pipes and cleaning liquids that keep dirt smaller than a virus out of chip factories. Factories: United States; Taiwan; South Korea; Japan; MY; CN; Germany. Programs: Liquid and gas filters and purifiers at parts-per-trillion; UHP PFA fluid handling (valves, tubing, containers); CMP slurries and pads (ex-CMC Materials); ALD precursors, SDS/VAC gas cylinders, FOUPs and reticle pods. Funded by: CHIPS Act incentive up to $75M for Colorado Springs plant; Term loans and senior notes from the $6.5B CMC Materials deal (deleveraging); Bank revolver. Chokepoints upstream: PFA/PTFE fluoropolymer resin (Chemours, Daikin; 3M exit); Filter membrane capacity; Customer fab qualification queues. Buyers: TSMC; Samsung; SK hynix; Micron; Intel; Applied Materials; Lam Research. _estimate, FY2025 / 2026 est._

**Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson)**. Japan's biggest gas maker, owner of Matheson in America, supplying gases and the cabinets that deliver them to chip tools. Factories: Japan; United States; Taiwan; South Korea; SG; CN; ES. Programs: Electronics specialty gases and gas cabinets (Japan, Taiwan, Korea); Matheson Tri-Gas US bulk and specialty gases; Gas purifiers and abatement for fabs. Funded by: Mitsubishi Chemical Group holds about half the shares; Japanese megabank loans (MUFG, Mizuho, SMBC); Yen and euro bonds. Chokepoints upstream: Helium; Rare gases; Specialty gas cylinder and valve supply. Buyers: TSMC; Kioxia; Sony; Renesas; US fabs via Matheson. _estimate, FY2025 / 2026 est._

**AGC Inc.**. A Japanese glass giant that makes the perfect blank glass plates that EUV chip stencils are drawn on. Factories: Japan; BE; United States; CN; South Korea; TH. Programs: EUV mask blanks (duopoly with Hoya); Glass-core substrate development; Fluoropolymers (PFA, ETFE) for ultra-pure fluid parts; Synthetic quartz. Funded by: Mitsubishi group relationship banks (MUFG); Investment-grade bonds. Chokepoints upstream: Ultra-low-expansion glass; Defect-free multilayer coating. Buyers: TSMC; Samsung; Intel; Mask shops; Display makers. _estimate, FY2025; mid-2026 mkt cap_

**Resonac Holdings (ex-Showa Denko / Hitachi Chemical)**. A Japanese chemical maker whose etching gases and chip glues end up inside almost every advanced chip package. Factories: Japan; South Korea; Taiwan; CN; SG; MY; United States. Programs: High-purity etch gases (C4F6, N2O, NH3); Ceria CMP slurries; Packaging materials: die-attach film, epoxy molding compound, copper-clad laminate; SiC epitaxial wafers. Funded by: Japanese megabank syndicate; Yen bonds; Leads US-JOINT advanced-packaging consortium in Silicon Valley. Chokepoints upstream: Fluorochemical feedstocks; Glass cloth for laminates; Qualification at each packaging line. Buyers: TSMC; Samsung; SK hynix; Ibiden; ASE; Infineon. _estimate, FY2025 / 2026 est._

**JSR Corporation**. Makes the light-sensitive coating that lets EUV machines print chip patterns; the Japanese government bought it to keep it home. Factories: Japan; United States; BE; South Korea; Taiwan. Programs: EUV photoresists incl. Inpria metal-oxide resist; ArF immersion resists; Underlayers and spin-on carbon; Belgium EUV resist JV with imec. Funded by: Taken private in 2024 by state-backed Japan Investment Corp (about ¥909B); JIC-arranged bank loans; Bought Inpria (metal-oxide EUV resist) 2021. Chokepoints upstream: Photo-acid generators and specialty monomers; Clean-room blending capacity; Customer recipe lock (copy-exact). Buyers: TSMC; Samsung; Intel; SK hynix; Micron. _estimate, 2025 est._

**Tokyo Ohka Kogyo (TOK)**. A Japanese company whose light-sensitive inks are used to print the tiny patterns on most of the world's chips. Factories: Japan; South Korea; Taiwan; United States; CN. Programs: KrF and ArF photoresists (global leader in KrF); EUV chemically amplified resists; High-purity developers, strippers and thinners; Packaging photoresists for bumps and RDL. Funded by: Net-cash balance sheet; Japanese bank lines. Chokepoints upstream: Specialty monomers and PAGs; Ultra-pure blending lines; Fab qualification time. Buyers: TSMC; Samsung; SK hynix; Micron; Intel. _estimate, FY2025 / 2026 est._

**Nitto Boseki (Nittobo)**. Weaves a special glass cloth that stops chip boards from warping when hot; almost nobody else can make it. Factories: Japan; Taiwan; CN. Programs: T-glass low-expansion glass cloth (near monopoly); NE-glass low-loss cloth for AI server boards; Glass fiber yarn. Funded by: Japanese megabanks; Self-funded capacity expansion. Chokepoints upstream: Platinum-rhodium bushings; Glass-furnace rebuild time (~2 years); High-purity silica and boron. Buyers: Mitsubishi Gas Chemical; Resonac; Ibiden; Unimicron; Apple supply chain. _estimate, FY3/2026 est.; mid-2026 mkt cap_

**SK Specialty (ex-SK Materials)**. Makes more of the gas used to clean chip machines than anyone else in the world, from plants in Korea. Factories: South Korea; CN; Japan; Taiwan. Programs: NF3 (largest global producer); WF6; SiH4 monosilane; High-purity fluorinated specialty gases. Funded by: Hahn & Co private equity bought ~85% from SK Inc. in 2024 (about $3B enterprise value); Acquisition loans from Korean banks. Chokepoints upstream: Fluorine and HF feedstock; Electrolysis cell capacity; Cylinder logistics. Buyers: Samsung; SK hynix; TSMC; Display makers (LGD, BOE). _estimate, 2025 est._

**SUMCO**. Grows giant silicon crystals and slices them into the perfectly flat discs that chips are printed on. Factories: Japan; Taiwan; United States. Programs: 300mm polished and epitaxial wafers; Long-term agreements with logic and memory fabs. Funded by: Customer long-term agreements with prepayments (used in 2021–23 upcycle); Japanese bank loans; METI subsidy support for new 300mm capacity. Chokepoints upstream: Electronic-grade polysilicon (Hemlock, Wacker, Tokuyama); High-purity quartz crucibles (Spruce Pine sand); Crystal puller capacity. Buyers: TSMC; Samsung; Intel; Micron; SK hynix. _estimate, FY2025 / 2026 est._

**Ultra Clean Holdings (UCT)**. Builds the gas plumbing boxes that go inside chip-making machines, mostly for Lam and Applied Materials. Factories: United States; SG; MY; CN; PH; IL; Czechia. Programs: Gas delivery subsystems (gas panels, weldments); Frames, chamber and fluid assemblies; Ham-Let UHP valves and fittings; Parts cleaning, coating and analytics services. Funded by: Term loan B (about $0.5B) from Ham-Let and other acquisitions; Bank revolver; Customer forecasts, no meaningful prepayments. Chokepoints upstream: UHP valves and mass-flow controllers; Electropolished tubing; Orbital welders; Customer copy-exact qualification per tool platform. Buyers: Lam Research; Applied Materials; Tokyo Electron; ASML (minor). _estimate, FY2025 / 2026 est._

**Ichor Holdings**. Another builder of gas plumbing kits for chip machines; it earns thin margins because it mostly assembles parts other people make. Factories: United States; SG; MY; Mexico; South Korea; United Kingdom. Programs: Gas delivery subsystems and fluid delivery modules; Weldments and precision machined parts; Push into proprietary components (valves, flow controllers) to lift margin. Funded by: Bank term loan and revolver; Equity raise 2023; Customer forecasts, no prepayments. Chokepoints upstream: Mass-flow controllers and pneumatic valves; Electropolished tubing; Qualified welders; Customer concentration (Lam about half of revenue). Buyers: Lam Research; Applied Materials; ASML; Tokyo Electron. _estimate, FY2025 / 2026 est._

**Central Glass**. An old Japanese glass company whose real treasure now is a handful of fluorine gases used to make and clean chips. Factories: Japan; United States; South Korea; CN. Programs: WF6 and fluorinated chamber-clean gases (ClF3); Li-ion electrolyte; Fluorine fine chemicals. Funded by: Japanese bank loans; Shrinking glass business funds chemicals. Chokepoints upstream: Fluorspar and HF feedstock; Purification column capacity. Buyers: Memory and logic fabs in Japan, Korea, Taiwan; Battery cell makers. _estimate, FY2025 / 2026 est._

**Kanto Denka Kogyo**. A small Japanese factory that makes a few rare gases chip plants cannot run without, like the one that lays down tungsten wires. Factories: Japan; South Korea; Taiwan; CN. Programs: WF6 tungsten hexafluoride; NF3 chamber-clean gas; COS, C4F6 and other etch gases; LiPF6 battery electrolyte salt. Funded by: Japanese regional and megabank loans; Customer long-term supply agreements. Chokepoints upstream: Fluorine and anhydrous HF feedstock; Tungsten metal; Cylinder and purification capacity. Buyers: Samsung; SK hynix; TSMC; Kioxia; Gas distributors. _estimate, FY2025 / 2026 est._

**SCHOTT AG**. A German glass maker whose glass barely grows or shrinks with heat, used in EUV mirrors and new glass chip boards. Factories: Germany; MY; Czechia; United States; CN; India. Programs: Zerodur glass-ceramic for EUV optics and stages; Glass wafers and glass-core substrates with through-glass vias; Specialty glass tubing. Funded by: Carl Zeiss Foundation (owner); Schott Pharma IPO (2023) proceeds. Chokepoints upstream: Melting-tank capacity; High-purity raw materials. Buyers: Zeiss; ASML; Glass-core substrate makers; Pharma. _estimate, FY2024/25 est._

**Exyte (M+W Group)**. A German builder that designs and builds entire chip factories, including the clean rooms and the pipes that carry pure gases. Factories: Germany; United States; SG; CN; Taiwan; IE; AT. Programs: Design-build of cleanrooms and full fabs (logic, memory, power, batteries); UHP gas and chemical distribution systems and tool hook-up; Hyperscale data-center builds. Funded by: Owned by M+W Group (Austrian investor Georg Stumpf); Customer progress billings on fab EPC contracts; Bank guarantee and bonding lines. Chokepoints upstream: Skilled pipefitters and orbital welders; Stainless EP tubing and UHP valves; Cleanroom fan-filter units. Buyers: Intel; Infineon; Micron; Bosch; GlobalFoundries; Data-center owners. _estimate, 2025 est._

**Kinetics Group**. Installs the miles of super-clean pipes that carry gases and liquids from tanks to every machine in a chip factory. Factories: United States; SG; Taiwan; South Korea; CN; IE; Germany. Programs: UHP process piping for gases and chemicals; Bulk chemical distribution systems; Tool hook-up and sub-fab installation. Funded by: Privately held; ownership details not public; Customer progress billings on fab construction packages. Chokepoints upstream: Certified orbital welders and pipefitters; Electropolished stainless tubing; UHP valves and fittings. Buyers: TSMC Arizona; Intel; Samsung Taylor; Micron; Texas Instruments. _estimate, 2025 est._

## Module 2. Budget and spending decomposition

### Global defense (2026 est.)

- **Global defense (2026 est.)**: $3.0T. The world spends about $3 trillion a year on defense, and about a third of it is America's.
  - **United States**: $1.0T. America's 2026 defense budget crossed $1 trillion for the first time, counting the extra money Congress added.
    - **Operations & personnel**: $470B. Paying, feeding, training and moving soldiers, sailors and pilots.
      - **Pay, healthcare & benefits**: $240B
      - **Operations & training**: $230B
    - **Procurement**: $225B. Buying new ships, planes, missiles and vehicles. This is where factories get paid.
      - **Naval shipbuilding**: $50B. Ships and submarines. Includes the extra $30.6B+ for shipbuilding Congress added in 2025.
        - **Aircraft carriers (CVN-80/81)**: $6.0B
        - **Attack & ballistic-missile submarines**: $24B
        - **Surface combatants & amphibs**: $15B
        - **Unmanned & auxiliary vessels**: $5.0B
      - **Missiles & munitions**: $40B. Bullets, shells and missiles, which are being used up faster than they can be made.
        - **Tactical & strike missiles**: $25B
        - **Artillery & small-arms ammunition**: $9.0B
        - **Solid rocket motors & energetics base**: $6.0B
      - **Golden Dome & missile defense**: $30B. A shield to stop incoming missiles. Its $25.6B down payment is spread across buying and research.
        - **Space-based sensors & interceptors**: $10B
        - **Ground interceptors & radars**: $12B
        - **Command, control & integration**: $8.0B
      - **Hypersonics & test infrastructure**: $8.0B. Super-fast missiles and the wind tunnels and test flights needed to prove they work.
        - **Offensive hypersonic weapons**: $5.0B
        - **Test ranges, tunnels & flight testbeds**: $3.0B
      - **Aircraft, CCA & drones**: $62B
        - **Fighters (F-35, F-15EX)**: $25B
        - **Bombers (B-21)**: $8.0B
        - **Tankers, transports & helicopters**: $17B
        - **Collaborative combat aircraft & drones**: $12B
      - **Space defense procurement**: $10B
        - **National security launch**: $2.5B
        - **SDA tranches**: $5.0B
        - **Other satellites**: $2.5B
      - **Ground vehicles**: $10B
      - **C4ISR & other procurement**: $15B
    - **RDT&E**: $180B. Inventing and testing new weapons before anyone buys them in bulk.
      - **Space systems**: $30B
      - **Aircraft (F-47, B-21, CCA)**: $30B
      - **Naval**: $25B
      - **Missile defense**: $15B
      - **Hypersonics**: $7.0B
      - **S&T, AI & autonomy**: $25B
      - **Other RDT&E**: $48B
    - **Sustainment & MRO**: $95B. Fixing and maintaining what the military already owns.
      - **Aviation**: $45B
      - **Ship depot maintenance**: $25B
      - **Ground & munitions**: $15B
      - **Space & other**: $10B
    - **MilCon & nuclear weapons (DOE)**: $30B
      - **Military construction**: $18B
      - **NNSA weapons activities**: $12B
  - **European NATO**: $560B. European allies grew defense spending about 14% in a year, mostly to buy ammunition, air defense and tanks fast.
    - **Operations & personnel**: $290B. Paying, feeding, training and moving soldiers, sailors and pilots.
    - **Procurement**: $165B. Buying new ships, planes, missiles and vehicles. This is where factories get paid.
      - **Naval**: $25B
        - **Submarines**: $8.0B
        - **Surface combatants**: $14B
        - **Unmanned vessels**: $3.0B
      - **Missiles & munitions**: $35B
        - **155mm & artillery ammunition**: $14B
        - **Missiles**: $17B
        - **Powder & explosives plants**: $4.0B
      - **Air & missile defense**: $25B
      - **Aircraft & drones**: $40B
        - **Fighters**: $25B
        - **Helicopters & transports**: $9.0B
        - **Drones & loitering munitions**: $6.0B
      - **Ground vehicles & artillery**: $30B
      - **Space defense**: $5.0B
      - **Other**: $5.0B
    - **RDT&E**: $35B. Inventing and testing new weapons before anyone buys them in bulk.
    - **Sustainment & MRO**: $50B. Fixing and maintaining what the military already owns.
    - **Infrastructure & other**: $20B
  - **Indo-Pacific**: $660B. China, Japan, India, South Korea, Australia and Taiwan are racing to build ships, missiles and air defense.
    - **Operations & personnel**: $340B. Paying, feeding, training and moving soldiers, sailors and pilots.
    - **Procurement**: $195B. Buying new ships, planes, missiles and vehicles. This is where factories get paid.
      - **Naval**: $55B
      - **Missiles & munitions**: $40B
      - **Hypersonics**: $5.0B
      - **Air & missile defense**: $24B
      - **Aircraft & drones**: $46B
      - **Ground vehicles**: $15B
      - **Space defense**: $6.0B
      - **Other**: $4.0B
    - **RDT&E**: $72B. Inventing and testing new weapons before anyone buys them in bulk.
    - **Sustainment & MRO**: $42B. Fixing and maintaining what the military already owns.
    - **Infrastructure & other**: $11B
  - **Middle East**: $260B. Gulf states and Israel spend heavily, mostly on jets and air defense bought from the US and Europe.
    - **Operations & personnel**: $130B. Paying, feeding, training and moving soldiers, sailors and pilots.
    - **Procurement**: $85B. Buying new ships, planes, missiles and vehicles. This is where factories get paid.
      - **Aircraft**: $30B
      - **Air & missile defense**: $25B
      - **Missiles & munitions**: $15B
      - **Naval**: $5.0B
      - **Ground vehicles**: $8.0B
      - **Other**: $2.0B
    - **RDT&E**: $10B. Inventing and testing new weapons before anyone buys them in bulk.
    - **Sustainment & MRO**: $30B. Fixing and maintaining what the military already owns.
    - **Infrastructure & other**: $5.0B
  - **Rest of world**: $520B. Russia, Ukraine, Canada, Latin America and Africa, with Russia and Ukraine using up huge amounts of ammunition and drones.
    - **Operations & personnel**: $300B. Paying, feeding, training and moving soldiers, sailors and pilots.
    - **Procurement**: $140B. Buying new ships, planes, missiles and vehicles. This is where factories get paid.
      - **Missiles, munitions & drones**: $60B
      - **Ground vehicles**: $27B
      - **Aircraft**: $25B
      - **Naval**: $15B
      - **Air defense**: $10B
      - **Other**: $3.0B
    - **RDT&E**: $30B. Inventing and testing new weapons before anyone buys them in bulk.
    - **Sustainment & MRO**: $40B. Fixing and maintaining what the military already owns.
    - **Infrastructure & other**: $10B

### Global space economy (2025)

- **Global space economy (2025)**: $686B. The space economy is about $686 billion a year, but most of it is GPS, TV and internet on Earth, not rockets.
  - **Civil government**: $52B. NASA, ESA, China, Japan and India exploring space and studying Earth.
    - **Launch**: $8.0B
    - **Spacecraft bus**: $7.0B
    - **Payloads & science instruments**: $9.0B
    - **Ground stations & operations**: $12B
    - **Exploration programs & services**: $16B
  - **National security**: $89B. Military and spy satellites; this is where most new hardware money comes from.
    - **Launch**: $6.0B
    - **Spacecraft bus**: $16B
    - **Payloads & sensors (missile warning, tracking, ISR)**: $22B
    - **Ground & command and control**: $18B
    - **Services & commercial buys**: $27B
  - **Commercial**: $545B. Companies selling internet, TV, maps and pictures from space, plus the rockets and satellites they buy.
    - **Launch**: $11B
    - **Spacecraft bus**: $16B
    - **Payloads & optical links**: $10B
    - **Ground segment & user terminals**: $135B
      - **GNSS chipsets & devices**: $95B
      - **Satcom terminals & gateways**: $40B
    - **Downstream services**: $373B
      - **Satellite broadband & comms**: $150B
      - **GNSS & positioning services**: $120B
      - **Satellite TV & radio**: $70B
      - **Earth observation & analytics**: $18B
      - **Other services**: $15B

### Semiconductor ecosystem (where ~$1T of chip revenue goes)

- **Semiconductor ecosystem (where ~$1T of chip revenue goes)**: $1.0T. People and companies spend about $1 trillion a year on chips; about a third goes to the machines, materials and factories that make them.
  - **Wafer fab equipment (WFE)**: $125B. The giant machines that print and carve chips.
    - **Lithography (EUV/DUV)**: $30B
    - **Deposition (CVD/ALD/PVD)**: $28B
    - **Etch**: $27B
    - **Process control & metrology**: $15B
    - **Clean, CMP, implant & thermal**: $25B
  - **Fab facility, cleanroom & sub-fab**: $55B. The super-clean building and the pipes underneath it.
    - **Cleanroom construction & HVAC**: $25B
    - **UHP gas & chemical delivery**: $12B
    - **Vacuum pumps & abatement**: $8.0B
    - **Ultrapure water & waste**: $10B
  - **Substation & power hookup**: $8.0B. Plugging a chip factory into the power grid.
    - **HV substation & transformers**: $5.0B
    - **Backup power & power quality**: $3.0B
  - **Test, burn-in & OSAT**: $75B. Checking every chip works and packaging it.
    - **ATE testers**: $9.0B
    - **Assembly & packaging equipment**: $7.0B
    - **Burn-in & system-level test**: $3.0B
    - **Probe cards & sockets**: $5.0B
    - **OSAT services**: $51B
  - **Substrates & advanced packaging**: $30B. The tiny boards chips sit on.
    - **ABF / IC substrates**: $15B
    - **Advanced packaging interposers**: $7.0B
    - **Leadframes & other**: $5.0B
    - **Bonding & underfill materials**: $2.0B
    - **Glass core / TGV**: $1.0B
  - **Wafers, gases & chemicals**: $52B. The ultra-pure ingredients.
    - **Silicon wafers**: $14B
    - **Electronic specialty gases**: $11B
    - **Wet chemicals**: $7.0B
    - **Photoresists & ancillaries**: $6.0B
    - **CMP slurries & pads**: $4.0B
    - **Precursors & sputter targets**: $5.0B
    - **Other materials**: $5.0B
  - **Chipmakers' design, R&D, opex & profit**: $655B. What chip companies keep for inventing, selling and profit.
    - **Design, EDA & IP**: $25B
    - **R&D**: $110B
    - **Sales, admin & other opex**: $80B
    - **Depreciation & other cost of sales**: $140B
    - **Operating profit**: $300B

### Industrial & defense orderbook (backlog)

- **Industrial & defense orderbook (backlog)**: $4.5T. Customers have already ordered about $4.5 trillion of planes, ships, weapons and power gear that has not been built yet.
  - **Commercial aviation**: $1.8T. About 15,000 jets are on order, years of work for factories.
    - **Airframes**: $1.2T
      - **Airbus**: $700B
      - **Boeing commercial**: $480B
      - **Other (Embraer, COMAC, business jets)**: $70B
    - **Engines & long-term service**: $450B
    - **Aerostructures, avionics & MRO contracts**: $100B
  - **Defense prime backlogs**: $1.2T. Weapons already ordered from big defense companies; Western primes alone hold about $960 billion.
    - **US primes**: $650B
      - **Lockheed Martin**: $179B
      - **RTX Raytheon**: $107B
      - **General Dynamics (defense)**: $85B
      - **Northrop Grumman**: $92B
      - **Boeing Defense, Space & Security**: $74B
      - **HII**: $56B
      - **L3Harris**: $35B
      - **Others (BWXT, Kratos, Karman, Curtiss-Wright)**: $22B
    - **European primes**: $310B
      - **BAE Systems**: $95B
      - **Rheinmetall**: $75B
      - **Thales**: $55B
      - **Leonardo**: $50B
      - **Airbus Defence & Space**: $15B
      - **Saab**: $20B
    - **Asia & other primes**: $220B
      - **Hanwha Aerospace**: $35B
      - **MHI defense**: $30B
      - **HAL & BEL**: $40B
      - **KAI & LIG Nex1**: $30B
      - **Elbit**: $23B
      - **Israeli state primes (IAI, Rafael)**: $42B
      - **Turkish primes**: $20B
  - **Commercial shipbuilding**: $520B. Container ships and gas tankers waiting in line at shipyards.
    - **China**: $290B
    - **Korea**: $160B
    - **Japan**: $45B
    - **Europe & other**: $25B
  - **Heavy turbines & nuclear**: $450B. Power-plant engines, sold out for years.
    - **Gas turbines**: $220B
    - **Steam, nuclear islands & SMRs**: $120B
    - **Wind turbines**: $110B
  - **Grid & data-center power**: $330B. The electrical gear that moves power to homes and AI data centers.
    - **Transformers & HVDC**: $140B
    - **Switchgear & breakers**: $70B
    - **HV cables**: $60B
    - **Data-center power & cooling**: $60B
  - **Recip engines, gensets & mining**: $220B. Big engines and machines for mines, ships and backup power.
    - **Caterpillar**: $78B
    - **Mining & construction (Komatsu and others)**: $50B
    - **Gensets & marine engines**: $60B
    - **Other**: $32B

### Sectors

| Sector | Pillar | Spend/yr | Backlog | Wait (mo) | Note |
|---|---|--:|--:|--:|---|
| Naval shipbuilding & submarines | Defense and hypersonics | $150B | $260B | 72 | US attack-sub output runs about 1.1 to 1.3 boats a year against 2.0 Virginia plus 1 Columbia needed. FY26 reconciliation added $30.6B+ mandatory shipbuilding incl. submarine industrial base money. Choke points: naval nuclear components (BWXT), HY-80/100 plate, large propulsor castings, valves and pumps (Curtiss-Wright), certified nuclear welders, SUBSAFE/Level I quality. |
| Missiles, munitions & solid rocket motors | Defense and hypersonics | $190B | $300B | 30 | SRM duopoly (Northrop Grumman, L3Harris/Aerojet Rocketdyne) gates PAC-3, SM-6, GMLRS, Javelin, Stinger; challengers Anduril, Ursa Major, X-Bow, Nammo. Tier-0: ammonium perchlorate (AMPAC sole US source), nitrocellulose, RDX/HMX (Holston AAP), HTPB. Multiyear procurement and 155mm ramp toward 100k rounds/month. |
| Golden Dome & integrated air and missile defense | Defense and hypersonics | $140B | $150B | 36 | $25.6B initial reconciliation funding toward a ~$175B architecture: PAC-3 MSE, SM-3/SM-6, THAAD, NGI, space-based interceptors, HBTSS/PWSA tracking layers. Seekers, GaN radar modules, SRMs and rad-hard electronics constrain the ramp. |
| Hypersonics & high-speed test | Defense and hypersonics | $32B | $25B | 15 | Flight-test cadence is the real constraint: MACH-TB (Kratos, $1.45B) and Stratolaunch Talon-A add affordable flights; arc-jet and hypersonic tunnel hours (AEDC, NASA Langley/Ames, Sandia) book 12 to 18 months out. Carbon-carbon and ablative TPS, scramjet combustors and SRMs gate production. |
| Combat aircraft, CCA & drones | Defense and hypersonics | $233B | $450B | 36 | F-35 (~150+/yr), B-21 LRIP, F-47 NGAD, CCA Increment 1 (Anduril YFQ-44A, GA-ASI YFQ-42A). Engine hot-section castings, transparencies, AESA T/R modules and small turbojets for Group 3+ drones gate output. |
| Ground vehicles & artillery | Defense and hypersonics | $90B | $160B | 30 | Rheinmetall, KNDS, Hanwha Aerospace (K9 via Poland), GD Land Systems, BAE Hagglunds. Gun-barrel forging, armor steel and 155mm shell-body capacity are the pinch points. |
| Defense electronics, avionics, seekers & C4ISR | Defense and hypersonics | $140B | $170B | 18 | Collins, L3Harris, BAE, Honeywell, Mercury, Curtiss-Wright, Teledyne FLIR, Garmin (COTS/MOSA cockpits). IR seekers and domes, GaN MMICs, rad-hard FPGAs and SOSA boards; CMMC Level 2 and DMEA trusted-foundry rules limit entrants. |
| Defense sustainment & MRO | Defense and hypersonics | $257B | $300B | 12 | About 70% of lifecycle cost. Depot backlogs (many ship availabilities finish late), sole-source spares (TransDigm, HEICO-type), PMA and DER repairs; performance-based logistics gives recurring revenue. |
| Launch vehicles & services | Space | $25B | $60B | 18 | SpaceX flew ~165 Falcon missions in 2025 plus Starship tests; ULA Vulcan, Blue Origin New Glenn, Rocket Lab Electron/Neutron, Firefly, ArianeGroup Ariane 6, MHI H3. NSSL Phase 3 lanes. Choke points: cryo composite tanks, copper-alloy chambers, turbopump blisks, helium, pad infrastructure. |
| Spacecraft bus & constellation manufacturing | Space | $39B | $85B | 24 | SDA PWSA Tranches 2/3, Golden Dome tracking, Starlink (in-house), Amazon Leo. Builders: SpaceX, Rocket Lab, York, Northrop, Lockheed, L3Harris, Millennium (Boeing), Airbus, Thales Alenia, OHB. Gates: rad-hard FPGAs, III-V solar cells on germanium, reaction wheels, star trackers, laser terminals. |
| Payloads, sensors & optical links | Space | $41B | $50B | 18 | Missile-warning/tracking IR focal planes (cooled HgCdTe, cryocoolers), optical inter-satellite links (Mynaric, Tesat, CACI, SpaceX), SAR, SIGINT. Focal-plane and cryocooler yields limit tracking-satellite cadence. |
| Ground segment & downstream services | Space | $581B | $60B | 6 | Commercial is $544B (79%) of the $686B 2025 space economy (Space Foundation). GNSS devices and satcom broadband dominate. Not a hardware chokepoint; shown as demand context. |
| Foundry fabs & wafer fab equipment | Chips and chip testing | $125B | $80B | 18 | WFE ~$125B in 2026 (SEMI). ASML EUV/High-NA monopoly (Zeiss optics, Trumpf CO2 drive lasers); AMAT, Lam, TEL, KLA, ASM, Disco, Lasertec. Tier-2: VAT valves, Edwards/Ebara pumps, MKS/AE RF power, ceramic chucks (Kyocera, NGK, CoorsTek), quartz. Copy-exact recipe locks of 12+ months. |
| Test, burn-in & OSAT | Chips and chip testing | $75B | $25B | 6 | Advantest/Teradyne ATE duopoly. AI accelerators push burn-in and SLT to 1 to 3.5 kW per device with liquid active thermal control (Cohu, Chroma, Aehr, Advantest). MEMS probe cards (FormFactor, Technoprobe, MJC) and high-current sockets (WinWay, LEENO, Smiths) are consumables with 3 to 6 month lead times. |
| Substrates & advanced packaging | Chips and chip testing | $30B | $20B | 13 | ABF build-up film ~95% Ajinomoto; low-CTE T-glass cloth mostly Nittobo; substrate makers Ibiden, Unimicron, Shinko, AT&S with lead times up to 56 weeks. Glass-core TGV substrates (Absolics, Intel, Schott, AGC, Corning, LPKF) target 2027 to 2029. |
| Fab facility, cleanroom & sub-fab delivery | Chips and chip testing | $63B | $60B | 18 | Exyte, Kinetics, UCT, Ichor, Fujikin, Swagelok. Gas boxes, VMB/VMP manifolds, PFA wet-chemical lines; 2nm fabs need ppt-level purity, weld logs and particle certificates. Sub-fab and utilities are roughly 30 to 40% of fab shell cost. |
| Electronic gases, wet chemicals, photoresists & wafers | Gases and special materials | $52B | $60B | 9 | Linde, Air Liquide, Air Products, Nippon Sanso on 15 to 20 year on-site contracts; specialties NF3, WF6, C4F6, ALD precursors (Merck, Entegris, Resonac, SK Specialty, Kanto Denka); EUV resists (JSR, TOK, Shin-Etsu, Fujifilm). Neon, xenon and helium carry geography risk. |
| Superalloys, titanium, castings & forgings | Gases and special materials | $60B | $45B | 20 | PCC (Berkshire), Howmet, CPP, Doncasters, Arconic, ATI, Carpenter, Haynes, TIMET; VSMPO is sanctioned. Single-crystal blade casting and 35k to 50k-ton closed-die press time booked 18 to 24 months; DFARS specialty-metals melt rules lock defense uses. |
| Carbon fiber, thermal protection & energetics | Gases and special materials | $22B | $18B | 18 | Hexcel, Toray, Syensqo, Teijin; carbon-carbon TPS (Karman, Materials Sciences, Spirit/Textron, Fiber Materials); AP (AMPAC), nitrocellulose, RDX/HMX, HTPB. Densification furnace cycles of 3 to 9 months and single-source AP are the gating constraints. |
| Large transformers, HVDC & HV cables | Power grid | $125B | $200B | 36 | Hitachi Energy, Siemens Energy, GE Vernova (Prolec), HD Hyundai Electric, Hyosung, LS. The US imports ~80% of large power transformers; GOES (Cleveland-Cliffs sole US maker), bushings (Trench, Hitachi), OLTCs (Reinhausen dominant), copper. 345 kV units quote 120 to 210 weeks. |
| Switchgear, breakers & data-center power and cooling | Power grid | $130B | $130B | 18 | Eaton, Schneider, ABB, Siemens, Vertiv, Powell, Mitsubishi Electric. 15 to 38 kV switchgear 40 to 80 weeks; vacuum interrupters, CDUs and chillers for 100+ kW racks. |
| Heavy gas, steam & nuclear turbines | Engines, planes and heavy machines | $70B | $340B | 60 | GE Vernova, Siemens Energy and MHI hold most of the heavy-duty gas turbine market; slot reservations run into 2029 to 2030. Gated by single-crystal blade castings (PCC, Howmet, Doncasters), rotor forgings (JSW, Doosan) and combustion test stands. |
| Recip engines, gensets & mining equipment | Engines, planes and heavy machines | $180B | $220B | 18 | Caterpillar ($78B backlog), Cummins, Rolls-Royce mtu, Wartsila, Komatsu, Everllence (MAN ES), WinGD. 2 to 3.5 MW gensets quote 52 to 104 weeks; gray-iron blocks, turbochargers and crankshaft forgings gate output. |
| Commercial aviation airframes & engines | Engines, planes and heavy machines | $350B | $1.8T | 84 | Airbus and Boeing backlogs ~15,000 aircraft; CFM LEAP, PW GTF, RR Trent. Gated by Howmet/PCC castings, forgings, seats, lavatories, avionics and engine shop visits. Sole-source spares (TransDigm, HEICO PMA) earn 45 to 60% EBITDA. |
| Commercial shipbuilding & marine engines | Engines, planes and heavy machines | $170B | $520B | 42 | China holds ~55 to 60% of the global orderbook, Korea ~25%, Japan ~8%. HD Hyundai, Hanwha Ocean, Samsung Heavy, Imabari; two-stroke engines are Everllence (MAN ES) and WinGD designs licensed to Asian builders. Korea's $150B MASGA pledge targets US yards. |
| Subsurface drilling, geothermal & fuel cells (reference only) | Power grid | $45B | $15B | 12 | Logged as end-market demand: rigs, EGS (Fervo, Sage), deep drilling R&D (Quaise, Telura) and SOFCs (Bloom, Ceres) all buy gensets, switchgear, transformers and castings from the stack mapped here. |

## Module 3. Multi-tier physical dependency trees

### 138–345 kV modular substation & HVDC converter block

The fenced yard of giant electric boxes that lets power plants feed a city; its biggest box, the transformer, now takes years to arrive.

US utilities, hyperscalers and transmission developers want far more 138–345 kV capacity than the installed factory base can ship. Large power transformers average about 130 weeks (GSUs about 145), HV breakers up to about 150 weeks, and VSC HVDC converter slots are sold into 2029–2031 (an HVDC station runs $400–900M on top of the ~$60M AC substation shown here). The binding parts sit two tiers down: GOES steel (one US mill, Cleveland-Cliffs Butler), condenser bushings, on-load tap changers (Reinhausen near-monopoly), transformerboard and press-pack IGBTs. Winners are OEMs with booked slots (Hitachi Energy, Siemens Energy, GE Vernova/Prolec, HD Hyundai Electric, Hyosung) and anyone who can pre-buy, certify and pool Tier-3 parts and standard spares.

Unit cost $60M, lead time 42 months. Built by Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova; HD Hyundai Electric; Quanta Services. Bought by Investor-owned utilities; Hyperscale data centers; Transmission developers; Renewable IPPs. Headline chokepoint: Large power transformer (230–345 kV, 100–600 MVA).

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | HVDC converter station valve hall (VSC, 1–2 GW) | ATTACKABLE (allied Tier-2) | 260 | 40% | $15B | Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova; Mitsubishi Electric | IEC 62501 valve tests, IEC 61954; OEM system design authority | Valve-module type and routine tests; control-system FAT/SAT on a real-time digital simulator | Redundant submodules inside each valve; OEM framework spares | 18 |
| Tier 1 | Power transformer & reactor bay (138–345 kV) | ATTACKABLE (allied Tier-2) | 130 | 30% | $40B | Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova; HD Hyundai Electric; Hyosung Heavy Industries; Virginia Transformer Corp; WEG | IEEE C57.12.00/.90 factory acceptance; utility approved-vendor list; NERC CIP-014 for critical stations | Serial-level FAT packet: lightning impulse, induced voltage with partial discharge, SFRA fingerprint, DGA baseline, heat run | Utility spare pools (EEI STEP, Grid Assurance) plus HSB equipment-breakdown and delay-in-start-up cover | 15 |
| Tier 1 | HV switchyard (AIS/GIS breakers, disconnects, instrument transformers) | ATTACKABLE (US Tier-2) | 120 | 25% | $35B | Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova; Mitsubishi Electric; Quanta Services | IEEE C37 series / IEC 62271; IEEE 693 seismic qualification | Contact-resistance, timing and gas leak tests per bay; IEEE 693 seismic file; as-built digital twin | Spare breaker pool by voltage class; builder's risk plus liquidated-damages wrap | 12 |
| Tier 1 | Protection, control & MV E-house (15–38 kV lineups, relays, batteries) | ATTACKABLE (US Tier-2) | 60 | 20% | $20B | Powell Industries; Eaton; ABB; Schneider Electric; Siemens AG (Smart Infrastructure) | UL 891/1558, IEEE C37.20.2, NETA ATS acceptance testing | Factory integration test, relay-settings verification, NETA ATS report, thermal scan, serial-traceable test log | Swap-ready skid spares; warranty wrap through a specialty insurer | 13 |
| Tier 2 | HVDC valve submodules (IGBT stacks, film capacitors, gate units) | ATTACKABLE (allied Tier-2) | 200 | 40% | $8.0B | Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova | IEC 62501 operational and dielectric tests | Submodule burn-in, capacitor ESR logs, thermal cycling data | Built-in redundant submodules plus OEM spares agreements | 18 |
| Tier 2 | HVDC converter transformer | ATTACKABLE (allied Tier-2) | 200 | 40% | $5.0B | Siemens Energy; Hitachi Ltd. (Hitachi Energy, Zurich); GE Vernova | IEC/IEEE 60076-57-129 converter-transformer tests | AC plus DC applied-voltage and polarity-reversal tests, PD under DC, SFRA | One spare per station pole; marine cargo and delay-in-start-up cover | 15 |
| Tier 2 | HVDC & EHV cable (525 kV XLPE / mass-impregnated) | ATTACKABLE (allied Tier-2) | 200 | 30% | $12B | Prysmian; Nexans; Sumitomo Electric Industries; LS Cable; NKT | CIGRE TB 852 / TB 496 prequalification and type tests; IEC 62067 | Routine PD and HV tests per drum length; factory-joint X-ray | Spare cable lengths and joints held by owner; marine and contractors'-all-risks cover | 14 |
| Tier 2 | HV dead-tank circuit breaker (145–362 kV) | ATTACKABLE (allied Tier-2) | 150 | 30% | $12B | Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova; Mitsubishi Electric; Hyosung Heavy Industries; HD Hyundai Electric | IEEE C37.04/.06/.09, IEC 62271-100 type tests at high-power labs (KEMA-class) | Timing, travel curves, contact resistance, gas moisture and leak logs per serial | Spare interrupter heads pooled by rating | 16 |
| Tier 2 | Large power transformer (230–345 kV, 100–600 MVA) | ATTACKABLE (allied Tier-2) | 130 | 30% | $32B | Hitachi Ltd. (Hitachi Energy, Zurich); Siemens Energy; GE Vernova; HD Hyundai Electric; Hyosung Heavy Industries; Virginia Transformer Corp; WEG | IEEE C57.12.00/.90; impulse and partial-discharge tests; utility design review | Impulse, PD, SFRA, DGA and heat-run data, with the frequency-response fingerprint stored per serial for later field comparison | Standardized golden-spec spare units in a pooled reserve; HSB breakdown plus transit and delay-in-start-up cover | 14 |
| Tier 2 | MV metal-clad switchgear (15–38 kV) | ATTACKABLE (allied Tier-2) | 60 | 20% | $28B | Eaton; Schneider Electric; ABB; Siemens AG (Smart Infrastructure); Powell Industries; LS Electric; Mitsubishi Electric | IEEE C37.20.2 / UL listing; arc-resistant IEEE C37.20.7 | Hi-pot, contact resistance, mechanical operations, arc-flash labels and IR scan tied to each section serial | Swap-in breaker trucks and spare sections in regional depots | 15 |
| Tier 3 | Press-pack IGBTs / StakPak (4.5 kV class) | ATTACKABLE (allied Tier-2) | 70 | 30% | $1.5B | Hitachi Ltd. (Hitachi Energy, Zurich); Infineon Technologies; Mitsubishi Electric; Toshiba; CRRC Times Electric | IEC 60747-9; OEM qualification and short-circuit failure-mode tests | Dynamic switching and short-circuit tests, thermal impedance and power-cycling data per lot | Redundant devices per valve; buffer-stock agreements | 18 |
| Tier 3 | HV condenser bushings (RIP/RIS, 69–800 kV) | ATTACKABLE (allied Tier-2) | 70 | 25% | $3.0B | Trench Group; Hitachi Ltd. (Hitachi Energy, Zurich); Reinhausen GmbH (Maschinenfabrik Reinhausen); Webster-Wilkinson; PFISTERER | IEEE C57.19.00/.01, IEC 60137 | Capacitance and tan-delta, PD at 1.5x Um, X-ray of the core, serial data packet | Pooled spare bushings by voltage class; equipment-breakdown cover (bushing failures start many transformer fires) | 16 |
| Tier 3 | On-load tap changer (OLTC) | ATTACKABLE (allied Tier-2) | 60 | 25% | $2.5B | Reinhausen GmbH (Maschinenfabrik Reinhausen); Hitachi Ltd. (Hitachi Energy, Zurich); Shanghai Huaming | IEC 60214-1 type tests; IEEE C57.131; utility approved-vendor lists | Mechanical endurance and contact-wear test log, dissolved-gas baseline, serial-level FAT data packet | Pooled spare diverter switches; HSB equipment-breakdown cover | 16 |
| Tier 3 | Continuously transposed conductor (CTC) & paper-insulated copper winding wire | ATTACKABLE (allied Tier-2) | 40 | 20% | $4.0B | Asta Elektrodraht; Essex Furukawa; Proterial; Hitachi Ltd. (Hitachi Energy, Zurich) | IEC 60317 / OEM spec; utility witness of winding | Strand insulation, dimensions and resistance per reel, traceable to the cathode lot | Reel inventory financed in a warehouse SPV | 10 |
| Tier 3 | Vacuum interrupters (MV breakers & reclosers) | ATTACKABLE (allied Tier-2) | 40 | 15% | $3.0B | Eaton; Siemens AG (Smart Infrastructure); ABB; Schneider Electric; Mitsubishi Electric; Meidensha | IEC 62271-100 / IEEE C37.09 type tests at breaker level | Helium leak rate, magnetron vacuum-integrity test and contact resistance per bottle | Consumable spares pool; replace-on-wear service contracts | 14 |
| Tier 3 | Transformer pressboard & insulation kits | ATTACKABLE (allied Tier-2) | 30 | 20% | $1.5B | Weidmann Electrical Technology; Hitachi Ltd. (Hitachi Energy, Zurich); Senapathy Whiteley | IEC 60641; OEM material qualification | Density, moisture and dielectric strength per lot; CMM of machined parts against drawing | Stocked standard kits per golden spec | 13 |
| Tier 0 | Grain-oriented electrical steel (GOES), high-permeability & laser-scribed grades | ATTACKABLE (allied Tier-2) | 52 | 25% | $16B | Cleveland-Cliffs; Nippon Steel (incl. U.S. Steel); POSCO Holdings; JFE Steel; thyssenkrupp Electrical Steel; Baowu | ASTM A876 / IEC 60404-8-7; OEM core-loss qualification | Epstein-frame core loss and permeability per coil; stacking-factor checks | Coil prepayment warehouse with price-escalator clauses | 7 |
| Tier 0 | Switchgear insulating gas (SF6 and C4-FN / C5-FK alternatives) | ATTACKABLE (allied Tier-2) | 16 | 20% | $600M | Kanto Denka Kogyo; Resonac Holdings (ex-Showa Denko / Hitachi Chemical); Syensqo; Linde plc | IEC 60376 (SF6); OEM qualification for fluoronitrile mixtures | Purity, moisture and decomposition-product tests per cylinder | Gas reclaim and cylinder-swap service | 12 |
| Tier 0 | Transformer insulating oil (naphthenic mineral & natural ester) | ATTACKABLE (allied Tier-2) | 12 | 10% | $3.0B | Nynas; Ergon; Cargill (FR3); Shell | ASTM D3487 / IEC 60296; IEEE C57.147 for esters | Dielectric breakdown, moisture and DGA baseline at fill | Bulk storage contracts | 10 |
| Tier 0 | Refined copper cathode (Grade A) | ATTACKABLE (allied Tier-2) | 8 | 5% | $280B | Freeport-McMoRan; Codelco; Southern Copper; Aurubis; BHP | LME Grade A / ASTM B115 | Assay certificate per lot (LME Grade A) | LME futures hedge inside the inventory SPV | 6 |

Bill of materials (part, then what it goes into):

- Power transformer & reactor bay (138–345 kV) → 138–345 kV modular substation & HVDC converter block: 1–4 bays per station; 36–48 month station lead time (severity 9/10)
- HV switchyard (AIS/GIS breakers, disconnects, instrument transformers) → 138–345 kV modular substation & HVDC converter block: 1 yard per station (severity 7/10)
- Protection, control & MV E-house (15–38 kV lineups, relays, batteries) → 138–345 kV modular substation & HVDC converter block: 1–2 E-houses per station (severity 6/10)
- HVDC converter station valve hall (VSC, 1–2 GW) → 138–345 kV modular substation & HVDC converter block: 2 per HVDC link (one at each end) (severity 9/10)
- Large power transformer (230–345 kV, 100–600 MVA) → Power transformer & reactor bay (138–345 kV): 1–3 per bay; ~130 week lead; 30–50% deposits common (severity 9/10)
- HVDC converter transformer → HVDC converter station valve hall (VSC, 1–2 GW): 6–7 per converter station including spare (severity 8/10)
- HV dead-tank circuit breaker (145–362 kV) → HV switchyard (AIS/GIS breakers, disconnects, instrument transformers): 4–12 per yard; up to ~150 weeks (severity 8/10)
- MV metal-clad switchgear (15–38 kV) → Protection, control & MV E-house (15–38 kV lineups, relays, batteries): 1–4 lineups per E-house (severity 6/10)
- HVDC valve submodules (IGBT stacks, film capacitors, gate units) → HVDC converter station valve hall (VSC, 1–2 GW): Thousands of submodules per station (severity 8/10)
- HVDC & EHV cable (525 kV XLPE / mass-impregnated) → HVDC converter station valve hall (VSC, 1–2 GW): One bipole per link; factory slots booked to ~2030 (severity 8/10)
- On-load tap changer (OLTC) → Large power transformer (230–345 kV, 100–600 MVA): 1–3 per LPT; 12–15 month lead (severity 8/10)
- On-load tap changer (OLTC) → HVDC converter transformer: 1 per unit (severity 8/10)
- HV condenser bushings (RIP/RIS, 69–800 kV) → Large power transformer (230–345 kV, 100–600 MVA): 3–6 per LPT (severity 8/10)
- HV condenser bushings (RIP/RIS, 69–800 kV) → HVDC converter transformer: AC and DC bushings per unit (severity 8/10)
- HV condenser bushings (RIP/RIS, 69–800 kV) → HV dead-tank circuit breaker (145–362 kV): 6 per dead-tank breaker (severity 6/10)
- Vacuum interrupters (MV breakers & reclosers) → MV metal-clad switchgear (15–38 kV): 3 per breaker (one per pole) (severity 5/10)
- Press-pack IGBTs / StakPak (4.5 kV class) → HVDC valve submodules (IGBT stacks, film capacitors, gate units): 1–2 per submodule (severity 8/10)
- Transformer pressboard & insulation kits → Large power transformer (230–345 kV, 100–600 MVA): 10–30 tonnes per LPT (severity 6/10)
- Transformer pressboard & insulation kits → HVDC converter transformer: Extra DC barrier insulation per unit (severity 6/10)
- Continuously transposed conductor (CTC) & paper-insulated copper winding wire → Large power transformer (230–345 kV, 100–600 MVA): 20–60 tonnes of copper conductor per LPT (severity 6/10)
- Continuously transposed conductor (CTC) & paper-insulated copper winding wire → HVDC converter transformer: Valve and line windings per unit (severity 6/10)
- Grain-oriented electrical steel (GOES), high-permeability & laser-scribed grades → Large power transformer (230–345 kV, 100–600 MVA): 80–150 tonnes of core steel per LPT; one US mill (severity 9/10)
- Grain-oriented electrical steel (GOES), high-permeability & laser-scribed grades → HVDC converter transformer: Core steel per unit (severity 9/10)
- Refined copper cathode (Grade A) → Continuously transposed conductor (CTC) & paper-insulated copper winding wire: Cathode drawn to rod and strip; 50% Section 232 tariff on semi-finished imports (severity 4/10)
- Refined copper cathode (Grade A) → HVDC & EHV cable (525 kV XLPE / mass-impregnated): Copper or aluminium conductor (severity 4/10)
- Transformer insulating oil (naphthenic mineral & natural ester) → Large power transformer (230–345 kV, 100–600 MVA): 60–100 kL per LPT (severity 3/10)
- Transformer insulating oil (naphthenic mineral & natural ester) → HVDC converter transformer: Fill per unit (severity 3/10)
- Switchgear insulating gas (SF6 and C4-FN / C5-FK alternatives) → HV dead-tank circuit breaker (145–362 kV): SF6 or C4-FN mixture fill per breaker and GIS bay (severity 5/10)

### 500 MW heavy gas turbine & 3 MW data-center reciprocating genset

A giant jet-engine-like machine that spins to make a town's electricity, plus truck-sized backup engines that keep data centers running.

Heavy-duty H/J-class gas turbine slots at GE Vernova, Siemens Energy and Mitsubishi Power are booked into about 2029–2030, with reservation fees and price escalators now standard; the ~$250M figure is a GT-plus-generator package, and a full 500 MW combined-cycle block runs about $1B+. The physical limit is hot-gas-path single-crystal blade and vane castings, ceramic cores and coatings, plus large rotor and generator forgings. On the small side, 2.5–3.5 MW high-speed gensets (Cat 3516/3520, Cummins QSK95, mtu 20V4000) run 60–100 weeks because data-center orders stack on engine block castings and alternators. Packaging, paralleling and commissioning of OEM engines is fragmented and attackable.

Unit cost $250M, lead time 60 months. Built by GE Vernova; Siemens Energy; Mitsubishi Heavy Industries; Caterpillar; Cummins; Rolls-Royce Holdings. Bought by Utilities and IPPs; Hyperscalers (behind-the-meter power); Colocation developers; Industrial plants. Headline chokepoint: Single-crystal & directionally-solidified superalloy airfoil castings.

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | Heavy-duty gas turbine core (H/J/HA class, 300–570 MW) | ATTACKABLE (allied Tier-2) | 260 | 35% | $25B | GE Vernova; Siemens Energy; Mitsubishi Heavy Industries; Doosan Enerbility; Ansaldo Energia | OEM design authority; ASME PTC 22 / ISO 2314 performance test; EPA NSPS KKKK emissions | Factory string test where available, site performance test, borescope baseline, vibration signature | OEM long-term service agreements with availability guarantees; rotor exchanges and lease units | 20 |
| Tier 1 | Hydrogen-cooled turbo-generator (400–700 MVA) | ATTACKABLE (allied Tier-2) | 150 | 30% | $6.0B | GE Vernova; Siemens Energy; Mitsubishi Heavy Industries; Toshiba; Doosan Enerbility | IEEE C50.13 / IEC 60034-3; OEM factory tests | Stator winding hi-pot, partial discharge, rotor balance and overspeed logs | Spare stator bars and rotor exchange programs | 14 |
| Tier 1 | Heat recovery steam generator (HRSG) for combined cycle | ATTACKABLE (allied Tier-2) | 100 | 25% | $6.0B | Nooter/Eriksen; Doosan Enerbility; John Cockerill; Babcock & Wilcox | ASME Section I S-stamp; National Board registration | Weld radiography / phased-array UT logs, hydrotest records, tube material certs | Spare harp modules; builder's risk plus liquidated-damages wrap | 9 |
| Tier 1 | 3 MW data-center reciprocating genset (diesel or gas, 1,800 rpm) | ATTACKABLE (US Tier-2) | 78 | 25% | $12B | Caterpillar; Cummins; Rolls-Royce Holdings; Wärtsilä; Rehlko | UL 2200, NFPA 110 Level 1, ISO 8528-5, EPA Tier 2 / Tier 4 permits | Factory load-bank test (block load, transient response), emissions stack test, vibration and thermal logs per serial | Regional hot-spare genset pool; uptime SLA backed by a specialty insurer | 12 |
| Tier 2 | Gas-turbine rotor (compressor & turbine discs, tie-bolts) | ATTACKABLE (allied Tier-2) | 100 | 25% | $4.0B | GE Vernova; Siemens Energy; Mitsubishi Heavy Industries; Japan Steel Works; Doosan Enerbility | OEM rotor-grade forging specs; ultrasonic per ASTM A418 | Ultrasonic and residual-stress maps per disc; spin-pit test data | Rotor exchange programs | 14 |
| Tier 2 | Generator retaining rings (18Mn-18Cr non-magnetic steel) & rotor forgings | ATTACKABLE (allied Tier-2) | 90 | 30% | $1.0B | Energietechnik Essen; Japan Steel Works; Doosan Enerbility | OEM specs; ASTM A289; ultrasonic and stress-corrosion tests | UT, yield strength and magnetic permeability per ring | Spare ring sets held for the fleet | 12 |
| Tier 2 | Hot-gas-path set (turbine blades, vanes, combustor liners, transition pieces) | ATTACKABLE (allied Tier-2) | 70 | 25% | $15B | GE Vernova; Siemens Energy; Mitsubishi Heavy Industries; PSM (Hanwha); EthosEnergy; Sulzer | OEM drawing and process specs; NADCAP coating and NDT at casting houses | CT and fluorescent-penetrant inspection, cooling-hole airflow test, eddy-current coating thickness | Rotable parts pools; exchange sets swapped during outages | 16 |
| Tier 2 | High-speed engine long-block (16–20 cylinder, 2.5–3.5 MW) | ATTACKABLE (allied Tier-2) | 70 | 25% | $8.0B | Caterpillar; Cummins; Rolls-Royce Holdings; Mitsubishi Heavy Industries | OEM spec; EPA engine-family certification | Dyno run, oil analysis, blow-by and vibration data per serial | Engine exchange pool | 13 |
| Tier 2 | Genset alternators (2–4 MVA, 4.16–13.8 kV) | ATTACKABLE (allied Tier-2) | 52 | 20% | $3.0B | Nidec Leroy-Somer; WEG; Kato Engineering; Cummins; Caterpillar | NEMA MG-1, IEC 60034; UL 2200 at set level | Winding insulation resistance, polarization index and heat run per serial | Spare alternators in a regional depot | 11 |
| Tier 2 | Large turbochargers | ATTACKABLE (allied Tier-2) | 52 | 20% | $2.0B | Accelleron; Everllence (formerly MAN Energy Solutions); Mitsubishi Heavy Industries; Caterpillar | OEM spec; burst-containment tests | Balance and overspeed logs per rotor | Exchange turbo pool | 16 |
| Tier 3 | Single-crystal & directionally-solidified superalloy airfoil castings | ATTACKABLE (allied Tier-2) | 90 | 25% | $12B | Howmet Aerospace; Precision Castparts Corp.; Consolidated Precision Products (CPP); Doncasters; Safran; Chromalloy | AS9100 + NADCAP (NDT, heat treat); OEM source approval (GE, Safran, Rolls-Royce, Siemens specs); FAA Part 21 production oversight for aero parts | Grain orientation by Laue X-ray, CT for core shift and wall thickness, FPI, chemistry per heat | Multi-year capacity reservations and buffer stock at the OEM | 22 |
| Tier 3 | Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) | LOCKED | 80 | 25% | $25B | Precision Castparts Corp.; Howmet Aerospace; ATI Inc.; Otto Fuchs (Weber Metals); Aubert & Duval; Japan Steel Works; Bharat Forge; Lehigh Heavy Forge | AS9100 + NADCAP; OEM rotating-part approval; NAVSEA Level I for naval; DFARS specialty-metal melt rules for defense | Ultrasonic C-scan and grain-flow macro-etch per forging; digital forge record (press tonnage, temperature, strain) per part | Long-term take-or-pay agreements and press-time reservation fees | 16 |
| Tier 3 | Nickel superalloy VIM/VAR/ESR melt & powder | LOCKED | 60 | 20% | $10B | Precision Castparts Corp.; ATI Inc.; Carpenter Technology; Haynes (Acerinox); VDM Metals (Acerinox); Aubert & Duval | AMS / OEM melt-practice approval (triple melt for rotating parts); DFARS 252.225-7009 US or qualifying-country melt for DoD | Heat chemistry, inclusion counts (EB button), billet ultrasonics, digital melt records | Alloy prepayment warehouse with nickel and cobalt hedges | 14 |
| Tier 3 | Large gray & ductile iron engine-block and head castings | ATTACKABLE (allied Tier-2) | 52 | 20% | $5.0B | Caterpillar; Waupaca Foundry; Grede; Kirloskar Ferrous | OEM PPAP / ISO 9001; IATF 16949 where shared with truck programs | Digital radiography and CT for porosity, CMM of machined bores, chemistry per pour | Buffer stock of machined blocks financed in an inventory SPV | 7 |
| Tier 3 | Ceramic cores & shell systems for investment casting | ATTACKABLE (allied Tier-2) | 40 | 30% | $1.5B | Precision Castparts Corp.; Howmet Aerospace; Morgan Advanced Materials; CoorsTek | OEM and casting-house qualification; AS9100 | CT dimensional scans, strength and leachability tests per lot | Safety-stock contracts | 15 |
| Tier 3 | Thermal barrier & bond coatings (EB-PVD, APS, MCrAlY) | ATTACKABLE (US Tier-2) | 30 | 20% | $4.0B | Linde plc; Oerlikon Metco; Chromalloy; Howmet Aerospace; GE Aerospace | NADCAP coatings; OEM process approval | Eddy-current coating thickness, microstructure cross-sections per lot, bond-strength tests | Reserved coating-capacity contracts; rework allowances | 15 |
| Tier 0 | Titanium sponge (aerospace grade) | ATTACKABLE (allied Tier-2) | 40 | 20% | $6.0B | Precision Castparts Corp.; Toho Titanium; OSAKA Titanium; UKTMP; VSMPO-AVISMA | AMS / OEM specs; DFARS 252.225-7009 counts the melt of the titanium mill product (US or qualifying country) | Chemistry (O, Fe, N) per lot; chain of custody excluding Russian and Chinese sponge | Sponge prepayment stockpile; National Defense Stockpile | 8 |
| Tier 0 | Yttria-stabilized zirconia, fused silica & alumina powders | ATTACKABLE (allied Tier-2) | 20 | 10% | $1.0B | Tosoh; Saint-Gobain; Daiichi Kigenso | OEM powder specs | Particle-size distribution and purity per lot | Safety stock | 11 |
| Tier 0 | Rhenium | ATTACKABLE (allied Tier-2) | 12 | 15% | $200M | Molymet; Freeport-McMoRan; KGHM | OEM alloy chemistry specs | Assay per lot; scrap-revert traceability | Strategic stock and revert-recycling loops | 8 |
| Tier 0 | Class 1 nickel & cobalt (superalloy base) | ATTACKABLE (allied Tier-2) | 8 | 5% | $60B | Vale; Norilsk Nickel; Glencore; Sherritt; Sumitomo Metal Mining | ASTM / OEM chemistry; DFARS melt rules apply at the alloy stage | Assay certificates and chain-of-custody per lot | LME hedges inside the alloy SPV | 6 |
| Tier 0 | Refined copper cathode (Grade A) | ATTACKABLE (allied Tier-2) | 8 | 5% | $280B | Freeport-McMoRan; Codelco; Southern Copper; Aurubis; BHP | LME Grade A / ASTM B115 | Assay certificate per lot (LME Grade A) | LME futures hedge inside the inventory SPV | 6 |

Bill of materials (part, then what it goes into):

- Heavy-duty gas turbine core (H/J/HA class, 300–570 MW) → 500 MW heavy gas turbine & 3 MW data-center reciprocating genset: 1 per 500 MW block; slot reservation fees and escalators (severity 10/10)
- Hydrogen-cooled turbo-generator (400–700 MVA) → 500 MW heavy gas turbine & 3 MW data-center reciprocating genset: 1 per gas turbine (severity 8/10)
- Heat recovery steam generator (HRSG) for combined cycle → 500 MW heavy gas turbine & 3 MW data-center reciprocating genset: 1 per gas turbine in combined cycle (severity 6/10)
- 3 MW data-center reciprocating genset (diesel or gas, 1,800 rpm) → 500 MW heavy gas turbine & 3 MW data-center reciprocating genset: 20–60 sets per hyperscale campus (severity 7/10)
- Hot-gas-path set (turbine blades, vanes, combustor liners, transition pieces) → Heavy-duty gas turbine core (H/J/HA class, 300–570 MW): 4 turbine stages per unit; replaced every 24,000–32,000 hours (severity 9/10)
- Gas-turbine rotor (compressor & turbine discs, tie-bolts) → Heavy-duty gas turbine core (H/J/HA class, 300–570 MW): 1 rotor per unit (severity 7/10)
- Generator retaining rings (18Mn-18Cr non-magnetic steel) & rotor forgings → Hydrogen-cooled turbo-generator (400–700 MVA): 2 rings per generator rotor (severity 7/10)
- High-speed engine long-block (16–20 cylinder, 2.5–3.5 MW) → 3 MW data-center reciprocating genset (diesel or gas, 1,800 rpm): 1 engine per set (severity 7/10)
- Large turbochargers → High-speed engine long-block (16–20 cylinder, 2.5–3.5 MW): 2–4 turbochargers per engine (severity 5/10)
- Genset alternators (2–4 MVA, 4.16–13.8 kV) → 3 MW data-center reciprocating genset (diesel or gas, 1,800 rpm): 1 alternator per set (severity 5/10)
- Single-crystal & directionally-solidified superalloy airfoil castings → Hot-gas-path set (turbine blades, vanes, combustor liners, transition pieces): Hundreds of airfoils per unit; multi-year capacity agreements (severity 10/10)
- Thermal barrier & bond coatings (EB-PVD, APS, MCrAlY) → Hot-gas-path set (turbine blades, vanes, combustor liners, transition pieces): Every hot part coated and recoated at overhaul (severity 6/10)
- Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) → Gas-turbine rotor (compressor & turbine discs, tie-bolts): Multi-tonne disc forgings (severity 8/10)
- Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) → Generator retaining rings (18Mn-18Cr non-magnetic steel) & rotor forgings: Ring and rotor forgings (severity 7/10)
- Large gray & ductile iron engine-block and head castings → High-speed engine long-block (16–20 cylinder, 2.5–3.5 MW): Block plus heads per engine (severity 7/10)
- Ceramic cores & shell systems for investment casting → Single-crystal & directionally-solidified superalloy airfoil castings: One core per airfoil; sets casting yield (severity 8/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Single-crystal & directionally-solidified superalloy airfoil castings: Master-alloy bar (severity 8/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Triple-melt billet for rotating parts (severity 8/10)
- Rhenium → Nickel superalloy VIM/VAR/ESR melt & powder: 3–6% rhenium in 2nd and 3rd generation single-crystal alloys (severity 6/10)
- Class 1 nickel & cobalt (superalloy base) → Nickel superalloy VIM/VAR/ESR melt & powder: About 60% nickel base plus cobalt (severity 4/10)
- Yttria-stabilized zirconia, fused silica & alumina powders → Ceramic cores & shell systems for investment casting: Silica and zircon core feedstock (severity 5/10)
- Yttria-stabilized zirconia, fused silica & alumina powders → Thermal barrier & bond coatings (EB-PVD, APS, MCrAlY): Yttria-stabilized zirconia top coat (severity 5/10)
- Refined copper cathode (Grade A) → Genset alternators (2–4 MVA, 4.16–13.8 kV): Stator and rotor windings (severity 3/10)
- Refined copper cathode (Grade A) → Hydrogen-cooled turbo-generator (400–700 MVA): Stator bars (severity 3/10)
- Titanium sponge (aerospace grade) → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Titanium fan and compressor disc forgings (severity 6/10)

### Nuclear attack submarine / aircraft carrier propulsion & hull sub-systems

The nuclear engine, steel body and propeller of a submarine; America needs about two new subs a year but builds only about one.

The Navy needs 2.0 Virginia-class plus 1 Columbia-class boats a year (about 2.33 Virginia equivalents); the base delivers roughly 1.1–1.3 Virginias a year. Delay sits mostly in the supplier base and labour, not the yards' docks: large steel and bronze castings, heavy forgings, SUBSAFE/Level I valves and pumps, and certified nuclear welders and NDT inspectors. Everything touching the reactor is LOCKED to BWXT, Bechtel Plant Machinery, Curtiss-Wright EMD and Naval Reactors. The attackable layer is outsourced non-nuclear structural units, piping assemblies and castings, funded by multi-billion submarine-industrial-base appropriations and about US$3B pledged by Australia under AUKUS.

Unit cost $4.6B, lead time 84 months. Built by General Dynamics (Electric Boat, Bath Iron Works, NASSCO); HII (Huntington Ingalls: Newport News, Ingalls); BWX Technologies; Leonardo DRS; Curtiss-Wright. Bought by US Navy (NAVSEA, Naval Reactors); Royal Australian Navy (AUKUS); Royal Navy. Headline chokepoint: Large steel, nickel-copper & bronze castings (valve bodies, pump casings, propulsors).

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | Pressure hull & super-modules (Virginia, Columbia, Ford-class) | LOCKED | 300 | 40% | $18B | General Dynamics (Electric Boat, Bath Iron Works, NASSCO); HII (Huntington Ingalls: Newport News, Ingalls) | NAVSEA SUBSAFE (0924-062-0010), Tech Pub 248 welding, Tech Pub 271 NDT, Level I material control; facility clearance; CMMC L2 | SUBSAFE objective quality evidence packages; radiography of every critical weld | Government self-insures; the Navy holds schedule risk | 12 |
| Tier 1 | Naval nuclear propulsion plant (S9G Virginia / S1B Columbia / A1B Ford) | LOCKED | 300 | 30% | $5.0B | BWX Technologies; Bechtel Plant Machinery; General Dynamics (Electric Boat, Bath Iron Works, NASSCO); HII (Huntington Ingalls: Newport News, Ingalls) | Naval Nuclear Propulsion Program qualification; NNPI controls; facility security clearance; NAVSEA Level I | Naval Reactors' own inspection regime; not delegable | None; the government self-insures | 20 |
| Tier 1 | Propulsion train (main shaft, thrust bearing, pump-jet propulsor; carrier shafts & propellers) | LOCKED | 150 | 35% | $2.0B | General Dynamics (Electric Boat, Bath Iron Works, NASSCO); HII (Huntington Ingalls: Newport News, Ingalls); Naval Foundry & Propeller Center; Lehigh Heavy Forge | NAVSEA Level I; SUBSAFE at hull penetrations; classified acoustic qualification; ITAR | Classified acoustic signature tests; CMM of blade geometry | Navy spares inventory | 14 |
| Tier 1 | Electric plant & power conversion (turbine generators, motor drive, switchboards) | LOCKED | 120 | 25% | $2.0B | Leonardo DRS; Curtiss-Wright | MIL-STD-1399, MIL-S-901D shock, MIL-STD-461 EMI; ITAR; CMMC L2 | Shock and EMI qualification reports; factory load tests | Navy spares and contractor depot repair | 15 |
| Tier 2 | Reactor pressure vessels, steam generators & pressurizers | LOCKED | 250 | 30% | $2.5B | BWX Technologies | Naval Nuclear Propulsion Program specs; NAVSEA Level I; facility clearance | Naval Reactors witness inspections | None | 20 |
| Tier 2 | Reactor coolant pumps & canned motors | LOCKED | 200 | 30% | $800M | Curtiss-Wright | Naval Nuclear Propulsion Program specs; NAVSEA Level I; MIL-S-901D shock | Naval Reactors witness tests; hydrostatic and performance tests | Navy rotatable spares | 18 |
| Tier 2 | Main propulsion shafting & nickel-aluminum-bronze propulsor castings | LOCKED | 150 | 35% | $800M | Naval Foundry & Propeller Center; Lehigh Heavy Forge; Ellwood National Forge | NAVSEA Level I; classified drawings; ITAR | Classified dimensional and acoustic checks; UT of shafts | Navy spares | 12 |
| Tier 2 | Permanent-magnet propulsion motor & drive (Columbia-class) | LOCKED | 150 | 30% | $600M | Leonardo DRS | ITAR; MIL-S-901D shock; NAVSEA qualification | Factory full-power test; shock and EMI qualification | Navy spares only | 15 |
| Tier 2 | SUBSAFE / Level I high-pressure valves & hull fittings | ATTACKABLE (US Tier-2) | 120 | 35% | $1.5B | Curtiss-Wright; Flowserve; CIRCOR; Emerson | NAVSEA SUBSAFE; Level I (NAVSEA 0948-LP-045-7010); MIL-V specs; ITAR; CMMC L2 | Hydrostatic and seat-leak tests, radiography of castings, digital OQE packet tied to heat numbers | Navy spares pool plus a supplier-held finished-goods buffer financed with SIB funds | 17 |
| Tier 2 | Outsourced non-nuclear structural units, piping & outfitting assemblies | ATTACKABLE (US Tier-2) | 80 | 40% | $3.0B | General Dynamics (Electric Boat, Bath Iron Works, NASSCO); HII (Huntington Ingalls: Newport News, Ingalls); Austal (incl. Austal USA); BlueForge Alliance network | NAVSEA Tech Pub 248 welding, Tech Pub 271 NDT; MIL-STD-1689; CMMC L2; facility clearance for some packages | Weld maps with phased-array UT, dimensional laser scans, digital weld-procedure and welder-qualification records | Yard-held buffer of finished units; performance bonds | 9 |
| Tier 3 | Naval reactor fuel fabrication (HEU cores) | LOCKED | 300 | 10% | $800M | BWX Technologies | Naval Nuclear Propulsion Program; DOE/NRC Category I security | Naval Reactors only | None | 20 |
| Tier 3 | Large steel, nickel-copper & bronze castings (valve bodies, pump casings, propulsors) | ATTACKABLE (US Tier-2) | 110 | 35% | $1.5B | Bradken; Sivyer Steel; Naval Foundry & Propeller Center; MetalTek | NAVSEA Level I; MIL-STD-2175 casting classes; NAVSEA radiographic standards | Digital radiography with machine defect reading, chemistry per heat, 3D scan against model, printed-sand mold records | Duplicate patterns and 3D-printed sand molds at a second foundry | 10 |
| Tier 3 | Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) | LOCKED | 80 | 25% | $25B | Precision Castparts Corp.; Howmet Aerospace; ATI Inc.; Otto Fuchs (Weber Metals); Aubert & Duval; Japan Steel Works; Bharat Forge; Lehigh Heavy Forge | AS9100 + NADCAP; OEM rotating-part approval; NAVSEA Level I for naval; DFARS specialty-metal melt rules for defense | Ultrasonic C-scan and grain-flow macro-etch per forging; digital forge record (press tonnage, temperature, strain) per part | Long-term take-or-pay agreements and press-time reservation fees | 16 |
| Tier 3 | Alloy 690 / 600 steam-generator tubing | LOCKED | 80 | 20% | $1.0B | Precision Castparts Corp.; Alleima; Valinox | Naval Nuclear Propulsion Program specs (SB-163 type); NAVSEA Level I | Eddy-current test of every tube; chemistry per heat | None | 13 |
| Tier 3 | Nickel superalloy VIM/VAR/ESR melt & powder | LOCKED | 60 | 20% | $10B | Precision Castparts Corp.; ATI Inc.; Carpenter Technology; Haynes (Acerinox); VDM Metals (Acerinox); Aubert & Duval | AMS / OEM melt-practice approval (triple melt for rotating parts); DFARS 252.225-7009 US or qualifying-country melt for DoD | Heat chemistry, inclusion counts (EB button), billet ultrasonics, digital melt records | Alloy prepayment warehouse with nickel and cobalt hedges | 14 |
| Tier 3 | Certified nuclear / SUBSAFE welders, NDT inspectors & QA staff | ATTACKABLE (US Tier-2) | 52 | 30% | $2.0B | General Dynamics (Electric Boat, Bath Iron Works, NASSCO); HII (Huntington Ingalls: Newport News, Ingalls); BlueForge Alliance training network | NAVSEA Tech Pub 248 welder qualification; Tech Pub 271 NDT Level II/III; ASNT | Digital welder-qualification records, arc-data weld monitoring and automated radiograph reading | Travelling certified crews dispatched under one SLA | 8 |
| Tier 0 | Nuclear-grade zirconium & hafnium | LOCKED | 52 | 15% | $2.0B | ATI Inc.; Westinghouse (Western Zirconium); Framatome | Naval Nuclear Propulsion Program / ASTM nuclear grades | Chemistry and hafnium-content certification per lot | Strategic stockpile | 11 |
| Tier 0 | HY-80 / HY-100 / HSLA high-yield steel plate | LOCKED | 52 | 25% | $800M | Cleveland-Cliffs | MIL-S-16216 (HY-80/100); NAVSEA Level I; DFARS domestic melt | Charpy impact, chemistry and UT per plate; mill certificates | Navy-funded plate stockpiles | 7 |
| Tier 0 | Titanium sponge (aerospace grade) | ATTACKABLE (allied Tier-2) | 40 | 20% | $6.0B | Precision Castparts Corp.; Toho Titanium; OSAKA Titanium; UKTMP; VSMPO-AVISMA | AMS / OEM specs; DFARS 252.225-7009 counts the melt of the titanium mill product (US or qualifying country) | Chemistry (O, Fe, N) per lot; chain of custody excluding Russian and Chinese sponge | Sponge prepayment stockpile; National Defense Stockpile | 8 |
| Tier 0 | NdFeB & SmCo rare-earth permanent magnets | ATTACKABLE (allied Tier-2) | 30 | 30% | $20B | MP Materials; Shin-Etsu Chemical; Proterial; TDK; Arnold Magnetic; JL Mag | DFARS 252.225-7052 (no CN, RU, NK or IR magnets; mine-to-magnet chain covered from 2027 under 10 USC 4872); OEM specs | BH-curve, coercivity and dimensional tests per lot; chain of custody back to oxide | Magnet inventory SPV; DoD price-floor offtake (MP Materials 2025 deal) as credit support | 14 |
| Tier 0 | Rhenium | ATTACKABLE (allied Tier-2) | 12 | 15% | $200M | Molymet; Freeport-McMoRan; KGHM | OEM alloy chemistry specs | Assay per lot; scrap-revert traceability | Strategic stock and revert-recycling loops | 8 |
| Tier 0 | Class 1 nickel & cobalt (superalloy base) | ATTACKABLE (allied Tier-2) | 8 | 5% | $60B | Vale; Norilsk Nickel; Glencore; Sherritt; Sumitomo Metal Mining | ASTM / OEM chemistry; DFARS melt rules apply at the alloy stage | Assay certificates and chain-of-custody per lot | LME hedges inside the alloy SPV | 6 |
| Tier 0 | Refined copper cathode (Grade A) | ATTACKABLE (allied Tier-2) | 8 | 5% | $280B | Freeport-McMoRan; Codelco; Southern Copper; Aurubis; BHP | LME Grade A / ASTM B115 | Assay certificate per lot (LME Grade A) | LME futures hedge inside the inventory SPV | 6 |
| Tier 0 | Highly enriched uranium (naval fuel stock) | LOCKED |  | n/a | n/a | US DOE / NNSA (Y-12) | DOE/NNSA custody; Category I security | Government only | None |  |

Bill of materials (part, then what it goes into):

- Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) → Main propulsion shafting & nickel-aluminum-bronze propulsor castings: Heavy naval shaft forgings (severity 8/10)
- Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) → Reactor pressure vessels, steam generators & pressurizers: Vessel heads, shells and nozzles (severity 8/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Triple-melt billet for rotating parts (severity 8/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Alloy 690 / 600 steam-generator tubing: Alloy 690 tube hollows (severity 7/10)
- Rhenium → Nickel superalloy VIM/VAR/ESR melt & powder: 3–6% rhenium in 2nd and 3rd generation single-crystal alloys (severity 6/10)
- Class 1 nickel & cobalt (superalloy base) → Nickel superalloy VIM/VAR/ESR melt & powder: About 60% nickel base plus cobalt (severity 4/10)
- Naval nuclear propulsion plant (S9G Virginia / S1B Columbia / A1B Ford) → Nuclear attack submarine / aircraft carrier propulsion & hull sub-systems: 1 per submarine, 2 per Ford-class carrier (severity 9/10)
- Pressure hull & super-modules (Virginia, Columbia, Ford-class) → Nuclear attack submarine / aircraft carrier propulsion & hull sub-systems: Super-modules joined at Groton or Newport News (severity 10/10)
- Propulsion train (main shaft, thrust bearing, pump-jet propulsor; carrier shafts & propellers) → Nuclear attack submarine / aircraft carrier propulsion & hull sub-systems: 1 train per submarine, 4 shafts per carrier (severity 8/10)
- Electric plant & power conversion (turbine generators, motor drive, switchboards) → Nuclear attack submarine / aircraft carrier propulsion & hull sub-systems: 1 per boat (severity 7/10)
- Reactor pressure vessels, steam generators & pressurizers → Naval nuclear propulsion plant (S9G Virginia / S1B Columbia / A1B Ford): Built years ahead of the hull (severity 9/10)
- Reactor coolant pumps & canned motors → Naval nuclear propulsion plant (S9G Virginia / S1B Columbia / A1B Ford): Sole-source pumps per plant (severity 8/10)
- SUBSAFE / Level I high-pressure valves & hull fittings → Naval nuclear propulsion plant (S9G Virginia / S1B Columbia / A1B Ford): Nuclear Level I valves (severity 8/10)
- SUBSAFE / Level I high-pressure valves & hull fittings → Pressure hull & super-modules (Virginia, Columbia, Ford-class): Hundreds of SUBSAFE valves and fittings per boat (severity 8/10)
- Main propulsion shafting & nickel-aluminum-bronze propulsor castings → Propulsion train (main shaft, thrust bearing, pump-jet propulsor; carrier shafts & propellers): Shaft plus propulsor per boat (severity 8/10)
- Permanent-magnet propulsion motor & drive (Columbia-class) → Propulsion train (main shaft, thrust bearing, pump-jet propulsor; carrier shafts & propellers): Columbia-class electric drive, single source (severity 8/10)
- Outsourced non-nuclear structural units, piping & outfitting assemblies → Pressure hull & super-modules (Virginia, Columbia, Ford-class): Growing share of construction hours outsourced; SIB-funded (severity 8/10)
- Certified nuclear / SUBSAFE welders, NDT inspectors & QA staff → Pressure hull & super-modules (Virginia, Columbia, Ford-class): Labour input; 6–12 months to qualify each welder (severity 9/10)
- Certified nuclear / SUBSAFE welders, NDT inspectors & QA staff → Outsourced non-nuclear structural units, piping & outfitting assemblies: Certified welders at supplier shops (severity 8/10)
- Large steel, nickel-copper & bronze castings (valve bodies, pump casings, propulsors) → SUBSAFE / Level I high-pressure valves & hull fittings: Valve bodies; high rework rates (severity 9/10)
- Large steel, nickel-copper & bronze castings (valve bodies, pump casings, propulsors) → Reactor coolant pumps & canned motors: Pump casings (severity 8/10)
- Large steel, nickel-copper & bronze castings (valve bodies, pump casings, propulsors) → Main propulsion shafting & nickel-aluminum-bronze propulsor castings: Nickel-aluminium-bronze propulsor castings (severity 8/10)
- Naval reactor fuel fabrication (HEU cores) → Naval nuclear propulsion plant (S9G Virginia / S1B Columbia / A1B Ford): Life-of-ship core (severity 7/10)
- Alloy 690 / 600 steam-generator tubing → Reactor pressure vessels, steam generators & pressurizers: Thousands of tubes per steam generator (severity 7/10)
- HY-80 / HY-100 / HSLA high-yield steel plate → Pressure hull & super-modules (Virginia, Columbia, Ford-class): Pressure-hull plate (severity 7/10)
- HY-80 / HY-100 / HSLA high-yield steel plate → Outsourced non-nuclear structural units, piping & outfitting assemblies: Plate for supplier-built modules (severity 7/10)
- Nuclear-grade zirconium & hafnium → Naval reactor fuel fabrication (HEU cores): Cladding and control material (severity 6/10)
- Highly enriched uranium (naval fuel stock) → Naval reactor fuel fabrication (HEU cores): Drawn from the government stockpile (severity 6/10)
- NdFeB & SmCo rare-earth permanent magnets → Permanent-magnet propulsion motor & drive (Columbia-class): Tonnes of NdFeB per motor; non-Chinese chain required (severity 7/10)
- Refined copper cathode (Grade A) → Main propulsion shafting & nickel-aluminum-bronze propulsor castings: Nickel-aluminium-bronze alloy base (severity 3/10)
- Refined copper cathode (Grade A) → Permanent-magnet propulsion motor & drive (Columbia-class): Stator windings (severity 3/10)
- Titanium sponge (aerospace grade) → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Titanium fan and compressor disc forgings (severity 6/10)

### Narrowbody jet engine & airframe actuation/avionics (CFM LEAP / Howmet / TransDigm / HEICO / Garmin stack)

The engine and moving wing parts of a normal passenger jet; planes get built faster than engines arrive, so new jets sit waiting.

Airbus and Boeing hold about 15,000 aircraft in backlog (over 10 years of output), and LEAP and GTF engine deliveries plus spare-engine demand are the pacing item; $15M is roughly one LEAP at list. The engine is paced by a few casting and forging houses: single-crystal turbine airfoils (Howmet, PCC, CPP, Doncasters), life-limited rotating parts from 30,000–60,000-ton presses (PCC Wyman-Gordon, Howmet, ATI, Otto Fuchs/Weber) and VIM/VAR superalloy melt. Actuation and avionics are sole-source LRUs whose aftermarket pricing funds TransDigm-style 50%+ EBITDA margins; FAA PMA (HEICO) is the legal wedge into that pricing.

Unit cost $15M, lead time 30 months. Built by GE Aerospace; Safran; RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Honeywell (Aerospace Technologies); Moog; Parker-Hannifin; Garmin. Bought by Airbus; Boeing; COMAC; Airlines; Lessors (AerCap, SMBC, Avolon). Headline chokepoint: Large closed-die & heavy open-die forgings (30,000–60,000-ton presses).

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative) | LOCKED | 130 | 20% | $35B | GE Aerospace; Safran; RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | FAA Part 33 type certificate; Part 21 production certificate; EASA CS-E; EAR 9A/9E controls | OEM pass-off test-cell data and borescope records | Spare-engine lease pools (lessors and OEM pools) and engine-hour agreements | 22 |
| Tier 1 | Nacelle & thrust reverser | ATTACKABLE (allied Tier-2) | 60 | 15% | $6.0B | Safran; RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Spirit AeroSystems (now Boeing) | FAA Part 25 at airframe level; AS9100; NADCAP composites | Ultrasonic C-scan of composite panels, CMM, AS9102 first-article inspection | Rotable exchange pools | 13 |
| Tier 1 | Primary & secondary flight-control actuation (ailerons, spoilers, flaps, slats) | ATTACKABLE (allied Tier-2) | 52 | 15% | $8.0B | Moog; Parker-Hannifin; RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Safran; Woodward | FAA Part 25 / TSO; DO-178C and DO-254 for electronics; AS9100; NADCAP | Acceptance test data per serial: leakage, frequency response, endurance | Rotable pools and power-by-the-hour contracts | 15 |
| Tier 1 | Flight deck avionics (displays, FMS, autopilot, radios, sensors) | ATTACKABLE (allied Tier-2) | 40 | 10% | $15B | Honeywell (Aerospace Technologies); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Thales; Garmin | FAA TSO (e.g. TSO-C113, C115), DO-178C DAL A, DO-254, DO-160 | DO-178C / DO-254 certification artifacts; DO-160 environmental test logs | Rotable LRU pools and power-by-the-hour contracts | 16 |
| Tier 2 | Life-limited rotating parts (discs, blisks, shafts) | LOCKED | 90 | 25% | $8.0B | Precision Castparts Corp.; Howmet Aerospace; ATI Inc.; Safran; GE Aerospace | FAA Part 33.70 life-limited-part rules; AS9100; NADCAP; OEM rotating-part source approval | UT and eddy-current of every disc; digital forging and machining record under process freeze | LLP exchange and used-serviceable-material pools | 18 |
| Tier 2 | High-pressure turbine module (single-crystal blades, nozzles, CMC shrouds) | LOCKED | 80 | 25% | $10B | GE Aerospace; Safran; Howmet Aerospace; Precision Castparts Corp. | FAA Part 33 / Part 21 production; AS9100; NADCAP | Blade CT, airflow and coating checks; module balance logs | OEM module exchange pools; MRO shop visits | 20 |
| Tier 2 | 3D-woven RTM carbon fan blades & fan case | ATTACKABLE (allied Tier-2) | 60 | 15% | $3.0B | Safran; Albany International | FAA Part 33 bird-strike and blade-out tests; AS9100; NADCAP composites | Ultrasonic C-scan, CT of the weave, moment-weight balancing | Blade exchange pools | 18 |
| Tier 2 | Fuel metering units, pumps & fuel nozzles | ATTACKABLE (allied Tier-2) | 52 | 15% | $4.0B | Woodward; Honeywell (Aerospace Technologies); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); GE Aerospace; Safran | FAA Part 33; AS9100; NADCAP | Flow-bench calibration per serial; spray-pattern imaging | Rotable pools and power-by-the-hour contracts | 17 |
| Tier 2 | Electro-hydraulic servovalves & servo-actuators | ATTACKABLE (US Tier-2) | 52 | 15% | $3.0B | Moog; Parker-Hannifin; Woodward; Safran | AS9100; NADCAP; OEM acceptance test procedure; DO-178C/254 for remote electronics | Acceptance data per serial: null bias, hysteresis, frequency response, particle cleanliness | Rotable exchange pool | 15 |
| Tier 2 | Sole-source proprietary components & FAA PMA alternatives (pumps, valves, ignition, sensors, latches, seals) | ATTACKABLE (US Tier-2) | 40 | 10% | $15B | TransDigm Group; HEICO; Parker-Hannifin; Honeywell (Aerospace Technologies); RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | FAA PMA (14 CFR 21 Subpart K) for HEICO-style parts; DER repairs; AS9100; NADCAP | Test-and-computation evidence, AS9102 first-article report, CMM and material verification per lot | Exchange pools; PMA parts run 30–50% cheaper and carry airline indemnities | 22 |
| Tier 2 | Certified avionics LRUs & sensors | ATTACKABLE (allied Tier-2) | 40 | 10% | $10B | Honeywell (Aerospace Technologies); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Thales; Garmin | FAA TSO; DO-178C; DO-254; DO-160 | DO-160 environmental logs; acceptance test per serial | Rotable pools | 16 |
| Tier 3 | Single-crystal & directionally-solidified superalloy airfoil castings | ATTACKABLE (allied Tier-2) | 90 | 25% | $12B | Howmet Aerospace; Precision Castparts Corp.; Consolidated Precision Products (CPP); Doncasters; Safran; Chromalloy | AS9100 + NADCAP (NDT, heat treat); OEM source approval (GE, Safran, Rolls-Royce, Siemens specs); FAA Part 21 production oversight for aero parts | Grain orientation by Laue X-ray, CT for core shift and wall thickness, FPI, chemistry per heat | Multi-year capacity reservations and buffer stock at the OEM | 22 |
| Tier 3 | Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) | LOCKED | 80 | 25% | $25B | Precision Castparts Corp.; Howmet Aerospace; ATI Inc.; Otto Fuchs (Weber Metals); Aubert & Duval; Japan Steel Works; Bharat Forge; Lehigh Heavy Forge | AS9100 + NADCAP; OEM rotating-part approval; NAVSEA Level I for naval; DFARS specialty-metal melt rules for defense | Ultrasonic C-scan and grain-flow macro-etch per forging; digital forge record (press tonnage, temperature, strain) per part | Long-term take-or-pay agreements and press-time reservation fees | 16 |
| Tier 3 | Engine main-shaft bearings (M50 / M50NiL) | ATTACKABLE (allied Tier-2) | 70 | 20% | $2.0B | Timken; Schaeffler; SKF; NSK; MinebeaMitsumi | FAA Part 33 (OEM part); AS9100; NADCAP; vacuum-melt bearing-steel specs | Ring hardness, X-ray-diffraction residual stress, dimensional and noise tests | Bearing exchange pools | 13 |
| Tier 3 | SiC fiber & ceramic matrix composites (CMC) | LOCKED | 60 | 30% | $1.5B | GE Aerospace; Safran; NGS Advanced Fibers; UBE | OEM materials specs; EAR controls; FAA Part 33 at engine level | Fiber tensile and diameter per spool; CT of CMC parts | None outside the OEM | 20 |
| Tier 3 | Nickel superalloy VIM/VAR/ESR melt & powder | LOCKED | 60 | 20% | $10B | Precision Castparts Corp.; ATI Inc.; Carpenter Technology; Haynes (Acerinox); VDM Metals (Acerinox); Aubert & Duval | AMS / OEM melt-practice approval (triple melt for rotating parts); DFARS 252.225-7009 US or qualifying-country melt for DoD | Heat chemistry, inclusion counts (EB button), billet ultrasonics, digital melt records | Alloy prepayment warehouse with nickel and cobalt hedges | 14 |
| Tier 3 | Ceramic cores & shell systems for investment casting | ATTACKABLE (allied Tier-2) | 40 | 30% | $1.5B | Precision Castparts Corp.; Howmet Aerospace; Morgan Advanced Materials; CoorsTek | OEM and casting-house qualification; AS9100 | CT dimensional scans, strength and leachability tests per lot | Safety-stock contracts | 15 |
| Tier 3 | Aerospace PAN precursor & high-modulus carbon fiber | ATTACKABLE (allied Tier-2) | 36 | 15% | $6.0B | Hexcel; Toray Industries; Mitsubishi Chemical; Teijin; Syensqo | AS9100D; prime material specs; qualified domestic PAN for some missile programs | Tensile and modulus lot certs, sizing chemistry, prepreg resin content | Multi-plant supply agreements; safety stock | 12 |
| Tier 3 | Thermal barrier & bond coatings (EB-PVD, APS, MCrAlY) | ATTACKABLE (US Tier-2) | 30 | 20% | $4.0B | Linde plc; Oerlikon Metco; Chromalloy; Howmet Aerospace; GE Aerospace | NADCAP coatings; OEM process approval | Eddy-current coating thickness, microstructure cross-sections per lot, bond-strength tests | Reserved coating-capacity contracts; rework allowances | 15 |
| Tier 0 | Titanium sponge (aerospace grade) | ATTACKABLE (allied Tier-2) | 40 | 20% | $6.0B | Precision Castparts Corp.; Toho Titanium; OSAKA Titanium; UKTMP; VSMPO-AVISMA | AMS / OEM specs; DFARS 252.225-7009 counts the melt of the titanium mill product (US or qualifying country) | Chemistry (O, Fe, N) per lot; chain of custody excluding Russian and Chinese sponge | Sponge prepayment stockpile; National Defense Stockpile | 8 |
| Tier 0 | NdFeB & SmCo rare-earth permanent magnets | ATTACKABLE (allied Tier-2) | 30 | 30% | $20B | MP Materials; Shin-Etsu Chemical; Proterial; TDK; Arnold Magnetic; JL Mag | DFARS 252.225-7052 (no CN, RU, NK or IR magnets; mine-to-magnet chain covered from 2027 under 10 USC 4872); OEM specs | BH-curve, coercivity and dimensional tests per lot; chain of custody back to oxide | Magnet inventory SPV; DoD price-floor offtake (MP Materials 2025 deal) as credit support | 14 |
| Tier 0 | Yttria-stabilized zirconia, fused silica & alumina powders | ATTACKABLE (allied Tier-2) | 20 | 10% | $1.0B | Tosoh; Saint-Gobain; Daiichi Kigenso | OEM powder specs | Particle-size distribution and purity per lot | Safety stock | 11 |
| Tier 0 | Rhenium | ATTACKABLE (allied Tier-2) | 12 | 15% | $200M | Molymet; Freeport-McMoRan; KGHM | OEM alloy chemistry specs | Assay per lot; scrap-revert traceability | Strategic stock and revert-recycling loops | 8 |
| Tier 0 | Class 1 nickel & cobalt (superalloy base) | ATTACKABLE (allied Tier-2) | 8 | 5% | $60B | Vale; Norilsk Nickel; Glencore; Sherritt; Sumitomo Metal Mining | ASTM / OEM chemistry; DFARS melt rules apply at the alloy stage | Assay certificates and chain-of-custody per lot | LME hedges inside the alloy SPV | 6 |

Bill of materials (part, then what it goes into):

- Single-crystal & directionally-solidified superalloy airfoil castings → High-pressure turbine module (single-crystal blades, nozzles, CMC shrouds): About 150 HPT airfoils per engine (severity 10/10)
- Thermal barrier & bond coatings (EB-PVD, APS, MCrAlY) → High-pressure turbine module (single-crystal blades, nozzles, CMC shrouds): EB-PVD on HPT blades and vanes (severity 6/10)
- Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) → Life-limited rotating parts (discs, blisks, shafts): Every life-limited part starts as a forging; take-or-pay press time (severity 9/10)
- Ceramic cores & shell systems for investment casting → Single-crystal & directionally-solidified superalloy airfoil castings: One core per airfoil; sets casting yield (severity 8/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Single-crystal & directionally-solidified superalloy airfoil castings: Master-alloy bar (severity 8/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Triple-melt billet for rotating parts (severity 8/10)
- Rhenium → Nickel superalloy VIM/VAR/ESR melt & powder: 3–6% rhenium in 2nd and 3rd generation single-crystal alloys (severity 6/10)
- Class 1 nickel & cobalt (superalloy base) → Nickel superalloy VIM/VAR/ESR melt & powder: About 60% nickel base plus cobalt (severity 4/10)
- Yttria-stabilized zirconia, fused silica & alumina powders → Ceramic cores & shell systems for investment casting: Silica and zircon core feedstock (severity 5/10)
- Yttria-stabilized zirconia, fused silica & alumina powders → Thermal barrier & bond coatings (EB-PVD, APS, MCrAlY): Yttria-stabilized zirconia top coat (severity 5/10)
- CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative) → Narrowbody jet engine & airframe actuation/avionics (CFM LEAP / Howmet / TransDigm / HEICO / Garmin stack): 2 per aircraft plus about 15% spares (severity 10/10)
- Nacelle & thrust reverser → Narrowbody jet engine & airframe actuation/avionics (CFM LEAP / Howmet / TransDigm / HEICO / Garmin stack): 1 per engine (severity 6/10)
- Primary & secondary flight-control actuation (ailerons, spoilers, flaps, slats) → Narrowbody jet engine & airframe actuation/avionics (CFM LEAP / Howmet / TransDigm / HEICO / Garmin stack): Shipset per aircraft (severity 6/10)
- Flight deck avionics (displays, FMS, autopilot, radios, sensors) → Narrowbody jet engine & airframe actuation/avionics (CFM LEAP / Howmet / TransDigm / HEICO / Garmin stack): Shipset per aircraft (severity 5/10)
- High-pressure turbine module (single-crystal blades, nozzles, CMC shrouds) → CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative): 1 HPT module per engine; frequent shop visits (severity 10/10)
- 3D-woven RTM carbon fan blades & fan case → CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative): 18 woven blades plus case per engine (severity 6/10)
- Life-limited rotating parts (discs, blisks, shafts) → CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative): Dozens of life-limited parts per engine (severity 9/10)
- Fuel metering units, pumps & fuel nozzles → CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative): Fuel metering unit, pumps and nozzles per engine (severity 6/10)
- Sole-source proprietary components & FAA PMA alternatives (pumps, valves, ignition, sensors, latches, seals) → CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative): Hundreds of sole-source part numbers; aftermarket at 3–5x OE price (severity 5/10)
- Sole-source proprietary components & FAA PMA alternatives (pumps, valves, ignition, sensors, latches, seals) → Primary & secondary flight-control actuation (ailerons, spoilers, flaps, slats): Seals, latches, sensors, valves (severity 5/10)
- Electro-hydraulic servovalves & servo-actuators → Primary & secondary flight-control actuation (ailerons, spoilers, flaps, slats): Dozens of servo-actuators per aircraft (severity 6/10)
- Certified avionics LRUs & sensors → Flight deck avionics (displays, FMS, autopilot, radios, sensors): Displays, FMS, radios, air-data sensors (severity 5/10)
- SiC fiber & ceramic matrix composites (CMC) → High-pressure turbine module (single-crystal blades, nozzles, CMC shrouds): CMC HPT shrouds (severity 7/10)
- Engine main-shaft bearings (M50 / M50NiL) → CFM LEAP-1A/1B turbofan (and Pratt & Whitney GTF alternative): About 5 main-shaft bearings per engine (severity 6/10)
- Titanium sponge (aerospace grade) → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Titanium fan and compressor disc forgings (severity 6/10)
- Titanium sponge (aerospace grade) → 3D-woven RTM carbon fan blades & fan case: Titanium leading edges (severity 5/10)
- NdFeB & SmCo rare-earth permanent magnets → Electro-hydraulic servovalves & servo-actuators: Torque motors and electro-mechanical actuators (severity 5/10)
- Aerospace PAN precursor & high-modulus carbon fiber → 3D-woven RTM carbon fan blades & fan case: IM7-class intermediate-modulus fiber for woven blades (severity 6/10)
- Aerospace PAN precursor & high-modulus carbon fiber → Nacelle & thrust reverser: Composite nacelle panels (severity 5/10)

### Mach 5+ hypersonic glide/cruise vehicle + affordable hypersonic testbed (Kratos / Karman / Ursa Major stack)

A missile that flies more than five times faster than sound, plus cheaper practice rockets used to test its parts.

Hypersonics are paced by test cadence, not software. Arc-jet and shock-tunnel slots at AEDC, NASA Ames and CUBRC are booked 12 to 18 months out, and the US flew only a few full-up tests a year before MACH-TB 2.0 ($1.45B, Kratos lead) began buying frequent cheap flights. Below that sit carbon-carbon densification furnace hours (months per nosetip), the SRM duopoly and its propellant mixers, and a single ammonium perchlorate plant. Winners are whoever owns test capacity and TPS throughput: Kratos (testbeds), Karman (TPS, shrouds, energetic separation), Ursa Major and Anduril (motors).

Unit cost $45M, lead time 30 months. Built by Lockheed Martin; RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Northrop Grumman; Kratos Defense & Security Solutions; Castelion. Bought by US Army RCCTO (LRHW Dark Eagle); US Navy SSP (CPS); US Air Force (HACM); Missile Defense Agency (Golden Dome, GPI); DoD TRMC / MACH-TB 2.0. Headline chokepoint: Hypersonic ground test: wind tunnels, shock tunnels & arc-jets.

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | Hypersonic glide body / cruise airframe (C-HGB, HACM class) | LOCKED | 130 | 30% | $4.0B | Lockheed Martin; RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Northrop Grumman; Leidos Dynetics | ITAR USML Cat IV; MTCR Category I; DoD special-access program security; CMMC L3 | Arc-jet coupon data, X-ray CT of TPS bond lines, flight telemetry correlation packet | None commercial; government self-insures; fixed-price production lots carry liquidated damages | 18 |
| Tier 1 | Two-stage solid booster stack (LRHW / CPS common booster) | LOCKED | 104 | 35% | $6.0B | Northrop Grumman; L3Harris Technologies (incl. Aerojet Rocketdyne); Anduril Industries; Ursa Major | ITAR USML Cat IV(d); MIL-STD-1316 / 1901 safety; DCMA surveillance | Static-fire lot acceptance, grain radiography, bondline ultrasonic | Government war-reserve stock; lot acceptance; no commercial cover for HD 1.1 production | 16 |
| Tier 1 | Seeker, guidance-navigation-control & mission avionics | LOCKED | 78 | 25% | $3.0B | L3Harris Technologies (incl. Aerojet Rocketdyne); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); BAE Systems; Mercury Systems; Honeywell (Aerospace Technologies) | ITAR USML Cat XI / XII; MIL-STD-810 / 461; NSA Type 1 crypto where fitted | Hardware-in-the-loop logs, thermal-vac and vibe test reports, MIL-STD-883 screening of parts | Spares pool at depot; warranty through prime contract | 15 |
| Tier 1 | Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes) | LOCKED | 52 | 50% | $1.5B | Kratos Defense & Security Solutions; Stratolaunch; Rocket Lab; Castelion; Leidos Dynetics | ITAR; range safety RCC 319; DoD TRMC test protocols; FAA Part 450 for suborbital | Instrumented flight data packet (heat flux, pressure, IMU) correlated to ground test | Reflight of spare payload slots; fixed-price per-flight task orders | 20 |
| Tier 2 | Solid rocket motors (booster, tactical, testbed) | LOCKED | 104 | 40% | $7.0B | Northrop Grumman; L3Harris Technologies (incl. Aerojet Rocketdyne); Anduril Industries; Ursa Major; X-Bow Systems; Nammo | ITAR USML Cat IV(d); DoD explosives safety DESR 6055.09; MIL-STD-1751 | CT of propellant grain voids, static-fire lot acceptance, bondline ultrasonic | Government-held war reserve; no commercial cover for production | 17 |
| Tier 2 | Hypersonic ground test: wind tunnels, shock tunnels & arc-jets | ATTACKABLE (US Tier-2) | 78 | 60% | $800M | AEDC Tunnel 9 & H2 arc heater (USAF); NASA Ames Arc Jet Complex (IHF/AHF); NASA Langley 8-ft HTT; CUBRC LENS I/II/XX; Purdue BAM6QT; Texas A&M BAM | Government facility scheduling (AEDC, NASA, TRMC); ITAR; test-article safety reviews | Calibrated heat-flux and pressure gauges, high-speed schlieren, certified test-condition packet | Duplicate model sets; slot-reservation fees | 12 |
| Tier 2 | Carbon-carbon / C-SiC nosetips, leading edges & aeroshells | LOCKED | 78 | 45% | $1.2B | Karman Space & Defense; Materials Sciences LLC; Fiber Materials Inc (Spirit Defense); Lockheed Martin; Carbon-Carbon Advanced Technologies | ITAR USML Cat IV(f); MTCR Cat II 2.A; NADCAP composites; AS9100D | Ultrasonic C-scan and CT density map per part, arc-jet witness coupons, AS9102 FAIR | Lot-level spares held at prime; fixed-price lot LDs | 16 |
| Tier 2 | Scramjet combustors & small expendable turbojets (GEK800/1500 class) | LOCKED | 65 | 35% | $1.0B | RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Northrop Grumman; Kratos Defense & Security Solutions; GE Aerospace; Hermeus | ITAR USML Cat XIX / IV; AS9100D; NADCAP heat treat & welding | Direct-connect combustor test logs, hot-section CT, engine acceptance run data | Spare engine pool per program; OEM warranty | 15 |
| Tier 2 | Energetic separation systems, pyro initiators & flight-termination ordnance | ATTACKABLE (US Tier-2) | 60 | 30% | $900M | Karman Space & Defense; Chemring Group; Ensign-Bickford Aerospace & Defense | ITAR USML Cat IV; MIL-DTL-23659 initiators; MIL-STD-1576; ATF explosives licence | Lot sample firing, X-ray of initiators, all-fire / no-fire Bruceton data | Lot acceptance plus shelf-life surveillance | 16 |
| Tier 2 | High-temperature fin control actuators (EMA) | ATTACKABLE (US Tier-2) | 52 | 25% | $700M | Moog; Curtiss-Wright; Woodward; Ducommun | ITAR USML Cat IV(h); AS9100D; MIL-STD-810 | Load-stroke-temperature test logs, CMM of housings, AS9102 FAIR | Spare actuator pool at prime; warranty flow-down | 14 |
| Tier 2 | Flight test ranges & instrumentation (PMRF, Point Mugu, White Sands, Wallops, Reagan Test Site) | LOCKED | 52 | 50% | $600M | US Navy PMRF; NAWC Point Mugu; White Sands Missile Range; NASA Wallops; Reagan Test Site (Kwajalein); Rocket Lab | Range safety RCC 319; DoD airspace; ITAR | Range telemetry, radar and optical track data products | Backup range windows; none commercial |  |
| Tier 2 | Thermal shrouds, payload fairings, interstages & composite missile structures | ATTACKABLE (US Tier-2) | 52 | 30% | $2.0B | Karman Space & Defense; Seemann Composites; Spirit AeroSystems Defense; Northrop Grumman; Rock West Composites | AS9100D; NADCAP composites & NDT; ITAR registration (DDTC); DFARS 252.204-7012 / CMMC L2 | Automated AS9102 FAIR, laser-tracker CMM, ultrasonic and thermography NDT logs, autoclave cure records | Pooled spare shrouds per lot; prime flow-down warranty wrapped by aerospace product-liability cover | 13 |
| Tier 2 | Storable / LOX-kerosene liquid engines for testbeds (Draper, Hadley class) | LOCKED | 40 | 40% | $400M | Ursa Major; Rocket Lab; Agile Space Industries | ITAR USML Cat IV(h); AS9100D; acceptance hot-fire | Acceptance hot-fire data, AM part CT, turbopump balance logs | Spare engines per flight lot | 14 |
| Tier 3 | Large vertical propellant mixers & motor casting pits | LOCKED | 104 | 55% | $500M | Northrop Grumman; L3Harris Technologies (incl. Aerojet Rocketdyne); Anduril Industries; Baker Perkins; Charles Ross & Son | DDESB explosives siting; ITAR; OSHA PSM 1910.119 | Mix-batch rheology and cure logs, grain CT | None; capacity reservation by government facilitization funds |  |
| Tier 3 | Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) | LOCKED | 80 | 25% | $25B | Precision Castparts Corp.; Howmet Aerospace; ATI Inc.; Otto Fuchs (Weber Metals); Aubert & Duval; Japan Steel Works; Bharat Forge; Lehigh Heavy Forge | AS9100 + NADCAP; OEM rotating-part approval; NAVSEA Level I for naval; DFARS specialty-metal melt rules for defense | Ultrasonic C-scan and grain-flow macro-etch per forging; digital forge record (press tonnage, temperature, strain) per part | Long-term take-or-pay agreements and press-time reservation fees | 16 |
| Tier 3 | IR focal-plane arrays (HgCdTe / SLS) & tactical cryocoolers | LOCKED | 78 | 35% | $1.5B | Teledyne Technologies (incl. Teledyne FLIR, e2v); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Leonardo DRS; L3Harris Technologies (incl. Aerojet Rocketdyne); Lockheed Martin | ITAR USML Cat XII; DMEA trusted; MIL-STD-883 | Pixel operability maps, NETD test, cryocooler life test | Spare focal planes per tranche | 17 |
| Tier 3 | Nickel superalloy VIM/VAR/ESR melt & powder | LOCKED | 60 | 20% | $10B | Precision Castparts Corp.; ATI Inc.; Carpenter Technology; Haynes (Acerinox); VDM Metals (Acerinox); Aubert & Duval | AMS / OEM melt-practice approval (triple melt for rotating parts); DFARS 252.225-7009 US or qualifying-country melt for DoD | Heat chemistry, inclusion counts (EB button), billet ultrasonics, digital melt records | Alloy prepayment warehouse with nickel and cobalt hedges | 14 |
| Tier 3 | Forged / flow-formed steel & filament-wound motor cases, graphite nozzle throats | ATTACKABLE (US Tier-2) | 60 | 35% | $800M | ATI Inc.; Scot Forge; Northrop Grumman; Spincraft | DFARS 252.225-7009 specialty metals (domestic melt); AS9100D; NADCAP heat treat & NDT | Hydroburst proof test, UT and MPI NDT, heat-treat charts, melt certs | Pooled spare cases; forge slot prepayments | 13 |
| Tier 3 | Radiation-hardened & rad-tolerant FPGAs / processors | LOCKED | 52 | 35% | $1.5B | Microchip Technology; AMD (Xilinx space-grade); BAE Systems; Renesas (Intersil); Frontgrade Technologies; SkyWater (trusted foundry) | QML-V / QML-Q (MIL-PRF-38535); DMEA Trusted Foundry; EAR 9A515 / ITAR | Total-dose and heavy-ion lot test (TAMU, LBNL cyclotrons), burn-in, destructive physical analysis | Lifetime buys and bonded inventory; no commercial insurance | 18 |
| Tier 3 | Sapphire / spinel / ALON IR domes & seeker windows | ATTACKABLE (US Tier-2) | 52 | 30% | $500M | Teledyne Technologies (incl. Teledyne FLIR, e2v); Coherent; Surmet (ALON); Saint-Gobain Crystals; RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | ITAR USML Cat XII; MIL-PRF-13830 optics; AS9100D | Interferometry, transmission spectra, thermal-shock test per lot | Spare domes per lot | 14 |
| Tier 3 | Carbon-carbon CVI densification & graphitization furnace capacity | ATTACKABLE (US Tier-2) | 40 | 50% | $600M | Fiber Materials Inc (Spirit Defense); Karman Space & Defense; SGL Carbon; Safran; Honeywell (Aerospace Technologies); RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | NADCAP composites; ITAR registration; prime process qualification | Bulk density and open porosity per cycle, CT scan, furnace thermocouple and gas-flow logs tied to serials | Furnace-hour reservation contracts; pre-densified spare preforms | 14 |
| Tier 3 | Aerospace PAN precursor & high-modulus carbon fiber | ATTACKABLE (allied Tier-2) | 36 | 15% | $6.0B | Hexcel; Toray Industries; Mitsubishi Chemical; Teijin; Syensqo | AS9100D; prime material specs; qualified domestic PAN for some missile programs | Tensile and modulus lot certs, sizing chemistry, prepreg resin content | Multi-plant supply agreements; safety stock | 12 |
| Tier 3 | Ultra-high-temperature ceramics (HfC, ZrB2) & C/SiC CMC coatings | ATTACKABLE (US Tier-2) | 36 | 45% | $400M | Ultramet; Exothermics; Plasma Processes; Applied Research Associates; GE Aerospace | NADCAP coatings; ITAR USML Cat IV / MTCR | Arc-jet coupon recession data, coating thickness by eddy current, SEM cross-sections | Coupon libraries; second-source coater | 15 |
| Tier 3 | 3D-woven & needled carbon preforms | ATTACKABLE (US Tier-2) | 30 | 40% | $300M | Bally Ribbon Mills; T.E.A.M. Inc; Albany Engineered Composites; Textron | AS9100D; ITAR registration; prime material specification | Fibre volume fraction, weave CT, dimensional scan | Second-source weave mill; preform buffer stock | 13 |
| Tier 0 | RDX / HMX / nitrocellulose energetics | LOCKED | 78 | 40% | $1.2B | BAE Systems; Eurenco; Nammo; Chemring Group | Army GOCO single source (Holston AAP, Radford AAP); ITAR; DESR 6055.09 | Purity, particle-size and stability tests per lot | War reserve; Army facilitization funds |  |
| Tier 0 | Ammonium perchlorate (AP) oxidizer | LOCKED | 52 | 25% | $300M | American Pacific Corp (AMPAC, NewMarket subsidiary) | Sole DoD-qualified US AP plant (Cedar City, UT); ITAR; DPA Title III support | Particle-size distribution and purity certs per lot | Government-funded buffer stock; no commercial cover | 12 |
| Tier 0 | Titanium sponge (aerospace grade) | ATTACKABLE (allied Tier-2) | 40 | 20% | $6.0B | Precision Castparts Corp.; Toho Titanium; OSAKA Titanium; UKTMP; VSMPO-AVISMA | AMS / OEM specs; DFARS 252.225-7009 counts the melt of the titanium mill product (US or qualifying country) | Chemistry (O, Fe, N) per lot; chain of custody excluding Russian and Chinese sponge | Sponge prepayment stockpile; National Defense Stockpile | 8 |
| Tier 0 | HTPB binder & IPDI curative | ATTACKABLE (allied Tier-2) | 40 | 30% | $100M | Cray Valley (TotalEnergies); Evonik (IPDI) | Propellant-grade specification qualification by motor primes | Hydroxyl number, viscosity and moisture certs per lot | Strategic stockpile; dual-source qualification | 10 |
| Tier 0 | Hafnium (by-product of nuclear-grade zirconium refining) | ATTACKABLE (allied Tier-2) | 40 | 30% | $100M | Framatome; ATI Inc.; Westinghouse; CNNC (China) | Reactor-grade Zr/Hf separation; SEMI purity specs for HfCl4 precursors | ICP-MS purity certs, Zr content per lot | Supplier stockpiles; long-term offtake |  |
| Tier 0 | NdFeB & SmCo rare-earth permanent magnets | ATTACKABLE (allied Tier-2) | 30 | 30% | $20B | MP Materials; Shin-Etsu Chemical; Proterial; TDK; Arnold Magnetic; JL Mag | DFARS 252.225-7052 (no CN, RU, NK or IR magnets; mine-to-magnet chain covered from 2027 under 10 USC 4872); OEM specs | BH-curve, coercivity and dimensional tests per lot; chain of custody back to oxide | Magnet inventory SPV; DoD price-floor offtake (MP Materials 2025 deal) as credit support | 14 |
| Tier 0 | Gallium & indium (III-V epitaxy feedstock) | ATTACKABLE (allied Tier-2) | 26 | 30% | $500M | China primary producers; Rio Tinto (Quebec); Metlen (Greece) | 6N–7N purity specs | GDMS purity certs per lot | Stockpile; recycled gallium |  |
| Tier 0 | Rhenium | ATTACKABLE (allied Tier-2) | 12 | 15% | $200M | Molymet; Freeport-McMoRan; KGHM | OEM alloy chemistry specs | Assay per lot; scrap-revert traceability | Strategic stock and revert-recycling loops | 8 |
| Tier 0 | Class 1 nickel & cobalt (superalloy base) | ATTACKABLE (allied Tier-2) | 8 | 5% | $60B | Vale; Norilsk Nickel; Glencore; Sherritt; Sumitomo Metal Mining | ASTM / OEM chemistry; DFARS melt rules apply at the alloy stage | Assay certificates and chain-of-custody per lot | LME hedges inside the alloy SPV | 6 |

Bill of materials (part, then what it goes into):

- Nickel superalloy VIM/VAR/ESR melt & powder → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Triple-melt billet for rotating parts (severity 8/10)
- Rhenium → Nickel superalloy VIM/VAR/ESR melt & powder: 3–6% rhenium in 2nd and 3rd generation single-crystal alloys (severity 6/10)
- Class 1 nickel & cobalt (superalloy base) → Nickel superalloy VIM/VAR/ESR melt & powder: About 60% nickel base plus cobalt (severity 4/10)
- Titanium sponge (aerospace grade) → Large closed-die & heavy open-die forgings (30,000–60,000-ton presses): Titanium fan and compressor disc forgings (severity 6/10)
- Hypersonic glide body / cruise airframe (C-HGB, HACM class) → Mach 5+ hypersonic glide/cruise vehicle + affordable hypersonic testbed (Kratos / Karman / Ursa Major stack): Integrated by prime; cost-plus EMD then fixed-price lots (severity 8/10)
- Two-stage solid booster stack (LRHW / CPS common booster) → Mach 5+ hypersonic glide/cruise vehicle + affordable hypersonic testbed (Kratos / Karman / Ursa Major stack): Integrated by prime; cost-plus EMD then fixed-price lots (severity 8/10)
- Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes) → Mach 5+ hypersonic glide/cruise vehicle + affordable hypersonic testbed (Kratos / Karman / Ursa Major stack): Integrated by prime; cost-plus EMD then fixed-price lots (severity 8/10)
- Seeker, guidance-navigation-control & mission avionics → Mach 5+ hypersonic glide/cruise vehicle + affordable hypersonic testbed (Kratos / Karman / Ursa Major stack): Integrated by prime; cost-plus EMD then fixed-price lots (severity 8/10)
- Carbon-carbon / C-SiC nosetips, leading edges & aeroshells → Hypersonic glide body / cruise airframe (C-HGB, HACM class): 1 nosetip + leading-edge set per body; 12–18 mo lead (severity 9/10)
- Carbon-carbon / C-SiC nosetips, leading edges & aeroshells → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Test-article TPS per flight; 9–12 mo (severity 7/10)
- Thermal shrouds, payload fairings, interstages & composite missile structures → Two-stage solid booster stack (LRHW / CPS common booster): Shroud, interstage and fairing set per round (severity 7/10)
- Thermal shrouds, payload fairings, interstages & composite missile structures → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Fairing and payload shroud per flight (severity 6/10)
- Solid rocket motors (booster, tactical, testbed) → Two-stage solid booster stack (LRHW / CPS common booster): Two stages per booster; 24 mo lead (severity 9/10)
- Solid rocket motors (booster, tactical, testbed) → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Surplus or new small motors per flight (severity 8/10)
- Scramjet combustors & small expendable turbojets (GEK800/1500 class) → Hypersonic glide body / cruise airframe (C-HGB, HACM class): Scramjet or turbojet per cruise round (severity 8/10)
- Scramjet combustors & small expendable turbojets (GEK800/1500 class) → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): GEK turbojets for low-cost flyers (severity 6/10)
- Storable / LOX-kerosene liquid engines for testbeds (Draper, Hadley class) → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Engine per testbed flight; reusable on some (severity 6/10)
- Energetic separation systems, pyro initiators & flight-termination ordnance → Two-stage solid booster stack (LRHW / CPS common booster): Separation and FTS ordnance per stage (severity 7/10)
- Energetic separation systems, pyro initiators & flight-termination ordnance → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Separation and FTS per flight (severity 6/10)
- Hypersonic ground test: wind tunnels, shock tunnels & arc-jets → Hypersonic glide body / cruise airframe (C-HGB, HACM class): Arc-jet and tunnel qualification; 12–18 mo queue (severity 10/10)
- Hypersonic ground test: wind tunnels, shock tunnels & arc-jets → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Pre-flight ground test of payloads (severity 8/10)
- Flight test ranges & instrumentation (PMRF, Point Mugu, White Sands, Wallops, Reagan Test Site) → Affordable hypersonic flight testbeds (MACH-TB 2.0, Talon-A, HASTE, Erinyes): Range windows booked 12 mo ahead (severity 8/10)
- Flight test ranges & instrumentation (PMRF, Point Mugu, White Sands, Wallops, Reagan Test Site) → Hypersonic glide body / cruise airframe (C-HGB, HACM class): Flight test campaigns (severity 8/10)
- High-temperature fin control actuators (EMA) → Hypersonic glide body / cruise airframe (C-HGB, HACM class): 4 fin actuators per vehicle (severity 6/10)
- Carbon-carbon CVI densification & graphitization furnace capacity → Carbon-carbon / C-SiC nosetips, leading edges & aeroshells: 3–6 CVI cycles per part, weeks each (severity 9/10)
- 3D-woven & needled carbon preforms → Carbon-carbon CVI densification & graphitization furnace capacity: Preform per nosetip or leading edge (severity 7/10)
- Ultra-high-temperature ceramics (HfC, ZrB2) & C/SiC CMC coatings → Carbon-carbon / C-SiC nosetips, leading edges & aeroshells: Coating on leading edges (severity 7/10)
- Ultra-high-temperature ceramics (HfC, ZrB2) & C/SiC CMC coatings → Scramjet combustors & small expendable turbojets (GEK800/1500 class): Combustor liners (severity 6/10)
- Large vertical propellant mixers & motor casting pits → Solid rocket motors (booster, tactical, testbed): Batch mixing and casting per motor (severity 9/10)
- Forged / flow-formed steel & filament-wound motor cases, graphite nozzle throats → Solid rocket motors (booster, tactical, testbed): Case and nozzle throat per motor (severity 7/10)
- Sapphire / spinel / ALON IR domes & seeker windows → Seeker, guidance-navigation-control & mission avionics: Dome per seeker (severity 6/10)
- Radiation-hardened & rad-tolerant FPGAs / processors → Seeker, guidance-navigation-control & mission avionics: 2–6 devices per avionics set (severity 7/10)
- IR focal-plane arrays (HgCdTe / SLS) & tactical cryocoolers → Seeker, guidance-navigation-control & mission avionics: IR focal plane per seeker (severity 7/10)
- Aerospace PAN precursor & high-modulus carbon fiber → Thermal shrouds, payload fairings, interstages & composite missile structures: Prepreg and fibre (severity 5/10)
- Aerospace PAN precursor & high-modulus carbon fiber → 3D-woven & needled carbon preforms: PAN or rayon-based fibre for weaving (severity 6/10)
- Ammonium perchlorate (AP) oxidizer → Solid rocket motors (booster, tactical, testbed): ~70% of propellant mass; sole US plant (severity 9/10)
- HTPB binder & IPDI curative → Solid rocket motors (booster, tactical, testbed): ~12% of propellant mass (severity 6/10)
- RDX / HMX / nitrocellulose energetics → Solid rocket motors (booster, tactical, testbed): HMX in high-energy propellants (severity 7/10)
- RDX / HMX / nitrocellulose energetics → Energetic separation systems, pyro initiators & flight-termination ordnance: RDX / HMX in initiators and linear charges (severity 7/10)
- Hafnium (by-product of nuclear-grade zirconium refining) → Ultra-high-temperature ceramics (HfC, ZrB2) & C/SiC CMC coatings: HfC / HfB2 ceramics (severity 5/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → Scramjet combustors & small expendable turbojets (GEK800/1500 class): Hot-section superalloys (severity 6/10)
- NdFeB & SmCo rare-earth permanent magnets → High-temperature fin control actuators (EMA): NdFeB / SmCo motor magnets (severity 7/10)
- Large closed-die & heavy open-die forgings (30,000–60,000-ton presses) → Forged / flow-formed steel & filament-wound motor cases, graphite nozzle throats: Forged case rings and domes (severity 6/10)
- Titanium sponge (aerospace grade) → Thermal shrouds, payload fairings, interstages & composite missile structures: Ti fittings and hot structures (severity 5/10)

### Medium-lift reusable rocket & LEO missile-warning / tracking satellite (Rocket Lab / SDA stack)

A rocket that lands and flies again, carrying satellites that watch for missile launches from space.

SDA buys hundreds of small LEO satellites on firm fixed-price tranches, so the bus primes carry schedule risk while Tier-3 parts set the pace. Optical laser terminals delayed Tranche 1, multi-junction solar cells come from essentially three makers (SolAero/Rocket Lab, Spectrolab/Boeing, AZUR/5N Plus) that all need germanium China restricted in Dec 2024, and QML-V rad-hard FPGAs need cyclotron time. Launch outside SpaceX remains thin until Neutron and New Glenn fly at rate. Vertical integrators (Rocket Lab, SpaceX, York) win because they own wheels, cells, structures and launch.

Unit cost $100M, lead time 30 months. Built by Rocket Lab; SpaceX; York Space Systems; Lockheed Martin; L3Harris Technologies (incl. Aerojet Rocketdyne); Northrop Grumman; Boeing. Bought by Space Development Agency (PWSA Tranche 2/3); US Space Force SSC (NSSL, SB-AMTI); Missile Defense Agency (Golden Dome tracking); NRO; Commercial constellations (Starlink, Amazon Leo). Headline chokepoint: III-V multi-junction space solar cells (GaInP / GaAs / Ge).

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | Missile warning / tracking OPIR payload (wide- and medium-field-of-view) | LOCKED | 104 | 35% | $6.0B | L3Harris Technologies (incl. Aerojet Rocketdyne); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Northrop Grumman; BAE Systems | ITAR USML Cat XV / XII; classified programs; MIL-STD-1540 | Radiometric calibration, thermal-vac focal-plane test, pointing knowledge test | Spare payloads per tranche | 18 |
| Tier 1 | Reusable medium-lift launch vehicle (Neutron, Falcon 9, New Glenn, Vulcan) | LOCKED | 78 | 30% | $22B | SpaceX; Rocket Lab; Blue Origin; United Launch Alliance; Firefly Aerospace | ITAR USML Cat IV / XV; FAA 14 CFR Part 450; USSF NSSL Phase 3 certification | Flight data review, stage recovery inspection, NSSL certification packet | Launch and third-party liability insurance; reflight guarantees | 25 |
| Tier 1 | LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites | LOCKED | 78 | 30% | $18B | Rocket Lab; York Space Systems; Lockheed Martin; Northrop Grumman; L3Harris Technologies (incl. Aerojet Rocketdyne); Boeing | ITAR USML Cat XV; CMMC L2; SDA PWSA interface specs; GSFC-STD-7000 (GEVS) | Thermal-vac, vibe and EMC test reports; GEVS compliance matrix | In-orbit insurance for commercial; SDA self-insures with spare satellites | 18 |
| Tier 1 | Ground segment: stations, mission ops & crypto | ATTACKABLE (US Tier-2) | 52 | 15% | $10B | L3Harris Technologies (incl. Aerojet Rocketdyne); Kongsberg Gruppen; Lockheed Martin; SAIC; Parsons | ITAR / EAR; NSA Type 1 crypto; RMF authority-to-operate; FCC / ITU licensing | Cyber accreditation evidence, link-budget test, antenna pattern measurements | Redundant sites; service-level credits | 14 |
| Tier 2 | 3D-printed copper regen thrust chambers & turbopumps | LOCKED | 52 | 40% | $2.0B | SpaceX; Rocket Lab; Blue Origin; Ursa Major; Velo3D; Sintavia | ITAR USML Cat IV(h); AS9100D; NADCAP additive, HIP & heat treat | CT of cooling channels, proof and flow test, turbopump balance and spin logs | Spare engines per vehicle | 18 |
| Tier 2 | Reaction wheels, star trackers & cryocoolers | ATTACKABLE (allied Tier-2) | 52 | 35% | $1.2B | Rocket Lab; Honeywell (Aerospace Technologies); BAE Systems; ArianeGroup; Airbus; Redwire; Bradford Space; Northrop Grumman | GEVS / MIL-STD-1540 qualification; ITAR (some) / EAR 9A515 | Jitter and torque test, life-test logs, star-catalogue accuracy | Spares on the shelf; flight-heritage swaps | 15 |
| Tier 2 | Carbon-composite cryogenic tanks & stage structures (AFP + autoclave / OOA) | ATTACKABLE (US Tier-2) | 52 | 35% | $1.5B | Rocket Lab; SpaceX; Electroimpact (AFP cells); ASC Process Systems (autoclaves); Infinite Composites | AS9100D; NADCAP composites & NDT; ITAR registration; NASA-STD-5019 fracture control | Proof-pressure and cryo-cycle test, ultrasonic C-scan, laser-tracker geometry | Spare tank sets; supplier performance bonds | 14 |
| Tier 2 | Optical inter-satellite link (OISL) laser terminals | ATTACKABLE (allied Tier-2) | 52 | 45% | $800M | Mynaric; Airbus; CACI; SpaceX; General Atomics (GA-ASI, GA-EMS); Skyloom | SDA Optical Communication Terminal standard interop test; ITAR / EAR; GEVS | Link acquisition and BER test, pointing jitter, thermal-vac | Spare terminals per tranche; vendor dual-sourcing | 15 |
| Tier 2 | Solar array wings & space battery packs | ATTACKABLE (US Tier-2) | 52 | 30% | $1.5B | Rocket Lab; Redwire; Boeing; EnerSys (ABSL); Saft | AIAA S-111 / S-112; GEVS; NDAA FY24 §154 battery sourcing | Flash test I-V curves, electroluminescence imaging, pack cycle test | Spare wings; cell lot reserves | 14 |
| Tier 2 | Hall-effect thrusters & power processing units | ATTACKABLE (allied Tier-2) | 40 | 30% | $600M | L3Harris Technologies (incl. Aerojet Rocketdyne); Safran; Busek; SpaceX; Exotrail | Vacuum-chamber life and qualification test; EAR 9A515; ITAR for some | Thrust stand data, plume and erosion life test | Spare thrusters; xenon or krypton reserve | 14 |
| Tier 2 | Launch-pad propellant & pressurant infrastructure (LOX, LNG/methane, LN2, helium) | ATTACKABLE (US Tier-2) | 40 | 25% | $1.0B | Linde plc; Air Liquide; Air Products and Chemicals; Chart Industries | ASME B31.3 / Section VIII; NFPA 55 / 59A; range safety | Hydro and pneumatic test records, weld radiography, cleanliness certs | Redundant tank trailers; supply contracts with take-or-pay | 12 |
| Tier 2 | Satellite wire harnesses, panels & secondary structures (build-to-print) | ATTACKABLE (US Tier-2) | 30 | 35% | $1.0B | Rocket Lab; Beyond Gravity (RUAG); Sierra Space; Ascent Aerospace | IPC/WHMA-A-620 Class 3 / NASA-STD-8739.4; AS9100D; ITAR registration; CMMC L2 | Automated continuity and hi-pot logs, AS9102 FAIR, panel flatness CMM | Pooled spare harness kits; prime warranty wrap | 12 |
| Tier 3 | IR focal-plane arrays (HgCdTe / SLS) & tactical cryocoolers | LOCKED | 78 | 35% | $1.5B | Teledyne Technologies (incl. Teledyne FLIR, e2v); RTX (Raytheon, Pratt & Whitney, Collins Aerospace); Leonardo DRS; L3Harris Technologies (incl. Aerojet Rocketdyne); Lockheed Martin | ITAR USML Cat XII; DMEA trusted; MIL-STD-883 | Pixel operability maps, NETD test, cryocooler life test | Spare focal planes per tranche | 17 |
| Tier 3 | Nickel superalloy VIM/VAR/ESR melt & powder | LOCKED | 60 | 20% | $10B | Precision Castparts Corp.; ATI Inc.; Carpenter Technology; Haynes (Acerinox); VDM Metals (Acerinox); Aubert & Duval | AMS / OEM melt-practice approval (triple melt for rotating parts); DFARS 252.225-7009 US or qualifying-country melt for DoD | Heat chemistry, inclusion counts (EB button), billet ultrasonics, digital melt records | Alloy prepayment warehouse with nickel and cobalt hedges | 14 |
| Tier 3 | III-V multi-junction space solar cells (GaInP / GaAs / Ge) | ATTACKABLE (allied Tier-2) | 52 | 40% | $800M | Rocket Lab; Boeing; 5N Plus (incl. AZUR SPACE); CESI; Sharp | AIAA S-111 / ECSS-E-ST-20-08; EAR | Lot qualification (radiation, thermal cycling), per-cell flash test | Cell banks; long-term supply agreements | 16 |
| Tier 3 | Radiation-hardened & rad-tolerant FPGAs / processors | LOCKED | 52 | 35% | $1.5B | Microchip Technology; AMD (Xilinx space-grade); BAE Systems; Renesas (Intersil); Frontgrade Technologies; SkyWater (trusted foundry) | QML-V / QML-Q (MIL-PRF-38535); DMEA Trusted Foundry; EAR 9A515 / ITAR | Total-dose and heavy-ion lot test (TAMU, LBNL cyclotrons), burn-in, destructive physical analysis | Lifetime buys and bonded inventory; no commercial insurance | 18 |
| Tier 3 | Space-qualified lithium-ion cells | ATTACKABLE (allied Tier-2) | 40 | 30% | $300M | EnerSys (ABSL); Saft; EaglePicher; GS Yuasa | AIAA S-155 qualification; NDAA FY24 §154 Chinese battery ban (from Oct 2027) | Cell matching, cycle life and abuse test | Cell lot reserves | 12 |
| Tier 3 | Precision space bearings & lubricants for reaction wheels and CMGs | ATTACKABLE (allied Tier-2) | 40 | 25% | $200M | Timken Aerospace; Schaeffler; MinebeaMitsumi; SKF | Space bearing specs; ASTM E595 outgassing | Torque noise and run-in logs | Matched spare sets | 13 |
| Tier 3 | Space-qualified lasers, fibre amplifiers & fast-steering mirrors | ATTACKABLE (allied Tier-2) | 40 | 35% | $400M | Coherent; Lumentum; NKT Photonics | Telcordia GR-468 with radiation screening; EAR | Radiation and life test, wavelength stability logs | Screened component banks | 14 |
| Tier 3 | Aerospace PAN precursor & high-modulus carbon fiber | ATTACKABLE (allied Tier-2) | 36 | 15% | $6.0B | Hexcel; Toray Industries; Mitsubishi Chemical; Teijin; Syensqo | AS9100D; prime material specs; qualified domestic PAN for some missile programs | Tensile and modulus lot certs, sizing chemistry, prepreg resin content | Multi-plant supply agreements; safety stock | 12 |
| Tier 3 | GRCop copper-alloy powder & large-format metal 3D printing | ATTACKABLE (US Tier-2) | 26 | 30% | $300M | Linde plc; Carpenter Technology; Elementum 3D; Velo3D; Sintavia | NASA-STD-6030 additive; AS9100D; NADCAP | Powder chemistry and PSD certs, build-plate witness coupons, CT | Second-source powder; printer-hour contracts | 13 |
| Tier 0 | Germanium wafers (space-solar substrate) | ATTACKABLE (allied Tier-2) | 52 | 40% | $150M | Umicore; 5N Plus (incl. AZUR SPACE); AXT (China fabs) | Space-grade Ge wafer specs (dislocation density, 4–6 inch) | Etch-pit density and resistivity maps per wafer | Strategic stock; recycling of kerf and scrap | 10 |
| Tier 0 | NdFeB & SmCo rare-earth permanent magnets | ATTACKABLE (allied Tier-2) | 30 | 30% | $20B | MP Materials; Shin-Etsu Chemical; Proterial; TDK; Arnold Magnetic; JL Mag | DFARS 252.225-7052 (no CN, RU, NK or IR magnets; mine-to-magnet chain covered from 2027 under 10 USC 4872); OEM specs | BH-curve, coercivity and dimensional tests per lot; chain of custody back to oxide | Magnet inventory SPV; DoD price-floor offtake (MP Materials 2025 deal) as credit support | 14 |
| Tier 0 | Beryllium & beryllium-copper | ATTACKABLE (US Tier-2) | 30 | 20% | $400M | Materion | DoD strategic material (DPA Title III history); OSHA beryllium standard | Alloy temper and conductivity certs | Defense stockpile | 14 |
| Tier 0 | Neon, xenon & krypton | ATTACKABLE (allied Tier-2) | 26 | 20% | $1.5B | Linde plc; Air Liquide; Air Products and Chemicals; Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson); Cryoin / Ingas (Ukraine); Iceblick | SEMI C3 gas purity; 5N–6N grades | GC-MS purity certs per cylinder | Multi-source contracts; recycling at fabs | 12 |
| Tier 0 | Gallium & indium (III-V epitaxy feedstock) | ATTACKABLE (allied Tier-2) | 26 | 30% | $500M | China primary producers; Rio Tinto (Quebec); Metlen (Greece) | 6N–7N purity specs | GDMS purity certs per lot | Stockpile; recycled gallium |  |
| Tier 0 | Helium | ATTACKABLE (allied Tier-2) | 12 | 10% | $4.0B | Air Products and Chemicals; Linde plc; Air Liquide; QatarEnergy; ExxonMobil LaBarge; Gazprom Amur; Messer | Grade 5 / 6 helium; SEMI C3 | Purity certs per ISO container | Long-term contracts; on-site recovery | 12 |
| Tier 0 | Rhenium | ATTACKABLE (allied Tier-2) | 12 | 15% | $200M | Molymet; Freeport-McMoRan; KGHM | OEM alloy chemistry specs | Assay per lot; scrap-revert traceability | Strategic stock and revert-recycling loops | 8 |
| Tier 0 | Class 1 nickel & cobalt (superalloy base) | ATTACKABLE (allied Tier-2) | 8 | 5% | $60B | Vale; Norilsk Nickel; Glencore; Sherritt; Sumitomo Metal Mining | ASTM / OEM chemistry; DFARS melt rules apply at the alloy stage | Assay certificates and chain-of-custody per lot | LME hedges inside the alloy SPV | 6 |
| Tier 0 | Refined copper cathode (Grade A) | ATTACKABLE (allied Tier-2) | 8 | 5% | $280B | Freeport-McMoRan; Codelco; Southern Copper; Aurubis; BHP | LME Grade A / ASTM B115 | Assay certificate per lot (LME Grade A) | LME futures hedge inside the inventory SPV | 6 |

Bill of materials (part, then what it goes into):

- Rhenium → Nickel superalloy VIM/VAR/ESR melt & powder: 3–6% rhenium in 2nd and 3rd generation single-crystal alloys (severity 6/10)
- Class 1 nickel & cobalt (superalloy base) → Nickel superalloy VIM/VAR/ESR melt & powder: About 60% nickel base plus cobalt (severity 4/10)
- Reusable medium-lift launch vehicle (Neutron, Falcon 9, New Glenn, Vulcan) → Medium-lift reusable rocket & LEO missile-warning / tracking satellite (Rocket Lab / SDA stack): Fixed-price SDA tranches and NSSL task orders (severity 8/10)
- LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites → Medium-lift reusable rocket & LEO missile-warning / tracking satellite (Rocket Lab / SDA stack): Fixed-price SDA tranches and NSSL task orders (severity 8/10)
- Missile warning / tracking OPIR payload (wide- and medium-field-of-view) → Medium-lift reusable rocket & LEO missile-warning / tracking satellite (Rocket Lab / SDA stack): Fixed-price SDA tranches and NSSL task orders (severity 8/10)
- Ground segment: stations, mission ops & crypto → Medium-lift reusable rocket & LEO missile-warning / tracking satellite (Rocket Lab / SDA stack): Fixed-price SDA tranches and NSSL task orders (severity 8/10)
- Carbon-composite cryogenic tanks & stage structures (AFP + autoclave / OOA) → Reusable medium-lift launch vehicle (Neutron, Falcon 9, New Glenn, Vulcan): Stage tanks and structures per vehicle (severity 7/10)
- 3D-printed copper regen thrust chambers & turbopumps → Reusable medium-lift launch vehicle (Neutron, Falcon 9, New Glenn, Vulcan): 9 or more engines per first stage plus upper stage (severity 8/10)
- Launch-pad propellant & pressurant infrastructure (LOX, LNG/methane, LN2, helium) → Reusable medium-lift launch vehicle (Neutron, Falcon 9, New Glenn, Vulcan): Propellant load per launch; take-or-pay supply (severity 6/10)
- Optical inter-satellite link (OISL) laser terminals → LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites: 2–4 terminals per satellite (severity 9/10)
- Reaction wheels, star trackers & cryocoolers → LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites: 4 wheels + 2 trackers per satellite (severity 8/10)
- Solar array wings & space battery packs → LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites: Array wings and battery per satellite (severity 8/10)
- Hall-effect thrusters & power processing units → LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites: 1–2 thrusters per satellite (severity 6/10)
- Satellite wire harnesses, panels & secondary structures (build-to-print) → LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites: Harness set and panels per satellite (severity 7/10)
- III-V multi-junction space solar cells (GaInP / GaAs / Ge) → Solar array wings & space battery packs: Thousands of cells per wing; 12 mo lead (severity 9/10)
- Space-qualified lithium-ion cells → Solar array wings & space battery packs: Cells per pack (severity 6/10)
- GRCop copper-alloy powder & large-format metal 3D printing → 3D-printed copper regen thrust chambers & turbopumps: Printed chamber liners (severity 7/10)
- Space-qualified lasers, fibre amplifiers & fast-steering mirrors → Optical inter-satellite link (OISL) laser terminals: Laser, amplifier and steering mirror per terminal (severity 8/10)
- Precision space bearings & lubricants for reaction wheels and CMGs → Reaction wheels, star trackers & cryocoolers: Bearing pair per wheel (severity 6/10)
- Radiation-hardened & rad-tolerant FPGAs / processors → LEO spacecraft bus (structure, power, ADCS, avionics) for 300–700 kg tracking satellites: Flight computer and payload processors (severity 8/10)
- Radiation-hardened & rad-tolerant FPGAs / processors → Missile warning / tracking OPIR payload (wide- and medium-field-of-view): On-board processing (severity 8/10)
- IR focal-plane arrays (HgCdTe / SLS) & tactical cryocoolers → Missile warning / tracking OPIR payload (wide- and medium-field-of-view): Focal planes and cryocoolers per payload (severity 9/10)
- Aerospace PAN precursor & high-modulus carbon fiber → Carbon-composite cryogenic tanks & stage structures (AFP + autoclave / OOA): Prepreg for tanks and stages (severity 6/10)
- Aerospace PAN precursor & high-modulus carbon fiber → Satellite wire harnesses, panels & secondary structures (build-to-print): Composite panels (severity 4/10)
- Germanium wafers (space-solar substrate) → III-V multi-junction space solar cells (GaInP / GaAs / Ge): One Ge wafer per cell batch; China export ban (severity 9/10)
- Gallium & indium (III-V epitaxy feedstock) → III-V multi-junction space solar cells (GaInP / GaAs / Ge): GaAs / GaInP epitaxy (severity 7/10)
- Gallium & indium (III-V epitaxy feedstock) → Space-qualified lasers, fibre amplifiers & fast-steering mirrors: InGaAs photodiodes and lasers (severity 5/10)
- Neon, xenon & krypton → Hall-effect thrusters & power processing units: Xenon or krypton propellant load (severity 6/10)
- Helium → Launch-pad propellant & pressurant infrastructure (LOX, LNG/methane, LN2, helium): Pressurant and purge per launch (severity 6/10)
- Beryllium & beryllium-copper → Missile warning / tracking OPIR payload (wide- and medium-field-of-view): Beryllium mirrors and structures (severity 6/10)
- Nickel superalloy VIM/VAR/ESR melt & powder → 3D-printed copper regen thrust chambers & turbopumps: Turbine wheels and housings (severity 7/10)
- NdFeB & SmCo rare-earth permanent magnets → Reaction wheels, star trackers & cryocoolers: Wheel motor magnets (severity 6/10)
- Refined copper cathode (Grade A) → GRCop copper-alloy powder & large-format metal 3D printing: Copper feedstock for GRCop powder (severity 4/10)

### 2nm EUV fab sub-fab & cleanroom UHP gas/chemical delivery (Ichor / UCT / VAT / Linde / Entegris stack)

All the hidden pipes, pumps and gas plants under a chip factory that feed ultra-clean gases and chemicals to each machine.

A leading-edge fab spends roughly 10 to 15% of its $20 to 28B cost on facility, sub-fab and UHP distribution. Tool output is gated by contract-manufactured gas and liquid delivery (Ichor and UCT build most panels for Lam and AMAT), by Japanese and US UHP valve and MFC makers, and by VAT's ~70% share of vacuum valves. Anything that touches the wafer (gases, resists, chucks, quartz, filters) is copy-exact locked for 6 to 12 months, while facility skids, BSGS/BCDS distribution and weldments are attackable in allied countries. Tier-0 risks are helium, Ukrainian/Russian neon, Spruce Pine quartz, Chinese fluorspar and the 3M PFAS exit.

Unit cost $2.5B, lead time 24 months. Built by Exyte (M+W Group); Kinetics Group; Linde plc; Air Liquide; Applied Materials; Lam Research; ASML Holding. Bought by Taiwan Semiconductor Manufacturing Co. (TSMC); Samsung Electronics (Memory + Foundry); Intel; SK hynix; Micron Technology. Headline chokepoint: UHP diaphragm valves, fittings & mass-flow controllers.

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | On-site bulk gas plants & pipelines (N2, O2, Ar, H2) | ATTACKABLE (allied Tier-2) | 104 | 15% | $8.0B | Linde plc; Air Liquide; Air Products and Chemicals; Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson) | 15-year take-or-pay supply contract; SEMI C3 purity; ASME / PED | Online purity analysers, ppb moisture and O2 logs | Backup liquid storage; force-majeure clauses | 15 |
| Tier 1 | Cleanroom shell, process utilities & facility hookup (EPC) | ATTACKABLE (allied Tier-2) | 52 | 25% | $40B | Exyte (M+W Group); Kinetics Group; Jacobs; Fluor; United Integrated Services; Kajima; Samsung C&T | ISO 14644 Class 1–3; SEMI S2 / S8; customer facility copy-exact specs | Particle counts, airflow and vibration certification, pressure-test records | Performance bonds; builder's-risk and delay-in-start-up cover | 11 |
| Tier 1 | UHP bulk specialty gas & chemical distribution (BSGS / BCDS, VMBs) | ATTACKABLE (US Tier-2) | 40 | 35% | $6.0B | Exyte (M+W Group); Kinetics Group; Air Liquide; Linde plc; Ultra Clean Holdings (UCT); SEMES; Hanyang ENG; Marketech | SEMI F57 / F20 / F19 surface finish; SEMI S2; ASME B31.3 high-purity; customer facility spec | Orbital-weld logs, borescope video, helium leak test, particle and moisture certs per line | Spare skids and valve boxes; contractor performance bonds | 12 |
| Tier 1 | Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools | LOCKED | 40 | 25% | $25B | Applied Materials; Lam Research; Tokyo Electron (TEL); ASML Holding; KLA Corporation | OEM copy-exact bill of materials; SEMI S2 / S8; NRTL | OEM source inspection, module acceptance test data | OEM spares pools and service contracts | 20 |
| Tier 2 | EUV light source (CO2 drive laser, tin plasma) & EUV mirror optics | LOCKED | 78 | 20% | $10B | ASML Holding; Carl Zeiss AG (ZEISS SMT); TRUMPF | ASML sole design; Dutch and US export controls (Wassenaar, EAR 3B001) | Mirror figure and roughness metrology; source power and dose stability logs | ASML service contracts with spare modules |  |
| Tier 2 | Dry vacuum pumps & point-of-use abatement | LOCKED | 30 | 20% | $6.0B | Atlas Copco (Edwards Vacuum); Ebara; Busch / Pfeiffer; CS Clean Solutions; Kanken Techno | OEM plan of record / fab copy-exact; SEMI S2; SEMI F5 exhaust | Pump signature monitoring, abatement destruction-efficiency test | Exchange-pump pools with rebuild contracts | 16 |
| Tier 2 | RF generators, matching networks & plasma power | LOCKED | 30 | 20% | $3.5B | MKS Inc.; Advanced Energy Industries; Comet; Daihen; Kyosan | OEM copy-exact; SEMI S2; CE / UL | RF calibration and power-accuracy reports | Repair-exchange pools | 15 |
| Tier 2 | Chemical & slurry liquid-delivery modules and wet-clean fluidics | ATTACKABLE (allied Tier-2) | 26 | 25% | $2.0B | Ultra Clean Holdings (UCT); Ichor Holdings; Entegris; SCREEN | SEMI F57 / F104 PFA; SEMI S2 | Metals and particle extraction tests, pressure decay logs | Spare modules; supplier warranty | 12 |
| Tier 2 | Tool gas delivery panels & integrated gas systems (IGS weldments) | ATTACKABLE (allied Tier-2) | 26 | 30% | $5.0B | Ichor Holdings; Ultra Clean Holdings (UCT); Fujikin | SEMI F57 / F20; OEM supplier qualification; ISO 9001; Class 100 assembly | Helium leak, particle and moisture certs; weld coupon and borescope logs per panel | Spare panel float at OEM; supplier warranty | 11 |
| Tier 2 | Electronic specialty gas packaging, purification & blending (cylinders, ISO tubes, gas cabinets) | ATTACKABLE (allied Tier-2) | 26 | 25% | $3.0B | Linde plc; Air Liquide; Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson); Merck KGaA (Electronics / EMD Electronics, incl. Versum); SK Specialty (ex-SK Materials); Entegris | SEMI C3; DOT / ADR cylinder rules; fab change-notice requalification | Cylinder-level GC-MS and moisture certs, valve particle tests | Cylinder float and swap programs | 13 |
| Tier 3 | Ceramic electrostatic chucks, heaters & SiC / alumina chamber parts | LOCKED | 40 | 25% | $3.0B | Kyocera; Ferrotec Holdings; CoorsTek; NGK Insulators; Shinko Electric Industries; Sumitomo Osaka Cement; MiCo Ceramics | OEM copy-exact; chamber plan of record | Chucking-force, flatness and helium-leak test per chuck | Refurb-exchange pools | 15 |
| Tier 3 | UHP diaphragm valves, fittings & mass-flow controllers | ATTACKABLE (allied Tier-2) | 30 | 30% | $3.0B | Fujikin; Swagelok; Parker-Hannifin; Horiba; MKS Inc.; Brooks Instrument (ITW); CKD; Kitz SCT | SEMI F32 / F57; OEM qualification; helium-leak and particle certs | Helium leak, particle and flow-calibration certs per unit | OEM spares; distributor buffer stock | 16 |
| Tier 3 | Electronic specialty gases & ALD / CVD precursors (NF3, WF6, C4F6, HfCl4, TEMAH) | LOCKED | 26 | 20% | $8.0B | Merck KGaA (Electronics / EMD Electronics, incl. Versum); SK Specialty (ex-SK Materials); Kanto Denka Kogyo; Resonac Holdings (ex-Showa Denko / Hitachi Chemical); Central Glass; Linde plc; Air Liquide; Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson) | Fab copy-exact recipe lock; SEMI C3; 6–12 month change requalification | Lot GC-MS, trace metals and moisture; fab incoming QC | Dual sourcing where qualified; safety stock | 13 |
| Tier 3 | EUV & ArF photoresists, underlayers & metal-oxide resists | LOCKED | 26 | 15% | $3.5B | JSR Corporation; Tokyo Ohka Kogyo (TOK); Shin-Etsu Chemical; Fujifilm Holdings (Electronic Materials); Merck KGaA (Electronics / EMD Electronics, incl. Versum); DuPont | Fab copy-exact; lot-to-lot CD and defect qualification | Lot sensitivity, CD and defect monitor wafers | Consignment stock | 15 |
| Tier 3 | High-purity fused-quartz chamber parts & crucibles | LOCKED | 26 | 15% | $2.0B | Heraeus; Shin-Etsu Chemical; Ferrotec Holdings; Tosoh; Momentive Technologies | OEM copy-exact; SEMI purity specs | Bubble and inclusion inspection, metals certs | Consignment stock | 13 |
| Tier 3 | Vacuum transfer, isolation & pendulum control valves | ATTACKABLE (allied Tier-2) | 26 | 20% | $1.3B | VAT Group; CKD; Kitz SCT | OEM plan of record; SEMI S2 | Leak rate and cycle-life test reports | Repair-exchange service | 25 |
| Tier 3 | UHP filters, gas purifiers & PFA tubing / valves | LOCKED | 20 | 20% | $2.5B | Entegris; Pall (Danaher); Saint-Gobain; Mott; Nippon Seisen | SEMI F21 / F57; particle and metals certs; customer copy-exact | Retention rating and extractables certs per lot | Consignment stock at fabs | 18 |
| Tier 0 | Hafnium (by-product of nuclear-grade zirconium refining) | ATTACKABLE (allied Tier-2) | 40 | 30% | $100M | Framatome; ATI Inc.; Westinghouse; CNNC (China) | Reactor-grade Zr/Hf separation; SEMI purity specs for HfCl4 precursors | ICP-MS purity certs, Zr content per lot | Supplier stockpiles; long-term offtake |  |
| Tier 0 | PFA / fluoropolymer resin | ATTACKABLE (allied Tier-2) | 30 | 25% | $1.5B | Chemours; Daikin; AGC Inc.; Syensqo | SEMI F57 high-purity resin grades | Melt-flow and extractables certs | Multi-year resin agreements | 10 |
| Tier 0 | Fluorspar & anhydrous hydrogen fluoride (fluorine feedstock) | ATTACKABLE (allied Tier-2) | 26 | 15% | $3.0B | Orbia (Koura); Honeywell (Aerospace Technologies); Syensqo; China producers | Acid-grade fluorspar and electronic-grade HF specs | Assay and impurity certs | Multi-source contracts | 9 |
| Tier 0 | Neon, xenon & krypton | ATTACKABLE (allied Tier-2) | 26 | 20% | $1.5B | Linde plc; Air Liquide; Air Products and Chemicals; Nippon Sanso Holdings (Taiyo Nippon Sanso, Matheson); Cryoin / Ingas (Ukraine); Iceblick | SEMI C3 gas purity; 5N–6N grades | GC-MS purity certs per cylinder | Multi-source contracts; recycling at fabs | 12 |
| Tier 0 | High-purity quartz sand (Spruce Pine, NC) | ATTACKABLE (US Tier-2) | 26 | 15% | $600M | Sibelco; The Quartz Corp | SEMI purity specs for crucible and fused-quartz feedstock | ICP-MS purity per lot | Stockpiles; synthetic quartz as fallback | 12 |
| Tier 0 | Helium | ATTACKABLE (allied Tier-2) | 12 | 10% | $4.0B | Air Products and Chemicals; Linde plc; Air Liquide; QatarEnergy; ExxonMobil LaBarge; Gazprom Amur; Messer | Grade 5 / 6 helium; SEMI C3 | Purity certs per ISO container | Long-term contracts; on-site recovery | 12 |

Bill of materials (part, then what it goes into):

- On-site bulk gas plants & pipelines (N2, O2, Ar, H2) → 2nm EUV fab sub-fab & cleanroom UHP gas/chemical delivery (Ichor / UCT / VAT / Linde / Entegris stack): Fab owner pays; milestone or take-or-pay (severity 8/10)
- Cleanroom shell, process utilities & facility hookup (EPC) → 2nm EUV fab sub-fab & cleanroom UHP gas/chemical delivery (Ichor / UCT / VAT / Linde / Entegris stack): Fab owner pays; milestone or take-or-pay (severity 8/10)
- UHP bulk specialty gas & chemical distribution (BSGS / BCDS, VMBs) → 2nm EUV fab sub-fab & cleanroom UHP gas/chemical delivery (Ichor / UCT / VAT / Linde / Entegris stack): Fab owner pays; milestone or take-or-pay (severity 8/10)
- Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools → 2nm EUV fab sub-fab & cleanroom UHP gas/chemical delivery (Ichor / UCT / VAT / Linde / Entegris stack): Fab owner pays; milestone or take-or-pay (severity 8/10)
- Tool gas delivery panels & integrated gas systems (IGS weldments) → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: 1–4 panels per tool; 16–26 wk (severity 8/10)
- Chemical & slurry liquid-delivery modules and wet-clean fluidics → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Fluid modules per wet / CMP tool (severity 6/10)
- Chemical & slurry liquid-delivery modules and wet-clean fluidics → UHP bulk specialty gas & chemical distribution (BSGS / BCDS, VMBs): Chemical dispense skids (severity 6/10)
- Dry vacuum pumps & point-of-use abatement → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Pumps and abatement per tool (severity 7/10)
- RF generators, matching networks & plasma power → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Generators per etch / deposition chamber (severity 7/10)
- EUV light source (CO2 drive laser, tin plasma) & EUV mirror optics → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Source and optics per EUV scanner (severity 10/10)
- Electronic specialty gas packaging, purification & blending (cylinders, ISO tubes, gas cabinets) → UHP bulk specialty gas & chemical distribution (BSGS / BCDS, VMBs): Cylinders and ISO tubes into gas cabinets (severity 7/10)
- UHP diaphragm valves, fittings & mass-flow controllers → Tool gas delivery panels & integrated gas systems (IGS weldments): 10–40 valves and MFCs per panel (severity 9/10)
- UHP diaphragm valves, fittings & mass-flow controllers → UHP bulk specialty gas & chemical distribution (BSGS / BCDS, VMBs): Valve manifold boxes (severity 8/10)
- Vacuum transfer, isolation & pendulum control valves → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Several per chamber (severity 8/10)
- UHP filters, gas purifiers & PFA tubing / valves → Tool gas delivery panels & integrated gas systems (IGS weldments): Point-of-use filters (severity 6/10)
- UHP filters, gas purifiers & PFA tubing / valves → Chemical & slurry liquid-delivery modules and wet-clean fluidics: Liquid filters and PFA tubing (severity 6/10)
- Ceramic electrostatic chucks, heaters & SiC / alumina chamber parts → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: One chuck per etch / CVD chamber (severity 8/10)
- High-purity fused-quartz chamber parts & crucibles → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Chamber consumables (severity 6/10)
- Electronic specialty gases & ALD / CVD precursors (NF3, WF6, C4F6, HfCl4, TEMAH) → Electronic specialty gas packaging, purification & blending (cylinders, ISO tubes, gas cabinets): Bulk molecules for fill and blend (severity 8/10)
- EUV & ArF photoresists, underlayers & metal-oxide resists → Process-tool subsystems inside AMAT / Lam / TEL / ASML / KLA tools: Resist dispensed in track tools (severity 7/10)
- High-purity quartz sand (Spruce Pine, NC) → High-purity fused-quartz chamber parts & crucibles: Feedstock for fused quartz and crucibles (severity 8/10)
- Fluorspar & anhydrous hydrogen fluoride (fluorine feedstock) → Electronic specialty gases & ALD / CVD precursors (NF3, WF6, C4F6, HfCl4, TEMAH): Fluorine source for NF3, WF6, C4F6 (severity 7/10)
- PFA / fluoropolymer resin → UHP filters, gas purifiers & PFA tubing / valves: Resin for tubing, valves and housings (severity 7/10)
- PFA / fluoropolymer resin → Chemical & slurry liquid-delivery modules and wet-clean fluidics: PFA fluid paths (severity 6/10)
- Hafnium (by-product of nuclear-grade zirconium refining) → Electronic specialty gases & ALD / CVD precursors (NF3, WF6, C4F6, HfCl4, TEMAH): HfCl4 / TEMAH high-k precursors (severity 5/10)
- Neon, xenon & krypton → Electronic specialty gas packaging, purification & blending (cylinders, ISO tubes, gas cabinets): Neon for DUV lasers, krypton, xenon (severity 7/10)
- Helium → On-site bulk gas plants & pipelines (N2, O2, Ar, H2): Bulk helium supply (severity 6/10)

### 3 kW 3D AI-chip burn-in / system-level test cell + MEMS probe/socket + TGV glass substrate

The machines that heat, power and check every giant AI chip before it goes into a data center, and the parts that touch the chip.

AI accelerators now draw 1.5 to 3.5 kW, test times have exploded with chiplets and HBM stacks, and most test floors were built for air-cooled sub-500 W parts. Logic ATE is an Advantest/Teradyne duopoly, but the physical layer around it (liquid-cooled burn-in and SLT cells, active thermal heads, 50,000-pin MEMS probe cards, 1,000 A pogo sockets, 50+ layer load boards) is fragmented and capacity-short. Upstream, ABF substrates run about 56 weeks because Ajinomoto film and Nittobo T-glass are near-monopolies, and glass-core TGV substrates are the next platform.

Unit cost $8M, lead time 10 months. Built by Advantest; Teradyne; Aehr Test Systems; Cohu; Chroma ATE; King Yuan Electronics (KYEC). Bought by NVIDIA; AMD; Broadcom / Google TPU; AWS Trainium; tsmc (CoWoS); ASE Technology Holding (incl. SPIL); Amkor Technology; King Yuan Electronics (KYEC). Headline chokepoint: Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells.

| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |
|---|---|---|--:|--:|--:|---|---|---|---|--:|
| Tier 1 | Advanced AI package (CoWoS-L / SoIC / HBM stack) on ABF or glass-core substrate | LOCKED | 52 | 30% | $15B | Taiwan Semiconductor Manufacturing Co. (TSMC); ASE Technology Holding (incl. SPIL); Amkor Technology; Intel | Copy-exact; JEDEC; customer qualification | Warpage, X-ray and acoustic microscopy per lot | Capacity prepayments; none commercial | 15 |
| Tier 1 | Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells | ATTACKABLE (allied Tier-2) | 40 | 45% | $2.5B | Aehr Test Systems; Cohu; Chroma ATE; Advantest; Teradyne; King Yuan Electronics (KYEC); Micro Control Company; Trio-Tech | SEMI S2 / S8; NRTL (UL / CE); JEDEC JESD22-A108 burn-in correlation | Per-slot thermal and power logs, golden-device correlation, SEMI S2 report | Pooled spare slots and racks; equipment-breakdown cover; uptime SLA | 14 |
| Tier 1 | Wafer probers & probe-card interface | ATTACKABLE (allied Tier-2) | 30 | 20% | $1.5B | Tokyo Electron (TEL); Tokyo Seimitsu (Accretech); Semics; MPI | OEM; SEMI S2 | Chuck temperature uniformity and alignment certs | OEM service | 15 |
| Tier 1 | High-end SoC automated test equipment (V93000, UltraFLEX+) | LOCKED | 30 | 20% | $7.0B | Advantest; Teradyne | Test-program correlation (copy-exact at OSAT); SEMI S2 | Golden-unit correlation, calibration certificates | OEM service contracts and spare boards | 30 |
| Tier 2 | ABF build-up substrate fabrication | LOCKED | 56 | 25% | $9.0B | Ibiden; Unimicron Technology; Shinko Electric Industries; AT&S Austria Technologie & Systemtechnik; Nan Ya PCB; Samsung Electro-Mechanics | Copy-exact customer qualification; JEDEC | Warpage, AOI and electrical test per panel | Capacity prepayments by chip makers | 12 |
| Tier 2 | Glass-core (through-glass-via) substrates | ATTACKABLE (allied Tier-2) | 52 | 70% | $300M | SKC / Absolics (glass-core substrates); Intel; Samsung Electro-Mechanics; LG Innotek; LPKF Laser & Electronics; SCHOTT AG | Customer qualification; JEDEC reliability | TGV inspection, warpage and crack screening | Pilot-line capacity reservations | 15 |
| Tier 2 | Active thermal control heads & liquid cold plates for 2–3.5 kW devices | ATTACKABLE (allied Tier-2) | 30 | 45% | $800M | Cohu; Advantest; Boyd | SEMI S2; customer thermal correlation | Thermal resistance and set-point accuracy test per head | Spare head pool; swap-in service | 14 |
| Tier 2 | Liquid chillers, CDUs & dielectric coolant loops for test floors | ATTACKABLE (allied Tier-2) | 20 | 30% | $600M | Vertiv Holdings; Lauda; SMC; Boyd; Laird Thermal | UL / CE; SEMI S2 | Flow, temperature stability and leak tests | Spare chiller pool; service SLA | 12 |
| Tier 2 | 50+ layer load boards, probe interface boards & burn-in boards | ATTACKABLE (allied Tier-2) | 20 | 35% | $1.2B | Advantest; Fastprint; TSE Co; Gorilla Circuits; Sanmina | IPC-6012 Class 3; TDR impedance test; OEM interface specs | TDR signal logs, microsection reports, flying-probe test | Spare boards per product; re-spin slots | 12 |
| Tier 2 | MEMS probe cards (50,000+ pins, HBM & CoWoS) | ATTACKABLE (allied Tier-2) | 16 | 30% | $3.5B | FormFactor; Technoprobe; Micronics Japan Co. (MJC); Japan Electronic Materials; MPI | Customer probe-card qualification; planarity and contact-force specs | Planarity, alignment and contact-resistance maps | Spare cards and probe repair service | 18 |
| Tier 2 | High-current pogo-pin burn-in & test sockets (1,000 A+) | ATTACKABLE (allied Tier-2) | 12 | 35% | $2.0B | WinWay Technology; LEENO Industrial; Smiths Interconnect (sold by Smiths Group to Molex/Koch, Apr 2026); Cohu; ISC; Yamaichi; Johnstech | Customer socket qualification; contact resistance and current-carrying tests | Contact-resistance maps, current-carrying and planarity tests per socket | Consignment socket pools at OSATs | 16 |
| Tier 3 | Low-CTE T-glass fibre cloth | LOCKED | 40 | 40% | $500M | Nitto Boseki (Nittobo); Asahi Kasei; Taiwan Glass; Grace Fabric | Copy-exact; IPC-4412 glass fabric | Weave and CTE certs per roll | Allocation agreements | 15 |
| Tier 3 | Ajinomoto build-up film (ABF) | LOCKED | 40 | 25% | $1.5B | Ajinomoto (Ajinomoto Fine-Techno, ABF); Sekisui Chemical; Taiyo Ink | Copy-exact; substrate maker qualification | Film thickness, dielectric and CTE certs | Long-term allocation agreements | 20 |
| Tier 3 | TGV laser-induced deep etching & low-CTE glass panels | ATTACKABLE (allied Tier-2) | 30 | 50% | $200M | LPKF Laser & Electronics; SCHOTT AG; AGC Inc.; Corning; Philoptics | Customer qualification | Via diameter and taper inspection, glass CTE certs | Dual glass sourcing | 14 |
| Tier 3 | MEMS probe fabrication & precious-metal spring alloys | ATTACKABLE (allied Tier-2) | 20 | 30% | $800M | FormFactor; Technoprobe; Micronics Japan Co. (MJC); Deringer-Ney; Heraeus | Probe-card maker internal qualification | Probe force and tip geometry inspection | Probe repair and rebuild | 18 |
| Tier 3 | High-current device power supplies (1–2 kA per device) | ATTACKABLE (allied Tier-2) | 20 | 30% | $600M | Advanced Energy Industries; Advantest; Teradyne; Delta Electronics; Vicor | OEM tester integration specs | Load-step and ripple test logs | Spare supplies; repair-exchange | 15 |
| Tier 3 | Microchannel cold plates & thermoelectric elements | ATTACKABLE (allied Tier-2) | 16 | 35% | $500M | Boyd; Asia Vital Components; Auras; Jentech; Ferrotec Holdings | Customer thermal specs | Pressure-drop and thermal resistance test | Spare plates | 13 |
| Tier 3 | Precision pogo pins & gold plating | ATTACKABLE (allied Tier-2) | 12 | 30% | $700M | LEENO Industrial; WinWay Technology; Smiths Interconnect (sold by Smiths Group to Molex/Koch, Apr 2026); Cohu; Ingun; QA Technology | Socket maker qualification | Spring force, resistance and plating thickness per lot | Pin stock at sockets makers | 16 |
| Tier 0 | PFA / fluoropolymer resin | ATTACKABLE (allied Tier-2) | 30 | 25% | $1.5B | Chemours; Daikin; AGC Inc.; Syensqo | SEMI F57 high-purity resin grades | Melt-flow and extractables certs | Multi-year resin agreements | 10 |
| Tier 0 | Beryllium & beryllium-copper | ATTACKABLE (US Tier-2) | 30 | 20% | $400M | Materion | DoD strategic material (DPA Title III history); OSHA beryllium standard | Alloy temper and conductivity certs | Defense stockpile | 14 |
| Tier 0 | Spherical silica filler & epoxy resin (ABF film raw materials) | ATTACKABLE (allied Tier-2) | 26 | 20% | $600M | Admatechs (Toyota group); Denka; Nippon Steel Chemical & Material; Tatsumori | Film maker qualification | Particle-size and purity certs | Allocation agreements | 12 |
| Tier 0 | Fluorinated dielectric coolants (test & immersion) | ATTACKABLE (allied Tier-2) | 20 | 30% | $800M | Chemours; Syensqo; Daikin; AGC Inc. | Customer fluid qualification | Fluid purity and dielectric strength certs | Fluid reserves; reclamation | 11 |
| Tier 0 | Refined copper cathode (Grade A) | ATTACKABLE (allied Tier-2) | 8 | 5% | $280B | Freeport-McMoRan; Codelco; Southern Copper; Aurubis; BHP | LME Grade A / ASTM B115 | Assay certificate per lot (LME Grade A) | LME futures hedge inside the inventory SPV | 6 |
| Tier 0 | Palladium, rhodium & gold (probe tips and pogo plating) | ATTACKABLE (allied Tier-2) | 8 | 10% | $30B | Nornickel (Russia); Valterra Platinum; Sibanye-Stillwater; Heraeus; Johnson Matthey | LBMA / LPPM good delivery; alloy specs | Assay certs | Metal leasing and hedging |  |

Bill of materials (part, then what it goes into):

- High-end SoC automated test equipment (V93000, UltraFLEX+) → 3 kW 3D AI-chip burn-in / system-level test cell + MEMS probe/socket + TGV glass substrate: OSAT or chip maker capex; capacity prepay common (severity 8/10)
- Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells → 3 kW 3D AI-chip burn-in / system-level test cell + MEMS probe/socket + TGV glass substrate: OSAT or chip maker capex; capacity prepay common (severity 8/10)
- Wafer probers & probe-card interface → 3 kW 3D AI-chip burn-in / system-level test cell + MEMS probe/socket + TGV glass substrate: OSAT or chip maker capex; capacity prepay common (severity 8/10)
- Advanced AI package (CoWoS-L / SoIC / HBM stack) on ABF or glass-core substrate → 3 kW 3D AI-chip burn-in / system-level test cell + MEMS probe/socket + TGV glass substrate: OSAT or chip maker capex; capacity prepay common (severity 8/10)
- Active thermal control heads & liquid cold plates for 2–3.5 kW devices → Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells: One head per test site (severity 8/10)
- Active thermal control heads & liquid cold plates for 2–3.5 kW devices → High-end SoC automated test equipment (V93000, UltraFLEX+): Handler thermal heads (severity 7/10)
- 50+ layer load boards, probe interface boards & burn-in boards → High-end SoC automated test equipment (V93000, UltraFLEX+): Board per device per tester (severity 7/10)
- 50+ layer load boards, probe interface boards & burn-in boards → Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells: Burn-in boards per rack (severity 7/10)
- High-current pogo-pin burn-in & test sockets (1,000 A+) → Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells: Socket per slot; replaced on wear (severity 8/10)
- High-current pogo-pin burn-in & test sockets (1,000 A+) → High-end SoC automated test equipment (V93000, UltraFLEX+): Final-test sockets (severity 7/10)
- MEMS probe cards (50,000+ pins, HBM & CoWoS) → Wafer probers & probe-card interface: Custom card per device; 8–16 wk (severity 8/10)
- Liquid chillers, CDUs & dielectric coolant loops for test floors → Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells: Chiller loop per rack row (severity 6/10)
- ABF build-up substrate fabrication → Advanced AI package (CoWoS-L / SoIC / HBM stack) on ABF or glass-core substrate: One substrate per package; 56 wk lead (severity 9/10)
- Glass-core (through-glass-via) substrates → Advanced AI package (CoWoS-L / SoIC / HBM stack) on ABF or glass-core substrate: Next-gen substrate for large packages (severity 6/10)
- Ajinomoto build-up film (ABF) → ABF build-up substrate fabrication: Film per build-up layer (severity 9/10)
- Low-CTE T-glass fibre cloth → ABF build-up substrate fabrication: Core laminate reinforcement (severity 9/10)
- Low-CTE T-glass fibre cloth → 50+ layer load boards, probe interface boards & burn-in boards: Low-CTE laminates (severity 5/10)
- TGV laser-induced deep etching & low-CTE glass panels → Glass-core (through-glass-via) substrates: Drilled glass core per panel (severity 7/10)
- MEMS probe fabrication & precious-metal spring alloys → MEMS probe cards (50,000+ pins, HBM & CoWoS): Tens of thousands of probes per card (severity 8/10)
- Precision pogo pins & gold plating → High-current pogo-pin burn-in & test sockets (1,000 A+): Thousands of pins per socket (severity 7/10)
- Microchannel cold plates & thermoelectric elements → Active thermal control heads & liquid cold plates for 2–3.5 kW devices: Cold plate per head (severity 6/10)
- High-current device power supplies (1–2 kA per device) → Liquid-cooled 2–3.5 kW burn-in & system-level test (SLT) cells: Supply per slot (severity 7/10)
- High-current device power supplies (1–2 kA per device) → High-end SoC automated test equipment (V93000, UltraFLEX+): Device power instruments (severity 6/10)
- Fluorinated dielectric coolants (test & immersion) → Liquid chillers, CDUs & dielectric coolant loops for test floors: Fluid fill per loop (severity 6/10)
- Fluorinated dielectric coolants (test & immersion) → Active thermal control heads & liquid cold plates for 2–3.5 kW devices: Coolant for direct-contact heads (severity 5/10)
- Beryllium & beryllium-copper → Precision pogo pins & gold plating: BeCu springs and barrels (severity 6/10)
- Palladium, rhodium & gold (probe tips and pogo plating) → MEMS probe fabrication & precious-metal spring alloys: Pd and Rh alloy probes (severity 5/10)
- Palladium, rhodium & gold (probe tips and pogo plating) → Precision pogo pins & gold plating: Gold and palladium plating (severity 5/10)
- Spherical silica filler & epoxy resin (ABF film raw materials) → Ajinomoto build-up film (ABF): Filler and resin (severity 6/10)
- Refined copper cathode (Grade A) → ABF build-up substrate fabrication: Copper foil and plating (severity 4/10)

## Module 4. Who pays who, who banks who, who insures who

### Contract vehicles and cash timing

| name | who_pays | who_gets | cash_timing | margin_or_fee | where_suppliers_suffocate |
|---|---|---|---|---|---|
| Cost-plus (CPFF / CPIF / CPAF) | DoD, MDA, NASA, Naval Reactors | Primes on development and first-of-kind builds | Costs billed monthly or bi-weekly; fee 6 to 10% partly withheld until milestones | Fee 6 to 15% of cost | Primes flow down fixed-price POs to Tier-2/3, so the risk the government absorbed lands on small shops |
| Firm-fixed-price (FFP / FPIF) | DoD production lots, SDA, foreign militaries | Primes and subcontractors on production | Paid on delivery or milestones; financing via progress or performance-based payments | 10 to 15% target, losses if costs run over | Material inflation and scrap on fixed prices; titanium and castings bought cash in advance |
| Other Transaction Authority (10 USC 4021/4022) | DoD (DIU, Army, Air Force, MDA, TRMC) | New entrants and consortia (Kratos MACH-TB, Anduril, Castelion) | Milestone payments, often monthly; fast award in weeks to months | Negotiated; no FAR cost accounting needed | Prototype money ends before production money starts (the 'valley of death') |
| Customary progress payments (FAR 32.5) | DoD on long fixed-price contracts | Primes and some direct subs | 80% of incurred cost for large businesses, 90% for small businesses, billed as costs occur | Rest of cash and all profit come at delivery | Rarely flows below Tier-1; Tier-2/3 wait for delivery plus net 60 to 120 days |
| Performance-based payments (FAR 32.10) | DoD on fixed-price contracts | Primes and capable subs | Up to 90% of price paid against measurable events (casting poured, unit tested) | Better cash than progress payments when events are well defined | Requires event definitions and audits small shops cannot staff; our digital test packets can be the event evidence |
| SDA firm-fixed-price tranches | Space Development Agency | Satellite primes (Rocket Lab, York, L3Harris, Lockheed, Northrop) | Milestones across ~3 years to launch; a new tranche every ~2 years | Thin to moderate; volume and cadence are the prize | Primes pre-buy rad-hard parts, solar cells and structures with long leads before milestones pay |
| IDIQ and multiyear procurement | DoD (Army munitions, PAC-3, GMLRS, Navy subs) | Primes with proven production | Task orders over 5 to 10 years; multiyear lets EOQ money buy long-lead material early | Lower unit price for the government, steadier volume for suppliers | EOQ cash often stops at the prime; Tier-3 still funds raw material itself |
| Semiconductor capacity prepayments and take-or-pay | NVIDIA, Apple, AMD, hyperscalers | TSMC, HBM makers, OSATs, substrate makers | Deposits quarters ahead to lock wafer, CoWoS, HBM, ABF and test capacity | Supplier gets cash before capex; buyer gets allocation | Tier-2 tool and socket suppliers are not covered; they build to forecast on their own cash |
| Turbine and transformer slot reservation fees | Hyperscalers, IPPs, utilities | GE Vernova, Siemens Energy, MHI, Hitachi Energy, transformer OEMs | Non-refundable fees today for delivery slots 2028 to 2031; convert to orders with 10 to 30% down payments | Raises pricing power; reservations carry little cost | Casting, forging and tap-changer suppliers see the orders but not the deposits |
| Aircraft pre-delivery payments (PDPs) | Airlines and lessors | Airbus, Boeing, Embraer | Roughly 20 to 30% paid over 18 to 24 months before delivery | Funds OEM working capital | Engine and structures suppliers carry inventory when OEMs slow deliveries |
| Letters of credit, advance-payment and refund guarantees | Export buyers and project owners | Shipyards, turbine and grid OEMs, EPCs | Bank guarantees let buyers pay 10 to 40% upfront safely | 0.5 to 2% per year guarantee fee | Small firms cannot get LC lines, so they cannot take advances |

### Credit and government leverage rails

| name | provider | size_usd_b | who_qualifies | terms | use_for_us |
|---|---|---|---|---|---|
| DoD Office of Strategic Capital loans | OSC (DoD) | 1.0 | US firms making covered critical technologies and components; must bring matching private capital | Direct loans ~$10M to $150M, long tenor, below-market; first direct loan Aug 2025 (MP Materials); $150M to Stoke Space and ~$450M to three space firms followed | Equipment for test cells, presses and NDT gear inside our Tier-2 clearing network |
| Defense Production Act Title III | DoD DPA Fund | 1.0 | Domestic producers of shortfall items (SRMs, energetics, castings, critical minerals) | Grants, purchase commitments and cost-share; awards $10M to $500M | Co-fund second sources for energetics, castings or TPS preforms |
| IBAS and Navy Submarine Industrial Base funds | OSD IBAS, PEO Columbia/Virginia | 3.0 | Submarine and munitions suppliers, workforce programs | Direct funding, tooling, workforce grants; SIB in the several $B per year range | Fund Tier-2 shop upgrades to Level I / SUBSAFE work |
| CHIPS incentives and 35% advanced manufacturing tax credit | Dept. of Commerce, IRS | 39 | US fabs, packaging, materials and equipment makers (FEOC restrictions apply) | Grants mostly awarded; tax credit raised from 25% to 35% for projects started by end of 2026 | Credit on US-built UHP skids, test racks and substrate lines |
| DOE Loan Programs Office (Energy Dominance Financing) | DOE | 100 | Grid, nuclear, firm power and energy manufacturing projects | Long-tenor Treasury-rate loans and guarantees, $100M+ | Finance a US transformer or switchgear factory, or a spare-equipment pool |
| US EXIM (incl. Make More in America) | US EXIM | 135 | US exporters and domestic manufacturers with export ties | Buyer credit, working capital guarantees (90% cover), supply-chain finance | Working-capital guarantees on allied grid exports; buyer credit for allied utilities |
| Allied export credit agencies (JBIC, KEXIM, K-Sure, Allianz Trade/Hermes, UKEF) | JP, KR, DE, UK governments | 200 | Exports containing national content; often co-finance US projects using allied gear | Buyer credits 10 to 18 years, refund guarantees, untied loans for strategic supply chains | Fund Korean/Japanese transformers, castings and ships we nameplate for US buyers |
| Private-credit asset-based lending (Ares, Apollo, Blackstone, KKR, Cerberus) | Private credit funds | 1500 | Companies with investment-grade customer receivables, inventory or equipment | SOFR + 4 to 8%; 80 to 90% advance on IG receivables, 40 to 60% on inventory | Revolving warehouse behind prime and hyperscaler POs |
| Bankruptcy-remote inventory, slot and equipment SPVs | Structured by us; funded by private credit, insurers' balance sheets, ECAs |  | Specific PO-backed material lots, spare pools, test equipment with offtake | True-sale of material or equipment to SPV; senior notes 60 to 80% LTV, equity first-loss 10 to 20%; insurance wrap lifts rating | Core of Layer 2: buy titanium, GOES, preforms or test racks against signed POs, lease to Tier-2 shops |
| Prime-sponsored supply-chain finance (reverse factoring) | Banks via Lockheed, Boeing, GE and others |  | Approved suppliers of investment-grade primes | Early payment at SOFR + 1 to 2% on approved invoices | Cheapest rail once our nameplate is an approved supplier |

### Insurance and qualification wraps

| name | carriers | covers | premium_rate_pct | what_replaces_balance_sheet |
|---|---|---|---|---|
| Equipment breakdown (boiler and machinery) | HSB / Munich Re; FM; AXA XL; Zurich | Sudden failure of transformers, switchgear, turbines, chillers; repair, replacement and business interruption | 0.15 | Insurer's inspection data plus our test packets show low failure risk, so a small seller is backed like a big one |
| Liquidated damages / delay-in-start-up (DSU, ALOP) | Munich Re; Swiss Re; Lloyd's syndicates; AXA XL | Penalties owed if delivery or commissioning is late | 1.0 | Buyers accept a small vendor when LDs are insured and a hot-swap spare can be shipped |
| Performance and warranty insurance | Munich Re; Swiss Re; Lloyd's syndicates | Multi-year warranty and output guarantees on equipment | 1.5 | Replaces the 'will you still exist in 10 years' question with an A+ insurer's promise |
| Launch, in-orbit and third-party liability | Global Aerospace; Starr; Munich Re; Swiss Re; Lloyd's syndicates (some exited 2023-24) | Loss of satellite at launch or early orbit; FAA third-party liability up to Maximum Probable Loss | 8.0 | Lets a new bus or subsystem supplier be accepted on a mission |
| Wafer excursion, contamination and product liability | Captives; Lloyd's syndicates; AXA XL; Chubb | Scrapped wafers or devices caused by a supplied gas, chemical, part or test fault | 2.0 | A small UHP-skid or socket supplier can offer excursion cover that fabs otherwise only trust from giants |
| Aviation products liability and recall | Global Aerospace; Starr; AIG; Allianz | Injury, grounding and recall costs from a faulty aircraft or defense part | 1.0 | Required by airlines and primes before buying PMA or build-to-print parts |
| Performance and payment surety bonds | Chubb; Liberty Mutual; Travelers; Zurich; Swiss Re | Completion of EPC, shipbuilding and construction contracts; payment of subcontractors | 1.0 | Bond capacity is sized off equity; an insured SPV structure can raise it |
| Trade credit insurance | Allianz Trade; Coface; Atradius | Customer non-payment on receivables | 0.3 | Makes receivables bankable at higher advance rates in the SPV |

### Cash gap examples

| part | pay_supplier_day | get_paid_day | cash_tied_pct | plain |
|---|---|---|---|---|
| Titanium 6Al-4V plate and forging billet | 0 | 240 | 40 | A machine shop pays for titanium today but gets paid about 8 months later, after machining, inspection and 90-day terms. |
| Carbon-carbon preforms for nosecones and TPS | 0 | 360 | 45 | Hot carbon parts bake in furnaces for many months, so the maker waits about a year to be paid. |
| Grain-oriented electrical steel (GOES) for transformer cores | 0 | 420 | 25 | Transformer makers buy special steel more than a year before the finished transformer is paid for. |
| Germanium substrates for space solar cells | 0 | 300 | 25 | Solar cell makers stockpile scarce germanium (China restricts exports) and wait about 10 months for satellite milestones to pay. |
| ABF build-up film and substrates | 0 | 150 | 30 | Chip-package makers order special film over a year ahead and wait about 5 months for chip buyers to pay. |
| Single-crystal superalloy castings (nickel, cobalt, rhenium) | 0 | 270 | 35 | Casting houses buy costly metals like rhenium up front and get paid about 9 months later. |

### Who pays who

| From | To | Terms | Pressure |
|---|---|---|--:|
| Northrop Grumman | American Pacific Corp (AMPAC, NewMarket subsidiary) | Ammonium perchlorate supply from the only US producer (Utah), long-term take-or-pay style | 10 |
| L3Harris Technologies (incl. Aerojet Rocketdyne) | American Pacific Corp (AMPAC, NewMarket subsidiary) | Ammonium perchlorate for Aerojet SRMs; single domestic source | 10 |
| ASML Holding | Carl Zeiss AG (ZEISS SMT) | Sole-source EUV optics; ASML owns 24.9% of Carl Zeiss SMT and co-funds its R&D and capex | 10 |
| Naval Sea Systems Command (incl. Naval Reactors interface) | General Dynamics (Electric Boat, Bath Iron Works, NASSCO) | Electric Boat: Columbia and Virginia Block V/VI, cost-plus incentive fee with progress payments; SIB co-funding | 9 |
| Naval Sea Systems Command (incl. Naval Reactors interface) | HII (Huntington Ingalls: Newport News, Ingalls) | Newport News: Ford-class carriers, Virginia modules, refuelings; Ingalls surface ships; FPIF/cost-plus | 9 |
| Naval Sea Systems Command (incl. Naval Reactors interface) | BWX Technologies | Naval Reactors (joint Navy/DOE) reactor components and cores, multi-year cost-plus awards in the $B range | 9 |
| Lockheed Martin | L3Harris Technologies (incl. Aerojet Rocketdyne) | Aerojet solid rocket motors for PAC-3, GMLRS, THAAD and Javelin; late SRMs gate missile deliveries | 9 |
| RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | Northrop Grumman | Solid rocket motors for Standard Missile family and other Raytheon missiles | 9 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | GE Vernova | Gas turbine slot reservation agreements into 2028 to 2030; non-refundable reservation fees convert to orders | 9 |
| Utilities & transmission operators (US IOUs, co-ops, EU TSOs) | Hitachi Ltd. (Hitachi Energy, Zurich) | Hitachi Energy transformer and HVDC frame agreements with capacity reservation; 20 to 30% advances | 9 |
| Virginia Transformer Corp | Cleveland-Cliffs | Grain-oriented electrical steel from the only US producer; allocation-based supply | 9 |
| NVIDIA | Taiwan Semiconductor Manufacturing Co. (TSMC) | N3/N2 wafers and CoWoS packaging capacity booked and partly prepaid quarters ahead | 9 |
| ASML Holding | TRUMPF | Sole-source CO2 drive lasers for EUV light sources | 9 |
| GE Aerospace | Howmet Aerospace | Single-crystal turbine airfoils under long-term agreements with metal pass-through | 9 |
| GE Aerospace | Precision Castparts Corp. | Structural castings, airfoils and forgings under long-term agreements | 9 |
| General Dynamics (Electric Boat, Bath Iron Works, NASSCO) | Curtiss-Wright | Submarine valves, pumps, actuators and reactor coolant pumps (also via Bechtel Plant Machinery); long-lead POs | 8 |
| US Army (JPEO Armaments & Ammunition, PEO Missiles & Space) | Lockheed Martin | PAC-3 MSE and GMLRS multiyear buys, FFP with ramp funding toward 650+ PAC-3/yr | 8 |
| European NATO ministries of defence (DE, PL, UK, FR, Nordics, Baltics) | Rheinmetall | Bundeswehr 155mm framework (up to ~EUR 8.5B, 2024) and NATO ammunition frameworks with advance payments | 8 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | Siemens Energy | Gas turbines, transformers and grid gear; capacity reservations with down payments | 8 |
| Utilities & transmission operators (US IOUs, co-ops, EU TSOs) | HD Hyundai Electric | 345 to 765 kV power transformers for US utilities, partial advance and milestone billing | 8 |
| Utilities & transmission operators (US IOUs, co-ops, EU TSOs) | GE Vernova | Prolec GE transformers and grid gear; reservation-style frame agreements | 8 |
| Utilities & transmission operators (US IOUs, co-ops, EU TSOs) | Prysmian | HVDC cable frame agreements with EU TSOs (multi-$B), capacity reserved years ahead | 8 |
| GE Vernova | Reinhausen GmbH (Maschinenfabrik Reinhausen) | On-load tap changers for Prolec GE transformers; near-monopoly supplier sets lead time | 8 |
| NVIDIA | SK hynix | HBM3E/HBM4 supply agreements, volume and price set a year ahead | 8 |
| Taiwan Semiconductor Manufacturing Co. (TSMC) | ASML Holding | EUV scanner orders with customer down payments (~$200M per low-NA tool, ~$400M High-NA) | 8 |
| Airbus | Safran | CFM LEAP engines (GE/Safran 50/50), sold near cost; profit comes later from spares and shop visits | 8 |
| US Department of Defense (Department of War) | Kratos Defense & Security Solutions | MACH-TB 2.0 hypersonic test-bed program, up to $1.45B ceiling; task orders paid on flight-test milestones | 7 |
| Kratos Defense & Security Solutions | Stratolaunch | MACH-TB teammate: Talon-A reusable hypersonic flights bought per mission | 7 |
| Missile Defense Agency | Northrop Grumman | Glide Phase Interceptor development, cost-plus with award fee | 7 |
| Missile Defense Agency | Lockheed Martin | Next Generation Interceptor and C2BMC, cost-plus; Golden Dome ($25.6B FY26 start) layers add task orders | 7 |
| Space Development Agency | Rocket Lab | Tranche 2 Transport Beta (~$515M) + Tranche 3 Tracking (~$805M, 18 satellites, Dec 2025); firm-fixed-price, milestone-paid | 7 |
| US Department of Energy / NNSA | BWX Technologies | NNSA site management JVs and naval fuel/HEU down-blending, cost-plus fee | 7 |
| US Army (JPEO Armaments & Ammunition, PEO Missiles & Space) | General Dynamics (Electric Boat, Bath Iron Works, NASSCO) | 155mm projectile metal parts (Texas plant) ramp toward 100k shells/month, FFP plus facilitization money | 7 |
| Lockheed Martin | Karman Space & Defense | Missile and hypersonic structures, nosecones, shrouds; FFP production POs | 7 |
| RTX (Raytheon, Pratt & Whitney, Collins Aerospace) | Karman Space & Defense | Thermal protection, structures and energetic separation systems for interceptors; FFP lots | 7 |
| European NATO ministries of defence (DE, PL, UK, FR, Nordics, Baltics) | Kongsberg Gruppen | NASAMS air-defense and NSM missile orders, FFP with advances | 7 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | Caterpillar | Recip gensets and Solar turbines for backup and behind-the-meter prime power; deposits on multi-year frame orders | 7 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | NVIDIA | GPU and rack-scale system purchases committed quarters ahead | 7 |
| NVIDIA | King Yuan Electronics (KYEC) | Final and system-level test capacity for AI accelerators; tester capex co-planned | 7 |
| Taiwan Semiconductor Manufacturing Co. (TSMC) | ASE Technology Holding (incl. SPIL) | Outsourced CoWoS back-end (on-substrate) steps and test | 7 |
| Intel | ASML Holding | First High-NA EUV tools (EXE:5000/5200) for 14A development | 7 |
| Applied Materials | VAT Group | Vacuum gate and pendulum valves; VAT holds most of the market | 7 |
| Airlines, lessors & MRO shops | Airbus | Pre-delivery payments (roughly 20 to 30% before delivery) on an 8,000+ aircraft backlog | 7 |
| Airlines, lessors & MRO shops | Boeing | Pre-delivery payments on ~6,000 aircraft backlog | 7 |
| Stratolaunch | Ursa Major | Hadley liquid engines for Talon-A vehicles; build-to-order with long-lead deposits | 6 |
| US Department of Defense (Department of War) | Ursa Major | Navy and AFRL solid rocket motor and Draper engine development awards (tens of $M), FFP/OTA milestones | 6 |
| US Department of Defense (Department of War) | Castelion | Army/Air Force OTAs for Blackbeard low-cost hypersonic strike; milestone-paid prototypes | 6 |
| Missile Defense Agency | L3Harris Technologies (incl. Aerojet Rocketdyne) | HBTSS hypersonic tracking satellites, cost-plus prototypes moving to production | 6 |
| Space Development Agency | York Space Systems | Tranche 1 and 2 Transport Layer buses, firm-fixed-price milestones | 6 |
| Space Development Agency | L3Harris Technologies (incl. Aerojet Rocketdyne) | Tranche 1/2/3 Tracking Layer satellites, firm-fixed-price | 6 |
| Space Development Agency | Lockheed Martin | Tranche 1/2/3 Transport and Tracking satellites, firm-fixed-price | 6 |
| Space Development Agency | Northrop Grumman | Tranche 1/2 Transport and Tranche 3 Tracking satellites, firm-fixed-price | 6 |
| US Space Force (Space Systems Command) | United Launch Alliance | NSSL Phase 3 Lane 2 launches (~$5.4B), fixed price per mission; Vulcan cadence is the risk | 6 |
| Naval Sea Systems Command (incl. Naval Reactors interface) | BAE Systems | Mk 41 vertical launch systems and US ship repair yards, FFP and cost-plus task orders | 6 |
| US Department of Defense (Department of War) | TransDigm Group | Sole-source spare parts on FFP; DoD Inspector General has repeatedly flagged very high margins | 6 |
| European NATO ministries of defence (DE, PL, UK, FR, Nordics, Baltics) | Hanwha Aerospace | Poland K9 howitzer and Chunmoo rocket executive contracts, staged advance payments | 6 |
| Japan Ministry of Defense | Mitsubishi Heavy Industries | Upgraded Type-12 stand-off missiles, hypersonic glide projectiles, ships; cost-based contracts | 6 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | Cummins | Backup diesel/gas gensets (2 to 3.5 MW), frame agreements | 6 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | Vertiv Holdings | UPS, busway and liquid cooling for AI halls; advance billing on large backlog | 6 |
| Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | Schneider Electric | Switchgear, UPS and prefabricated power modules under multi-year frame agreements | 6 |
| Utilities & transmission operators (US IOUs, co-ops, EU TSOs) | Quanta Services | Transmission EPC master service agreements, monthly progress billing | 6 |
| Taiwan Semiconductor Manufacturing Co. (TSMC) | Entegris | Filters, purifiers, wafer carriers and CMP consumables, qualified per node then copy-exact | 6 |
| King Yuan Electronics (KYEC) | Advantest | SoC tester purchases (V93000) tied to AI accelerator test demand | 6 |
| Applied Materials | Ultra Clean Holdings (UCT) | Gas delivery and process subsystems contract manufacturing; build-to-forecast | 6 |
| Lam Research | Ichor Holdings | Gas and fluid delivery subsystems; Lam is the largest share of Ichor revenue | 6 |
| Airlines, lessors & MRO shops | Rolls-Royce Holdings | TotalCare power-by-the-hour: airlines pay per engine flying hour, cash comes in before shop visits | 6 |
| US Space Force (Space Systems Command) | Blue Origin | NSSL Phase 3 Lane 2 launches (~$2.4B) once New Glenn is certified | 5 |
| US Department of Defense (Department of War) | Anduril Industries | Air Force CCA Increment 1 (YFQ-44A), counter-drone and solid rocket motor OTAs; milestone payments | 5 |
| US Department of Defense (Department of War) | General Atomics (GA-ASI, GA-EMS) | CCA Increment 1 (YFQ-42A) and MQ-9 family, OTA and FFP | 5 |
| Taiwan Semiconductor Manufacturing Co. (TSMC) | Air Liquide | On-site nitrogen and UHP gas supply, 15+ year take-or-pay contracts | 5 |
| Airlines, lessors & MRO shops | TransDigm Group | Proprietary aftermarket spares via OEMs and distributors at sole-source prices | 5 |
| US Space Force (Space Systems Command) | SpaceX | NSSL Phase 3 Lane 2 launches (~$5.9B of $13.7B, 2025 to 2029), fixed price per mission | 4 |
| National Reconnaissance Office | SpaceX | Proliferated reconnaissance constellation built on Starshield (~$1.8B, 2021 onward) | 4 |
| NASA | SpaceX | Commercial crew, cargo and Starship lunar lander (HLS ~$4B), milestone payments | 4 |
| Airlines, lessors & MRO shops | HEICO | FAA PMA replacement parts sold 30 to 50% below OEM list; repeat consumable buying | 4 |

### Who banks who

| From | To | Terms | Pressure |
|---|---|---|--:|
| Defense Production Act Title III | L3Harris Technologies (incl. Aerojet Rocketdyne) | ~$216M DPA Title III award (2023) to expand Aerojet solid rocket motor capacity | 9 |
| Industrial Base Analysis & Sustainment (IBAS) / Navy SIB program | General Dynamics (Electric Boat, Bath Iron Works, NASSCO) | Submarine Industrial Base funds for supplier capacity, workforce and second-source castings around Electric Boat | 8 |
| Industrial Base Analysis & Sustainment (IBAS) / Navy SIB program | HII (Huntington Ingalls: Newport News, Ingalls) | SIB and shipbuilding workforce funds; FY26 reconciliation adds shipbuilding money (~$30.6B mandatory boost) | 8 |
| Berkshire Hathaway | Precision Castparts Corp. | Owner since 2016 ($37B deal); funds presses and foundries from Berkshire's balance sheet | 7 |
| CHIPS Program Office (Dept. of Commerce) | Intel | CHIPS award ~$7.9B (Nov 2024) converted in Aug 2025 into a ~10% US government equity stake (~$8.9B) | 6 |
| CHIPS Program Office (Dept. of Commerce) | Amkor Technology | ~$407M for Arizona advanced packaging and test campus | 6 |
| CHIPS Program Office (Dept. of Commerce) | SK hynix | ~$458M for Indiana HBM packaging plant | 6 |
| CHIPS Program Office (Dept. of Commerce) | Taiwan Semiconductor Manufacturing Co. (TSMC) | $6.6B grant plus up to $5B loans for Arizona fabs, milestone disbursement | 5 |
| CHIPS Program Office (Dept. of Commerce) | Micron Technology | ~$6.1B+ grants for Idaho and New York memory fabs | 5 |
| CHIPS Program Office (Dept. of Commerce) | Samsung Electronics (Memory + Foundry) | $4.75B for Taylor, Texas fab | 5 |
| CHIPS Program Office (Dept. of Commerce) | Entegris | Up to $75M for Colorado Springs materials plant | 5 |
| Brookfield Asset Management | Intel | Semiconductor Co-Investment Program: Brookfield funds 49% of Arizona fab build (~$30B project) for a share of output economics | 5 |
| Apollo Global Management | Intel | $11B for 49% of the Ireland Fab 34 joint venture, off Intel's balance sheet | 5 |
| Export-Import Bank of Korea | Hanwha Ocean | Refund guarantees on ship orders so buyers safely pay 20 to 40% before delivery | 5 |
| Export-Import Bank of Korea | HD Hyundai Heavy Industries | Refund guarantees and export loans for naval and commercial ship orders | 5 |
| Export-Import Bank of Korea | Hanwha Aerospace | Export credit lines to Poland that fund K9 and Chunmoo purchases | 5 |
| Allianz Trade (Euler Hermes) / German Hermes cover | Siemens Energy | German Hermes export credit cover for HVDC and turbine exports; also part of the 2023 EUR 7.5B state-backed guarantee frame | 5 |
| CHIPS Program Office (Dept. of Commerce) | GlobalFoundries | $1.5B for New York and Vermont capacity | 4 |
| Mubadala (Abu Dhabi) | GlobalFoundries | Majority owner (~80%); patient sovereign equity behind US/EU/SG fabs | 4 |
| Japan Bank for International Cooperation | Mitsubishi Heavy Industries | Buyer credit for overseas gas turbine and power plant projects using MHI equipment | 4 |
| Export-Import Bank of the United States | Boeing | Loan guarantees to foreign airlines buying Boeing jets; EXIM's largest historic exposure | 3 |
| Goldman Sachs | Firefly Aerospace | Lead underwriter of the Aug 2025 IPO (~$868M raised) | 3 |
| JPMorgan Chase | Firefly Aerospace | Joint lead underwriter of the Aug 2025 IPO | 3 |

### Who insures who

| From | To | Terms | Pressure |
|---|---|---|--:|
| HSB (Hartford Steam Boiler, Munich Re group) | Hyperscalers & AI data-center builders (Microsoft, Amazon, Google, Meta, Oracle, neoclouds) | Equipment breakdown cover on transformers, switchgear and chillers, with engineering inspection | 5 |
| HSB (Hartford Steam Boiler, Munich Re group) | Utilities & transmission operators (US IOUs, co-ops, EU TSOs) | Boiler and machinery / equipment breakdown, including large transformer failures | 5 |
| Munich Re | Taiwan Semiconductor Manufacturing Co. (TSMC) | Reinsurance layer on property damage and business interruption programs for fabs (syndicated; carrier illustrative) | 5 |
| Swiss Re (Corporate Solutions) | Quanta Services | Performance and payment surety bonds on transmission EPC (syndicate; carrier illustrative) | 4 |
| Global Aerospace | Rocket Lab | FAA-required third-party launch liability up to Maximum Probable Loss; customers insure payloads (carrier illustrative) | 4 |
| Lloyd's of London market (specialty syndicates) | Iridium Communications | Launch and in-orbit cover for constellation replenishment (syndicates; carrier illustrative) | 4 |
| AXA XL | GE Vernova | Construction all-risk and delay-in-start-up on turbine projects bought by owners/EPCs (carrier illustrative) | 4 |
| Starr Insurance Companies | HEICO | Aviation products liability on PMA parts (market placement; carrier illustrative) | 3 |

## Module 5. Countries, alliances, tariffs and ITAR

### United States (USMCA / NATO / Five Eyes / AUKUS)

The biggest buyer of all, with strict rules that only trusted American factories can make weapons parts. **Home base for cleared defense and space work: buy capacity in fragmented AS9100 shops and wrap it with finance and test.** Defense spend $1.0T.

- Tier-2 strengths: Thousands of AS9100 and NADCAP aerospace shops (Midwest, Texas, Southern California, Connecticut); Cleared ITAR facilities and DMEA trusted foundries; Munitions and energetics plants (Holston, Radford, Iowa, McAlester); Superalloy melt, casting and forging (PCC, Howmet, ATI, Carpenter); Semiconductor sub-fab and UHP delivery (UCT, Ichor, Entegris)
- Idle or fast capacity: Auto-supplier machining and castings in Michigan, Ohio, Indiana; Oil-field machine shops in Texas and Oklahoma with large-bore capability; Gulf Coast former shipyard workforce
- Legal borders: ITAR (22 CFR 120-130) for USML articles and technical data; EAR 600-series and 9x515 for military and space items; DFARS 252.225-7009 specialty metals: titanium, nickel and cobalt superalloys, certain steels melted in US or a qualifying country; Berry Amendment (10 USC 4862): strict domestic for textiles, food, hand tools; DFARS 252.225-7052: no Chinese, Russian, North Korean or Iranian magnets and tungsten (widening in 2027); CMMC 2.0 Level 2/3 phased into DoD contracts from Nov 2025; NAVSEA SUBSAFE and Level I for submarine parts; CHIPS guardrails: 10-year limit on expanding advanced capacity in China
- Tariffs and trade: Section 232: 50% on steel, aluminum and many derivatives incl. electrical-steel parts; Section 232: 50% on semi-finished copper (Aug 2025); Section 232 probes on semiconductors, aircraft parts, critical minerals, polysilicon, drones; Trade deals cap EU, Japan and Korea goods at 15%
- Government credit: DoD Office of Strategic Capital loans (2025 reconciliation credit subsidy supports up to ~$100B lending); DPA Title III grants and purchase commitments; Industrial Base Analysis and Sustainment (IBAS); US EXIM Make More in America and Supply Chain Resiliency; DOE Loan Programs Office (grid, nuclear); CHIPS grants and 35% advanced manufacturing investment credit; SBIR, STRATFI, TACFI and OTA prototypes
- Best wedges: Hypersonic TPS and carbon-carbon nosecone, shroud and fairing sub-assemblies; SDA satellite bus structures, harnesses, thermal straps and power units (build-to-print); FAA PMA and DER-repair aftermarket parts (HEICO playbook); 3D AI-chip burn-in & SLT capacity; Semi UHP gas and chemical delivery skids and sub-fab modules (Ichor/UCT challenger)

### Canada (USMCA / NATO / Five Eyes)

America's neighbor, allowed to help make many defense parts with far less paperwork. **Closest thing to domestic: the ITAR exemption and qualifying-country metal make it the easiest allied overflow.** Defense spend $45B.

- Tier-2 strengths: Montreal aerospace cluster (Pratt & Whitney Canada, Bombardier, Heroux-Devtek, CAE); Titanium and metal powders (Rio Tinto Sorel-Tracy, AP&C); Nuclear components (BWXT Canada); Space robotics and satellites (MDA Space)
- Idle or fast capacity: Ontario auto-parts machining hurt by tariffs; Hydro-powered aluminum smelters
- Legal borders: ITAR Canadian exemption (22 CFR 126.5) for many unclassified defense articles; Controlled Goods Program registration; DFARS qualifying country: specialty metals melted in Canada count; Defence Production Sharing Agreement with the US
- Tariffs and trade: USMCA-compliant goods largely exempt from 2025 US emergency tariffs (subject to court rulings); Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: Export Development Canada (EDC); Business Development Bank of Canada (BDC); Canada Infrastructure Bank; Canadian Commercial Corporation (government-to-government sales)
- Best wedges: SDA satellite bus structures, harnesses, thermal straps and power units (build-to-print); FAA PMA and DER-repair aftermarket parts (HEICO playbook); Hypersonic TPS and carbon-carbon nosecone, shroud and fairing sub-assemblies

### Mexico (USMCA)

Next-door factories that build electrical gear cheaply and ship it to the US without big tariffs. **Best for commercial grid and data-center power skids; avoid for ITAR and specialty-metal parts.** Defense spend $12B.

- Tier-2 strengths: Switchgear, transformer and wire-harness plants in Monterrey, Queretaro, Juarez (Prolec GE, WEG, Schneider, Eaton, Siemens Energy); Queretaro and Chihuahua aerospace cluster (Safran, GE, Bombardier, Honeywell); Low-cost precision machining and cable assembly under IMMEX
- Idle or fast capacity: New nearshoring industrial parks; Harness and electromechanical assembly lines
- Legal borders: Not a DFARS qualifying country: specialty metals for DoD cannot be melted here; ITAR work needs licenses (TAA/MLA); USMCA rules of origin set regional content for duty-free entry
- Tariffs and trade: USMCA-compliant goods largely exempt from 2025 US emergency tariffs; Section 232 steel and aluminum tariffs (50%) still apply; Mexico raised tariffs on non-FTA Asian imports (up to 50%) from 2026
- Government credit: Bancomext and Nafin; Plan Mexico incentives and accelerated depreciation; US EXIM and DFC for US-bound supply chains
- Best wedges: Insured HV power skids; Data-center power distribution skids; Commercial aero harnesses & cable assemblies

### United Kingdom (NATO / Five Eyes / AUKUS)

A close US partner that can now share many secret weapons projects without slow paperwork. **AUKUS makes it the most open door for sharing hypersonic and undersea work with the US.** Defense spend $85B.

- Tier-2 strengths: Submarines and naval reactors (BAE Barrow, Rolls-Royce Raynesway); Large forgings (Sheffield Forgemasters, state-owned since 2021); Aero engines and composites (Rolls-Royce, GKN); Energetics and countermeasures (Chemring, BAE Glascoed)
- Idle or fast capacity: Precision machining around Derby, Bristol and Lancashire; Small-satellite builders in Glasgow
- Legal borders: AUKUS Pillar II ITAR exemption (22 CFR 126.7) since Sept 2024 for authorized users; DFARS qualifying country; UK Strategic Export Controls
- Tariffs and trade: US-UK Economic Prosperity Deal (2025): 10% baseline, aerospace parts tariff-free; Steel and aluminum under separate quota terms
- Government credit: UK Export Finance (UKEF); National Wealth Fund; Defence and Security Accelerator (DASA); British Business Bank
- Best wedges: Hypersonic TPS and carbon-carbon nosecone, shroud and fairing sub-assemblies; Naval & submarine sub-assemblies (AUKUS); Energetics & SRM components

### Australia (Five Eyes / AUKUS)

A far-away partner with wide open test ranges and many of the special minerals weapons need. **Strong for hypersonic testing, munitions and minerals; a small industrial base, so pair it with US and UK shops.** Defense spend $40B.

- Tier-2 strengths: AUKUS submarine yards being built (Osborne, Henderson); Guided Weapons and Explosive Ordnance enterprise with Lockheed Martin and RTX; Hypersonic research heritage (HIFiRE, University of Queensland, Hypersonix); Rare earths and critical minerals (Lynas, Iluka)
- Idle or fast capacity: Mining-equipment fabrication shops in WA and Queensland; Huge open test ranges (Woomera)
- Legal borders: AUKUS Pillar II ITAR exemption since Sept 2024; DFARS qualifying country; Defence Trade Controls Act amendments (2024)
- Tariffs and trade: 10% US baseline tariff under the US-Australia FTA relationship; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: Export Finance Australia (EFA); National Reconstruction Fund (A$15B); Critical Minerals Facility; Defence Industry Development Grants
- Best wedges: Hypersonic flight-test services; Rare-earth magnet & mineral offtake; Munitions & SRM components

### Germany (NATO / EU)

Germany makes the special switches inside giant transformers and is turning car factories into defense factories. **Best for grid chokepoint parts and auto-to-defense conversion, with US tariffs capped at 15%.** Defense spend $120B.

- Tier-2 strengths: Tap changers and HV components (Reinhausen, Siemens Energy, Trench); Mittelstand precision machining, gears and bearings; EUV supply chain (Zeiss SMT, Trumpf lasers); Munitions and vehicles (Rheinmetall, KNDS, Diehl, Hensoldt); Industrial gases and chemicals (Linde, Merck KGaA)
- Idle or fast capacity: Auto-supplier plants converting to defense; Machine-tool makers with spare capacity
- Legal borders: DFARS qualifying country; German export controls (BAFA) and EU dual-use regulation; Debt-brake exemption for defense above 1% of GDP (2025)
- Tariffs and trade: US-EU deal (2025): 15% cap on most EU goods; aircraft and parts exempt; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: KfW and KfW IPEX; Euler Hermes federal export credit guarantees (Hermes cover); EU SAFE (EUR 150B defense loans) and EDIP; European Investment Bank
- Best wedges: Insured HV power skids; Tap-changer & bushing spares pool; Ammunition & energetics capacity

### France (NATO / EU)

France builds its own submarines, rockets and jet engines and likes parts without US strings attached. **Deep sovereign base that prefers ITAR-free parts; good for energetics and space sub-systems.** Defense spend $65B.

- Tier-2 strengths: Naval Group submarines and frigates; Safran engines, Dassault, Thales, MBDA missiles; ArianeGroup launchers and SRMs, Sodern star trackers; Aubert & Duval and Eramet superalloys and large forgings
- Idle or fast capacity: Aerospace subcontractors in Occitanie and Nouvelle-Aquitaine; Eurenco powder plant restart at Bergerac
- Legal borders: DFARS qualifying country; French war-materiel export licensing (CIEEMG); Strong preference for ITAR-free designs
- Tariffs and trade: US-EU deal (2025): 15% cap on most EU goods; aircraft and parts exempt; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: Bpifrance and Bpifrance Assurance Export; DGA advances and war-economy contracts; EU SAFE loans and EIB
- Best wedges: Hypersonic TPS & ablatives; Energetics capacity; Space sub-systems (star trackers, solar arrays)

### Italy (NATO / EU)

Italy has thousands of small precision workshops and one of Europe's big rocket-motor makers. **Strong machining districts and Avio motors; good allied overflow for NATO munitions and grid parts.** Defense spend $42B.

- Tier-2 strengths: Leonardo helicopters, electronics and aerostructures; Fincantieri naval and cruise yards; Avio solid rocket motors (and Avio USA); Precision castings and forgings districts; HV cables and transformers (Prysmian, Tamini)
- Idle or fast capacity: Machining districts in Lombardy and Emilia-Romagna; Spare shipyard space
- Legal borders: DFARS qualifying country; Law 185/90 arms export rules
- Tariffs and trade: US-EU deal (2025): 15% cap on most EU goods; aircraft and parts exempt; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: SACE; Cassa Depositi e Prestiti (CDP); SIMEST; EU SAFE loans
- Best wedges: HV cable & transformer components; SRM & motor-case capacity; Naval sub-assemblies

### Poland (NATO / EU)

Poland spends more of its money on defense than any other NATO country and needs factories fast. **Europe's fastest-rising defense spender, near 4.7% of GDP; buy capacity here for NATO munitions and grid gear.** Defense spend $55B.

- Tier-2 strengths: Fast-growing state defense group (PGZ, Huta Stalowa Wola) building Korean K2 and K9 under license; Rzeszow Aviation Valley (Pratt & Whitney, Lockheed PZL Mielec); Transformer factories (Hitachi Energy Lodz); Ammunition and TNT (Mesko, Nitro-Chem)
- Idle or fast capacity: Steel fabrication and machining shops in the southeast; New EU-funded defense plants
- Legal borders: DFARS qualifying country; EU dual-use and Polish export licensing
- Tariffs and trade: US-EU deal (2025): 15% cap on most EU goods; aircraft and parts exempt; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: BGK and the Armed Forces Support Fund; KUKE export credit; EU SAFE loans (Poland is the largest borrower)
- Best wedges: Munitions & energetics capacity; Transformer & switchgear assembly; Aerostructure machining

### Czechia (NATO / EU)

Czechia has some of Europe's busiest ammunition factories and many skilled metal workshops. **Small country with big ammunition makers and affordable skilled machinists.** Defense spend $9.0B.

- Tier-2 strengths: CSG (Czechoslovak Group) ammunition and vehicles; Explosia propellants and explosives; Aero Vodochody and precision aero machining; Auto-industry castings
- Idle or fast capacity: Skoda-ecosystem auto machining; Ammunition lines built for Ukraine supply
- Legal borders: DFARS qualifying country; Czech arms export licensing
- Tariffs and trade: US-EU deal (2025): 15% cap on most EU goods; aircraft and parts exempt; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: EGAP export insurance; National Development Bank (NRB); EU SAFE loans
- Best wedges: Ammunition & propellant capacity; Machined aerostructure parts

### Sweden (Nordics) (NATO / EU (Nordics: SE, NO, FI, DK))

The Nordic countries make excellent missiles and rocket motors and have huge empty places to test them. **Rich in rocket motors, missiles, steel and empty test ranges; an ideal allied partner for munitions and testing.** Defense spend $46B.

- Tier-2 strengths: Saab (Gripen, Carl-Gustaf, GlobalEye), Kongsberg (NSM, JSM missiles), Nammo (rocket motors, ammo), Patria; Powder and energetics (Nammo, Eurenco Karlskoga); Space ports (Esrange, Andoya); Specialty steel (SSAB, Sandvik, Outokumpu)
- Idle or fast capacity: Forestry and mining machine shops; Arctic test ranges (Vidsel, Esrange)
- Legal borders: All four are DFARS qualifying countries; Sweden and Finland joined NATO in 2023 to 2024; National export controls (ISP, Norwegian MFA)
- Tariffs and trade: US-EU 15% cap for SE, FI, DK; Norway faces a separate US rate; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: EKN and SEK (Sweden); Export Finance Norway (Eksfin); Finnvera; EIFO (Denmark); Nordic Investment Bank
- Best wedges: Rocket motor & energetics partnerships; Arctic hypersonic & launch test services; Specialty steel & armor

### Japan (US treaty ally)

Japan makes the special chemicals, films and giant metal parts that the whole world quietly depends on. **Owns hidden chip-material monopolies and big forging presses; a qualified partner for defense metals.** Defense spend $62B.

- Tier-2 strengths: Large forgings (Japan Steel Works) and titanium sponge (Toho Titanium, Osaka Titanium); Chip materials (Shin-Etsu, Sumco, JSR, TOK, Resonac, Ajinomoto ABF, Nittobo T-glass); Naval and heavy industry (MHI, KHI, JMU); HV equipment (Mitsubishi Electric, Toshiba, Hitachi)
- Idle or fast capacity: Shipyards below capacity outside the top builders; Machine-tool makers (Fanuc, DMG Mori, Okuma) with export capacity
- Legal borders: Defense equipment transfer rules relaxed in 2014, 2023 and 2024 (PAC-3 exports to the US); DFARS qualifying country; Japanese FEFTA export controls
- Tariffs and trade: US-Japan deal (2025): 15% cap plus a $550B Japanese investment pledge; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: JBIC and NEXI; Development Bank of Japan; METI economic-security subsidies (Rapidus, TSMC Kumamoto); Defense Production Base Strengthening Act (2023) funds
- Best wedges: TGV glass & substrate materials; Large forgings & castings offtake; Naval repair & sub-assemblies for the US 7th Fleet

### South Korea (US treaty ally)

Korea builds ships and giant transformers faster than anyone and wants to help fix American shipyards. **The fastest builder of ships and transformers on Earth; route Navy work through US yards.** Defense spend $46B.

- Tier-2 strengths: World No. 2 shipbuilder (HD Hyundai, Hanwha Ocean, Samsung Heavy) with naval lines; HV transformers (HD Hyundai Electric, Hyosung, LS Electric); Artillery and armor (Hanwha Aerospace K9, Hyundai Rotem K2); Memory fabs and test sockets (LEENO, ISC)
- Idle or fast capacity: Shipyard capacity for US Navy repair (Hanwha Philly Shipyard, MASGA); Mid-size yards (HJ Shipbuilding, K Shipbuilding)
- Legal borders: Not a DFARS qualifying country (reciprocal procurement talks ongoing); Byrnes-Tollefson (10 USC 8679) bars foreign construction of US Navy hulls; ITAR licenses required
- Tariffs and trade: US-Korea deal (2025): 15% cap; $350B investment pledge incl. $150B MASGA shipbuilding fund; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: KEXIM; K-sure; Korea Development Bank; K-Chips Act tax credits
- Best wedges: HV transformer & switchgear overflow; Naval MRO & hull blocks via US yards; High-current burn-in and test sockets and pogo pins (consumables)

### Taiwan (US partner (Taiwan Relations Act))

Taiwan makes most of the world's best chips and many of the tools that test them. **The center of chip test and packaging; partner here for semiconductor test consumables.** Defense spend $31B.

- Tier-2 strengths: TSMC and the densest chip supply chain on Earth; OSAT and test (ASE, KYEC, Chroma, WinWay, MPI); Substrates (Unimicron, Nan Ya PCB, Kinsus); Taichung machine-tool cluster
- Idle or fast capacity: Machine-tool and PCB capacity seeking non-China customers
- Legal borders: Not a DFARS qualifying country; N-1 rule keeps the most advanced node at home; US EAR controls on China-bound chips and tools
- Tariffs and trade: US reciprocal tariff about 15 to 20% (deal-dependent) with a Section 232 semiconductor tariff threat
- Government credit: Taiwan EXIM; National Development Fund; Industrial Innovation Act tax credits
- Best wedges: 3D AI-chip burn-in & SLT capacity; Probe card & socket consumables; Load-board fabrication

### India (US major defense partner / Quad)

India has many skilled engineers and big factories for transformers and forged metal at low cost. **Low-cost transformers, forgings and engineers; best for commercial work while US tariffs are unsettled.** Defense spend $82B.

- Tier-2 strengths: HV transformers and switchgear for export (Hitachi Energy India, Siemens, CG Power, BHEL); Forgings and castings (Bharat Forge, L&T); Naval yards (Mazagon Dock, GRSE, Cochin); Aero parts (HAL, Tata Advanced Systems, Azad Engineering)
- Idle or fast capacity: Forging presses and transformer lines with export headroom; Large engineering-services talent pool
- Legal borders: Not a DFARS qualifying country; ITAR licenses needed; iCET/TRUST and INDUS-X ease co-production; SCOMET export controls
- Tariffs and trade: US tariffs up to 50% from Aug 2025 (incl. a Russia-oil penalty); trade talks ongoing, check current rate
- Government credit: EXIM Bank of India; SIDBI; iDEX (Innovations for Defence Excellence); India Semiconductor Mission (50% fiscal support); Production-linked incentives
- Best wedges: HV transformer & bushing overflow; Forgings & castings for commercial aero and turbines; Engineering & digital qualification packets

### Turkey (NATO)

Turkey builds many drones and missiles but has trouble working on US weapons right now. **Capable and cheap, but US sanctions make it a poor fit for cleared US defense work.** Defense spend $30B.

- Tier-2 strengths: Drones (Baykar TB2, Akinci); Aselsan electronics, Roketsan missiles, MKE ammunition; Shipyards and steel
- Idle or fast capacity: Castings and machining for European auto
- Legal borders: DFARS qualifying country; CAATSA sanctions on SSB (2020) and F-35 removal restrict cleared US work
- Tariffs and trade: US reciprocal tariff about 15%; Section 232 steel and aluminum tariffs (50%) still apply
- Government credit: Turk Eximbank; SSB defense-industry funding; Development and Investment Bank of Turkiye
- Best wedges: Commercial castings & machining for EU customers

## Module 6. Twenty entry wedges, ranked

| # | Wedge | Division | Deal | Deals to $100M | Mo to 1st rev | Mo to $100M | Cert (mo) | Queue saved (mo) | Gross | Repeat | Insurable | SPV fit | Roll-up | Founder fit | Score |
|--:|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | Roll-up of transformer chokepoint components: bushings, tap-changer parts, radiators, retrofits | A commercial | $1.5M | 67 | 6 | 36 | 9 | 12 | 45% | 7 | 7 | 8 | 10 | 7 | 76.2 |
| 2 | Insured hot-swap spare transformer and switchgear pool (spares-as-a-service) | A commercial | $3M | 33 | 12 | 60 | 6 | 30 | 45% | 7 | 10 | 10 | 5 | 8 | 74.2 |
| 3 | 3 kW liquid-cooled burn-in and system-level test capacity as a service for AI chips | A commercial | $10M | 10 | 12 | 42 | 6 | 9 | 40% | 8 | 8 | 9 | 7 | 8 | 68.7 |
| 4 | Defense sole-source spares and obsolescence redesign (MIL-SPEC, DLA) | B cleared | $0.3M | 333 | 9 | 48 | 9 | 9 | 55% | 9 | 6 | 5 | 10 | 5 | 67.8 |
| 5 | Factory-built 15-38 kV e-house power skids for AI data centers | A commercial | $8M | 13 | 9 | 40 | 6 | 18 | 28% | 3 | 9 | 9 | 7 | 9 | 66.8 |
| 6 | FAA PMA and DER-repair aftermarket parts (HEICO playbook) | A commercial | $0.5M | 200 | 6 | 54 | 15 | 6 | 50% | 9 | 7 | 6 | 10 | 7 | 66.0 |
| 7 | Sub-fab vacuum pump, abatement and RF generator exchange pool | A commercial | $0.8M | 125 | 6 | 54 | 6 | 5 | 40% | 8 | 8 | 7 | 8 | 6 | 64.2 |
| 8 | 3 MW reciprocating genset and bridge-power skid integrator for data centers | A commercial | $12M | 9 | 10 | 36 | 6 | 18 | 20% | 5 | 9 | 9 | 5 | 7 | 62.2 |
| 9 | Hypersonic and supersonic ground-test qualification cells (arc-jet, thermal, vibe, shock) as a service | B cleared | $3M | 33 | 15 | 60 | 9 | 18 | 45% | 6 | 6 | 7 | 6 | 8 | 61.9 |
| 10 | NETA commissioning and HV testing as a service with digital test packets | A commercial | $0.5M | 200 | 3 | 54 | 3 | 4 | 35% | 8 | 7 | 4 | 8 | 6 | 59.9 |
| 11 | High-current burn-in and test sockets and pogo pins (consumables) | A commercial | $0.3M | 333 | 9 | 60 | 9 | 3 | 50% | 10 | 5 | 4 | 9 | 6 | 59.7 |
| 12 | MEMS probe card repair, rebuild and spares service | A commercial | $0.4M | 250 | 6 | 60 | 6 | 4 | 45% | 9 | 6 | 4 | 8 | 5 | 59.6 |
| 13 | Allied-built 69-230 kV power transformers under our nameplate with US final test | A commercial | $6M | 17 | 14 | 48 | 12 | 24 | 22% | 2 | 8 | 10 | 6 | 8 | 58.5 |
| 14 | SDA satellite bus structures, harnesses, thermal straps and power units (build-to-print) | B cleared | $3M | 33 | 9 | 48 | 9 | 6 | 28% | 4 | 7 | 8 | 8 | 7 | 56.6 |
| 15 | Semi UHP gas and chemical delivery skids and sub-fab modules (Ichor/UCT challenger) | A commercial | $2M | 50 | 12 | 48 | 12 | 6 | 22% | 6 | 7 | 7 | 8 | 6 | 52.3 |
| 16 | Hypersonic TPS and carbon-carbon nosecone, shroud and fairing sub-assemblies | B cleared | $4M | 25 | 18 | 60 | 18 | 12 | 35% | 4 | 5 | 8 | 9 | 8 | 51.0 |
| 17 | Space solar supply hedge: allied germanium substrate warehouse plus panel integration | B cleared | $5M | 20 | 15 | 54 | 12 | 9 | 25% | 5 | 6 | 9 | 6 | 7 | 50.9 |
| 18 | Solid rocket motor cases, insulation sub-assemblies and energetics prepay warehouse | B cleared | $6M | 17 | 18 | 54 | 18 | 12 | 25% | 5 | 5 | 9 | 7 | 7 | 46.4 |
| 19 | Submarine industrial base Tier-2: valves, machined castings and modules under NAVSEA | B cleared | $5M | 20 | 18 | 60 | 24 | 12 | 22% | 3 | 5 | 8 | 8 | 7 | 40.7 |
| 20 | Through-glass-via glass-core substrate pilot line (license plus make) | A commercial | $5M | 20 | 24 | 66 | 18 | 6 | 35% | 7 | 4 | 6 | 6 | 5 | 38.7 |

Score = weighted average of nine 0–10 sub-scores (speed to $10M ×1.5, certificate friction ×1, buyer queue saved ×1, gross margin ×1, repeat purchase ×1, insurability ×0.75, SPV fit ×1, roll-up potential ×1.25, founder fit ×1), × 10. Change the weights in the explorer.

### Roll-up of transformer chokepoint components: bushings, tap-changer parts, radiators, retrofits

Buy the small family companies that make the few parts every transformer needs, and help them make more.

- Why now: Bushings and tap changers are dominated by a handful of firms (Reinhausen, Hitachi, Trench) with long waits
- First customer move: Acquire one US bushing or radiator maker with OEM approvals
- Customers: Transformer OEMs; Utilities (aftermarket); Repair shops
- Where it can be built: United States; Canada; Mexico; Germany; Italy; Poland; India
- Credit SPV: Acquisition unitranche at 4-5x EBITDA plus OSC-style equipment loans for capacity
- Roll-up targets: HV condenser bushings; OLTC diverter switches; Transformer radiators; Grain-oriented electrical steel (GOES), high-permeability & laser-scribed grades
- Risks: Few targets; incumbent price response
- Equity $40M, SPV leverage 4.5x, year-3 EBITDA margin 32%

### Insured hot-swap spare transformer and switchgear pool (spares-as-a-service)

Like a spare tire club for giant electrical machines: members pay yearly, and if theirs breaks, we ship a spare fast.

- Why now: A failed large transformer can mean a 2-4 year outage; insurers and buyers both want spares they cannot get
- First customer move: Sign three hyperscaler campuses sharing one pool of 230/34.5 kV units
- Customers: Utilities; Hyperscalers; Industrial campuses
- Where it can be built: United States; Canada; Mexico
- Credit SPV: Equipment SPV owns spares, leases subscription access; insurer co-funds because pool cuts their BI losses
- Roll-up targets: Mobile substations; Transformer repair shops
- Risks: Standardizing ratings across members; capital intensity
- Equity $30M, SPV leverage 4x, year-3 EBITDA margin 35%

### 3 kW liquid-cooled burn-in and system-level test capacity as a service for AI chips

AI chips get cooked hot for hours to catch weak ones before they ship; we rent out the ovens.

- Why now: Chips at 1-3.5 kW overwhelm air-cooled testers; test capacity lags packaging capacity
- First customer move: Capacity contract with one custom-silicon team for a US test floor
- Customers: AI chip designers; Hyperscaler custom silicon teams; OSATs
- Where it can be built: United States; Taiwan; MY; Japan; South Korea
- Credit SPV: Test-rack equipment SPV backed by take-or-pay capacity contract from an IG chip buyer
- Roll-up targets: Burn-in boards; High-current sockets; Thermal heads and chillers
- Risks: Customer moves test in-house; tester OEM competition
- Equity $25M, SPV leverage 3x, year-3 EBITDA margin 30%

### Defense sole-source spares and obsolescence redesign (MIL-SPEC, DLA)

Make old but still-needed military spare parts that nobody else bothers to make anymore.

- Why now: Readiness is limited by missing spares; many legacy suppliers are closing
- First customer move: Acquire a small sole-source spares maker
- Customers: DLA; Army/Navy/Air Force sustainment; Primes
- Where it can be built: United States
- Credit SPV: Acquisition unitranche; little working-capital need
- Roll-up targets: Obsolete component makers; Qualified small machine shops
- Risks: DoD IG pricing scrutiny; reputation
- Equity $50M, SPV leverage 5x, year-3 EBITDA margin 40%

### Factory-built 15-38 kV e-house power skids for AI data centers

Pre-built boxes full of electrical gear that plug a data center into power, delivered in months instead of years.

- Why now: Switchgear waits of 80-120 weeks block AI campuses that are otherwise ready; buyers pay for speed
- First customer move: Take one neocloud's 20 MW phase, deliver UL-listed skids from Mexico and Texas shops with a hot-swap spare
- Customers: Hyperscalers; Neoclouds; Colocation developers; Data-center EPCs
- Where it can be built: United States; Mexico; Canada; South Korea; India; Germany; Poland
- Credit SPV: Hyperscaler 20-30% deposit plus SPV advancing 60% of bill of materials against the PO; HSB breakdown and LD wraps
- Roll-up targets: Vacuum interrupters; MV breaker mechanisms; Busway and enclosure shops
- Risks: Big OEMs cut lead times; UL listing of mixed-vendor assemblies
- Equity $15M, SPV leverage 3x, year-3 EBITDA margin 16%

### FAA PMA and DER-repair aftermarket parts (HEICO playbook)

FAA-approved copies of airplane parts that cost airlines less and arrive faster than the original brand.

- Why now: Engine shop visits are waiting on parts; airlines want cheaper alternatives to OEM list prices
- First customer move: Buy a small PMA holder and add parts using our test data
- Customers: Airlines; MRO shops; Lessors
- Where it can be built: United States; Canada; Mexico; United Kingdom; Germany; India
- Credit SPV: Acquisition debt for PMA holders; rotable inventory SPV for airline exchange
- Roll-up targets: Single-crystal & directionally-solidified superalloy airfoil castings; Small PMA holders; DER repair stations
- Risks: OEM warranty pushback; FAA approval time per part
- Equity $40M, SPV leverage 4x, year-3 EBITDA margin 30%

### Sub-fab vacuum pump, abatement and RF generator exchange pool

Keep spare pumps and power boxes ready so a chip factory never stops while one is being fixed.

- Why now: Every tool-down hour at a 2nm fab costs a fortune; US fabs lack local rebuild capacity
- First customer move: Exchange program for one US fab's dry pumps
- Customers: Fabs; WFE field service groups
- Where it can be built: United States; Taiwan; Japan; South Korea; SG; Germany
- Credit SPV: Rotable inventory SPV leased to fabs per tool-hour
- Roll-up targets: Pump rebuild shops; RF generator repair
- Risks: OEM service contracts (Edwards, Ebara)
- Equity $15M, SPV leverage 3x, year-3 EBITDA margin 25%

### 3 MW reciprocating genset and bridge-power skid integrator for data centers

Packages engine generators into ready-to-run power blocks so data centers can turn on before the grid connects.

- Why now: Grid interconnection waits of 3-7 years push AI campuses to on-site power
- First customer move: Bridge power for one 50 MW campus using allied engines packaged in Texas
- Customers: Hyperscalers; Neoclouds; Behind-the-meter IPPs
- Where it can be built: United States; Mexico; South Korea; Japan; Germany; FI
- Credit SPV: Engine slot prepayment SPV backed by offtake; power-as-a-service lease option
- Roll-up targets: Packaging and enclosure shops; Large gray-iron castings; Emissions aftertreatment
- Risks: Engine OEM allocation; air permits
- Equity $20M, SPV leverage 3x, year-3 EBITDA margin 13%

### Hypersonic and supersonic ground-test qualification cells (arc-jet, thermal, vibe, shock) as a service

Build giant hair-dryer and shake machines that copy the heat and shaking of hypersonic flight, and rent time on them.

- Why now: Government arc-jet and wind-tunnel queues run 12-24 months
- First customer move: Contract test hours with one new-entrant hypersonic company
- Customers: Primes; New hypersonic entrants; MDA; AFRL
- Where it can be built: United States; United Kingdom; Australia
- Credit SPV: Equipment SPV against DoD OTA test-hour commitments; OSC equipment loan
- Roll-up targets: Arc-jet facilities; Environmental test labs
- Risks: Government facility competition; capital intensity
- Equity $60M, SPV leverage 2x, year-3 EBITDA margin 35%

### NETA commissioning and HV testing as a service with digital test packets

Expert crews who test the electrical gear before it is switched on, so nothing blows up.

- Why now: Certified test technicians are a bottleneck to energizing new sites
- First customer move: Subcontract to one data-center EPC in Texas or Virginia
- Customers: Data-center EPCs; Utilities; Solar and storage developers
- Where it can be built: United States; Canada
- Credit SPV: Light: receivables ABL; roll-up financed with unitranche
- Roll-up targets: Regional NETA firms; Relay test shops
- Risks: Labor-bound; low barrier to entry
- Equity $8M, SPV leverage 2x, year-3 EBITDA margin 18%

### High-current burn-in and test sockets and pogo pins (consumables)

Tiny spring pins that touch every chip during testing; they wear out, so testers keep buying new ones.

- Why now: Higher current per pin and bigger packages wear sockets faster
- First customer move: Second-source one AI package socket at a test house
- Customers: OSATs; Test houses; Chip designers
- Where it can be built: United States; Taiwan; South Korea; Japan
- Credit SPV: Light; inventory ABL
- Roll-up targets: Pogo pin makers; Socket body molders
- Risks: Strong Korean/Taiwanese incumbents (LEENO, WinWay)
- Equity $15M, SPV leverage 2x, year-3 EBITDA margin 30%

### MEMS probe card repair, rebuild and spares service

Fix the tiny needle beds that check chips while they are still on the wafer, so fabs are not stuck waiting.

- Why now: AI wafers need 50,000+ pin cards with long waits from FormFactor and Technoprobe
- First customer move: Repair service for a US fab's probe fleet
- Customers: Fabs; OSATs; Test houses
- Where it can be built: United States; Taiwan; Japan; South Korea
- Credit SPV: Light; spares inventory ABL
- Roll-up targets: Probe repair shops; Space transformer substrates
- Risks: OEM IP and warranty restrictions
- Equity $10M, SPV leverage 2x, year-3 EBITDA margin 28%

### Allied-built 69-230 kV power transformers under our nameplate with US final test

We find good transformer factories in friendly countries, test every unit ourselves, and sell them under our name so utilities can trust them.

- Why now: US transformer lead times of 2-4 years and ~80% import reliance; utilities need approved second sources
- First customer move: Win a co-op or municipal utility with a 115 kV GSU built in Korea or India, tested in the US
- Customers: Utilities; Data-center substations; Renewable developers
- Where it can be built: United States; South Korea; India; Mexico; Turkey; Poland; Japan
- Credit SPV: GOES and copper prepayment warehouse funded by ECAs (KEXIM, EXIM) and private credit against utility POs
- Roll-up targets: Grain-oriented electrical steel (GOES), high-permeability & laser-scribed grades; HV condenser bushings; OLTC diverter switches
- Risks: Section 232 tariffs on transformers; utility approval cycles
- Equity $25M, SPV leverage 3.5x, year-3 EBITDA margin 14%

### SDA satellite bus structures, harnesses, thermal straps and power units (build-to-print)

Make the frames, wires and power boxes inside military satellites so builders can make hundreds faster.

- Why now: SDA buys satellites in waves every two years; primes need extra capacity per tranche
- First customer move: Harness and structure lot for a Tranche 3 prime
- Customers: Rocket Lab; York Space; L3Harris; Lockheed Martin; Northrop Grumman
- Where it can be built: United States
- Credit SPV: Milestone-backed SPV against FFP tranche subcontract; long-lead parts prebuy
- Roll-up targets: Radiation-hardened & rad-tolerant FPGAs / processors; Harness shops; Honeycomb panel makers
- Risks: Tranche-to-tranche lumpiness
- Equity $15M, SPV leverage 2.5x, year-3 EBITDA margin 16%

### Semi UHP gas and chemical delivery skids and sub-fab modules (Ichor/UCT challenger)

The super-clean plumbing that carries special gases into chip machines, built by a new, faster supplier.

- Why now: US fab build-out needs local, qualified sub-fab capacity; copy-exact rules reward the first qualified vendor
- First customer move: Qualify one bulk-specialty-gas skid at a US fab expansion through the fab EPC
- Customers: Fabs (TSMC AZ, Intel, Samsung Taylor, Micron); WFE OEMs; Fab EPCs
- Where it can be built: United States; Taiwan; Japan; South Korea; SG; MY; Germany
- Credit SPV: Component kitting warehouse (valves, regulators, PFA) against fab EPC POs; CHIPS 35% credit
- Roll-up targets: UHP weld and orbital-weld shops; PFA fittings; High-purity regulators
- Risks: 12-month qualification; copy-exact lock-out if late
- Equity $20M, SPV leverage 2.5x, year-3 EBITDA margin 15%

### Hypersonic TPS and carbon-carbon nosecone, shroud and fairing sub-assemblies

Make the heat shields that stop super-fast missiles from melting, like sunscreen for a rocket.

- Why now: Few US carbon-carbon sources; hypersonic programs moving from test to production
- First customer move: Build-to-print shroud for a MACH-TB or Karman program
- Customers: Lockheed Martin; RTX; Northrop Grumman; Kratos; Karman; Castelion
- Where it can be built: United States
- Credit SPV: Preform and fiber prepayment warehouse against prime POs; DPA Title III co-funding for furnaces
- Roll-up targets: Aerospace PAN precursor & high-modulus carbon fiber; CVI densification furnaces; Ablative resin suppliers
- Risks: ITAR facility clearance; long densification cycles
- Equity $40M, SPV leverage 2x, year-3 EBITDA margin 22%

### Space solar supply hedge: allied germanium substrate warehouse plus panel integration

Satellite solar panels need a rare metal mostly sold by China; we keep a safe stock from friendly countries.

- Why now: China restricts germanium exports; constellation demand is surging
- First customer move: Consigned germanium supply contract with one cell maker
- Customers: Satellite primes; Solar cell makers (Rocket Lab SolAero, Spectrolab, Azur)
- Where it can be built: United States; Canada; Germany; BE; Japan
- Credit SPV: Germanium stockpile SPV with DPA or OSC support; consignment to cell makers
- Roll-up targets: Germanium wafers (space-solar substrate); Coverglass; Panel laydown
- Risks: Price swings; small market
- Equity $35M, SPV leverage 3x, year-3 EBITDA margin 15%

### Solid rocket motor cases, insulation sub-assemblies and energetics prepay warehouse

Missiles need rocket motors, and motors need strong tubes and special salts; we stock the salts and make the tubes.

- Why now: SRM duopoly is the main limit on missile output; DoD is funding new sources
- First customer move: Second-source motor cases for a tactical missile SRM
- Customers: Northrop Grumman; L3Harris Aerojet; Anduril; Ursa Major; X-Bow
- Where it can be built: United States
- Credit SPV: Ammonium perchlorate and HTPB warehouse SPV; DPA Title III and OSC for case-winding equipment
- Roll-up targets: Ammonium perchlorate (AP) oxidizer; Motor case forging and winding; EPDM insulators
- Risks: Explosive-safety siting; customer concentration
- Equity $50M, SPV leverage 2.5x, year-3 EBITDA margin 18%

### Submarine industrial base Tier-2: valves, machined castings and modules under NAVSEA

Help build parts for submarines, which the Navy needs twice as fast as factories can make them today.

- Why now: Virginia-class output near 1.2 boats/yr vs 2.0 needed plus Columbia; SIB money is flowing
- First customer move: Qualify one Midwest machine shop network for Level I valve bodies
- Customers: General Dynamics Electric Boat; HII Newport News; Curtiss-Wright; Bechtel Plant Machinery
- Where it can be built: United States
- Credit SPV: SIB grants plus OSC equipment loans; material prepay against EB and HII POs
- Roll-up targets: Large closed-die & heavy open-die forgings (30,000–60,000-ton presses); Large bronze and steel castings; Certified nuclear welding shops
- Risks: Longest certification; low margins
- Equity $40M, SPV leverage 2x, year-3 EBITDA margin 15%

### Through-glass-via glass-core substrate pilot line (license plus make)

A new kind of chip base made of glass that stays flat and lets more wires through.

- Why now: Organic ABF substrates warp at AI package sizes; glass cores target 2028+
- First customer move: Joint pilot with an OSAT and a glass maker
- Customers: AI chip designers; OSATs; Substrate makers
- Where it can be built: United States; South Korea; Japan; Germany; Taiwan
- Credit SPV: CHIPS credit plus equipment SPV once a customer offtake exists
- Roll-up targets: Laser via drilling; Glass panels; Ajinomoto build-up film (ABF)
- Risks: Yield and reliability still unproven at scale (physics risk on day one)
- Equity $80M, SPV leverage 1.5x, year-3 EBITDA margin 20%

### The conglomerate playbook

**Division A: Commercial Power, Compute & Semi Infrastructure.** Synthetic Tier-1 nameplate for power skids, allied transformers and spare pools, plus test-as-a-service and sub-fab exchange for fabs and AI chips, built across US and allied Tier-2 shops Customers: Hyperscalers, neoclouds, utilities, fabs, OSATs, airlines. First wedges: Factory-built 15-38 kV e-house power skids for AI data centers; Insured hot-swap spare transformer and switchgear pool (spares-as-a-service); 3 kW liquid-cooled burn-in and system-level test capacity as a service for AI chips; Roll-up of transformer chokepoint components: bushings, tap-changer parts, radiators, retrofits.

**Division B: Cleared US/AUKUS Defense, Hypersonics & Space Systems.** ITAR-cleared US build-to-print sub-assemblies, qualification test cells and sole-source spares for missiles, hypersonics, submarines and SDA satellites Customers: Primes, new-entrant defense companies, SDA primes, DLA, MDA. First wedges: SDA satellite bus structures, harnesses, thermal straps and power units (build-to-print); Hypersonic and supersonic ground-test qualification cells (arc-jet, thermal, vibe, shock) as a service; Hypersonic TPS and carbon-carbon nosecone, shroud and fairing sub-assemblies; Defense sole-source spares and obsolescence redesign (MIL-SPEC, DLA).

Shared engine:

- **Digital qualification engine**: Automated AS9102 FAIR, CMM, ultrasonic, X-ray/CT, IEEE impulse, TDR and burn-in logs tied to every serial number; becomes performance-based payment evidence and insurer underwriting data
- **Merchant-bank SPV architecture**: Bankruptcy-remote material, slot and equipment SPVs funded by private credit, ECAs, OSC and DOE LPO against investment-grade POs
- **Insurance and spare-pool desk**: Placed programs with Munich Re/HSB, Swiss Re and Lloyd's for LD, warranty, breakdown, excursion and launch risks, backed by hot-swap spares
- **Audited Tier-2 network graph**: Live capacity, certification and quality data on vetted shops across US, USMCA, NATO, Japan, Korea, Taiwan and India
- **Chokepoint M&A radar**: Uses order and lead-time telemetry from Layers 1-3 to find sole-source Tier-3 makers worth buying at 10-14x EBITDA

Phases:

- **Prove one unit** (0-9, $0 to first PO): Pick two wedges: power skid (Div A) and SDA bus harness/structures (Div B); Sign 5-8 audited Tier-2 shops; build the FAIR/NDT data pipeline; Place first insurance wrap and a $25-50M material warehouse line
- **$10M: one wedge per division** (9-24, $10M GAAP principal revenue): Deliver first skids with hot-swap spare and LD cover; Launch burn-in test floor under a take-or-pay contract; Acquire first chokepoint business (bushings or PMA holder)
- **$100M: two divisions, SPV live** (24-54, $100M): Scale SPV to $300-500M with private credit and ECA co-lenders; Add spare pool subscription and hypersonic test cells; Two to four bolt-on acquisitions at 10-14x EBITDA
- **$1B: nameplate and roll-up** (54-108, $1B): Our nameplate on utility, hyperscaler and prime approved-vendor lists; Roll-up portfolio delivering 40%+ EBITDA on sole-source parts; Off-balance-sheet SPVs exceed $2B; insurance capacity grows with loss data

## Module 7. Graph schema

`hard_tech_atlas.json` holds: `meta`, `takeaways` (10), `sectors` (26), `budget_waterfall`, `companies` (196), `systems` (8), `bottleneck_nodes` (160), `flows` (336), `entities` (43), `plumbing`, `countries` (16), `wedges` (20), `playbook`, `subsurface_reference`. Ids join everything: `flows[].from_id/to_id` point at companies, entities, bottleneck nodes or systems; `bottleneck_nodes[].sole_source_owners` point at company ids.

## Reference only: subsurface drilling and fuel cells

These companies dig deep or make fuel cells; we only note them as customers for the power gear we care about.
