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
  * Working capital: change in net prepayments = wc_pct x change in run-rate (positive = customers
    prepay more than the company prepays suppliers; negative = net supplier prepayments).
  * Cash: opening cash + primary financing + EBITDA + interest + working capital - capex - acquisitions.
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
    wc_pct: float = 0.0                    # net prepayment balance change per $ of run-rate change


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
    wc = np.concatenate([[0.0], np.diff(rr)]) * s.wc_pct
    cash = np.zeros(n)
    interest = np.zeros(n)
    c = s.opening_cash
    for i in range(n):
        interest[i] = max(c, 0) * s.interest_yield / 12
        c = c + fin[i] + ebitda[i] + interest[i] + wc[i] - capex[i] - acq[i]
        cash[i] = c
    net_income = op_inc + interest
    ocf = ebitda + interest + wc
    fcf = ocf - capex
    df = pd.DataFrame({
        "month": MONTHS.astype(str), "run_rate": rr, "revenue": rev, "cogs": cogs, "gross_profit": gp,
        "gross_margin": gm, "headcount": hc, "payroll_cash": payroll, "sbc": sbc, "rd": rd, "sm": sm,
        "ga": ga, "rd_compute": rdc, "opex_cash": opex_cash, "ebitda": ebitda, "da": da,
        "operating_income": op_inc, "interest": interest, "net_income": net_income,
        "working_capital": wc, "ocf": ocf, "capex": capex, "fcf": fcf, "financing": fin, "acquisitions": acq, "cash": cash,
    })
    return df


def annual(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["year"] = d["month"].str[:4]
    flows = ["revenue", "cogs", "gross_profit", "payroll_cash", "sbc", "rd", "sm", "ga", "rd_compute",
             "opex_cash", "ebitda", "da", "operating_income", "interest", "net_income", "working_capital",
             "ocf", "capex", "fcf", "financing", "acquisitions"]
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


def tri_inv(u: float, lo: float, mode: float, hi: float) -> float:
    """Inverse CDF of a triangular distribution (lo <= mode <= hi after sorting)."""
    a, b = min(lo, mode, hi), max(lo, mode, hi)
    c = mode
    if b - a < 1e-12:
        return c
    fc = (c - a) / (b - a)
    if u < fc:
        return a + np.sqrt(u * (b - a) * (c - a))
    return b - np.sqrt((1 - u) * (b - a) * (b - c))


def monte_carlo(scen: dict[str, Scenario], n: int = 10_000, seed: int = 7,
                rr_keys: list[str] | None = None) -> pd.DataFrame:
    """10,000 draws. Each scalar is drawn independently from triangular(low, base, high).
    Each dated anchor PATH (run-rate, gross margin, headcount, training compute) is drawn with ONE
    common percentile per iteration, so all anchors on a path move together (fully correlated within
    a path; independent across paths). Observed anchors (low = base = high) stay fixed. This replaced
    an earlier design that drew every anchor independently and understated uncertainty
    (adversarial review, general finding #17)."""
    rng = np.random.default_rng(seed)
    lo, ba, hi = scen["low"], scen["base"], scen["high"]
    out = []

    def path_draw(attr, u):
        a_lo, a_ba, a_hi = getattr(lo, attr), getattr(ba, attr), getattr(hi, attr)
        if attr in ("rd_compute",):
            # for cost paths the 'low' (bear) column holds the higher value; use bull->bear ordering
            return [(m, float(tri_inv(u, v2, v1, v0))) for (m, v0), (_, v1), (_, v2) in zip(a_lo, a_ba, a_hi)]
        return [(m, float(tri_inv(u, v0, v1, v2))) for (m, v0), (_, v1), (_, v2) in zip(a_lo, a_ba, a_hi)]

    scal = {k: tri(rng, getattr(lo, k), getattr(ba, k), getattr(hi, k), n)
            for k in ["loaded_cost", "sbc_per_head", "nonpayroll_opex_pct", "capex_pct", "haircut", "wc_pct"]}
    U = rng.random((n, 4))
    for i in range(n):
        s = Scenario(
            rr=path_draw("rr", U[i, 0]), gm=path_draw("gm", U[i, 1]), hc=path_draw("hc", U[i, 2]),
            loaded_cost=scal["loaded_cost"][i], sbc_per_head=scal["sbc_per_head"][i],
            nonpayroll_opex_pct=scal["nonpayroll_opex_pct"][i], rd_compute=path_draw("rd_compute", U[i, 3]),
            capex_pct=scal["capex_pct"][i], haircut=scal["haircut"][i], financing=ba.financing,
            opening_cash=ba.opening_cash, acq_cash=ba.acq_cash, interest_yield=ba.interest_yield,
            payroll_split=ba.payroll_split, wc_pct=scal["wc_pct"][i],
        )
        out.append(metrics(run(s)))
    return pd.DataFrame(out)


def metrics(df: pd.DataFrame) -> dict:
    """Headline outputs used in the comparison table (one dict per run)."""
    a = annual(df)
    dec26 = df[df.month == "2026-12"].iloc[0]
    burn_dec26 = -dec26["fcf"]
    return {
        "rev_2024": a.loc["2024", "revenue"], "rev_2025": a.loc["2025", "revenue"],
        "rev_2026": a.loc["2026", "revenue"], "rev_2027": a.loc["2027", "revenue"],
        "exit_rr_2026": a.loc["2026", "exit_run_rate"], "exit_rr_2027": a.loc["2027", "exit_run_rate"],
        "gp_2026": a.loc["2026", "gross_profit"], "gm_2026": a.loc["2026", "gross_margin"],
        "gm_2027": a.loc["2027", "gross_margin"],
        "opex_cash_2026": a.loc["2026", "opex_cash"], "sbc_2026": a.loc["2026", "sbc"],
        "ebitda_2026": a.loc["2026", "ebitda"], "opinc_2026": a.loc["2026", "operating_income"],
        "ni_2026": a.loc["2026", "net_income"], "ni_2027": a.loc["2027", "net_income"],
        "ocf_2026": a.loc["2026", "ocf"], "capex_2026": a.loc["2026", "capex"],
        "fcf_2026": a.loc["2026", "fcf"], "fcf_2027": a.loc["2027", "fcf"],
        "burn_monthly_avg_2026": -a.loc["2026", "fcf"] / 12, "burn_dec_2026": burn_dec26,
        "ye_cash_2026": a.loc["2026", "ye_cash"], "ye_cash_2027": a.loc["2027", "ye_cash"],
        "runway_months_dec26": (dec26["cash"] / burn_dec26) if burn_dec26 > 0 else np.inf,
    }


def summarize_mc(mc: pd.DataFrame) -> pd.DataFrame:
    q = mc.quantile([0.05, 0.25, 0.5, 0.75, 0.95]).T
    q.columns = ["p05", "p25", "p50", "p75", "p95"]
    q["mean"] = mc.mean()
    return q


# --------------------------------------------------------------------------------------
# Driver: model_inputs.json -> scenarios, Monte Carlo, revenue_history.csv, summaries
# --------------------------------------------------------------------------------------
def scenario_from_inputs(spec: dict, which: str) -> Scenario:
    sc = {k: v[which] for k, v in spec["scalars"].items()}
    anc = lambda tab: [(a["month"], float(a[which])) for a in spec[tab]]
    return Scenario(
        rr=anc("rr"), gm=anc("gm"), hc=anc("hc"), rd_compute=anc("rd_compute"),
        loaded_cost=sc["loaded_cost"], sbc_per_head=sc["sbc_per_head"],
        nonpayroll_opex_pct=sc["nonpayroll_opex_pct"], capex_pct=sc["capex_pct"], haircut=sc["haircut"],
        financing=[(e["month"], float(e["amount"])) for e in spec.get("financing", [])],
        acq_cash=[(e["month"], float(e["amount"])) for e in spec.get("acq_cash", [])],
        opening_cash=sc["opening_cash"], interest_yield=sc["interest_yield"],
        payroll_split=(sc["payroll_rd"], sc["payroll_sm"], 1 - sc["payroll_rd"] - sc["payroll_sm"]),
        wc_pct=sc["wc_pct"],
    )


def revenue_history(comp: str, spec: dict, runs: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Monthly + quarterly run-rate and recognized revenue, flagging observed vs interpolated months."""
    obs = {a["month"]: a for a in spec["rr"]}
    rows = []
    for i, m in enumerate(MONTHS.astype(str)):
        a = obs.get(m)
        rows.append({
            "company": comp, "period_type": "month", "period": m,
            "run_rate_low": runs["low"].run_rate[i], "run_rate_base": runs["base"].run_rate[i],
            "run_rate_high": runs["high"].run_rate[i],
            "recognized_revenue_low": runs["low"].revenue[i], "recognized_revenue_base": runs["base"].revenue[i],
            "recognized_revenue_high": runs["high"].revenue[i],
            "run_rate_status": ("anchor: " + a["class"]) if a else "interpolated (E)",
            "anchor_note": a["note"] if a else "",
            "recognized_revenue_status": "modelled (E): run-rate/12 x (1 - haircut); no recognized revenue is public",
        })
    df = pd.DataFrame(rows)
    df["q"] = pd.PeriodIndex(df.period, freq="M").asfreq("Q").astype(str)
    qa = df.groupby("q").agg(
        run_rate_low=("run_rate_low", "last"), run_rate_base=("run_rate_base", "last"),
        run_rate_high=("run_rate_high", "last"), recognized_revenue_low=("recognized_revenue_low", "sum"),
        recognized_revenue_base=("recognized_revenue_base", "sum"),
        recognized_revenue_high=("recognized_revenue_high", "sum"),
        anchors=("run_rate_status", lambda x: "; ".join(v for v in x if v.startswith("anchor"))),
    ).reset_index().rename(columns={"q": "period"})
    qa["company"], qa["period_type"] = comp, "quarter"
    qa["run_rate_status"] = "quarter-end month run-rate (E unless anchored)"
    qa["anchor_note"] = qa.pop("anchors")
    qa["recognized_revenue_status"] = "sum of modelled months (E)"
    return pd.concat([df.drop(columns="q"), qa], ignore_index=True)


def main() -> None:
    inputs = json.loads((ROOT / "model_inputs.json").read_text())
    comps = [k for k in inputs if not k.startswith("_")]
    (ROOT / "work").mkdir(exist_ok=True)
    hist, summary = [], {}
    for comp in comps:
        spec = inputs[comp]
        scen = {w: scenario_from_inputs(spec, w) for w in SCEN}
        runs = {w: run(s) for w, s in scen.items()}
        for w, df in runs.items():
            df.to_csv(ROOT / "work" / f"monthly_{comp.lower()}_{w}.csv", index=False)
            annual(df).to_csv(ROOT / "work" / f"annual_{comp.lower()}_{w}.csv")
        hist.append(revenue_history(comp, spec, runs))
        mc = monte_carlo(scen, n=10_000, seed=7)
        mc.to_csv(ROOT / "work" / f"mc_draws_{comp.lower()}.csv", index=False)
        sm = summarize_mc(mc.replace(np.inf, np.nan))
        sm.to_csv(ROOT / "work" / f"mc_{comp.lower()}.csv")
        summary[comp] = {"deterministic": {w: metrics(df) for w, df in runs.items()},
                         "monte_carlo": sm.to_dict(orient="index"),
                         "p_cash_negative_2027": float((mc.ye_cash_2027 < 0).mean())}
    pd.concat(hist, ignore_index=True).to_csv(ROOT / "revenue_history.csv", index=False)
    (ROOT / "work" / "model_summary.json").write_text(json.dumps(summary, indent=1, default=float))
    for comp in comps:
        b = summary[comp]["deterministic"]["base"]
        print(f"{comp}: rev2026 {b['rev_2026']/1e6:,.0f}M  gm {b['gm_2026']:.1%}  ebitda {b['ebitda_2026']/1e6:,.0f}M  "
              f"fcf {b['fcf_2026']/1e6:,.0f}M  ye cash {b['ye_cash_2026']/1e6:,.0f}M")


if __name__ == "__main__":
    main()
