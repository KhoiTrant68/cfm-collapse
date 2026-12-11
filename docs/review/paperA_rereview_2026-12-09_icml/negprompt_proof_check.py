"""Checks for negprompt_proof.tex (review note, not part of the paper).

1. Symbolic: G(zeta) = g_s(e^{2 zeta}), the coefficients of N_s, the cubic P whose positive roots
   are the profiles, and L_s - (s-1) > 0.
2. Numeric: every cell of Table 14 (tab:negprompt) from the two positive roots of N_s, the
   recipe s=0.91, s_neg=4, B=(2,1/4), and equal scales s_neg=s for the three pairs and for (3,2).
Run: python negprompt_proof_check.py
"""
import numpy as np
import sympy as sp

x, s, n, ap, an, z = sp.symbols("x s n a_p a_n zeta", positive=True)

# --- 1. symbolic -------------------------------------------------------------------------
Q = ap * x**2 + (2 * s - 1) * (ap - 1) * x - 1
num = Q * (1 + an * x)
den = x * (1 + ap * x)
g = num / (2 * (an - 1) * den)

Bp, Bn = sp.symbols("B_p B_n", positive=True)
H = (1 - s) * sp.tanh(z) + s * sp.tanh(z + Bp)
Delta = sp.tanh(z) - sp.tanh(z + Bn)
G = -H / Delta
diff = (G - g.subs({ap: sp.exp(2 * Bp), an: sp.exp(2 * Bn), x: sp.exp(2 * z)})).rewrite(sp.exp)
assert sp.simplify(diff) == 0, "G != g(e^{2 zeta})"

N = sp.expand(sp.diff(num, x) * den - num * sp.diff(den, x))
kappa = ap**2 + an - 2 * s * (ap - 1) * (ap - an)
N_claim = an * ap**2 * x**4 + 2 * an * ap * x**3 + kappa * x**2 + 2 * ap * x + 1
assert sp.expand(N - N_claim) == 0, "N coefficients"
assert sp.simplify(sp.diff(g, x) - N / (2 * (an - 1) * den**2)) == 0, "g' = N / (2(a_n-1) den^2)"

fields = [(ap, s), (1, 1 - s + n), (an, -n)]
Pi = sp.prod([1 + a * x for a, _ in fields])
P = sp.expand(Pi - 2 * sum(c * sp.prod([1 + b * x for b, _ in fields if b is not a]) for a, c in fields))
F = sum(c * (a * x - 1) / (a * x + 1) for a, c in fields)
assert sp.simplify(F * Pi - P) == 0, "F = P / Pi"
p = sp.Poly(P, x).all_coeffs()[::-1]
assert sp.expand(p[0] + 1) == 0
assert sp.expand(p[1] - ((2 * s - 1) * (ap - 1) - an - 2 * n * (an - 1))) == 0
assert sp.expand(p[2] - ((2 * s - 1) * an * (ap - 1) + ap - 2 * n * ap * (an - 1))) == 0
assert sp.expand(p[3] - an * ap) == 0
L = ((2 * s - 1) * an * (ap - 1) + ap) / (2 * ap * (an - 1))
print("L_s - (s-1) =", sp.factor(sp.simplify(L - (s - 1))))
print("symbolic checks: ok")


# --- 2. numeric --------------------------------------------------------------------------
def interval(Bpos, Bneg, sv):
    a1, a2 = np.exp(2 * Bpos), np.exp(2 * Bneg)
    k = a1**2 + a2 - 2 * sv * (a1 - 1) * (a1 - a2)
    r = np.roots([a2 * a1**2, 2 * a2 * a1, k, 2 * a1, 1])
    xs = sorted(t.real for t in r if abs(t.imag) < 1e-9 and t.real > 0)
    gf = lambda t: (a1 * t**2 + (2 * sv - 1) * (a1 - 1) * t - 1) * (1 + a2 * t) / (2 * (a2 - 1) * t * (1 + a1 * t))
    if len(xs) < 2 or abs(xs[0] - xs[1]) < 1e-12:
        return None, xs
    return (gf(xs[1]), gf(xs[0])), xs


print("\nTable 14 from the roots of N_s (3 significant digits):")
for sv in [0.5, 0.91, 1, 1.5, 2, 3, 5, 7.5, 10]:
    row = []
    for Bpos, Bneg in [(2, 0.25), (2, 1), (3, 0.5)]:
        I, _ = interval(Bpos, Bneg, sv)
        row.append("none" if I is None else "(%.3g, %.3g)" % I)
    print(f"  s={sv:<5} " + "  ".join(f"{c:>18}" for c in row))

I, xs = interval(2, 0.25, 0.91)
print("\nB=(2,1/4), s=0.91: I_s = (%.4f, %.4f), decreasing on zeta in (%.4f, %.4f)" % (*I, *(0.5 * np.log(t) for t in xs)))
zz = np.linspace(-6, 4, 2_000_001)
Fz = (1 - 0.91 + 4) * np.tanh(zz) + 0.91 * np.tanh(zz + 2) - 4 * np.tanh(zz + 0.25)
idx = np.where(np.diff(np.sign(Fz)) != 0)[0]
print("  s_neg=4: profiles zeta =", np.round(zz[idx], 3), " F' =", np.round(np.diff(Fz)[idx] / (zz[1] - zz[0]), 3))


def equal_scales(Bpos, Bneg, grid=np.linspace(0.01, 50, 500_000)):
    hit = []
    for sv in grid:
        I, _ = interval(Bpos, Bneg, sv)
        if I is not None and I[0] < sv < I[1]:
            hit.append(sv)
    return (min(hit), max(hit)) if hit else None


print("\nEqual scales s_neg = s, s in (0, 50], grid step 1e-4:")
for Bpos, Bneg in [(2, 0.25), (2, 1), (3, 0.5), (3, 2)]:
    a1, a2 = np.exp(2 * Bpos), np.exp(2 * Bneg)
    print(f"  B=({Bpos},{Bneg}): (a_p-2)(a_n-2) = {(a1 - 2) * (a2 - 2):9.3f},"
          f" Descartes window for s = ({(a1 + a2 - 1) / (2 * (a1 - a2)):.4f}, {(a1 * a2 - a1 - a2) / (2 * (a1 - a2)):.4f}),"
          f" blends for s in {equal_scales(Bpos, Bneg)}")
