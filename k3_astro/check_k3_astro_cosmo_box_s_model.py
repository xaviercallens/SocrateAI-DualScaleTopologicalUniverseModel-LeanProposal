#!/usr/bin/env python3
"""
check_k3_astro_cosmo_box_s_model.py — target no. 6 follow-up (EXPLORATORY, Tier X): the operator 𝓛₅ pushed down to s = Σ².

Input: 𝓛₅ of McCune–Schwartz arXiv:2610.38725, eq. (eq:L5), appB_box.tex l. 172–183 (same transcription as
check_k3_astro_cosmo_box.py; the polynomials are imported from that file, not retyped).
Checks (exact, SymPy): (1) push-down Σ·𝓛₅ = 𝓛ₛ(s, d/ds) at s = Σ², by the chain rule; (2) INDEPENDENT check of the identity on all
monomials: Σ·𝓛₅[Σ^{2k}] = 𝓛ₛ[s^k]|_{s=Σ²} as polynomials in Σ and a symbolic k; (3) Riemann scheme of 𝓛ₛ (Fuchsian, exponents)
and the Fuchs relation; (4) the quadratic relation survives in the s-model: exactly one quadratic relation of rank 5 among the 15
products of a solution basis at s = 1/4 (PASS(60)).
Negative control: 𝓛ₛ with P0 → P0 + s⁴ has no quadratic relation (order 40).
Certificate: k3_astro/certificates/K3_ASTRO_COSMO_BOX_S_MODEL.json (deterministic). Exit 0 iff every expectation holds.
EXPLORATORY (Tier X). Generated-by: Claude Opus 5.5 | Verified-by: controls in this file | Reviewed-by: T0 N
"""
import importlib.util
import json
import math
import os
import sys
from fractions import Fraction as F

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
FAILS = []


def load(name, f):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, f))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


cb = load("cb", "check_k3_astro_cosmo_box.py")
S, r, t, k = cb.S, cb.r, cb.t, sp.symbols("k")
s = sp.symbols("s")
Q = cb.Q


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


def pushdown(Qs):
    """Coefficients P_j(s) with Σ·Σ_i q_i(Σ) d^i/dΣ^i [g(Σ²)] = Σ_j P_j(Σ²) g^{(j)}(Σ²)."""
    # D_Σ^i g(Σ²) = Σ_j c[i][j](Σ) g^{(j)}(s); D(a(Σ) g^{(j)}) = a' g^{(j)} + 2 Σ a g^{(j+1)}
    c = [{0: sp.Integer(1)}]
    for i in range(1, 6):
        prev, new = c[-1], {}
        for j, a in prev.items():
            new[j] = sp.expand(new.get(j, 0) + sp.diff(a, S))
            new[j + 1] = sp.expand(new.get(j + 1, 0) + 2 * S * a)
        c.append(new)
    P = []
    for j in range(6):
        pj = sp.expand(S * sum(Qs[i] * c[i].get(j, 0) for i in range(6)))
        poly = sp.Poly(pj, S)
        assert all(m[0] % 2 == 0 for m in poly.monoms()), "Σ·p_j must be even in Σ"
        P.append(sp.expand(sum(cf * s ** (m[0] // 2) for m, cf in zip(poly.monoms(), poly.coeffs()))))
    g = sp.Integer(0)
    for p in P:
        g = sp.gcd(g, p)
    g = sp.factor(g)
    P = [sp.expand(sp.cancel(p / g)) for p in P]
    return P, g


def indicial_at(p, ops, var):
    terms = [(i, sp.Poly(sp.expand(q.subs(var, p + t)), t)) for i, q in enumerate(ops)]
    vals = [min(m[0] for m in pq.monoms()) - i for i, pq in terms if not pq.is_zero]
    m = min(vals)
    fuchs = all(v >= m for v in vals) and (min(mm[0] for mm in terms[5][1].monoms()) - 5 == m)
    ind = sum(pq.coeff_monomial(t ** (m + i)) * sp.ff(r, i) for i, pq in terms if m + i >= 0)
    return fuchs, sorted(sp.roots(sp.Poly(ind, r), multiple=True))


def exponents_simple_root(f, ops, var):
    num, den = sp.rem(sp.expand(ops[4]), f, var), sp.rem(sp.expand(sp.diff(ops[5], var)), f, var)
    s_, _, g = sp.gcdex(den, f, var)
    val = sp.simplify(sp.rem(sp.expand(num * s_ / g), f, var))
    return [0, 1, 2, 3, sp.nsimplify(4 - val)]


def series_relations(ops, x0, N, var):
    C = [[F(int(c.p), int(c.q)) for c in reversed(sp.Poly(sp.expand(q.subs(var, x0 + t)), t).all_coeffs())] for q in ops]
    sols = []
    for kk in range(5):
        a = [F(0)] * (N + 6)
        a[kk] = F(1, math.factorial(kk))
        for m in range(N + 1):
            tot, lead = F(0), None
            for i in range(6):
                for j, cc in enumerate(C[i]):
                    idx = m - j + i
                    if idx < 0 or cc == 0:
                        continue
                    coef = cc * math.perm(idx, i)
                    if idx == m + 5:
                        lead = coef
                        continue
                    tot += coef * a[idx]
            a[m + 5] = -tot / lead
        sols.append(a[:N + 1])
    pairs = [(i, j) for i in range(5) for j in range(i, 5)]
    prod = lambda u, v: [sum(u[i] * v[kk - i] for i in range(kk + 1)) for kk in range(N + 1)]
    M = sp.Matrix([[prod(sols[i], sols[j])[kk] for (i, j) in pairs] for kk in range(N + 1)])
    ker = M.nullspace()
    rank = None
    if len(ker) == 1:
        Qm = sp.zeros(5, 5)
        for (i, j), c in zip(pairs, ker[0]):
            if i == j:
                Qm[i, i] = c
            else:
                Qm[i, j] = Qm[j, i] = c / 2
        rank = Qm.rank()
    return len(ker), rank


def main():
    out = {"certificate": "K3_ASTRO_COSMO_BOX_S_MODEL", "checker": "k3_astro/check_k3_astro_cosmo_box_s_model.py",
           "input": "arXiv:2610.38725 appB_box.tex l. 172-183 (eq:L5), via check_k3_astro_cosmo_box.py", "status": "EXPLORATORY (Tier X)"}
    P, g = pushdown(Q)
    expect(all(sp.Poly(p, s).degree() >= 0 for p in P), f"push-down: Σ·𝓛₅ = (common factor {sp.factor(g)}) · 𝓛ₛ, coefficients polynomial in s")
    # independent check on monomials (symbolic k)
    lhs = sp.expand(S * sum(Q[i] * sp.expand_func(sp.ff(2 * k, i)) * S ** (2 * k - i) for i in range(6)) / S ** (2 * k))
    rhs = sp.expand(g.subs(s, S ** 2) * sum(P[j].subs(s, S ** 2) * sp.expand_func(sp.ff(k, j)) * S ** (2 * k - 2 * j) for j in range(6)) / S ** (2 * k))
    expect(sp.expand(sp.powsimp(lhs - rhs)) == 0, "INDEPENDENT CHECK: Σ·𝓛₅[Σ^{2k}] = 𝓛ₛ[s^k] at s = Σ², identically in Σ and k")
    P5f = sp.factor(P[5])
    expect(sp.expand(P[5] - 16 * s * (s - 1) ** 2 * (3 * s + 1) * (s ** 2 - 4 * s + 12) * (26 * s ** 2 - 41 * s + 47)) == 0,
           f"leading coefficient P5 = {P5f}: singular points s = 0, 1, −1/3, roots of s²−4s+12, roots of 26s²−41s+47, ∞ (7 finite → 8 with ∞)")
    scheme = {}
    for p in (0, 1):
        fu, ex = indicial_at(p, P, s)
        expect(fu, f"s = {p}: Fuchsian")
        scheme[str(p)] = [str(e) for e in ex]
    expect(scheme["0"] == ["0", "1/2", "1", "2", "3"], f"exponents at s = 0: {scheme['0']} (halves of {{0,1,2,4,6}}: reflection type)")
    expect(scheme["1"] == ["0", "0", "0", "1", "2"], f"exponents at s = 1: {scheme['1']} (K3-type MUM; Σ = ±1 both map here)")
    for nm, f in {"3s+1": 3 * s + 1, "s^2-4s+12": s ** 2 - 4 * s + 12, "26s^2-41s+47": 26 * s ** 2 - 41 * s + 47}.items():
        scheme[nm] = [str(e) for e in exponents_simple_root(f, P, s)]
    expect(scheme["3s+1"] == scheme["s^2-4s+12"] == ["0", "1", "2", "3", "1/2"], "s = −1/3 and the 2 roots of s²−4s+12: exponents {0,1,2,3,1/2}")
    expect(scheme["26s^2-41s+47"] == ["0", "1", "2", "3", "5"], "the 2 roots of 26s²−41s+47: exponents {0,1,2,3,5} (apparent type)")
    degs = [sp.Poly(p, s).degree() for p in P]
    lead = [sp.Poly(p, s).LC() for p in P]
    top = max(degs[i] - i for i in range(6))
    ind_inf = sp.Poly(sum((lead[i] if degs[i] - i == top else 0) * (-1) ** i * sp.rf(r, i) for i in range(6)), r)
    ex_inf = sorted(sp.roots(ind_inf, multiple=True))
    expect(all(degs[i] - i <= top for i in range(6)) and degs[5] - 5 == top and ex_inf == [sp.Rational(1, 2), 1, sp.Rational(3, 2), sp.Rational(5, 2), sp.Rational(7, 2)],
           f"∞ Fuchsian, exponents (in 1/s) {ex_inf} (halves of {{1,2,3,5,7}})")
    scheme["inf"] = [str(e) for e in ex_inf]
    total = sum(sp.Rational(e) for e in scheme["0"]) + sum(sp.Rational(e) for e in scheme["1"]) \
        + 3 * sum(sp.Rational(e) for e in scheme["3s+1"]) + 2 * sum(sp.Rational(e) for e in scheme["26s^2-41s+47"]) + sum(ex_inf)
    expect(total == 10 * (8 - 2), f"Fuchs relation: sum of exponents {total} = C(5,2)·(8 − 2) = 60 (8 singular points)")
    kd, rk = series_relations(P, sp.Rational(1, 4), 60, s)
    expect(kd == 1 and rk == 5, f"the quadratic relation survives the push-down: one relation, rank 5, at s = 1/4 (PASS(60)); kernel {kd}")
    Pbad = [P[0] + s ** 4] + P[1:]
    kdb, _ = series_relations(Pbad, sp.Rational(1, 4), 40, s)
    expect(kdb == 0, f"NEGATIVE CONTROL P0 → P0 + s⁴: no quadratic relation (order 40; kernel {kdb})")
    out.update({"common_factor": str(sp.factor(g)), "P_coefficients_s": [str(sp.expand(p)) for p in P], "riemann_scheme_s": scheme,
                "fuchs_sum": str(total), "quadratic_relation_s": {"order": 60, "kernel_dim": kd, "rank": rk},
                "negative_control_kernel_dim_order40": kdb})
    out["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", out["verdict"])
    if "--no-write" not in sys.argv:
        with open(os.path.join(HERE, "certificates", "K3_ASTRO_COSMO_BOX_S_MODEL.json"), "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
