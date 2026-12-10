"""Turn hard_tech_atlas.json into REPORT.md (the written version of the explorer).

Run from this folder:  python3 make_report.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(HERE, 'hard_tech_atlas.json')))
PILLAR = {'Heavy_Machinery_Aero': 'Engines, planes and heavy machines', 'Defense_Hypersonics': 'Defense and hypersonics',
          'Space_Systems': 'Space', 'Power_Grid': 'Power grid', 'Semiconductors_Test': 'Chips and chip testing',
          'Specialty_Gases_Materials': 'Gases and special materials'}
TIER = {'EndBuyer_Gov': 'Buyer', 'Tier1_Prime': 'Tier 1', 'Tier2_SubPrime': 'Tier 2', 'Tier3_Chokepoint': 'Tier 3', 'Tier0_RawChemEnergetic': 'Tier 0'}
TORD = list(TIER)
REG = {'LOCKED': 'LOCKED', 'ATTACKABLE_US': 'ATTACKABLE (US Tier-2)', 'ATTACKABLE_ALLIED': 'ATTACKABLE (allied Tier-2)'}
NAME = {}
for k in ['companies', 'bottleneck_nodes', 'systems', 'entities', 'countries', 'wedges']:
    for x in A.get(k, []): NAME[x['id']] = x['name']


def b(v):
    if not isinstance(v, (int, float)): return 'n/a'
    if v >= 1000: return f'${v/1000:.1f}T'
    if v >= 10: return f'${v:.0f}B'
    if v >= 1: return f'${v:.1f}B'
    return f'${v*1000:.0f}M'


def m(v):
    return 'n/a' if not isinstance(v, (int, float)) else (f'${v/1000:.1f}B' if v >= 1000 else f'${v:g}M')


def p(v):
    return 'n/a' if not isinstance(v, (int, float)) else f'{v:.0f}%'


def cell(v):
    if isinstance(v, list): v = '; '.join(str(NAME.get(x, x)) for x in v)
    return str(v if v is not None else '').replace('|', '/').replace('\n', ' ')


def nm(i): return NAME.get(i, i)


out = []
w = out.append
meta = A.get('meta', {})
w(f"# {meta.get('title', 'Hard-Tech Atlas')}: the global hard-engineering economy, mapped\n")
w(f"As of {meta.get('as_of', '')}. {meta.get('caveat', '')}\n")
w(f"Sources: {meta.get('sources_note', '')}\n")
w('Open `index.html` (served over http) for the clickable version. Every section below is generated from `hard_tech_atlas.json`.\n')

w('## Summary: what to remember\n')
for t in A.get('takeaways', []):
    w(f"- **{t['kid']}** {t['expert']}")
w('')

# Module 1
w('## Module 1. Titan and gatekeeper census\n')
C = A.get('companies', [])
w(f"{len(C)} companies: {sum(c.get('size_class') == 'Titan' for c in C)} titans ($30B+), {sum(c.get('size_class') == 'Gatekeeper' for c in C)} gatekeepers ($1B to $30B), {sum(c.get('size_class') == 'Specialist' for c in C)} specialists.\n")
for pk, pn in PILLAR.items():
    cs = sorted([c for c in C if c.get('pillar') == pk], key=lambda c: -(c.get('market_cap_usd_b') or 0))
    if not cs: continue
    w(f'### {pn} ({len(cs)})\n')
    w('| Company | Ticker | HQ | Size | Tier | Mkt cap | Revenue | Backlog | Bklg yrs | 3y CAGR | Gross | EBITDA | Regime |')
    w('|---|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|---|')
    for c in cs:
        by = c.get('backlog_years')
        w(f"| {cell(c['name'])} | {cell(c.get('ticker'))} | {cell(c.get('hq_country'))} | {cell(c.get('size_class'))} | {TIER.get(c.get('tier'), '')} | {b(c.get('market_cap_usd_b'))} | {b(c.get('revenue_usd_b'))} | {b(c.get('backlog_usd_b'))} | {by if isinstance(by,(int,float)) else 'n/a'} | {p(c.get('growth_cagr_pct'))} | {p(c.get('gross_margin_pct'))} | {p(c.get('ebitda_margin_pct'))} | {cell(c.get('security_regime'))} |")
    w('')
    for c in cs:
        w(f"**{c['name']}**. {c.get('plain', '')} Factories: {cell(c.get('mfg_countries'))}. Programs: {cell(c.get('key_programs'))}. Funded by: {cell(c.get('financiers'))}. Chokepoints upstream: {cell(c.get('upstream_bottlenecks'))}. Buyers: {cell(c.get('downstream_buyers'))}. _{c.get('confidence', '')}, {c.get('as_of', '')}_\n")

# Module 2
w('## Module 2. Budget and spending decomposition\n')
def tree(n, d=0):
    w('  ' * d + f"- **{n['name']}**: {b(n.get('value_usd_b'))}" + (f". {n['plain']}" if n.get('plain') else ''))
    for c in n.get('children') or []: tree(c, d + 1)
for k, t in A.get('budget_waterfall', {}).items():
    w(f'### {t["name"]}\n'); tree(t); w('')
w('### Sectors\n')
w('| Sector | Pillar | Spend/yr | Backlog | Wait (mo) | Note |'); w('|---|---|--:|--:|--:|---|')
for s in A.get('sectors', []):
    w(f"| {cell(s['name'])} | {PILLAR.get(s.get('pillar'), '')} | {b(s.get('global_annual_spend_usd_b'))} | {b(s.get('total_backlog_usd_b'))} | {cell(s.get('avg_wait_months'))} | {cell(s.get('expert_note'))} |")
w('')

# Module 3
w('## Module 3. Multi-tier physical dependency trees\n')
N = {n['id']: n for n in A.get('bottleneck_nodes', [])}
F = A.get('flows', [])
for s in A.get('systems', []):
    ids = {n['id'] for n in N.values() if s['id'] in n.get('system_ids', [])}
    grow = True
    while grow:
        grow = False
        for f in F:
            if f['flow_type'] == 'PHYSICAL_BOM' and (f['to_id'] in ids or f['to_id'] == s['id']) and f['from_id'] in N and f['from_id'] not in ids:
                ids.add(f['from_id']); grow = True
    w(f"### {s['name']}\n")
    w(f"{s.get('plain', '')}\n\n{s.get('expert_summary', '')}\n")
    w(f"Unit cost {m(s.get('unit_cost_usd_m'))}, lead time {s.get('lead_time_months', 'n/a')} months. Built by {cell(s.get('tier1_owners'))}. Bought by {cell(s.get('end_buyers'))}. Headline chokepoint: {nm(s.get('headline_chokepoint'))}.\n")
    w('| Tier | Node | Regime | Wait (wk) | Deficit | Market | Makers | Certificate | Verification | Insurance / spares | EV/EBITDA |')
    w('|---|---|---|--:|--:|--:|---|---|---|---|--:|')
    for n in sorted((N[i] for i in ids), key=lambda n: (TORD.index(n['tier']) if n['tier'] in TORD else 9, -(n.get('wait_weeks') or 0))):
        w(f"| {TIER.get(n['tier'], '')} | {cell(n['name'])} | {REG.get(n.get('regime'), '')} | {cell(n.get('wait_weeks'))} | {p(n.get('capacity_deficit_pct'))} | {b(n.get('annual_market_usd_b'))} | {cell(n.get('sole_source_owners'))} | {cell(n.get('cert_required'))} | {cell(n.get('kla_verification_method'))} | {cell(n.get('hot_swap_or_insurance_mechanism'))} | {cell(n.get('acquisition_multiple_ev_ebitda'))} |")
    w('\nBill of materials (part, then what it goes into):\n')
    for f in F:
        if f['flow_type'] == 'PHYSICAL_BOM' and f['from_id'] in ids and (f['to_id'] in ids or f['to_id'] == s['id']):
            w(f"- {nm(f['from_id'])} → {nm(f['to_id'])}: {f.get('terms_summary', '')} (severity {f.get('bottleneck_severity_1_10', '')}/10)")
    w('')

# Module 4
w("## Module 4. Who pays who, who banks who, who insures who\n")
P = A.get('plumbing', {})
for key, title, cols in [('contract_vehicles', 'Contract vehicles and cash timing', ['who_pays', 'who_gets', 'cash_timing', 'margin_or_fee', 'where_suppliers_suffocate']),
                         ('credit_rails', 'Credit and government leverage rails', ['provider', 'size_usd_b', 'who_qualifies', 'terms', 'use_for_us']),
                         ('insurance_wraps', 'Insurance and qualification wraps', ['carriers', 'covers', 'premium_rate_pct', 'what_replaces_balance_sheet']),
                         ('cash_gap_examples', 'Cash gap examples', ['pay_supplier_day', 'get_paid_day', 'cash_tied_pct', 'plain'])]:
    rows = P.get(key, [])
    if not rows: continue
    w(f'### {title}\n')
    first = 'part' if key == 'cash_gap_examples' else 'name'
    w('| ' + ' | '.join([first] + cols) + ' |'); w('|' + '---|' * (len(cols) + 1))
    for r in rows: w('| ' + ' | '.join(cell(r.get(c)) for c in [first] + cols) + ' |')
    w('')
for t, title in [('PREPAYMENT_OR_CONTRACT', 'Who pays who'), ('BANK_SPV_OR_OSC_CREDIT', 'Who banks who'), ('INSURANCE_OR_WARRANTY', 'Who insures who')]:
    w(f'### {title}\n'); w('| From | To | Terms | Pressure |'); w('|---|---|---|--:|')
    for f in sorted([f for f in F if f['flow_type'] == t], key=lambda f: -(f.get('bottleneck_severity_1_10') or 0)):
        w(f"| {cell(nm(f['from_id']))} | {cell(nm(f['to_id']))} | {cell(f.get('terms_summary'))} | {cell(f.get('bottleneck_severity_1_10'))} |")
    w('')

# Module 5
w('## Module 5. Countries, alliances, tariffs and ITAR\n')
for c in A.get('countries', []):
    w(f"### {c['name']} ({c.get('bloc', '')})\n")
    w(f"{c.get('plain', '')} **{c.get('verdict', '')}** Defense spend {b(c.get('defense_spend_usd_b'))}.\n")
    for k, t in [('tier2_strengths', 'Tier-2 strengths'), ('idle_or_fast_capacity', 'Idle or fast capacity'), ('legal_borders', 'Legal borders'), ('tariffs_and_trade', 'Tariffs and trade'), ('gov_credit', 'Government credit'), ('best_wedges', 'Best wedges')]:
        if c.get(k): w(f"- {t}: {cell(c[k])}")
    w('')

# Module 6
w('## Module 6. Twenty entry wedges, ranked\n')
W = sorted(A.get('wedges', []), key=lambda x: -(x.get('total_score') or 0))
w('| # | Wedge | Division | Deal | Deals to $100M | Mo to 1st rev | Mo to $100M | Cert (mo) | Queue saved (mo) | Gross | Repeat | Insurable | SPV fit | Roll-up | Founder fit | Score |')
w('|--:|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|')
for i, x in enumerate(W, 1):
    w(f"| {i} | {cell(x['name'])} | {'B cleared' if x.get('division') == 'Cleared_Defense_Space' else 'A commercial'} | {m(x.get('avg_deal_usd_m'))} | {cell(x.get('deals_to_100m'))} | {cell(x.get('months_to_first_rev'))} | {cell(x.get('months_to_100m'))} | {cell(x.get('cert_friction_months'))} | {cell(x.get('buyer_queue_saved_months'))} | {p(x.get('gross_margin_pct'))} | {cell(x.get('consumable_repeatability_1_10'))} | {cell(x.get('insurability_1_10'))} | {cell(x.get('spv_synergy_1_10'))} | {cell(x.get('rollup_potential_1_10'))} | {cell(x.get('thesis_fit_1_10'))} | {cell(x.get('total_score'))} |")
w('\nScore = weighted average of nine 0–10 sub-scores (speed to $10M ×1.5, certificate friction ×1, buyer queue saved ×1, gross margin ×1, repeat purchase ×1, insurability ×0.75, SPV fit ×1, roll-up potential ×1.25, founder fit ×1), × 10. Change the weights in the explorer.\n')
for x in W:
    w(f"### {x['name']}\n\n{x.get('plain', '')}\n")
    for k, t in [('why_now', 'Why now'), ('first_customer_move', 'First customer move'), ('target_customers', 'Customers'), ('allowed_geographies', 'Where it can be built'), ('credit_spv_structure', 'Credit SPV'), ('future_mna_chokepoints', 'Roll-up targets'), ('risks', 'Risks')]:
        if x.get(k): w(f"- {t}: {cell(x[k])}")
    w(f"- Equity {m(x.get('equity_required_usd_m'))}, SPV leverage {x.get('spv_leverage_x', 'n/a')}x, year-3 EBITDA margin {p(x.get('yr3_ebitda_margin_pct'))}\n")
PB = A.get('playbook', {})
w('### The conglomerate playbook\n')
for d in PB.get('divisions', []):
    w(f"**{d['name']}.** {d.get('what', '')} Customers: {cell(d.get('customers'))}. First wedges: {cell(d.get('first_wedges'))}.\n")
w('Shared engine:\n')
for e in PB.get('shared_engine', []): w(f"- **{e['name']}**: {e.get('what', '')}")
w('\nPhases:\n')
for ph in PB.get('phases', []):
    w(f"- **{ph['name']}** ({ph.get('months', '')}, {ph.get('revenue_target', '')}): {cell(ph.get('moves'))}")
w('')

# Module 7
w('## Module 7. Graph schema\n')
w('`hard_tech_atlas.json` holds: ' + ', '.join(f"`{k}` ({len(v)})" if isinstance(v, list) else f"`{k}`" for k, v in A.items()) + '. Ids join everything: `flows[].from_id/to_id` point at companies, entities, bottleneck nodes or systems; `bottleneck_nodes[].sole_source_owners` point at company ids.\n')
sr = A.get('subsurface_reference', {})
if sr:
    w('## Reference only: subsurface drilling and fuel cells\n'); w(sr.get('plain', '') + '\n')

open(os.path.join(HERE, 'REPORT.md'), 'w').write('\n'.join(out))
print('REPORT.md', sum(len(x) for x in out) // 1024, 'KB')
