"""Fraction of sources still near the midpoint at a positive cutoff, under label averaging without guidance (w = 0).

See Section sec:limitations and Appendix apx:finite-cutoff.

Setting of Theorem thm:composition with w = 0 and u0 = ell = 1: atoms {-1, +1} in R, the field is
the average of the two exact conditional fields at the label queries +1 and -1, B = u0*ell/h^2.
In tau = -log(1 - t) the flow is dx/dtau = F(s) - x with s = t x / eps^2, eps = 1 - t, and

    F(s) = (tanh(s + B) + tanh(s - B)) / 2.

Theorem thm:composition(b) gives a training atom almost surely as t -> 1. At a positive cutoff eps
the question is which fraction of the N(0,1) source still lies within
DELTA = 0.05 of the midpoint 0. Flows in one dimension preserve order and this field is odd, so
that set of sources is an interval (-x*, x*), and the fraction is 2*Phi(x*) - 1; x* is found by
bisection on x0 with |x(eps)| = DELTA.

Integration (as in composition_counterexample.py): Radau, rtol 1e-11, atol 1e-13, a burn-in in x
up to tau = 0.5, then the variable s, ds/dtau = beta F(s) + (1 + eps/t) s with beta = t/eps^2.
Once s exceeds B + 40, F(s) equals 1 in double precision and x(tau) = 1 - (1 - x1) e^{-(tau - tau1)}
is used exactly to the cutoff. The output is a numerical evaluation, not a bound.

Output: results/paperA_rev_20261209/finite_cutoff_midpoint.{json,md}
Usage:  uv run --no-project --with numpy --with scipy python scripts/theory/finite_cutoff_midpoint.py
"""
import json
import math
from pathlib import Path

from scipy.integrate import solve_ivp
from scipy.special import ndtr

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "paperA_rev_20261209"
BURN_IN = 0.5
RTOL, ATOL = 1e-11, 1e-13
DELTA = 0.05
HS = (0.05, 0.2)
EPSS = (1e-3, 1e-4, 1e-5)


def make_F(B):
    return lambda s: 0.5 * (math.tanh(s + B) + math.tanh(s - B))


def x_at_cutoff(x0, B, eps_end):
    """Position x at t = 1 - eps_end of the trajectory from x0 at t = 0."""
    F = make_F(B)
    tau_end = -math.log(eps_end)
    burn = solve_ivp(lambda tau, x: [F(-math.expm1(-tau) * x[0] / math.exp(-2 * tau)) - x[0]],
                     (0.0, BURN_IN), [x0], method="Radau", rtol=RTOL, atol=ATOL)
    assert burn.success, burn.message
    t = -math.expm1(-BURN_IN)
    s = t * burn.y[0, -1] / math.exp(-2 * BURN_IN)

    def rhs(tau, y):
        e = math.exp(-tau); tt = -math.expm1(-tau)
        return [tt / e ** 2 * F(y[0]) + (1 + e / tt) * y[0]]

    def leave(tau, y):  # F(s) == 1 (or -1) in double precision beyond B + 40
        return abs(y[0]) - (B + 40.0)
    leave.terminal = True
    sol = solve_ivp(rhs, (BURN_IN, tau_end), [s], method="Radau", rtol=RTOL, atol=ATOL,
                    events=leave)
    assert sol.success, sol.message
    tau1, s1 = sol.t[-1], sol.y[0, -1]
    e1 = math.exp(-tau1); t1 = -math.expm1(-tau1)
    x1 = s1 * e1 ** 2 / t1
    if tau1 >= tau_end - 1e-12:
        return x1
    sign = 1.0 if s1 > 0 else -1.0
    return sign - (sign - x1) * math.exp(-(tau_end - tau1))


def threshold_source(B, eps_end):
    """x* > 0 with |x(eps_end)| = DELTA, by bisection (x(eps_end) is increasing in x0)."""
    lo, hi = 0.0, 1.0
    while x_at_cutoff(hi, B, eps_end) < DELTA:
        lo, hi = hi, 2 * hi
    while hi - lo > 1e-10 * max(hi, 1e-12):
        mid = 0.5 * (lo + hi)
        if x_at_cutoff(mid, B, eps_end) < DELTA:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    rows = []
    for h in HS:
        B = 1.0 / h ** 2
        for eps in EPSS:
            xs = threshold_source(B, eps)
            frac = 2 * ndtr(xs) - 1
            est = 2 * ndtr(B * eps) - 1
            rows.append({"h": h, "B": B, "eps": eps, "x_star": xs, "fraction_within_0.05": frac,
                         "estimate_2Phi(B eps)-1": est})
            print(f"h={h} B={B:g} eps={eps:g}: x*={xs:.6g}  fraction={frac:.4g}  2Phi(B eps)-1={est:.4g}")
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"setting": "Theorem thm:composition, w = 0, u0 = ell = 1, atoms -1 and +1, source N(0,1)",
            "delta": DELTA, "integrator": "Radau rtol 1e-11 atol 1e-13; exact x-solution once F = +-1"}
    with open(OUT / "finite_cutoff_midpoint.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"meta": meta, "rows": rows}, indent=1) + "\n")
    lines = ["# Fraction of N(0,1) within 0.05 of the midpoint at cutoff eps (w = 0, u0 = ell = 1)", "",
             "| h | B | eps | x* | fraction | 2Phi(B eps) - 1 |", "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['h']} | {r['B']:g} | {r['eps']:g} | {r['x_star']:.4g} | "
                     f"{r['fraction_within_0.05']:.4g} | {r['estimate_2Phi(B eps)-1']:.4g} |")
    with open(OUT / "finite_cutoff_midpoint.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
