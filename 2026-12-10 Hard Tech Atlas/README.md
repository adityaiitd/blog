# Hard-Tech Atlas

A clickable map of the hard-engineering economy: defense, space, semiconductors, power grid, and heavy machinery and aviation. It follows the money from national budgets down to the single casting house, gas purifier or tap-changer maker that holds everything up. It ends with twenty ranked ways to enter and a simulator showing how fast each could reach $100M in revenue.

| File | What it is |
|---|---|
| `index.html` | The explorer: 8 sheets (start, money, supply chains, companies, money plumbing, countries, wedges, data). |
| `hard_tech_atlas.json` | The normalized graph behind every sheet: companies, systems, bottleneck nodes, flows, entities, countries, wedges. |
| `REPORT.md` | The written report (modules 1–7), generated from the JSON. |
| `make_report.py` | Rebuilds `REPORT.md` from the JSON. |

## Run it locally

The page loads the JSON with `fetch`, so open it through a local server rather than straight from disk:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000 in a browser. To rebuild the report after you edit the JSON:

```bash
python3 make_report.py
```

## How to read it

Every card starts with one plain sentence that a 10-year-old can follow, then gives the expert numbers. Every part carries one of three badges:

- **Locked**: needs ITAR clearance, NAVSEA SUBSAFE, domestic melt or a fab copy-exact lock. Only cleared facilities can make it.
- **Open in the US**: fragmented US AS9100/NADCAP/UL shops can build it if someone finances the material and certifies every unit.
- **Open with allies**: USMCA, NATO, Japan, Korea, Taiwan or India can build it to IEEE/IEC/UL/SEMI standards.

## Caveats

Figures are rounded public numbers and estimates as of late 2026. Each record is marked `reported` or `estimate` with an `as_of` date. Market values move daily. Check filings before acting on any number. This is not investment advice.
