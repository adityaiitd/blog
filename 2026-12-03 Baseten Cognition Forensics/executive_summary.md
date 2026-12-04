# Baseten and Cognition: forensic pre-IPO financial review

Research cutoff: 2026-12-03. All figures are USD.

Neither company has published audited or recognized revenue. Every revenue, margin, loss and cash figure below is either a company claim (class B), a reported leak (C), a calculation from verified inputs (D) or a model output (E). The model sits in `financial_model.xlsx`, and every number in it traces back to `evidence.csv`.

Classes: **A** primary filing · **B** company or executive statement · **C** credible reporting of non-public data · **D** calculated from verified data · **E** modelled · **F** unverified.

## 1. Comparison table

How to read the table:
- The three values in each cell are **bear / base / bull** scenarios (Low, Base and High in the workbook). Base is in bold.
- For multiples the bear case gives the *higher* multiple.
- Bear and bull are coherent scenarios. The 10,000-run Monte Carlo 90% intervals are narrower (notes below the table), because the draws are independent.

| Metric | Period | Baseten | Class | Cognition | Class |
|---|---|---|---|---|---|
| Valuation, latest round (post-money) | 2026-12-03 | $26B / **$30B** / $30B (two tranches) | B/C | **$78B** (includes the new money) | B/C |
| Primary capital raised | Jan-2024 to Dec-2026 | **$5.06B** (incl. $1.50B Series F, $3.0B Series G) | A/B | **$6.6B+** (excl. undisclosed Mar-2025 round) | B/D |
| Annualized run-rate | Nov-2026 | $2.0B / **$2.7B** / $3.5B | D/E | **over $1.4B** (company) | B |
| Recognized revenue | CY2026 | $0.92B / **$1.31B** / $1.74B | E | $0.56B / **$0.65B** / $0.73B | E |
| Gross margin | CY2026 | 13% / **22%** / 32% | E (D unit-cost check) | 15% / **30%** / 44% | E |
| Gross profit | CY2026 | $119M / **$285M** / $553M | E | $84M / **$199M** / $320M | E |
| Cash opex excl. SBC (incl. training compute) | CY2026 | $321M / **$262M** / $227M | E | $1,035M / **$788M** / $588M | E |
| of which training / research compute | CY2026 | $77M / **$51M** / $38M | E | $740M / **$560M** / $402M | E |
| Stock-based compensation | CY2026 | $160M / **$100M** / $60M | E | $186M / **$131M** / $75M | E |
| EBITDA (before SBC) | CY2026 | -$201M / **+$23M** / +$326M | E | -$951M / **-$590M** / -$269M | E |
| Net income | CY2026 | -$350M / **-$49M** / +$312M | E | -$1,094M / **-$660M** / -$265M | E |
| Annual cash burn (negative FCF) | CY2026 | $500M / **$174M** / cash-generative $312M | E | $917M / **$472M** / $41M | E. Reported "could reach $800M" (C) |
| Average monthly burn | CY2026 | $42M / **$14M** / -$26M | E | $76M / **$39M** / $3M | E |
| Compute commitments | at 2026-12 | ≥ **$165M** TCV named (A); **~$517M** identifiable (A + D/E); total undisclosed. Annualized compute bill ~$2.2B (E) | A/D/E | Not disclosed. NVIDIA cluster lease "hundreds of millions of dollars annually" (C); 2026 compute spend ~**$1.0B** (E) | C/E |
| Cash | 2026-02-01 | ≥ **$386M** in one money-market fund | D | not observable | n/a |
| Cash | 2026-12-31 | $4.46B / **$4.82B** / $5.35B | E | $5.63B / **$6.16B** / $6.67B | E |
| Runway at Dec-2026 burn | months | 84 / **>400** / cash-generative | E | 56 / **146** / cash-generative | E |
| EV / recognized revenue | CY2026 | 27.8x / **19.2x** / 14.2x | D/E | 130x / **110x** / 98x | D/E |
| EV / gross profit | CY2026 | 214x / **88x** / 45x | D/E | 864x / **361x** / 223x | D/E |
| EV / exit run-rate | Dec-2026 | 12.1x / **8.7x** / 6.5x | D/E | 50x / **48x** / 46x | D/E |

Notes on the table:
- EV is the headline post-money valuation less modelled year-end-2026 cash. No debt has been found for either company.
- Year-end cash assumes both December 2026 rounds were fully primary and funded in December. That has not been verified.
- Monte Carlo 90% intervals (p05 to p95):
  - Baseten: CY2026 revenue $1.14-1.48B, EBITDA -$57M to +$86M, FCF -$329M to -$75M.
  - Cognition: CY2026 revenue $0.60-0.69B, EBITDA -$709M to -$524M, FCF -$599M to -$383M.

## 2. Ten non-obvious findings

**1. Baseten's own cash shows up in a mutual-fund filing, and it caps lifetime burn (A/D).** An HSBC U.S. Government Money Market Fund prospectus supplement lists "HSBC FBO Baseten Labs Inc" as owning 9.38% of the fund's Intermediary Service Class as of 2026-02-01. The class had $4,116,855,585.70 of net assets on 2026-01-31 (N-MFP3 0001410368-26-010391), so Baseten held about **$386M** in that one fund. By then it had raised about $585M including the Jan-2026 Series E. Lifetime cash consumption to Jan-2026, including acquisitions and supplier prepayments, was therefore **at most about $200M**. This is a hard floor on cash, not a full balance.

**2. Baseten's only hard cost datapoint is $4.51 per B300 GPU-hour (A/D).** WhiteFiber's 10-Q names "BaseTen Labs, Inc." for 1,392 NVIDIA B300 GPUs over 36 months, about $165.2M. That works out to $4.51 per GPU-hour, or about $55M a year once live. Baseten's highest list price is $9.98/hr, for a B200.
- At a 35% enterprise discount and 92% billable use, the margin on resold capacity is about **19%** (GPU_Unit_Econ sheet).
- This was derived independently of the unverified "17% gross margin" rumor and lands in the same place.
- Economically, Baseten looks more like a GPU reseller with a strong software layer than a software company.

**3. Baseten probably has a second, unnamed WhiteFiber order, and some suppliers are fragile (A/D).**
- WhiteFiber's Q3 10-Q describes "two service orders with a new customer" (1,392 and 968 B300 GPUs). The first is the order already named as Baseten. That makes about 2,360 GPUs and about $280M TCV.
- Bit Digital, WhiteFiber's parent, repeats the same text. It is counted once.
- ChronoScale, formerly the exoskeleton maker Ekso Bionics, signed a 3-year, about 4 MW deal with Baseten on 2026-08-28. Delivery depends on ChronoScale obtaining financing, with penalties or credits if it misses milestones.
- Identified commitments (about $0.5B TCV) cover less than a tenth of Baseten's modelled annual compute bill (about $2.2B at the Dec-2026 run-rate). Most of its supply contracts are not public.

**4. Baseten's Series F was primary cash, and the Form D shows the board (A).** The Form D filed 2026-06-30 reports $1,096,448,855 sold of a $1,499,995,892 offering to 41 investors, first sale 2026-06-15, with no sales commissions. T. Rowe Price funds paid $268.0863 per share, which implies about 48.5M fully diluted shares at the $13B tranche or 41.0M at the $11B tranche. The filing lists investor Sarah Guo (Conviction) as both "Executive Officer" and "Director". That looks like a filing error, but it is on the record. Her "more than $1B of revenue in 2026" remark is investor commentary, not company guidance.

**5. Baseten has never given an absolute revenue number, and its growth multiples do not fit one path (B/C).**
- The only absolute figures are leaks: about $200M and about $600M annualized revenue in Dec-2025 and Mar-2026 (The Information, C). Sacra repeats them, which is not a confirmation.
- The company's multiples cannot all be true on that path: "6x" (fiscal year to Jan-2025), "10x" (Sep-2025), "~20x" (Jun-2026), "30x" (May-2026 podcast), "3x since our last fundraise" (Dec-2026).
- The Series G "3x" implies roughly $2.0-3.5B of run-rate today. See contradictions C-B1 and C-B2.

**6. Baseten is capacity-bound and moving compute onto its balance sheet (B).**
- From 2026-12-03 its Model APIs return "529 Overloaded" when capacity runs out.
- Job posts from Sep to Nov 2026 say the GPU fleet "will more than double over the next six months". They also say Baseten now designs and builds its own "basemetal" clusters (with Dell, Lenovo, Pegatron and Supermicro), sources "data center and powered land", and that "every day a cluster is late is contracted capacity we cannot sell".
- The CEO says new B200 capacity needs 3-5 year contracts with 20-30% of the contract value prepaid.
- So the $4.5B raised in H2 2026 most likely funds prepayments and hardware, not operating losses. No debt facility was found.

**7. Some of Baseten's growth runs through other companies' bills (B).** Several channels raise the question of whether revenue is booked gross or net:
- Microsoft Foundry, billed through Azure against customers' Azure commitments (MACC).
- The OpenAI B2B marketplace, where customers spend OpenAI commitments on Baseten-served models.
- The AWS and Google Cloud marketplaces.
- The Frontier Gateway "revenue sharing" with model labs such as Poolside and Writer.
- Self-hosted licences, where the customer pays its own cloud for compute.

How a principal-versus-agent test treats these channels could move reported revenue a long way from the "ARR" in press releases.

**8. Cognition's $78B round priced far above its secondary market (A/C/D).**
- Robinhood Ventures Fund I's N-CSR shows it bought 37,679 Cognition Series E shares on 2026-09-04 for $7,999,998, i.e. **$212.32 per share**. At $48B that implies about 226M fully diluted shares.
- Nasdaq Private Market's indicative price on 2026-11-19 was $206.17, with a last trade at $234 and a best bid of $260.80.
- Two weeks later the $78B round implies about **$332-345 per share**, a 56-62% step-up in three months.

**9. Cognition's burn is a choice to train models on Chinese open-weight bases (B/C/E).**
- In Sep-2025 Cognition said its lifetime net burn was under $20M. A year later The Information reported burn "could" reach $800M in 2026, mostly to lease NVIDIA servers.
- The model puts 2026 training and research compute at about $560M (E). Without it, the product business is roughly **EBITDA-breakeven** at the Dec-2026 run-rate (Scale_Economics sheet).
- SWE-1.7 and SWE-2 are post-trained from Moonshot AI's Kimi K2.7 and K3 open-weight models. The Kimi K3 licence requires displaying "Kimi K3". SWE-2 Flash builds on Thinking Machines' Inkling-Small.
- Separately, a U.S. directive suspended Anthropic's Fable 5 for all customers on 2026-06-12, a model Devin used.
- Both are model-supply and regulatory risks an IPO prospectus would have to disclose.

**10. Cognition's headline run-rate overstates both history and organic growth (B/D).**
- CY2026 recognized revenue is modelled at about $0.65B, only 44% of the Dec-2026 exit run-rate, because most growth came in H2.
- The "from $73M to $500M+" story starts from Devin alone. The combined base at the Windsurf merger was about $155M, $82M of it Windsurf, so the organic multiple to Jul-2026 is about 3.2x.
- A 30-40% usage-price cut around 2026-09-28 made the run-rate dip ("revenue dropped at first", CEO).
- The CEO's own target of about $1.6B by end-January 2027 implies monthly growth slowing from about 17% to about 7%.
- Federal revenue is immaterial: USASpending shows $443,629 across five awards, mostly Windsurf licences sold through resellers.

## 3. Answers to the seven questions

**1. What is the real revenue?** It is unknown, because no recognized revenue has been disclosed by either company. Model estimates for calendar 2026:
- **Baseten:** about **$1.31B** (bear $0.92B, bull $1.74B), with a Nov-2026 run-rate of about **$2.7B** ($2.0-3.5B). The anchors are The Information's leaked monthly-revenue figures (C) and the company's own growth multiples (B).
- **Cognition:** about **$0.65B** ($0.56-0.73B) against a company-stated run-rate of "over $1.4B" (B). Cognition has never defined "run-rate".

**2. How much gross profit do they keep?**
- **Baseten:** about 22% gross margin in 2026 (13-32%), or about **$285M** of gross profit. The unit-cost evidence (D) points to thin resale margins.
- **Cognition:** about 30% blended (15-44%), or about **$199M**. The only margin datapoints are an unattributed "enterprise ~50%" (F) and Windsurf's "very negative" margin before the deal (C).
- Both margins are modelled (E). Neither company has disclosed one.

**3. What are the actual losses?**
- **Baseten:** near EBITDA breakeven in the base case (+$23M; bear -$201M). Net loss is about -$49M after about $100M of stock compensation and depreciation. Cash burn of about $174M comes mostly from supplier prepayments and owned hardware.
- **Cognition:** EBITDA about **-$590M**, net loss about **-$660M** and cash burn about **-$472M** (bear -$917M), against a reported "could reach $800M" (C). Training compute is most of the loss.

**4. How much capital do they need?** Neither needs new money for 2027 in any scenario, if the December rounds were primary and have been funded:
- **Baseten:** about $4.8B of cash at year-end 2026.
- **Cognition:** about $6.2B.

What remains is commitment risk, not liquidity risk:
- Baseten's multi-year GPU contracts and prepayments, plus self-build capex.
- Cognition's cluster leases.

Both are undisclosed in size. Cognition's bear case burns about $1.5B in 2027 and still ends 2027 with more than $4B.

**5. Are unit economics improving?** Not proven for either company.
- **Baseten:**
  - List GPU prices fell about 35% since Feb-2024 (H100 $9.98 to $6.50/hr).
  - Flagship token prices rose with model size (Kimi K3 output $15/M vs K2 $2.50).
  - Supply costs are locked in for 3 years.
  - Unverified reports say margin guidance was cut.
  - Utilization is already in the mid-90s, so there is little slack left to gain.
- **Cognition:**
  - Moving traffic to its own SWE models served on Cerebras, Fireworks and CoreWeave Vera Rubin (4.8x throughput, A) should lower cost per task.
  - But it cut usage prices 30-40%, and nothing public shows whether cost fell faster.

**6. Profitability at $5B and $10B of revenue?** These are judgement cases on the Scale_Economics sheet, not forecasts. Operating margin after SBC:
- **Baseten:** about **7%** at $5B (bear -4%, bull 25%) and about **15%** at $10B (bear 4%, bull 31.5%). The cap is the GPU cost line. Owning clusters is the main lever.
- **Cognition, keeping its model-training programme:** about **-10%** at $5B and **8%** at $10B.
- **Cognition, without proprietary model development:** about **10%** at $5B and **23%** at $10B (bull 41%). That only holds if open or bought models keep gross margin near 45-50%. If it has to buy frontier APIs at their prices, margin falls toward the Windsurf precedent (bear case -13% at $5B).

**7. What remains unverifiable?**
- Recognized revenue, gross margin, cash balances (apart from Baseten's Feb-2026 floor), net loss and stock compensation, for both companies.
- How each company defines "ARR" or "run-rate".
- Customer concentration. Cursor's share of Baseten is only a rumor (28-57%, F).
- The total size, prepayment terms and take-or-pay status of compute commitments.
- Whether the December 2026 rounds were partly secondary, and whether they have been funded.
- Cognition's Windsurf purchase price and consideration mix (reported about $250M, C).
- Cognition's spend with Anthropic and OpenAI.
- Any debt or lease financing.

## 4. Review status

ADVERSARIAL_PLACEHOLDER

## 5. Files

| File | What it holds |
|---|---|
| `evidence.csv` | 324 curated datapoints with source, exact quote, as-of and published dates, method, class, confidence, de-duplication group and review status |
| `counterparty_contracts.csv` | 123 supplier, customer, partner, investor and acquisition records. Only three Baseten contracts enter the commitment total; the parent and subsidiary disclosure is counted once |
| `revenue_history.csv` | Monthly and quarterly run-rate and recognized revenue, 2024-2027, bear/base/bull, with observed anchors flagged |
| `financial_model.xlsx` | Formula-driven model: Assumptions (scenario switch in C3), monthly P&L and cash for each company, Annual, Scale_Economics, GPU_Unit_Econ, Calibration, MonteCarlo, Evidence |
| `contradictions.md` | 30 documented conflicts and how each was handled |
| `research.py` | Reproducible pipeline: EDGAR Form D and full-text search, counterparty filings, web capture, hashing and dedup, curation, evidence DB, graph, retention |
| `model.py`, `build_xlsx.py`, `model_inputs.json` | Python model (scenarios plus 10,000-run Monte Carlo) and workbook builder. The Excel output matches Python to the cent |
| `documents_index.csv`, `source_documents/` | 461 hashed source documents; oversized ones kept as hashed excerpts |
| `entities.csv`, `relationships.csv`, `evidence.duckdb` | Entity-resolution graph (68 entities, 79 edges) and a queryable database of every table |
| `research_log.jsonl` | Every fetch, block, rejection, curation and model run |
