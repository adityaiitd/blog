#!/usr/bin/env python3
"""
Monthly P&L / cash-flow reconstruction and Monte Carlo for Baseten and Cognition.

Method (identical logic is written as live formulas into financial_model.xlsx):
  * Revenue: dated annualized run-rate (RR) observations are interpolated log-linearly
    (constant monthly growth between observations). Recognized revenue in month m is
    RR_m / 12 x (1 - run-rate haircut). A run-rate is NOT treated as annual revenue.
  * Gross margin follows an interpolated path between dated margin anchors (scenario-specific).
  * Opex = headcount x fully loaded cash cost / 12 + non-payroll opex (% of revenue)
           + discretionary model-training compute (Cognition) / R&D compute (Baseten).
  * SBC is shown separately (non-cash), so EBITDA (pre-SBC) and GAAP-like operating income differ.
  * Cash: opening cash + primary financing - operating burn - capex + interest income
          (+ customer prepayments / - supplier prepayments where evidenced).
Every input that is not source-backed is a labeled assumption with a low/base/high range.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
MONTHS = pd.period_range("2024-01", "2027-12", freq="M")
SCEN = ["low", "base", "high"]


def mi(p: str) -> int:
    """Month index (0 = Jan-2024)."""
    per = pd.Period(p, "M")
    return (per.year - 2024) * 12 + per.month - 1


def loglin(anchors: list[tuple[str, float]], n: int = len(MONTHS)) -> np.ndarray:
    """Log-linear interpolation of (month, value) anchors; flat extrapolation outside."""
    xs = np.array([mi(a) for a, _ in anchors], dtype=float)
    ys = np.log(np.array([v for _, v in anchors], dtype=float))
    return np.exp(np.interp(np.arange(n), xs, ys))


def lin(anchors: list[tuple[str, float]], n: int = len(MONTHS)) -> np.ndarray:
    xs = np.array([mi(a) for a, _ in anchors], dtype=float)
    ys = np.array([v for _, v in anchors], dtype=float)
    return np.interp(np.arange(n), xs, ys)


@dataclass
class Scenario:
    rr: list[tuple[str, float]]            # annualized run-rate anchors (USD)
    gm: list[tuple[str, float]]            # gross-margin anchors (fraction)
    hc: list[tuple[str, float]]            # headcount anchors
    loaded_cost: float                     # cash cost per head per year (salary+benefits+payroll tax+T&E)
    sbc_per_head: float                    # stock comp per head per year (non-cash)
    nonpayroll_opex_pct: float             # non-payroll S&M + G&A + R&D tools, % of revenue
    rd_compute: list[tuple[str, float]]    # discretionary training / research compute, USD per month
    capex_pct: float                       # capex % of revenue (owned equipment, office build-outs)
    haircut: float                         # run-rate -> recognized revenue haircut
    financing: list[tuple[str, float]]     # primary equity raised (month, USD)
    opening_cash: float                    # cash at 2024-01
    acq_cash: list[tuple[str, float]] = field(default_factory=list)  # cash paid for acquisitions
    interest_yield: float = 0.04
    payroll_split: tuple[float, float, float] = (0.6, 0.25, 0.15)  # R&D, S&M, G&A


def run(s: Scenario) -> pd.DataFrame:
    n = len(MONTHS)
    rr = loglin(s.rr)
    rev = rr / 12 * (1 - s.haircut)
    gm = lin(s.gm)
    gp = rev * gm
    cogs = rev - gp
    hc = lin(s.hc)
    payroll = hc * s.loaded_cost / 12
    sbc = hc * s.sbc_per_head / 12
    nonpay = rev * s.nonpayroll_opex_pct
    rdc = lin(s.rd_compute)
    rd = payroll * s.payroll_split[0] + rdc + nonpay * 0.2
    sm = payroll * s.payroll_split[1] + nonpay * 0.5
    ga = payroll * s.payroll_split[2] + nonpay * 0.3
    opex_cash = rd + sm + ga
    ebitda = gp - opex_cash
    capex = rev * s.capex_pct
    da = pd.Series(capex).rolling(36, min_periods=1).sum().values / 36  # 3-yr straight line
    op_inc = ebitda - sbc - da
    fin = np.zeros(n)
    for m, v in s.financing:
        fin[mi(m)] += v
    acq = np.zeros(n)
    for m, v in s.acq_cash:
        acq[mi(m)] += v
    cash = np.zeros(n)
    interest = np.zeros(n)
    c = s.opening_cash
    for i in range(n):
        interest[i] = max(c, 0) * s.interest_yield / 12
        c = c + fin[i] + ebitda[i] + interest[i] - capex[i] - acq[i]
        cash[i] = c
    net_income = op_inc + interest
    ocf = ebitda + interest
    fcf = ocf - capex
    df = pd.DataFrame({
        "month": MONTHS.astype(str), "run_rate": rr, "revenue": rev, "cogs": cogs, "gross_profit": gp,
        "gross_margin": gm, "headcount": hc, "payroll_cash": payroll, "sbc": sbc, "rd": rd, "sm": sm,
        "ga": ga, "rd_compute": rdc, "opex_cash": opex_cash, "ebitda": ebitda, "da": da,
        "operating_income": op_inc, "interest": interest, "net_income": net_income,
        "ocf": ocf, "capex": capex, "fcf": fcf, "financing": fin, "acquisitions": acq, "cash": cash,
    })
    return df


def annual(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["year"] = d["month"].str[:4]
    flows = ["revenue", "cogs", "gross_profit", "payroll_cash", "sbc", "rd", "sm", "ga", "rd_compute",
             "opex_cash", "ebitda", "da", "operating_income", "interest", "net_income", "ocf", "capex",
             "fcf", "financing", "acquisitions"]
    a = d.groupby("year")[flows].sum()
    a["exit_run_rate"] = d.groupby("year")["run_rate"].last()
    a["gross_margin"] = a["gross_profit"] / a["revenue"]
    a["ye_cash"] = d.groupby("year")["cash"].last()
    a["ye_headcount"] = d.groupby("year")["headcount"].last()
    a["monthly_burn_avg"] = -a["fcf"] / 12
    return a


def tri(rng, lo, mode, hi, size):
    lo, mode, hi = sorted([lo, mode, hi])[0], mode, sorted([lo, mode, hi])[2]
    if hi - lo < 1e-12:
        return np.full(size, mode)
    return rng.triangular(lo, mode, hi, size)


def monte_carlo(scen: dict[str, Scenario], n: int = 10_000, seed: int = 7,
                rr_keys: list[str] | None = None) -> pd.DataFrame:
    """Sample each scalar parameter from a triangular(low, base, high) distribution and each
    run-rate / GM / headcount anchor value independently (anchors that are observed facts are
    identical across scenarios, so they do not vary). Returns one row per iteration."""
    rng = np.random.default_rng(seed)
    lo, ba, hi = scen["low"], scen["base"], scen["high"]
    out = []

    def anchor_draw(attr, i):
        a_lo, a_ba, a_hi = getattr(lo, attr), getattr(ba, attr), getattr(hi, attr)
        res = []
        for (m, v0), (_, v1), (_, v2) in zip(a_lo, a_ba, a_hi):
            res.append((m, float(tri(rng, v0, v1, v2, 1)[0])))
        return res

    scal = {k: tri(rng, getattr(lo, k), getattr(ba, k), getattr(hi, k), n)
            for k in ["loaded_cost", "sbc_per_head", "nonpayroll_opex_pct", "capex_pct", "haircut"]}
    for i in range(n):
        s = Scenario(
            rr=anchor_draw("rr", i), gm=anchor_draw("gm", i), hc=anchor_draw("hc", i),
            loaded_cost=scal["loaded_cost"][i], sbc_per_head=scal["sbc_per_head"][i],
            nonpayroll_opex_pct=scal["nonpayroll_opex_pct"][i], rd_compute=anchor_draw("rd_compute", i),
            capex_pct=scal["capex_pct"][i], haircut=scal["haircut"][i], financing=ba.financing,
            opening_cash=ba.opening_cash, acq_cash=ba.acq_cash,
        )
        a = annual(run(s))
        out.append({
            "rev_2025": a.loc["2025", "revenue"], "rev_2026": a.loc["2026", "revenue"],
            "rev_2027": a.loc["2027", "revenue"], "exit_rr_2026": a.loc["2026", "exit_run_rate"],
            "gp_2026": a.loc["2026", "gross_profit"], "gm_2026": a.loc["2026", "gross_margin"],
            "ebitda_2026": a.loc["2026", "ebitda"], "opinc_2026": a.loc["2026", "operating_income"],
            "ni_2026": a.loc["2026", "net_income"], "fcf_2026": a.loc["2026", "fcf"],
            "fcf_2027": a.loc["2027", "fcf"], "ye_cash_2026": a.loc["2026", "ye_cash"],
            "ye_cash_2027": a.loc["2027", "ye_cash"],
        })
    return pd.DataFrame(out)


def summarize_mc(mc: pd.DataFrame) -> pd.DataFrame:
    q = mc.quantile([0.05, 0.25, 0.5, 0.75, 0.95]).T
    q.columns = ["p05", "p25", "p50", "p75", "p95"]
    q["mean"] = mc.mean()
    return q
