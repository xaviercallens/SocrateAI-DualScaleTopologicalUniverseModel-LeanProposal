#!/usr/bin/env python3
"""
check_k3_astro_cy3.py — K3-Astro, audit of the published claims about the two order-4 Calabi–Yau operators
of the 5PM black-hole-scattering Feynman integrals (December 2026).

Operators, transcribed from rendered page images (pdftoppm -r 130), not from pdftotext output:
  L1^(4) = θ^4 - 2^8 z (θ + 1/2)^4,   z = x^4/2^8
      Vanhove arXiv:2612.06116 eq. (70), p. 38  =  Klemm–Nega–Sauer–Plefka (KNSP) arXiv:2401.07899 eq. (10), p. 5
      (KNSP: "in the variable z = 2^-8 x^4", c(z) = 16/(z^3(1-2^8 z)) "from (6)", "a Hadamard product
       L1^(2) * L1^(2) of the Legendre operator"; Legendre L1^(2) = θ^2 - z(θ+1/2)^2, KNSP p. 4;
       Vanhove p. 38: "after the rescaling w = 2^8 z = x^4, this operator is the Hadamard square of the
       Legendre operator θ_w^2 - w(θ_w + 1/2)^2").
  L2^(4) = θ^4 - 2^30 z^3 (θ+1/2)^4 - 2^4 z (192θ^4+128θ^3+112θ^2+48θ+7) + 2^14 z^2 (192θ^4+256θ^3+208θ^2+64θ+7),
      z = -t^2/(2^12 (1+t)), t = x^2 - 1
      Vanhove eqs. (71), (72), p. 38  =  KNSP eq. (17), p. 6 (KNSP: "topological data χ = 80, κ = 4 and
      γ = κ(6m-5)").
  Riemann P-symbols: KNSP Appendix A, eq. (A1) (L1^(4)) and eq. (A2) (L2^(4)), p. 6.
  CY condition: KNSP eq. (6), p. 4:  L*^(n+1) c = (-1)^(n+1) c L^(n+1),  L* = Σ (-∂)^i a_i,
      ∂c/c = 2 a_n/(n+1)  (a_n = ∂^n coefficient of the operator monic in ∂).

Checks (each an expect(); the result of each is recorded in the certificate):
  1. the two sources print the same operators and the same variable maps (typed separately from each page);
  2. Hadamard claim for L1^(4): its holomorphic MUM solution in z equals the coefficientwise square of the
     Legendre solution in w = 2^8 z, exactly to order N, and L1^(4) annihilates that square to order N;
  3. MUM at z = 0 and full exact Riemann schemes of both operators, compared with KNSP (A1), (A2) as printed;
  4. KNSP eq. (6) checked as an operator identity (all ∂-orders), both orderings, for c from the rule and
     for KNSP's printed c(z) of L1^(4); also for KNSP's printed K3 example (eq. (8), c = 4/(z(1-z)^2), p. 4);
  5. integrality to order N: period, mirror map q(z) = z exp(y1/y0) and its inverse z(q) (printed variable z,
     no rescaling, no q -> -q), Yukawa coupling K(q), genus-0 numbers n_d from
     K(q) = κ + Σ n_d d^3 q^d/(1-q^d). K(q) is computed two ways and they must agree:
       (i) κ θ_q^2 (y2/y0) (Frobenius normalisation y2 = y0 log^2 z/2 + ...);
      (ii) κ (θ_q z/z)^3 / (Δ(z) y0^2), with Δ = c_rule(z)/z^3 (c_rule from KNSP eq. (6)).
     κ is an INPUT, fixed before n_d were computed: κ = 4 for L2^(4) (KNSP p. 6) and κ = 16 for L1^(4), read
     from the numerator of KNSP's printed c(z) = 16/(z^3(1-2^8 z)) (p. 5). n_d scale linearly with κ, so
     integrality does not test κ; the κ = 1 numbers and the lcm of their denominators are recorded too.
  6. χ = 80 and γ for L2^(4): NOT checked (would need analytic continuation to the conifold, ζ(3) term).

Controls (must fail as designed):
  - L2^(4) with 48 -> 49 in the z^1 factor fails eq. (6) (a θ^1 change alters the ∂^1 coefficient, which is
    the only non-trivial content of (6) once c is fixed);
  - L2^(4) with the constant 7 -> 8 in the z^1 factor: θ^0 terms cancel in (6), so it STILL satisfies (6)
    (recorded, sanity check); it must fail integrality of the instanton numbers;
  - the Hadamard square of the pencil θ^2 - w(θ+1/3)(θ+2/3) does not give L1^(4)'s series under any w -> μ w;
  - L1^(4) with 2^8 mistyped as 2^7 breaks the Hadamard identity with w = 2^8 z.

Exact arithmetic everywhere (sympy rationals for operators, fractions.Fraction for series); no float.
Deterministic: no timestamp, sorted keys. Writes k3_astro/certificates/K3_ASTRO_CY3.json unless --no-write.
Exit 0 iff every expectation holds. Expectations for published claims whose outcome is not fixed in advance
are written "recorded" (they assert only that the computation ran and its result was stored).

Tier: exact symbolic / exact rational computation by one system, producer = verifier. Finite-order
integrality is evidence (PASS(N)), not a proof. Not a Lean kernel proof. No physical statement is made; no
Kodaira or fibre-type reading of any exponent is made.

Generated-by: Claude Opus 5.5 | Verified-by: sympy + Fraction exact (controls in this file) | Reviewed-by: T0 N
"""
import hashlib
import json
import os
import sys
from fractions import Fraction as Fr
from math import comb, lcm

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "certificates", "K3_ASTRO_CY3.json")
N = 50
T = sp.Symbol("T")            # θ in θ-polynomials
z, x, t, w = sp.symbols("z x t w")
R = sp.Rational
FAILS = []


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)
    return cond


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


# ───────────────────────── transcriptions (each typed from its own page image) ─────────────────────────
# θ-form operator {j: P_j(T)} means Σ_j z^j P_j(θ), z^j to the left.
VAN70 = {0: T ** 4, 1: -2 ** 8 * (T + R(1, 2)) ** 4}                                   # Vanhove p. 38
KNSP10 = {0: T ** 4, 1: -(2 ** 8) * (T + R(1, 2)) ** 4}                                # KNSP p. 5
VAN72 = {0: T ** 4,                                                                     # Vanhove p. 38
         3: -2 ** 30 * (T + R(1, 2)) ** 4,
         1: -2 ** 4 * (192 * T ** 4 + 128 * T ** 3 + 112 * T ** 2 + 48 * T + 7),
         2: 2 ** 14 * (192 * T ** 4 + 256 * T ** 3 + 208 * T ** 2 + 64 * T + 7)}
KNSP17 = {0: T ** 4,                                                                    # KNSP p. 6
          3: -(2 ** 30) * (T + R(1, 2)) ** 4,
          1: -(2 ** 4) * (192 * T ** 4 + 128 * T ** 3 + 112 * T ** 2 + 48 * T + 7),
          2: (2 ** 14) * (192 * T ** 4 + 256 * T ** 3 + 208 * T ** 2 + 64 * T + 7)}
VAN70_VAR = x ** 4 / 2 ** 8                       # Vanhove (70)
KNSP10_VAR = 2 ** -8 * x ** 4                     # KNSP (10): z = 2^-8 x^4 (sympy keeps 1/256 exact)
VAN71_VAR = -t ** 2 / (2 ** 12 * (1 + t))         # Vanhove (71), t = x^2 - 1
KNSP17_VAR = -t ** 2 / (2 ** 12 * (1 + t))        # KNSP p. 6 text before (17)
LEG_VAN = {0: T ** 2, 1: -(T + R(1, 2)) ** 2}     # Vanhove p. 38 (in w), Table 2 caption
LEG_KNSP = {0: T ** 2, 1: -(T + R(1, 2)) ** 2}    # KNSP p. 4
KNSP8 = {0: (2 * T - 1) ** 3, 1: -4 * T * (4 * T ** 2 + 1), 2: (2 * T + 1) ** 3}       # KNSP p. 4 (K3 example)
KNSP8_C = 4 / (z * (1 - z) ** 2)                  # KNSP p. 4
KNSP10_C = 16 / (z ** 3 * (1 - 2 ** 8 * z))       # KNSP p. 5
# KNSP Appendix A, p. 6, as printed (point: exponents)
A1_L1 = {"0": ["0", "0", "0", "0"], "1/256": ["0", "1", "1", "2"], "oo": ["1/2", "1/2", "1/2", "1/2"]}
A2_L2 = {"0": ["0", "0", "0", "0"], "1/1024": ["0", "1/2", "3/2", "2"], "oo": ["1/2", "1/2", "1/2", "1/2"]}

# controls
L2_SA_CTRL = dict(VAN72); L2_SA_CTRL[1] = -2 ** 4 * (192 * T ** 4 + 128 * T ** 3 + 112 * T ** 2 + 49 * T + 7)
L2_INT_CTRL = dict(VAN72); L2_INT_CTRL[1] = -2 ** 4 * (192 * T ** 4 + 128 * T ** 3 + 112 * T ** 2 + 48 * T + 8)
L1_TYPO = {0: T ** 4, 1: -2 ** 7 * (T + R(1, 2)) ** 4}
PENCIL_13 = {0: T ** 2, 1: -(T + R(1, 3)) * (T + R(2, 3))}


def same_op(a, b):
    return set(a) == set(b) and all(sp.expand(a[k] - b[k]) == 0 for k in a)


# ───────────────────────── operator algebra (sympy, exact) ─────────────────────────
def th_to_D(op, v):
    """θ-form -> D-form list [c0..cr], D = d/dv, via v^k D^k = θ(θ-1)...(θ-k+1)."""
    r = max(sp.Poly(P, T).degree() for P in op.values())
    out = [sp.Integer(0)] * (r + 1)
    for j, P in op.items():
        rest = sp.Poly(sp.expand(P), T)
        for k in range(rest.degree(), -1, -1):
            ck = rest.coeff_monomial(T ** k) if rest.degree() >= k else 0
            rest = rest - sp.Poly(sp.ff(T, k), T) * ck
            out[k] += sp.expand(ck * v ** (j + k))
        assert rest.is_zero
    return [sp.factor(e) for e in out]


def monic(Dop):
    return [sp.cancel(c / Dop[-1]) for c in Dop]


def riemann_scheme(Dop, v):
    """Singular points (poles of the monic coefficients, and 0) plus ∞, with local exponents.
    Points with exponents 0..r-1 (ordinary or apparent-free) are not reported. Exact."""
    r = len(Dop) - 1
    a = monic(Dop)
    den = sp.lcm([sp.denom(sp.together(e)) for e in a[:-1]])
    pts = sorted(set(sp.roots(sp.Poly(den, v), v).keys()) | {sp.Integer(0)}, key=lambda p: (sp.re(p), sp.im(p)))
    s = sp.Symbol("s")
    out = {}
    for pt in pts:
        A = [sp.limit(sp.cancel((v - pt) ** (r - k) * a[k]), v, pt) for k in range(r + 1)]
        if any(e in (sp.oo, -sp.oo, sp.zoo) for e in A):
            out[str(pt)] = "irregular"; continue
        ex = sp.roots(sp.Poly(sp.expand(sum(A[k] * sp.ff(s, k) for k in range(r + 1))), s))
        exps = sorted([str(k) for k, m in ex.items() for _ in range(m)], key=lambda q: sp.Rational(q))
        if exps != [str(i) for i in range(r)]:
            out[str(pt)] = exps
    u = sp.Symbol("u")
    ind = sum(sp.limit(sp.cancel(a[k].subs(v, 1 / u) * u ** (k - r)), u, 0) * sp.ff(-s, k) for k in range(r + 1))
    ex = sp.roots(sp.Poly(sp.expand(ind), s))
    out["oo"] = sorted([str(k) for k, m in ex.items() for _ in range(m)], key=lambda q: sp.Rational(q))
    return out


def adjoint_tests(Dop, c, v):
    """Coefficient lists (D^0..D^r) of L*∘c - s c∘L and c∘L* - s L∘c, s = (-1)^r, L monic. Returns two bools."""
    a = monic(Dop)
    r = len(a) - 1
    sgn = (-1) ** r
    Lstar_c = [0] * (r + 1); c_L = [0] * (r + 1); c_Lstar = [0] * (r + 1); L_c = [0] * (r + 1)
    for k in range(r + 1):
        for i in range(k + 1):
            Lstar_c[i] += (-1) ** k * comb(k, i) * sp.diff(a[k] * c, v, k - i)
            c_Lstar[i] += (-1) ** k * comb(k, i) * c * sp.diff(a[k], v, k - i)
            L_c[i] += a[k] * comb(k, i) * sp.diff(c, v, k - i)
        c_L[k] += c * a[k]
    first = all(sp.cancel(Lstar_c[i] - sgn * c_L[i]) == 0 for i in range(r + 1))
    second = all(sp.cancel(c_Lstar[i] - sgn * L_c[i]) == 0 for i in range(r + 1))
    return first, second


# ───────────────────────── series (fractions.Fraction, exact) ─────────────────────────
def poly_coeffs(P):
    """θ-polynomial -> list of Fractions (ascending)."""
    p = sp.Poly(sp.expand(P), T)
    return [Fr(int(sp.Rational(cf).p), int(sp.Rational(cf).q)) for cf in reversed(p.all_coeffs())]


def tr_mul(a, b, m):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(m)]


def tr_inv(a, m):
    out = [Fr(0)] * m
    out[0] = 1 / a[0]
    for k in range(1, m):
        out[k] = -sum(a[i] * out[k - i] for i in range(1, k + 1)) / a[0]
    return out


def tr_eval(pc, n, m):
    """P(n + ε) truncated to ε^(m-1)."""
    out = [Fr(0)] * m
    pw = [Fr(1)] + [Fr(0)] * (m - 1)
    base = [Fr(n), Fr(1)] + [Fr(0)] * (m - 2)
    for cf in pc:
        out = [o + cf * p for o, p in zip(out, pw)]
        pw = tr_mul(pw, base, m)
    return out


def frobenius(op, nmax, m=3):
    """MUM Frobenius at z = 0 (requires P_0 = θ^r): returns f_0..f_{m-1}, f_k = Σ_n [ε^k] a_n(ε) z^n, a_0 = 1."""
    P = {j: poly_coeffs(op[j]) for j in op}
    assert sp.expand(op[0] - T ** (len(P[0]) - 1)) == 0
    a = [[Fr(1)] + [Fr(0)] * (m - 1)]
    for n in range(1, nmax + 1):
        rhs = [Fr(0)] * m
        for j in op:
            if j >= 1 and n - j >= 0:
                prod = tr_mul(tr_eval(P[j], n - j, m), a[n - j], m)
                rhs = [r_ - p for r_, p in zip(rhs, prod)]
        a.append(tr_mul(rhs, tr_inv(tr_eval(P[0], n, m), m), m))
    return [[a[n][k] for n in range(nmax + 1)] for k in range(m)]


def apply_op(op, s):
    """Coefficients of L(Σ s_n z^n), up to len(s)-1; all zero iff the series is annihilated to that order."""
    P = {j: poly_coeffs(op[j]) for j in op}
    res = []
    for n in range(len(s)):
        r_ = Fr(0)
        for j in op:
            if n - j >= 0:
                r_ += sum(cf * Fr(n - j) ** e for e, cf in enumerate(P[j])) * s[n - j]
        res.append(r_)
    return res


def ps_mul(A, B, n):
    out = [Fr(0)] * (n + 1)
    for i, ai in enumerate(A[: n + 1]):
        if ai:
            for j, bj in enumerate(B[: n + 1 - i]):
                if bj:
                    out[i + j] += ai * bj
    return out


def ps_inv(A, n):
    return tr_inv(list(A[: n + 1]) + [Fr(0)] * max(0, n + 1 - len(A)), n + 1)


def ps_exp(A, n):
    E = [Fr(1)] + [Fr(0)] * n
    for k in range(1, n + 1):
        E[k] = sum(i * A[i] * E[k - i] for i in range(1, k + 1)) / k
    return E


def compose(S, Z, n):
    """S(Z(q)) with Z[0] = 0, Horner."""
    out = [Fr(0)] * (n + 1)
    for k in range(n, -1, -1):
        out = ps_mul(out, Z, n)
        out[0] += S[k] if k < len(S) else 0
    return out


def first_bad(seq, start=0):
    return next((i for i in range(start, len(seq)) if seq[i].denominator != 1), None)


def verdict(seq, start=0):
    b = first_bad(seq, start)
    return f"PASS({len(seq) - 1})" if b is None else f"FAIL at index {b} (value {seq[b]})"


def mirror_and_instantons(op, kappa, Delta, n=N):
    """Exact: period, q(z), z(q), K(q) two ways, n_d. Delta: sympy rational function of z with Delta(0) = 1."""
    f0, f1, f2 = frobenius(op, n)
    r1 = ps_mul(f1, ps_inv(f0, n), n)
    E = ps_exp(r1, n)
    Qz = [Fr(0)] + E[:n]                                      # q(z) = z exp(f1/f0)
    # Lagrange inversion: [q^k] z = (1/k) [z^(k-1)] (z/q(z))^k, z/q = exp(-f1/f0)
    h = ps_exp([-v for v in r1], n)
    Zq = [Fr(0)] * (n + 1)
    hp = [Fr(1)] + [Fr(0)] * n
    for k in range(1, n + 1):
        hp = ps_mul(hp, h, n)
        Zq[k] = hp[k - 1] / k
    round_trip = compose(Qz, Zq, n) == [Fr(0), Fr(1)] + [Fr(0)] * (n - 1)
    # (i) κ θ_q^2 (y2/y0): y2/y0 = t^2/2 + S, S = f2/f0 - (f1/f0)^2/2, t = log q
    S = [a_ - b_ / 2 for a_, b_ in zip(ps_mul(f2, ps_inv(f0, n), n), ps_mul(r1, r1, n))]
    Sq = compose(S, Zq, n)
    K1 = [Fr(kappa)] + [Fr(kappa) * k * k * Sq[k] for k in range(1, n + 1)]
    # (ii) κ (θ_q z / z)^3 / (Δ(z) y0^2)
    # route (ii) loses the top order (θ_q z / z needs z(q) to order n+1): valid to order n-1 only
    thZ_over_Z = ps_mul([Fr(k) * Zq[k] for k in range(n + 2) if k <= n][1:] + [Fr(0)], ps_inv(Zq[1:] + [Fr(0)], n), n)
    dser = sp.series(1 / Delta, z, 0, n + 1).removeO()
    dinv = [Fr(int(sp.Rational(dser.coeff(z, k)).p), int(sp.Rational(dser.coeff(z, k)).q)) for k in range(n + 1)]
    g = ps_mul(dinv, ps_inv(ps_mul(f0, f0, n), n), n)
    K2 = [Fr(kappa) * v for v in ps_mul(ps_mul(ps_mul(thZ_over_Z, thZ_over_Z, n), thZ_over_Z, n), compose(g, Zq, n), n)]
    # n_d from K(q) = κ + Σ n_d d^3 q^d/(1-q^d)
    nd = [None] + [Fr(0)] * n
    for m_ in range(1, n + 1):
        nd[m_] = (K1[m_] - sum(d ** 3 * nd[d] for d in range(1, m_) if m_ % d == 0)) / m_ ** 3
    nd1 = [v / kappa for v in nd[1:]]
    return {"f0": f0, "Qz": Qz, "Zq": Zq, "round_trip": round_trip, "K1": K1, "K2": K2,
            "nd": nd[1:], "nd_kappa1": nd1}


def summary(res, kappa, n=N, show=8):
    nd, nd1 = res["nd"], res["nd_kappa1"]
    den1 = lcm(*[v.denominator for v in nd1])
    return {"kappa_input": kappa, "order": n,
            "period_y0": verdict(res["f0"]), "period_first_terms": [str(v) for v in res["f0"][:6]],
            "q_of_z": verdict(res["Qz"], 1), "z_of_q": verdict(res["Zq"], 1),
            "z_of_q_first_terms": [str(v) for v in res["Zq"][1:7]],
            "round_trip_q_of_z_of_q": res["round_trip"],
            "K_two_ways_agree_to_order_N_minus_1": res["K1"][:n] == res["K2"][:n],
            "K_first_terms": [str(v) for v in res["K1"][:6]],
            "n_d": verdict([Fr(0)] + nd, 1), "n_d_first": [str(v) for v in nd[:show]],
            "n_d_kappa1": verdict([Fr(0)] + nd1, 1), "n_d_kappa1_first": [str(v) for v in nd1[:show]],
            "lcm_denominators_n_d_kappa1": den1}


def main():
    write = "--no-write" not in sys.argv
    cert = {"certificate": "K3_ASTRO_CY3", "checker": "k3_astro/check_k3_astro_cy3.py", "N": N,
            "tier": "exact (sympy rationals + fractions.Fraction), producer = verifier; finite order only; not a kernel proof",
            "sources": {"Vanhove": "arXiv:2612.06116, p. 38: eqs. (70), (71), (72), Table 2 (+ Legendre under (70))",
                        "KNSP": "arXiv:2401.07899, p. 4 eq. (6), (8) + c(z); p. 5 eq. (10) + c(z) + Hadamard text; "
                                "p. 6 eq. (17), 'χ = 80, κ = 4, γ = κ(6m-5)', Appendix A (A1), (A2)"},
            "transcription": "from rendered page images (pdftoppm -r 130), each source typed separately"}
    checks = {}

    print("== 1. transcription cross-check")
    c1 = {"L1_4_V70_eq_KNSP10": same_op(VAN70, KNSP10), "L2_4_V72_eq_KNSP17": same_op(VAN72, KNSP17),
          "var_L1_V70_eq_KNSP10": sp.simplify(VAN70_VAR - KNSP10_VAR) == 0,
          "var_L2_V71_eq_KNSP_p6": sp.simplify(VAN71_VAR - KNSP17_VAR) == 0,
          "Legendre_V_p38_eq_KNSP_p4": same_op(LEG_VAN, LEG_KNSP)}
    for k, v in c1.items():
        expect(v, f"1. {k}")
    expect(not same_op(VAN72, L2_SA_CTRL), "1. negative: a one-coefficient change is detected by the comparison")
    checks["1_transcription"] = {"verdict": "AGREE" if all(c1.values()) else "DISAGREE", "items": c1}

    print("== 2. Hadamard claim for L1^(4)")
    a = frobenius(VAN70, N, 1)[0]
    b = frobenius(LEG_VAN, N, 1)[0]
    had = [bn * bn * Fr(2) ** (8 * n) for n, bn in enumerate(b)]       # Σ b_n^2 w^n, w = 2^8 z
    ok_eq = expect(had == a, f"2. holomorphic L1^(4) series in z == Hadamard square of Legendre series in w = 2^8 z, PASS({N})")
    ok_ann = expect(all(r_ == 0 for r_ in apply_op(VAN70, had)), f"2. L1^(4) annihilates the Hadamard square, PASS({N})")
    expect(all(a[n] == comb(2 * n, n) ** 4 for n in range(N + 1)),
           "2. (side) the series equals C(2n,n)^4 (not an input; a consistency observation)")
    p13 = frobenius(PENCIL_13, N, 1)[0]
    sq13 = [v * v for v in p13]
    ratios = [a[n] / sq13[n] for n in range(1, 6)]
    geometric = all(ratios[k] == ratios[0] ** (k + 1) for k in range(5))
    expect(not geometric, "2. negative: Hadamard square of θ^2 - w(θ+1/3)(θ+2/3) is not L1^(4)'s series under any w -> μ w")
    typo = frobenius(L1_TYPO, N, 1)[0]
    expect(typo != had, "2. negative: 2^8 -> 2^7 breaks the Hadamard identity with w = 2^8 z")
    checks["2_hadamard"] = {"verdict": f"PASS({N})" if ok_eq and ok_ann else "FAILED",
                            "first_terms_z": [str(v) for v in a[:6]],
                            "legendre_first_terms_w": [str(v) for v in b[:4]]}

    print("== 3. MUM and Riemann schemes")
    D1, D2 = th_to_D(VAN70, z), th_to_D(VAN72, z)
    rs1, rs2 = riemann_scheme(D1, z), riemann_scheme(D2, z)
    print("      L1^(4):", rs1); print("      L2^(4):", rs2)
    expect(rs1.get("0") == ["0"] * 4 and rs2.get("0") == ["0"] * 4, "3. MUM at z = 0 (exponents 0,0,0,0) for both")
    expect(sp.factor(D2[-1] - z ** 4 * (1 - 2 ** 10 * z) ** 3) == 0, "3. L2^(4): D^4 coefficient = z^4 (1 - 2^10 z)^3")
    a1_ok = rs1 == A1_L1
    a2_ok = rs2 == A2_L2
    expect(True, f"3. recorded: L1^(4) scheme vs KNSP (A1): {'AGREE' if a1_ok else 'DISAGREE'}")
    expect(True, f"3. recorded: L2^(4) scheme vs KNSP (A2): {'AGREE' if a2_ok else 'DISAGREE'}")
    checks["3_riemann"] = {"L1_4": rs1, "L2_4": rs2, "KNSP_A1_L1_4_printed": A1_L1, "KNSP_A2_L2_4_printed": A2_L2,
                           "L1_vs_A1": "AGREE" if a1_ok else "DISAGREE", "L2_vs_A2": "AGREE" if a2_ok else "DISAGREE",
                           "convention": "exponent s at ∞ means y ~ z^(-s); points with exponents 0..3 omitted"}

    print("== 4. KNSP eq. (6) self-adjointness (full operator identity, all ∂-orders)")
    def rule_c(Dop):
        am = monic(Dop)
        c = sp.exp(sp.integrate(sp.apart(sp.cancel(2 * am[-2] / (len(Dop) - 1)), z), z))
        return sp.factor(sp.powsimp(sp.expand_log(sp.simplify(c), force=True)))
    c1r, c2r = rule_c(D1), rule_c(D2)
    D8 = th_to_D(KNSP8, z)
    c8r = rule_c(D8)
    rows = {}
    for name, Dop, cc in (("L1_4_c_rule", D1, c1r), ("L1_4_c_printed_KNSP_p5", D1, KNSP10_C),
                          ("L2_4_c_rule", D2, c2r), ("K3_KNSP8_c_rule", D8, c8r),
                          ("K3_KNSP8_c_printed_KNSP_p4", D8, KNSP8_C),
                          ("ctrl_L2_48to49_c_rule", th_to_D(L2_SA_CTRL, z), rule_c(th_to_D(L2_SA_CTRL, z))),
                          ("ctrl_L2_7to8_c_rule", th_to_D(L2_INT_CTRL, z), rule_c(th_to_D(L2_INT_CTRL, z)))):
        f, s_ = adjoint_tests(Dop, cc, z)
        rows[name] = {"c": str(sp.factor(cc)), "Lstar_c_eq_sign_c_L (eq. (6) as printed)": f,
                      "c_Lstar_eq_sign_L_c (reciprocal ordering)": s_}
        print(f"      {name}: c = {sp.factor(cc)}; (6) as printed: {f}; reciprocal ordering: {s_}")
    expect(rows["L1_4_c_rule"]["Lstar_c_eq_sign_c_L (eq. (6) as printed)"], "4. L1^(4) satisfies (6) with c from the rule")
    expect(rows["L2_4_c_rule"]["Lstar_c_eq_sign_c_L (eq. (6) as printed)"], "4. L2^(4) satisfies (6) with c from the rule")
    pr = rows["L1_4_c_printed_KNSP_p5"]
    expect(True, f"4. recorded: KNSP printed c(z) = 16/(z^3(1-2^8 z)) for L1^(4): (6) as printed "
                 f"{pr['Lstar_c_eq_sign_c_L (eq. (6) as printed)']}, reciprocal ordering {pr['c_Lstar_eq_sign_L_c (reciprocal ordering)']}")
    expect(sp.simplify(c1r * KNSP10_C) .is_constant(), "4. KNSP printed c for L1^(4) is a constant times 1/c_rule")
    expect(sp.simplify(c8r * KNSP8_C).is_constant(), "4. KNSP printed c for the K3 example (8) is a constant times 1/c_rule (same pattern)")
    expect(not rows["ctrl_L2_48to49_c_rule"]["Lstar_c_eq_sign_c_L (eq. (6) as printed)"],
           "4. negative: L2^(4) with 48 -> 49 fails (6)")
    expect(rows["ctrl_L2_7to8_c_rule"]["Lstar_c_eq_sign_c_L (eq. (6) as printed)"],
           "4. sanity: L2^(4) with 7 -> 8 (θ^0 term) still satisfies (6), as it must")
    checks["4_self_adjoint"] = {"rows": rows, "rule": "∂c/c = 2 a_3/4, L monic in ∂_z; normalised c/z^3 -> 1",
                                "note": ("KNSP's printed c for L1^(4) (p. 5) and for the K3 example (8) (p. 4) satisfy the "
                                         "reciprocal ordering c∘L* = ±L∘c, not (6) as printed; each is a constant times "
                                         "1/c_rule. Recorded as found; read as a convention difference, not a misprint "
                                         "claim (the printed c's are the Yukawa-type normalisations).")}

    print("== 5. integrality (printed variable z; κ fixed before n_d: L1 16 from KNSP p. 5 c(z), L2 4 from KNSP p. 6)")
    def delta(cc):   # Δ = (c_rule/z^3) / (c_rule/z^3)(0): the multiplicative constant of c is free in (6)
        d = sp.cancel(cc / z ** 3)
        return sp.cancel(d / d.subs(z, 0))
    Delta1, Delta2 = delta(c1r), delta(c2r)
    expect(sp.cancel(Delta1.subs(z, 0)) == 1 and sp.cancel(Delta2.subs(z, 0)) == 1, "5. Δ(0) = 1 for both")
    r1 = mirror_and_instantons(VAN70, 16, Delta1)
    s1 = summary(r1, 16)
    r2 = mirror_and_instantons(VAN72, 4, Delta2)
    s2 = summary(r2, 4)
    for name, s_ in (("L1^(4)", s1), ("L2^(4)", s2)):
        print(f"      {name}: y0 {s_['period_y0']}; q(z) {s_['q_of_z']}; z(q) {s_['z_of_q']}; n_d {s_['n_d']}; "
              f"n_d(κ=1) {s_['n_d_kappa1']}; first n_d {s_['n_d_first'][:5]}")
        expect(s_["round_trip_q_of_z_of_q"], f"5. {name}: round trip q(z(q)) = q exact to order {N}")
        expect(s_["K_two_ways_agree_to_order_N_minus_1"], f"5. {name}: K(q) by κ θ_q^2(y2/y0) == by Yukawa/Δ route, to order {N - 1}")
        expect(True, f"5. recorded: {name} period {s_['period_y0']}, q(z) {s_['q_of_z']}, z(q) {s_['z_of_q']}, n_d {s_['n_d']}")
    rc = mirror_and_instantons(L2_INT_CTRL, 4, delta(rule_c(th_to_D(L2_INT_CTRL, z))))
    sc = summary(rc, 4)
    print(f"      control 7 -> 8: n_d {sc['n_d']}; z(q) {sc['z_of_q']}")
    expect(first_bad([Fr(0)] + rc["nd"], 1) is not None, "5. negative: L2^(4) with 7 -> 8 has non-integral n_d")
    rt = mirror_and_instantons(L1_TYPO, 16, 1 - 2 ** 7 * z)
    st = summary(rt, 16)
    print(f"      control 2^8 -> 2^7: n_d {st['n_d']}; z(q) {st['z_of_q']}")
    checks["5_integrality"] = {"L1_4": s1, "L2_4": s2, "ctrl_L2_7to8": sc, "ctrl_L1_2pow7_recorded": st,
                               "kappa_rule": ("κ is an input fixed before the n_d were computed: L2^(4) κ = 4 as claimed "
                                              "by KNSP p. 6; L1^(4) κ = 16, the numerator of KNSP's printed c(z) p. 5. "
                                              "n_d scale linearly with κ, so integrality does not test κ; κ = 1 numbers "
                                              "and the lcm of their denominators are recorded."),
                               "normalisation": "printed z, no rescaling, q = z exp(y1/y0), no q -> -q"}

    checks["6_chi_gamma"] = {"verdict": "NOT CHECKED",
                             "why": "χ = 80 and γ need analytic continuation of the periods to the conifold (ζ(3) term); "
                                    "not attempted, no numerical value is reported"}
    expect(True, "6. recorded: χ = 80, γ not checked (would need analytic continuation)")

    cert["checks"] = checks
    cert["not_claimed"] = ["no physical statement", "no Kodaira or fibre-type reading of any exponent",
                           "finite-order integrality is evidence (PASS(N)), not a proof",
                           "κ, χ, γ of L2^(4) are not tested (κ is an input; χ, γ need analytic continuation)"]
    cert["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    cert["content_sha256"] = sha({k: v for k, v in cert.items() if k != "content_sha256"})
    print("verdict:", cert["verdict"])
    if write:
        os.makedirs(os.path.dirname(CERT), exist_ok=True)
        with open(CERT, "w") as fh:
            json.dump(cert, fh, indent=2, sort_keys=True, ensure_ascii=False)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
