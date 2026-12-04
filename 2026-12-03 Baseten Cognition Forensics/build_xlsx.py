#!/usr/bin/env python3
"""Write financial_model.xlsx: live-formula monthly P&L / cash-flow models for both companies.

Sheets
  README          legend, colour code, method
  Assumptions     scenario selector + every input (low/base/high/selected) with source or rationale
  Baseten_Monthly / Cognition_Monthly   formula grid, Jan-2024 .. Dec-2027
  Annual          SUMIFS roll-up by year + multiples
  Scale_Economics profitability at $5B / $10B revenue (formula grid)
  GPU_Unit_Econ   Baseten dedicated-GPU gross margin vs realized price and utilization (formula grid)
  MonteCarlo      10,000-iteration results from model.py (static values, labelled as such)
  Evidence        source-backed observations (static, from evidence.csv)
Blue = hard-coded input; black = formula; green = cross-sheet link; yellow fill = key assumption.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent
F = "Arial"
BLUE = Font(name=F, color="0000FF", size=10)
BLACK = Font(name=F, color="000000", size=10)
GREEN = Font(name=F, color="008000", size=10)
BOLD = Font(name=F, bold=True, size=10)
HEAD = Font(name=F, bold=True, size=11, color="FFFFFF")
TITLE = Font(name=F, bold=True, size=14)
YELLOW = PatternFill("solid", fgColor="FFFF00")
HEADFILL = PatternFill("solid", fgColor="1F3864")
SUBFILL = PatternFill("solid", fgColor="D9E1F2")
THIN = Side(style="thin", color="BFBFBF")
USD = '$#,##0;($#,##0);"-"'
USDM = '$#,##0.0,,"M";($#,##0.0,,"M");"-"'
PCT = '0.0%;(0.0%);"-"'
NUM = '#,##0;(#,##0);"-"'
MULT = '0.0"x"'

MONTHS = pd.period_range("2024-01", "2027-12", freq="M").astype(str).tolist()
FIRST_ROW = 6  # first data row on monthly sheets


def mi(p: str) -> int:
    y, m = int(p[:4]), int(p[5:7])
    return (y - 2024) * 12 + m - 1


def hdr(ws, row, labels, widths=None):
    for j, lab in enumerate(labels, start=1):
        c = ws.cell(row=row, column=j, value=lab)
        c.font = HEAD
        c.fill = HEADFILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for j, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(j)].width = w


def build(inputs: dict, mc_summary: dict[str, pd.DataFrame], evidence: pd.DataFrame, out: Path):
    companies = [k for k in inputs if not k.startswith("_")]
    wb = Workbook()
    # ------------------------------------------------------------------ README
    ws = wb.active
    ws.title = "README"
    lines = [
        ("Forensic financial reconstruction - Baseten Labs, Inc. & Cognition AI, Inc.", TITLE),
        ("Research cutoff 2026-12-03. All figures USD. Private companies: no audited financials are public.", BLACK),
        ("", BLACK),
        ("How to use", BOLD),
        ("1. Pick a scenario in Assumptions!C3 (low / base / high). Every monthly formula re-computes.", BLACK),
        ("2. Edit only blue cells on the Assumptions sheet. Yellow-filled cells are the key judgement calls.", BLACK),
        ("3. Monthly sheets are pure formulas; Annual rolls them up with SUMIFS.", BLACK),
        ("", BLACK),
        ("Colour code", BOLD),
        ("Blue text = hard-coded input (source-backed observation or labelled assumption)", BLUE),
        ("Black text = formula", BLACK),
        ("Green text = link to another sheet", GREEN),
        ("Yellow fill = key assumption", BLACK),
        ("", BLACK),
        ("Method", BOLD),
        ("Run-rate: dated annualized run-rate observations, log-linear (constant monthly growth) interpolation between them.", BLACK),
        ("Recognized revenue (month) = run-rate / 12 x (1 - haircut). Run-rate claims are NOT annual revenue.", BLACK),
        ("Gross margin, headcount and training compute: linear interpolation between dated anchors.", BLACK),
        ("EBITDA here excludes stock-based comp (cash view). Operating income = EBITDA - SBC - D&A.", BLACK),
        ("Cash = prior cash + primary equity + EBITDA + interest + working capital - capex - cash acquisitions.", BLACK),
        ("Working capital = wc_pct x change in run-rate (+ = net customer prepayments; - = net prepayments to GPU suppliers).", BLACK),
        ("Scenario columns: Low = bear case (lower revenue/margin, higher costs), High = bull case. Not statistical bounds.", BLACK),
        ("Calibration sheet compares model outputs with the dated evidence they must respect.", BLACK),
        ("Evidence classes: A primary filing; B company/exec statement; C credible reporting of non-public data;", BLACK),
        ("   D calculated from verified data; E modelled estimate; F unverified.", BLACK),
        ("MonteCarlo sheet holds static outputs of model.py (10,000 iterations); re-run model.py to refresh.", BLACK),
    ]
    for i, (t, f) in enumerate(lines, start=1):
        c = ws.cell(row=i, column=1, value=t)
        c.font = f
        if "Yellow fill" in t:
            c.fill = YELLOW
    ws.column_dimensions["A"].width = 120

    # ------------------------------------------------------------- Assumptions
    wa = wb.create_sheet("Assumptions")
    wa["A1"] = "Assumptions and source-backed inputs"
    wa["A1"].font = TITLE
    wa["A3"] = "Scenario (low / base / high)"
    wa["A3"].font = BOLD
    wa["C3"] = "base"
    wa["C3"].font = BLUE
    wa["C3"].fill = YELLOW
    wa["E3"], wa["F3"], wa["G3"] = "low", "base", "high"
    for c in ("E3", "F3", "G3"):
        wa[c].font = BLUE
    wa["A4"] = "Scenario index"
    wa["C4"] = "=MATCH(C3,E3:G3,0)"
    wa["C4"].font = BLACK
    dv = DataValidation(type="list", formula1='"low,base,high"', allow_blank=False)
    wa.add_data_validation(dv)
    dv.add("C3")
    for col, w in zip("ABCDEFGHI", [44, 12, 16, 16, 16, 16, 12, 70, 10]):
        wa.column_dimensions[col].width = w

    refs: dict[str, dict] = {}
    row = 6
    for comp in companies:
        spec = inputs[comp]
        refs[comp] = {}
        wa.cell(row=row, column=1, value=comp).font = Font(name=F, bold=True, size=13)
        row += 1
        # scalars
        hdr_row = row
        for j, lab in enumerate(["Parameter", "Unit", "Low (bear)", "Base", "High (bull)", "Selected", "Class", "Source / rationale"], 1):
            c = wa.cell(row=hdr_row, column=j, value=lab)
            c.font = HEAD
            c.fill = HEADFILL
        row += 1
        for name, p in spec["scalars"].items():
            wa.cell(row=row, column=1, value=name).font = BLACK
            wa.cell(row=row, column=2, value=p.get("unit", "")).font = BLACK
            fmt = PCT if p.get("unit") == "%" else USD
            for j, k in zip((3, 4, 5), ("low", "base", "high")):
                c = wa.cell(row=row, column=j, value=p[k])
                c.font = BLUE
                c.number_format = fmt
                if p.get("key"):
                    c.fill = YELLOW
            c = wa.cell(row=row, column=6, value=f"=INDEX(C{row}:E{row},1,$C$4)")
            c.font = BLACK
            c.number_format = fmt
            wa.cell(row=row, column=7, value=p.get("class", "E")).font = BLACK
            wa.cell(row=row, column=8, value=p.get("note", "")).font = BLACK
            refs[comp][name] = f"Assumptions!$F${row}"
            row += 1
        row += 1
        # anchor tables
        for tab, label, fmt in [("rr", "Annualized run-rate anchors (USD)", USD), ("gm", "Gross margin anchors", PCT),
                                ("hc", "Headcount anchors", NUM), ("rd_compute", "Discretionary training / research compute (USD per month)", USD)]:
            wa.cell(row=row, column=1, value=label).font = BOLD
            wa.cell(row=row, column=1).fill = SUBFILL
            row += 1
            for j, lab in enumerate(["Month", "Month idx", "Low (bear)", "Base", "High (bull)", "Selected", "Class", "Source / rationale"], 1):
                c = wa.cell(row=row, column=j, value=lab)
                c.font = HEAD
                c.fill = HEADFILL
            row += 1
            start = row
            for a in spec[tab]:
                wa.cell(row=row, column=1, value=a["month"]).font = BLUE
                wa.cell(row=row, column=2, value=f'=(VALUE(LEFT(A{row},4))-2024)*12+VALUE(RIGHT(A{row},2))-1').font = BLACK
                for j, k in zip((3, 4, 5), ("low", "base", "high")):
                    c = wa.cell(row=row, column=j, value=a[k])
                    c.font = BLUE
                    c.number_format = fmt
                    if a.get("key"):
                        c.fill = YELLOW
                c = wa.cell(row=row, column=6, value=f"=INDEX(C{row}:E{row},1,$C$4)")
                c.font = BLACK
                c.number_format = fmt
                wa.cell(row=row, column=7, value=a.get("class", "E")).font = BLACK
                wa.cell(row=row, column=8, value=a.get("note", "")).font = BLACK
                row += 1
            end = row - 1
            refs[comp][tab] = (f"Assumptions!$B${start}:$B${end}", f"Assumptions!$F${start}:$F${end}")
            row += 1
        # cash events
        for tab, label in [("financing", "Primary equity financing (cash in; same in all scenarios)"), ("acq_cash", "Cash paid for acquisitions (same in all scenarios)")]:
            wa.cell(row=row, column=1, value=label).font = BOLD
            wa.cell(row=row, column=1).fill = SUBFILL
            row += 1
            for j, lab in enumerate(["Month", "Month idx", "Amount (USD)", "", "", "", "Class", "Source / rationale"], 1):
                c = wa.cell(row=row, column=j, value=lab)
                c.font = HEAD
                c.fill = HEADFILL
            row += 1
            start = row
            evs = spec.get(tab, []) or [{"month": "2024-01", "amount": 0, "note": "none", "class": ""}]
            for e in evs:
                wa.cell(row=row, column=1, value=e["month"]).font = BLUE
                wa.cell(row=row, column=2, value=f'=(VALUE(LEFT(A{row},4))-2024)*12+VALUE(RIGHT(A{row},2))-1').font = BLACK
                c = wa.cell(row=row, column=3, value=e["amount"])
                c.font = BLUE
                c.number_format = USD
                wa.cell(row=row, column=7, value=e.get("class", "")).font = BLACK
                wa.cell(row=row, column=8, value=e.get("note", "")).font = BLACK
                row += 1
            end = row - 1
            refs[comp][tab] = (f"Assumptions!$B${start}:$B${end}", f"Assumptions!$C${start}:$C${end}")
            row += 1
        row += 2

    # ---------------------------------------------------------------- Monthly
    cols = ["Month", "Idx", "Year", "Run-rate (annualized)", "Recognized revenue", "Gross margin", "Gross profit",
            "COGS", "Headcount", "Payroll (cash)", "SBC (non-cash)", "Non-payroll opex", "Training/research compute",
            "R&D (cash)", "S&M (cash)", "G&A (cash)", "Total opex (cash)", "EBITDA (pre-SBC)", "Capex", "D&A",
            "Operating income", "Equity raised", "Acquisitions (cash)", "Interest income", "Net income",
            "Working capital", "Operating cash flow", "Free cash flow", "Cash (end of month)"]
    L = {name: get_column_letter(i) for i, name in enumerate(cols, start=1)}

    def interp(xr, yr, m, log=True):
        k = f"MATCH({m},{xr},1)"
        x0, x1 = f"INDEX({xr},{k})", f"INDEX({xr},{k}+1)"
        y0, y1 = f"INDEX({yr},{k})", f"INDEX({yr},{k}+1)"
        frac = f"({m}-{x0})/({x1}-{x0})"
        body = f"{y0}*({y1}/{y0})^({frac})" if log else f"{y0}+({y1}-{y0})*{frac}"
        return f"=IFERROR(IF({m}>=MAX({xr}),INDEX({yr},COUNT({xr})),{body}),INDEX({yr},1))"

    for comp in companies:
        w = wb.create_sheet(f"{comp}_Monthly")
        r = refs[comp]
        w["A1"] = f"{comp} - monthly reconstruction (formulas; scenario per Assumptions!C3)"
        w["A1"].font = TITLE
        w["A2"] = "=\"Scenario: \"&Assumptions!$C$3"
        w["A2"].font = GREEN
        w["A3"] = "USD. Revenue = run-rate/12 x (1-haircut). EBITDA excludes SBC. Values before first observation are flat-extrapolated."
        w["A3"].font = BLACK
        hdr(w, FIRST_ROW - 1, cols, [9, 5, 6] + [15] * (len(cols) - 3))
        last = FIRST_ROW + len(MONTHS) - 1
        for i, m in enumerate(MONTHS):
            rr_ = FIRST_ROW + i
            idx = f"$B{rr_}"
            f = {}
            f["Month"] = m
            f["Idx"] = f'=(VALUE(LEFT(A{rr_},4))-2024)*12+VALUE(RIGHT(A{rr_},2))-1'
            f["Year"] = f"=LEFT(A{rr_},4)"
            f["Run-rate (annualized)"] = interp(*r["rr"], idx, log=True)
            f["Recognized revenue"] = f"={L['Run-rate (annualized)']}{rr_}/12*(1-{r['haircut']})"
            f["Gross margin"] = interp(*r["gm"], idx, log=False)
            f["Gross profit"] = f"={L['Recognized revenue']}{rr_}*{L['Gross margin']}{rr_}"
            f["COGS"] = f"={L['Recognized revenue']}{rr_}-{L['Gross profit']}{rr_}"
            f["Headcount"] = interp(*r["hc"], idx, log=False)
            f["Payroll (cash)"] = f"={L['Headcount']}{rr_}*{r['loaded_cost']}/12"
            f["SBC (non-cash)"] = f"={L['Headcount']}{rr_}*{r['sbc_per_head']}/12"
            f["Non-payroll opex"] = f"={L['Recognized revenue']}{rr_}*{r['nonpayroll_opex_pct']}"
            f["Training/research compute"] = interp(*r["rd_compute"], idx, log=False)
            P, NP, RC = L["Payroll (cash)"], L["Non-payroll opex"], L["Training/research compute"]
            f["R&D (cash)"] = f"={P}{rr_}*{r['payroll_rd']}+{RC}{rr_}+{NP}{rr_}*0.2"
            f["S&M (cash)"] = f"={P}{rr_}*{r['payroll_sm']}+{NP}{rr_}*0.5"
            f["G&A (cash)"] = f"={P}{rr_}*(1-{r['payroll_rd']}-{r['payroll_sm']})+{NP}{rr_}*0.3"
            f["Total opex (cash)"] = f"={L['R&D (cash)']}{rr_}+{L['S&M (cash)']}{rr_}+{L['G&A (cash)']}{rr_}"
            f["EBITDA (pre-SBC)"] = f"={L['Gross profit']}{rr_}-{L['Total opex (cash)']}{rr_}"
            f["Capex"] = f"={L['Recognized revenue']}{rr_}*{r['capex_pct']}"
            cx = L["Capex"]
            f["D&A"] = f"=SUM(INDEX(${cx}$1:${cx}${last},MAX(ROW()-35,{FIRST_ROW})):{cx}{rr_})/36"
            f["Operating income"] = f"={L['EBITDA (pre-SBC)']}{rr_}-{L['SBC (non-cash)']}{rr_}-{L['D&A']}{rr_}"
            f["Equity raised"] = f"=SUMIF({r['financing'][0]},{idx},{r['financing'][1]})"
            f["Acquisitions (cash)"] = f"=SUMIF({r['acq_cash'][0]},{idx},{r['acq_cash'][1]})"
            prev_cash = r["opening_cash"] if i == 0 else f"{L['Cash (end of month)']}{rr_ - 1}"
            f["Interest income"] = f"=MAX({prev_cash},0)*{r['interest_yield']}/12"
            f["Net income"] = f"={L['Operating income']}{rr_}+{L['Interest income']}{rr_}"
            RRc = L["Run-rate (annualized)"]
            f["Working capital"] = "=0" if i == 0 else f"={r['wc_pct']}*({RRc}{rr_}-{RRc}{rr_ - 1})"
            f["Operating cash flow"] = f"={L['EBITDA (pre-SBC)']}{rr_}+{L['Interest income']}{rr_}+{L['Working capital']}{rr_}"
            f["Free cash flow"] = f"={L['Operating cash flow']}{rr_}-{L['Capex']}{rr_}"
            f["Cash (end of month)"] = (f"={prev_cash}+{L['Equity raised']}{rr_}+{L['Free cash flow']}{rr_}"
                                        f"-{L['Acquisitions (cash)']}{rr_}")
            for name in cols:
                c = w[f"{L[name]}{rr_}"]
                c.value = f[name]
                c.font = BLUE if name == "Month" else BLACK
                if name in ("Gross margin",):
                    c.number_format = PCT
                elif name in ("Headcount",):
                    c.number_format = NUM
                elif name not in ("Month", "Idx", "Year"):
                    c.number_format = USD
        w.freeze_panes = w[f"D{FIRST_ROW}"]
        refs[comp]["monthly"] = (f"'{comp}_Monthly'", FIRST_ROW, last, L)

    # ----------------------------------------------------------------- Annual
    an = wb.create_sheet("Annual")
    an["A1"] = "Annual roll-up (SUMIFS over monthly formulas)"
    an["A1"].font = TITLE
    an["A2"] = "=\"Scenario: \"&Assumptions!$C$3"
    an["A2"].font = GREEN
    years = ["2024", "2025", "2026", "2027"]
    flow_rows = ["Recognized revenue", "COGS", "Gross profit", "Payroll (cash)", "SBC (non-cash)", "R&D (cash)",
                 "S&M (cash)", "G&A (cash)", "Training/research compute", "Total opex (cash)", "EBITDA (pre-SBC)",
                 "D&A", "Operating income", "Interest income", "Net income", "Working capital", "Operating cash flow", "Capex",
                 "Free cash flow", "Equity raised", "Acquisitions (cash)"]
    row = 4
    for comp in companies:
        sheet, fr, lr, LL = refs[comp]["monthly"]
        an.cell(row=row, column=1, value=comp).font = Font(name=F, bold=True, size=13)
        row += 1
        for j, lab in enumerate(["Metric (USD)"] + years, 1):
            c = an.cell(row=row, column=j, value=lab)
            c.font = HEAD
            c.fill = HEADFILL
        row += 1
        rowmap = {}
        yr_rng = f"{sheet}!${LL['Year']}${fr}:${LL['Year']}${lr}"
        for metric in flow_rows:
            an.cell(row=row, column=1, value=metric).font = BLACK
            for j, y in enumerate(years, start=2):
                rng = f"{sheet}!${LL[metric]}${fr}:${LL[metric]}${lr}"
                c = an.cell(row=row, column=j, value=f'=SUMIFS({rng},{yr_rng},"{y}")')
                c.font = GREEN
                c.number_format = USD
            rowmap[metric] = row
            row += 1
        # derived
        derived = [
            ("Gross margin", lambda col: f"=IF({col}{rowmap['Recognized revenue']}=0,0,{col}{rowmap['Gross profit']}/{col}{rowmap['Recognized revenue']})", PCT),
            ("EBITDA margin", lambda col: f"=IF({col}{rowmap['Recognized revenue']}=0,0,{col}{rowmap['EBITDA (pre-SBC)']}/{col}{rowmap['Recognized revenue']})", PCT),
            ("Exit run-rate (Dec)", None, USD),
            ("Year-end cash", None, USD),
            ("Year-end headcount", None, NUM),
            ("Average monthly cash burn (-FCF/12)", lambda col: f"=-{col}{rowmap['Free cash flow']}/12", USD),
            ("Revenue growth y/y", lambda col: (f"=IF({chr(ord(col) - 1)}{rowmap['Recognized revenue']}=0,0,{col}{rowmap['Recognized revenue']}/{chr(ord(col) - 1)}{rowmap['Recognized revenue']}-1)" if col != "B" else "=0"), PCT),
        ]
        for name, fn, fmt in derived:
            an.cell(row=row, column=1, value=name).font = BOLD
            for j, y in enumerate(years, start=2):
                col = get_column_letter(j)
                dec_row = fr + (int(y) - 2024) * 12 + 11
                if name == "Exit run-rate (Dec)":
                    v = f"={sheet}!{LL['Run-rate (annualized)']}{dec_row}"
                elif name == "Year-end cash":
                    v = f"={sheet}!{LL['Cash (end of month)']}{dec_row}"
                elif name == "Year-end headcount":
                    v = f"={sheet}!{LL['Headcount']}{dec_row}"
                else:
                    v = fn(col)
                c = an.cell(row=row, column=j, value=v)
                c.font = GREEN if v.startswith(f"={sheet}") else BLACK
                c.number_format = fmt
            rowmap[name] = row
            row += 1
        # multiples
        val_row = row
        an.cell(row=row, column=1, value="Latest valuation (post-money, USD)").font = BOLD
        c = an.cell(row=row, column=2, value=inputs[comp]["valuation"]["value"])
        c.font = BLUE
        c.number_format = USD
        an.cell(row=row, column=3, value=inputs[comp]["valuation"]["note"]).font = BLACK
        row += 1
        for lab, ref in [("Valuation / 2026 recognized revenue", f"D{rowmap['Recognized revenue']}"),
                         ("Valuation / Dec-2026 exit run-rate", f"D{rowmap['Exit run-rate (Dec)']}"),
                         ("Valuation / 2026 gross profit", f"D{rowmap['Gross profit']}"),
                         ("Valuation / 2027 recognized revenue", f"E{rowmap['Recognized revenue']}")]:
            an.cell(row=row, column=1, value=lab).font = BOLD
            c = an.cell(row=row, column=2, value=f"=IF({ref}<=0,0,$B${val_row}/{ref})")
            c.font = BLACK
            c.number_format = MULT
            row += 1
        an.cell(row=row, column=1, value="Runway at Dec-2026 burn rate (months, if burning)").font = BOLD
        c = an.cell(row=row, column=2, value=f"=IF({sheet}!{LL['Free cash flow']}{fr + 35}>=0,\"cash-flow positive\",{sheet}!{LL['Cash (end of month)']}{fr + 35}/-{sheet}!{LL['Free cash flow']}{fr + 35})")
        c.font = GREEN
        c.number_format = '0.0'
        row += 3
        refs[comp]["annual"] = rowmap
    an.column_dimensions["A"].width = 44
    for col in "BCDE":
        an.column_dimensions[col].width = 18
    an.column_dimensions["C"].width = 18

    # -------------------------------------------------------- Scale_Economics
    se = wb.create_sheet("Scale_Economics")
    se["A1"] = "Steady-state profitability at $5B and $10B recognized revenue"
    se["A1"].font = TITLE
    se["A2"] = "Operating margin = gross margin - cash opex % - SBC %. Inputs are judgement calls, not observations."
    hdr(se, 4, ["Company / case", "Revenue (USD)", "Gross margin", "Cash opex % rev", "SBC % rev",
                "Gross profit", "EBITDA (pre-SBC)", "Operating income", "Operating margin", "Rationale"],
        [34, 18, 13, 14, 11, 18, 18, 18, 14, 90])
    row = 5
    for comp, cases in inputs.get("_scale", {}).items():
        for case in cases:
            se.cell(row=row, column=1, value=f"{comp} - {case['label']}").font = BLACK
            for j, k, fmt in [(2, "revenue", USD), (3, "gm", PCT), (4, "opex_pct", PCT), (5, "sbc_pct", PCT)]:
                c = se.cell(row=row, column=j, value=case[k])
                c.font = BLUE
                c.number_format = fmt
                if j in (3, 4):
                    c.fill = YELLOW
            for j, fml, fmt in [(6, f"=B{row}*C{row}", USD), (7, f"=F{row}-B{row}*D{row}", USD),
                                (8, f"=G{row}-B{row}*E{row}", USD), (9, f"=IF(B{row}=0,0,H{row}/B{row})", PCT)]:
                c = se.cell(row=row, column=j, value=fml)
                c.font = BLACK
                c.number_format = fmt
            se.cell(row=row, column=10, value=case["note"]).font = BLACK
            row += 1
    row += 2
    se.cell(row=row, column=1, value="Sensitivity: operating margin at any revenue = GM - opex% (rows GM, cols opex% incl. SBC)").font = BOLD
    row += 1
    gms = [0.25, 0.35, 0.45, 0.55, 0.65, 0.75]
    opx = [0.20, 0.30, 0.40, 0.50, 0.60]
    se.cell(row=row, column=1, value="GM \\ opex%").font = BOLD
    for j, o in enumerate(opx, start=2):
        c = se.cell(row=row, column=j, value=o)
        c.font = BLUE
        c.number_format = PCT
    top = row
    for i, g in enumerate(gms, start=1):
        c = se.cell(row=top + i, column=1, value=g)
        c.font = BLUE
        c.number_format = PCT
        for j in range(2, 2 + len(opx)):
            col = get_column_letter(j)
            c = se.cell(row=top + i, column=j, value=f"=$A{top + i}-{col}${top}")
            c.font = BLACK
            c.number_format = PCT

    # ---------------------------------------------------------- GPU_Unit_Econ
    gu = wb.create_sheet("GPU_Unit_Econ")
    gu["A1"] = "Baseten dedicated-GPU unit economics (per GPU-hour) - CLASS E (modelled): price, discount and utilization are assumptions"
    gu["A1"].font = TITLE
    ue = inputs["_gpu"]
    items = [("Wholesale cost per B300 GPU-hour (WhiteFiber TCV / GPU-hours)", ue["cost_per_hr"], USD + ".00", "A/D: $165.2M / (1,392 GPUs x 36 mo x 730.5 h) - WhiteFiber 10-Q Aug-2026"),
             ("Other direct cost per GPU-hour (network, storage, egress, support, tooling)", ue["other_cost_per_hr"], '$0.00', "E: assumption"),
             ("Published B200 list price per GPU-hour", ue["list_price"], '$0.00', "B: baseten.co/pricing ($0.16633/min)"),
             ("Assumed enterprise discount to list", ue["discount"], PCT, "E: assumption (volume/reserved pricing)"),
             ("Billable utilization of contracted GPU-hours", ue["utilization"], PCT, "E: assumption (idle, failover, burst headroom)")]
    for i, (lab, v, fmt, src) in enumerate(items, start=3):
        gu.cell(row=i, column=1, value=lab).font = BLACK
        c = gu.cell(row=i, column=2, value=v)
        c.font = BLUE
        c.number_format = fmt.replace("$#,##0;($#,##0);\"-\".00", "$0.00")
        if "assumption" in src:
            c.fill = YELLOW
        gu.cell(row=i, column=3, value=src).font = BLACK
    gu["B3"].number_format = "$0.00"
    gu["A9"] = "Realized price per billed GPU-hour"
    gu["B9"] = "=B5*(1-B6)"
    gu["A10"] = "Cost per billed GPU-hour = (wholesale + other) / utilization"
    gu["B10"] = "=(B3+B4)/B7"
    gu["A11"] = "Gross margin per billed GPU-hour"
    gu["B11"] = "=IF(B9=0,0,1-B10/B9)"
    for c, fmt in (("B9", "$0.00"), ("B10", "$0.00"), ("B11", PCT)):
        gu[c].number_format = fmt
        gu[c].font = BLACK
    gu["A13"] = "Sensitivity: gross margin by realized price (cols) and utilization (rows)"
    gu["A13"].font = BOLD
    prices = [5.0, 6.0, 7.0, 8.0, 9.0, 10.0]
    utils = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    gu["A14"] = "Util \\ $/hr"
    for j, p in enumerate(prices, start=2):
        c = gu.cell(row=14, column=j, value=p)
        c.font = BLUE
        c.number_format = "$0.00"
    for i, u in enumerate(utils, start=15):
        c = gu.cell(row=i, column=1, value=u)
        c.font = BLUE
        c.number_format = PCT
        for j in range(2, 2 + len(prices)):
            col = get_column_letter(j)
            c = gu.cell(row=i, column=j, value=f"=1-($B$3+$B$4)/$A{i}/{col}$14")
            c.font = BLACK
            c.number_format = PCT
    gu["A22"] = "Contracted WhiteFiber capacity (GPUs)"
    gu["B22"] = ue["gpus"]
    gu["B22"].font = BLUE
    gu["C22"] = "A + D: 1,392 (named) + 968 (same customer, Q3-2026 10-Q)"
    gu["A23"] = "Annual wholesale cost of that capacity"
    gu["B23"] = "=B22*B3*8766"
    gu["B23"].number_format = USD
    gu["A24"] = "Revenue needed to earn the modeled gross margin on it"
    gu["B24"] = "=B22*8766*B7*B9"
    gu["B24"].number_format = USD
    gu["A26"] = "Sensitivity: gross margin by enterprise discount to list (other inputs as above)"
    gu["A26"].font = BOLD
    gu["A27"] = "Discount"
    gu["B27"] = "Gross margin"
    for i, dsc in enumerate([0.15, 0.25, 0.35, 0.45], start=28):
        c = gu.cell(row=i, column=1, value=dsc)
        c.font = BLUE
        c.number_format = PCT
        c = gu.cell(row=i, column=2, value=f"=IF($B$5*(1-A{i})=0,0,1-(($B$3+$B$4)/$B$7)/($B$5*(1-A{i})))")
        c.font = BLACK
        c.number_format = PCT
    gu["A33"] = ("Reading: the result swings from about 38% to about 4% across plausible discounts. The realized price is "
                 "not disclosed, so this sheet bounds the margin; it does not measure it (adversarial review).")
    gu.column_dimensions["A"].width = 70
    gu.column_dimensions["B"].width = 14
    gu.column_dimensions["C"].width = 70

    # ------------------------------------------------------------- MonteCarlo
    mc = wb.create_sheet("MonteCarlo")
    mc["A1"] = "Monte Carlo (10,000 iterations, model.py) - static outputs, USD"
    mc["A1"].font = TITLE
    mc["A2"] = "Each scalar and each non-observed anchor drawn from triangular(low, base, high). Observed anchors fixed."
    row = 4
    for comp, df in mc_summary.items():
        mc.cell(row=row, column=1, value=comp).font = Font(name=F, bold=True, size=13)
        row += 1
        hdr(mc, row, ["Output"] + list(df.columns), [30] + [16] * len(df.columns))
        row += 1
        for name, rec in df.iterrows():
            mc.cell(row=row, column=1, value=name).font = BLACK
            for j, v in enumerate(rec.values, start=2):
                c = mc.cell(row=row, column=j, value=float(v))
                c.font = BLUE
                c.number_format = PCT if name.startswith("gm") else ('0.0' if name.startswith("runway") else USD)
            row += 1
        row += 2

    # ------------------------------------------------------------ Calibration
    cb = wb.create_sheet("Calibration")
    cb["A1"] = "Calibration: model outputs vs dated evidence (live formulas; change the scenario on Assumptions!C3)"
    cb["A1"].font = TITLE
    hdr(cb, 3, ["Company", "Check", "Evidence (class)", "Evidence value", "Model value", "Test", "Result"],
        [11, 62, 58, 16, 16, 10, 16])

    def mref(comp, col, idx):
        sheet, fr, lr, LL = refs[comp]["monthly"]
        return f"{sheet}!{LL[col]}{fr + idx}"

    def msum(comp, col, i0, i1):
        sheet, fr, lr, LL = refs[comp]["monthly"]
        return f"SUM({sheet}!{LL[col]}{fr + i0}:{LL[col]}{fr + i1})"

    checks = []
    if "Baseten" in refs:
        checks += [
            ("Baseten", "Cash at end of Jan-2026 >= cash held in one HSBC money-market fund (Feb-1-2026)",
             "D: 9.38% x $4,116.9M class net assets (HSBC 497 / N-MFP3)", 386_161_054, "=" + mref("Baseten", "Cash (end of month)", 24), ">="),
            ("Baseten", "Calendar-2026 recognized revenue > $1B",
             "B-: Sarah Guo (investor/director), No Priors, May-2026", 1_000_000_000, "=" + msum("Baseten", "Recognized revenue", 24, 35), ">="),
            ("Baseten", "FY Feb-2024..Jan-2025 revenue vs '6x prior fiscal year' on a ~$5M base",
             "B: CEO to CNBC Feb-2025 (6x); C: Forbes ~$5M 2023", 30_000_000, "=" + msum("Baseten", "Recognized revenue", 1, 12), "ratio"),
            ("Baseten", "Run-rate growth Sep-2024 -> Sep-2025 (x)", "B: Fortune Sep-2025 '10x'", 10,
             "=" + mref("Baseten", "Run-rate (annualized)", 20) + "/" + mref("Baseten", "Run-rate (annualized)", 8), "ratio"),
            ("Baseten", "Run-rate growth Jun-2025 -> Jun-2026 (x)", "B: Series F release '~20x y/y'", 20,
             "=" + mref("Baseten", "Run-rate (annualized)", 29) + "/" + mref("Baseten", "Run-rate (annualized)", 17), "ratio"),
            ("Baseten", "Run-rate growth Apr-2025 -> Apr-2026 (x)", "B-: No Priors May-2026 '30x in the last 12 months'", 30,
             "=" + mref("Baseten", "Run-rate (annualized)", 27) + "/" + mref("Baseten", "Run-rate (annualized)", 15), "ratio"),
            ("Baseten", "Run-rate growth Sep-2025 -> Sep-2026 (x)", "F: X paraphrase of Sources podcast '~10x' (unverified)", 10,
             "=" + mref("Baseten", "Run-rate (annualized)", 32) + "/" + mref("Baseten", "Run-rate (annualized)", 20), "ratio"),
            ("Baseten", "Run-rate growth May-2026 -> Nov-2026 (x)", "B: Series G 'ARR 3x since our last fundraise'", 3,
             "=" + mref("Baseten", "Run-rate (annualized)", 34) + "/" + mref("Baseten", "Run-rate (annualized)", 28), "ratio"),
        ]
    if "Cognition" in refs:
        checks += [
            ("Cognition", "Cumulative free cash flow Jan-2024..Sep-2025 vs 'total net burn under $20M across the company's entire history' "
             "(info only: Windsurf brought acquired cash and the bull case passes, so this is not a contradiction)",
             "B: Cognition blog 2025-09-08 (self-reported)", -20_000_000, "=" + msum("Cognition", "Free cash flow", 0, 20), "info"),
            ("Cognition", "2026 free cash flow vs 'could push total cash burn to $800 million this year'",
             "C: The Information 2026-08-27 via TechCrunch (projection)", -800_000_000, "=" + msum("Cognition", "Free cash flow", 24, 35), ">="),
            ("Cognition", "Q2-2026 free cash flow vs 'burned roughly $200 million in Q2 2026'",
             "F: single unattributed aggregator", -200_000_000, "=" + msum("Cognition", "Free cash flow", 27, 29), "ratio"),
            ("Cognition", "Nov-2026 run-rate vs 'over $1.4B' (2026-12-03)", "B: company blog", 1_400_000_000,
             "=" + mref("Cognition", "Run-rate (annualized)", 34), ">="),
            ("Cognition", "2026 recognized revenue / Dec-2026 exit run-rate", "D: arithmetic - shows how far a run-rate overstates trailing revenue", 1,
             "=" + msum("Cognition", "Recognized revenue", 24, 35) + "/" + mref("Cognition", "Run-rate (annualized)", 35), "info"),
        ]
    for i, (comp, lab, evd, val, fml, test) in enumerate(checks, start=4):
        cb.cell(row=i, column=1, value=comp).font = BLACK
        cb.cell(row=i, column=2, value=lab).font = BLACK
        cb.cell(row=i, column=3, value=evd).font = BLACK
        c = cb.cell(row=i, column=4, value=val)
        c.font = BLUE
        c.number_format = USD if abs(val) > 1000 else "0.0x"
        c = cb.cell(row=i, column=5, value=fml)
        c.font = GREEN
        c.number_format = USD if abs(val) > 1000 else "0.0x"
        cb.cell(row=i, column=6, value=test).font = BLACK
        if test == ">=":
            res = f'=IF(E{i}>=D{i},"consistent","INCONSISTENT")'
        elif test == "ratio":
            res = f'=IF(D{i}=0,"n/a",IF(AND(E{i}/D{i}>=0.67,E{i}/D{i}<=1.5),"consistent",IF(E{i}/D{i}<0.67,"model LOWER","model HIGHER")))'
        else:
            res = '="info"'
        cb.cell(row=i, column=7, value=res).font = BLACK
    cb.cell(row=len(checks) + 6, column=1,
            value="'ratio' test: consistent if model/evidence is within 0.67x-1.5x (growth multiples and podcast figures are approximate).").font = BLACK

    # --------------------------------------------------------------- Evidence
    ev = wb.create_sheet("Evidence")
    cols_ev = ["id", "company", "metric", "value", "unit", "as_of", "published", "classification", "confidence",
               "source_org", "url"]
    hdr(ev, 1, cols_ev, [8, 11, 60, 18, 14, 11, 11, 8, 10, 40, 60])
    for i, rec in enumerate(evidence[cols_ev].itertuples(index=False), start=2):
        for j, v in enumerate(rec, start=1):
            c = ev.cell(row=i, column=j, value=(None if (isinstance(v, float) and pd.isna(v)) else v))
            c.font = BLUE if j == 4 else BLACK
            if j == 4:
                c.number_format = '#,##0.####'

    for sh in wb.worksheets:
        for row_ in sh.iter_rows():
            for c in row_:
                if c.font is None or c.font.name != F:
                    c.font = Font(name=F, size=c.font.size if c.font else 10, bold=c.font.bold if c.font else False,
                                  color=c.font.color if c.font else None)
    wb.save(out)
    return refs


if __name__ == "__main__":
    inputs = json.loads((ROOT / "model_inputs.json").read_text())
    mc = {k: pd.read_csv(ROOT / "work" / f"mc_{k.lower()}.csv", index_col=0) for k in inputs if not k.startswith("_")}
    evidence = pd.read_csv(ROOT / "evidence.csv")
    build({k: v for k, v in inputs.items() if not k.startswith("_")} | {"_scale": inputs["_scale"], "_gpu": inputs["_gpu"]},
          mc, evidence, ROOT / "financial_model.xlsx")
    print("wrote financial_model.xlsx")
