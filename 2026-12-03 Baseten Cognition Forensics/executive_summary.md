# Baseten and Cognition: forensic pre-IPO financial review

Research cutoff: 2026-12-03. All figures are USD. Periods marked CY are calendar years. Baseten's fiscal year ends in January (CNBC), so its own FY2027 would run Feb-2026 to Jan-2027.

Neither company has published audited or recognized revenue. Every revenue, margin, loss and cash figure below is a company claim (B), a reported leak (C), a calculation from verified inputs (D) or a model output (E). The model is `financial_model.xlsx`, and every input traces to `evidence.csv`. An independent adversarial review tested 20 conclusions. Section 4 lists what it changed.

Classes: **A** primary filing · **B** company or executive statement · **C** credible reporting of non-public data · **D** calculated from verified data · **E** modelled · **F** unverified.

## 1. Comparison table

How to read it:
- Each cell shows **bear / base / bull** (Low, Base and High in the workbook). Base is in bold.
- The deterministic bear-to-bull range is the primary range. The Monte Carlo bands (notes below) are narrower and are secondary.
- Gross margin is the least certain line for both companies. EBITDA is the better headline because it does not depend on how compute is split between cost of revenue and R&D.

| Metric | Period | Baseten | Class | Cognition | Class |
|---|---|---|---|---|---|
| Valuation, latest round (post-money) | 2026-12-03 | **$26-30B** (two tranches, weights undisclosed, $30B headline) | B/C | **$78B** (includes the new money) | B/C |
| Primary capital raised | Jan-2024 to Dec-2026 | **$5.06B** (incl. $1.50B Series F, $3.0B Series G) | A/B | **$6.6-6.8B** (Mar-2025 amount undisclosed, primary assumed) | B/D |
| Annualized run-rate | Nov-2026 | $1.85B / **$2.15B** / $2.7B | E | **over $1.4B** (company) | B |
| Recognized revenue | CY2026 | $0.83B / **$1.07B** / $1.40B | E | $0.56B / **$0.65B** / $0.73B | E |
| Gross margin | CY2026 | 7% / **21%** / 36% (undetermined) | E | 6% / **29%** / 44% (allocation-dependent, -15% to +45% plausible) | E |
| Gross profit | CY2026 | $61M / **$225M** / $505M | E | $33M / **$187M** / $320M | E |
| Cash opex excl. SBC (incl. training compute) | CY2026 | $311M / **$248M** / $214M | E | $1,135M / **$915M** / $686M | E |
| of which training / research compute | CY2026 | $77M / **$51M** / $38M | E | $840M / **$686M** / $500M | E (calibrated plug) |
| Stock-based compensation | CY2026 | $160M / **$100M** / $60M | E | $186M / **$131M** / $75M | E |
| EBITDA (before SBC) | CY2026 | -$250M / **-$22M** / +$291M | E | -$1,102M / **-$728M** / -$366M | E |
| Operating income (after SBC and D&A) | CY2026 | -$430M / **-$136M** / +$223M | E | -$1,290M / **-$860M** / -$442M | E |
| Net income | CY2026 | -$398M / **-$93M** / +$279M | E | -$1,247M / **-$802M** / -$365M | E |
| Annual cash burn (negative FCF) | CY2026 | $517M / **$170M** / cash-generative $292M | E | $1,070M / **$639M** / $166M | E. Reported "could push total cash burn to $800M" (C) |
| Average monthly burn | CY2026 | $43M / **$14M** / -$24M | E | $89M / **$53M** / $14M | E |
| Compute commitments | at 2026-12 | Firm **$165.2M** TCV (A). Firm plus probable about **$280M** (D/E). ChronoScale contingent, value undisclosed. Annualized cost of revenue about $1.5-1.9B at Dec-2026 (E) | A/D/E | Not disclosed. NVIDIA cluster lease "hundreds of millions of dollars annually" (C). CY2026 compute spend about **$0.9-1.4B** (E) | C/E |
| Cash | 2026-02-01 | ≥ **$386M** in one money-market fund (a floor, see finding 1) | D | not observable | n/a |
| Cash | 2026-12-31 | $4.44B / **$4.83B** / $5.33B (about $0.4B less if the second Series F tranche is unfunded) | E | $5.46B / **$5.97B** / $6.54B | E |
| Runway at Dec-2026 burn | months | 80 / **over 400** / cash-generative | E | 46 / **102** / cash-generative | E |
| EV / recognized revenue | CY2026 | 26.1x / **23.5x** / 17.6x | D/E | 131x / **110x** / 98x | D/E |
| EV / gross profit | CY2026 | 353x / **112x** / 49x | D/E | 2,166x / **385x** / 224x | D/E |
| EV / exit run-rate | Dec-2026 | 11.2x / **11.0x** / 8.4x | D/E | 50x / **48x** / 46x | D/E |

Notes on the table:
- EV is the post-money valuation less modelled year-end-2026 cash. No debt has been found for either company. Baseten's bear case uses the $26B tranche, so its EV multiples do not always rise from bull to bear.
- Year-end cash assumes both December 2026 rounds were fully primary and funded in December. That has not been verified.
- Every point of Baseten gross margin is worth about $11M of 2026 EBITDA. Base-case breakeven needs about 23%. Cognition's EBITDA range is driven by the training-compute input, which is calibrated to a reported burn figure and not observed.
- Monte Carlo, 10,000 runs with correlated paths (p05 to p95):
  - Baseten: CY2026 revenue $0.95-1.25B, EBITDA -$138M to +$84M, FCF -$335M to -$56M.
  - Cognition: CY2026 revenue $0.60-0.69B, EBITDA -$894M to -$603M, FCF -$801M to -$488M.
  - Neither company runs out of cash by end-2027 in any run, given the December rounds.

## 2. Ten non-obvious findings

**1. Baseten's cash shows up in a mutual-fund filing, and it bounds lifetime burn (A/D).** An HSBC U.S. Government Money Market Fund prospectus supplement lists "HSBC FBO Baseten Labs Inc" as owning 9.38% of the fund's Intermediary Service Class as of 2026-02-01. The class had $4,116,855,585.70 of net assets on 2026-01-31 (N-MFP3 0001410368-26-010391), so Baseten held about **$386M** in that one fund. By then it had raised about $585M including the Jan-2026 Series E. Cumulative cash consumption to Jan-2026 was therefore at most about $200M. Three caveats:
- "FBO" marks a sweep or for-the-benefit-of holding. It may include customer prepayments, so the $200M bounds burn after working capital, not operating losses.
- The record address (28 2nd St) differs from both Form D addresses.
- The Nov-2026 statement of additional information repeats the Feb-1 data. It is not a second observation.

**2. Baseten's only hard cost figure is $4.51 per B300 GPU-hour, and it cannot pin down margin (A/D, margin E).** WhiteFiber's 10-Q names "BaseTen Labs, Inc." for 1,392 NVIDIA B300 GPUs over 36 months, about $165.2M, which is $4.51 per GPU-hour. Baseten's highest list price is $9.98/hr for a B200. The realized price is not disclosed. Across enterprise discounts of 15%, 25%, 35% and 45%, the margin on that capacity comes out at about 38%, 29%, 19% and 4% (GPU_Unit_Econ sheet, class E). The unverified "17% gross margin" rumor (F) sits inside that range but is not confirmed by it. Economically, Baseten looks more like a GPU reseller with a strong software layer than a software company.

**3. Baseten's disclosed compute commitments cover only a sliver of its cost base (A/D/E).**
- **Firm:** $165.2M, WhiteFiber order #1 (A). Bit Digital, WhiteFiber's parent, repeats the same text. It is counted once.
- **Probable:** about $280M including WhiteFiber's second order for 968 B300 GPUs "with a new customer". The customer is very likely Baseten (D), and the value is estimated (E).
- **Contingent:** ChronoScale, formerly the exoskeleton maker Ekso Bionics, signed a 3-year, about 4 MW deal with Baseten on 2026-08-28. Delivery depends on ChronoScale obtaining financing. Value undisclosed (E about $190-237M). Not counted.
- Other WhiteFiber orders (1,024 B300 over 48 months, a 2,048-B300 SOW) name no customer. They cannot be ruled in or out.
- Firm plus probable is about $93M a year, roughly 5% of Baseten's modelled annualized cost of revenue at Dec-2026. Most of its supply contracts are not public.

**4. Baseten's Series F was primary cash, and the Form D names an investor as an officer (A).** The Form D filed 2026-06-30 reports $1,096,448,855 sold of a $1,499,995,892 offering to 41 investors, first sale 2026-06-15, with no sales commissions. T. Rowe Price funds paid $268.0863 per share. That implies about 48.5M fully diluted shares at the $13B tranche or 41.0M at the $11B tranche. The filing lists investor Sarah Guo (Conviction) as both "Executive Officer" and "Director". It looks like a filing error, but it is on the record. Her "more than $1B of revenue in 2026" remark is investor commentary, not company guidance. The base case clears it narrowly ($1.07B) and the bear case does not.

**5. Baseten has never given an absolute revenue number, and its growth multiples do not fit one path (B/C).**
- The only absolute figures are leaks: about $200M and about $600M annualized revenue in Dec-2025 and Mar-2026 (The Information, C). Sacra repeats them, which is not a confirmation.
- The Series F "~20x" most likely restates the same March-to-March move ($30M to $600M). It is not independent support for a higher level, so the May-2026 anchor was cut to about $0.72B and Nov-2026 to about $2.15B.
- "30x" (May-2026 podcast) does not fit any path built on the leaks. A Sep-2026 "~10x" comes only from an X paraphrase (F).
- The Series G "3x since our last fundraise" then implies a Nov-2026 run-rate of about $1.85-2.7B. See contradictions C-B1 and C-B2.

**6. Baseten is capacity-bound and moving compute onto its balance sheet (B).**
- As of 2026-12-03 its Model APIs return "529 Overloaded" when capacity runs out.
- Job posts from Sep to Nov 2026 say the GPU fleet "will more than double over the next six months". They also say Baseten now designs and builds its own "basemetal" clusters (with Dell, Lenovo, Pegatron and Supermicro), sources "data center and powered land", and that "every day a cluster is late is contracted capacity we cannot sell".
- The CEO says new B200 capacity needs 3-5 year contracts with 20-30% of the contract value prepaid.
- So the $4.5B raised in H2 2026 most likely funds prepayments and hardware, not operating losses. No debt facility was found, though one job post says capacity is "financed".

**7. Some of Baseten's growth runs through other companies' bills (B).** Several channels raise the question of whether revenue is booked gross or net:
- Microsoft Foundry, billed through Azure against customers' Azure commitments (MACC).
- The OpenAI B2B marketplace, where customers spend OpenAI commitments on Baseten-served models.
- The AWS and Google Cloud marketplaces.
- The Frontier Gateway "revenue sharing" with model labs such as Poolside and Writer.
- Self-hosted licences, where the customer pays its own cloud for compute.

A principal-versus-agent test on these channels could move reported revenue a long way from the "ARR" in press releases.

**8. Cognition's $78B round priced far above its secondary market (A/C/D).**
- Robinhood Ventures Fund I's N-CSR shows it bought 37,679 Cognition Series E shares on 2026-09-04 for $7,999,998, or **$212.32 per share**. At $48B post-money that implies about 226M fully diluted shares.
- Nasdaq Private Market's indicative price on 2026-11-19 was $206.17, with a last trade at $234 and a best bid of $260.80.
- The $78B includes at least $3B of new money, so pre-money is at most $75B. On 226M shares that is **at most $331.75 per share**, and about $315-332 after option-pool top-ups and stock acquisitions. That is a 48-56% step-up on the Series E in three months, and 53-61% above the secondary market's indicative price two weeks earlier.

**9. Most of Cognition's loss is compute, and nobody outside knows how much is training (B/C/E).**
- In Sep-2025 Cognition said its lifetime net burn was under $20M. A year later The Information reported burn "could" reach $800M in 2026, mostly to lease NVIDIA servers. Nothing found contradicts the earlier claim, because the Windsurf deal brought acquired cash, but it cannot be verified.
- The model needs about $690M of 2026 training and research compute (range $500-840M) to approach the reported burn. That figure is a calibrated plug. The leased cluster serves both training and inference, and no source splits them.
- So "the product business would break even without model training" is an **assumption**, not a finding. If more of the cluster is inference, gross margin is lower and the product business loses money on its own.
- SWE-1.7 and SWE-2 are post-trained from Moonshot AI's Kimi K2.7 and K3 open-weight models. The Kimi K3 licence requires displaying "Kimi K3". SWE-2 Flash builds on Thinking Machines' Inkling-Small. Separately, a U.S. directive suspended Anthropic's Fable 5 for all customers on 2026-06-12, a model Devin used. Both are model-supply and regulatory risks a prospectus would have to disclose.

**10. Cognition's headline run-rate overstates both history and organic growth (B/D).**
- CY2026 recognized revenue is modelled at about $0.65B, only 44% of the Dec-2026 exit run-rate, because most growth came in H2.
- The "from $73M to $500M+" story starts from Devin alone. The combined base at the Windsurf merger was about $155M, $82M of it Windsurf, so the organic multiple to Jul-2026 is about 3.2x.
- A 30-40% usage-price cut around 2026-09-28 made the run-rate dip ("revenue dropped at first", CEO).
- The CEO's target of about $1.6B by end-January 2027 implies monthly growth slowing from about 17% to about 7%.
- Federal revenue is immaterial. USASpending shows $443,629 across five awards, mostly Windsurf licences sold through resellers.

## 3. Answers to the seven questions

**1. What is the real revenue?** Unknown. Neither company has disclosed recognized revenue. Model estimates for CY2026:
- **Baseten:** about **$1.07B** (bear $0.83B, bull $1.40B), with a Nov-2026 run-rate of about **$2.15B** ($1.85-2.7B). The anchors are The Information's leaked figures (C) and the company's growth multiples (B).
- **Cognition:** about **$0.65B** ($0.56-0.73B) against a company-stated run-rate of "over $1.4B" (B). Cognition has never defined "run-rate".

**2. How much gross profit do they keep?** Undetermined for both.
- **Baseten:** base 21% gross margin, about **$225M** of gross profit, but the honest range is about 7-36%. The unit-cost evidence bounds it and does not measure it, because the realized price is unknown.
- **Cognition:** base 29%, about **$187M**. Depending on how cluster costs split between serving and training, anything from about -15% to +45% is plausible. The only outside datapoints are an unattributed "enterprise ~50%" (F) and Windsurf's "very negative" margin before the deal (C).

**3. What are the actual losses?**
- **Baseten:** EBITDA roughly breakeven (base -$22M, range -$250M to +$291M). Operating loss after SBC and depreciation about -$136M, net loss about -$93M. Cash burn of about $170M comes mostly from assumed supplier prepayments and owned hardware.
- **Cognition:** EBITDA about **-$728M** (range -$1.10B to -$0.37B), net loss about **-$802M** and cash burn about **$639M** (bear $1.07B). That sits close to the reported "could reach $800M" (C). Compute is most of the loss.

**4. How much capital do they need?** Neither needs new money for 2027 in any scenario, if the December rounds were primary and have been funded.
- **Baseten:** about $4.8B of cash at year-end 2026, or about $4.4B if the second Series F tranche never closed. The bear case burns $0.76B in 2027 and ends it with $3.7B.
- **Cognition:** about $6.0B. The bear case burns about $1.7B in 2027 and ends it with about $3.8B.

The risk is commitments, not liquidity: Baseten's multi-year GPU contracts, prepayments and self-build capex, and Cognition's cluster leases. Both are undisclosed in size.

**5. Are unit economics improving?** Not proven for either company.
- **Baseten:** List GPU prices fell about 35% since Feb-2024 (H100 $9.98 to $6.50/hr). Flagship token prices rose with model size (Kimi K3 output $15/M vs K2 $2.50). Supply costs are locked for 3 years. Unverified reports say margin guidance was cut. Utilization is already in the mid-90s, so there is little slack to gain.
- **Cognition:** Moving traffic to its own SWE models served on Cerebras, Fireworks and CoreWeave Vera Rubin (4.8x throughput, A) should lower cost per task. But it also cut usage prices 30-40%, and nothing public shows whether cost fell faster.

**6. Profitability at $5B and $10B of revenue?** These are judgement cases on the Scale_Economics sheet, not forecasts. Operating margin after SBC:
- **Baseten:** about **7%** at $5B (bear -4%, bull 25%) and about **15%** at $10B (bear 4%, bull 31.5%). The GPU cost line caps it. Owning clusters is the main lever.
- **Cognition, keeping its model programme:** about **-10%** at $5B and **8%** at $10B. At today's scale it is about -82%.
- **Cognition, without proprietary model development:** about **10%** at $5B and **23%** at $10B (bull 41%). This is an assumption. It holds only if open or bought models keep gross margin near 45-50%. Buying frontier APIs at their prices would push margin toward the Windsurf precedent (bear -13% at $5B).

**7. What remains unverifiable?**
- Recognized revenue, gross margin, cash balances (apart from Baseten's Feb-2026 floor), net loss and stock compensation, for both companies.
- How each company defines "ARR" or "run-rate", and whether a run-rate annualizes a month, a week or a day.
- Customer concentration. Cursor's share of Baseten is only a rumor (28-57%, F). Anthropic's IPO prospectus (424B4, 2026-11-18) names neither company.
- The total size, prepayment terms and take-or-pay status of compute commitments.
- How Cognition's compute splits between serving and training.
- Whether the December 2026 rounds were partly secondary, whether they have been funded, and whether Baseten's second Series F tranche closed.
- Cognition's Windsurf purchase price and consideration mix (reported about $250M, C).
- Cognition's spend with Anthropic and OpenAI.
- Any debt or lease financing.

## 4. Review status

An adversarial reviewer re-checked 20 conclusions against the source documents and ran its own searches (`work/adversarial_review.json`, `work/adversarial_searches.json`). Verdicts: **6 upheld, 12 weakened, 1 refuted, 1 unresolved.** Changes made:
- **Baseten run-rate path lowered.** The Series F "~20x" was double-counted with the March leak. May-2026 is now about $0.72B and Nov-2026 about $2.15B, both labelled E. CY2026 revenue fell from $1.31B to $1.07B.
- **Baseten gross margin widened** to about 7-36% and the GPU unit-economics sheet relabelled E with a discount sensitivity. Base EBITDA moved from +$23M to -$22M, and is now described as roughly breakeven.
- **Commitments split into three tiers.** "About $517M committed" is gone.
- **Valuation written as $26-30B** for Baseten, since tranche weights are undisclosed.
- **Cognition burn recalibrated.** Base 2026 FCF moved from -$472M to -$639M against the reported $800M. "Ex-training breakeven" is now stated as an assumption.
- **Refuted:** the claimed inconsistency with Cognition's "lifetime net burn under $20M". The bull case passes and Windsurf brought acquired cash. It is now unverifiable, not contradicted.
- **Cognition price per share** corrected to at most $331.75 (about $315-332). Total primary capital is now $6.6-6.8B everywhere.
- **Monte Carlo** now moves all anchors on a path together. The old independent draws made the bands too narrow. The deterministic range is primary.
- **Classes corrected** on several notes. The Sep-2026 "~10x" X paraphrase is now F. HSBC caveats added.
- **Unresolved:** Cognition's gross margin. It depends on a compute allocation no public source gives.

Upheld, some with added caveats: no absolute Baseten revenue figure exists anywhere, the HSBC cash floor, the Series F amounts from the Form D, the Series G as primary money at a $30B headline, Cognition's "over $1.4B" and CY2026 revenue figures, and the double-counting checks on capital raised.

## 5. Files

| File | What it holds |
|---|---|
| `evidence.csv` | 324 curated datapoints with source, exact quote, as-of and published dates, method, class, confidence, de-duplication group and review status |
| `counterparty_contracts.csv` | 123 supplier, customer, partner, investor and acquisition records. Baseten commitments carry a tier (firm, probable, contingent). The parent and subsidiary disclosure is counted once |
| `revenue_history.csv` | Monthly and quarterly run-rate and recognized revenue, 2024-2027, bear/base/bull, with observed anchors flagged |
| `financial_model.xlsx` | Formula-driven model: Assumptions (scenario switch in C3), monthly P&L and cash for each company, Annual, Scale_Economics, GPU_Unit_Econ, Calibration, MonteCarlo, Evidence |
| `contradictions.md` | 35 documented conflicts and 2 method notes, with how each was handled |
| `research.py` | Reproducible pipeline: EDGAR Form D and full-text search, counterparty filings, web capture, hashing and dedup, curation, evidence DB, graph, retention |
| `model.py`, `build_xlsx.py`, `model_inputs.json` | Python model (scenarios plus 10,000-run correlated Monte Carlo) and workbook builder. The Excel output matches Python to the dollar |
| `documents_index.csv`, `source_documents/` | Hashed source documents; oversized ones kept as hashed excerpts |
| `entities.csv`, `relationships.csv`, `evidence.duckdb` | Entity-resolution graph (68 entities, 79 edges) and a queryable database of every table |
| `research_log.jsonl` | Every fetch, block, rejection, curation, review and model run |
