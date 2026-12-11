#!/usr/bin/env python3
"""TE-9: the simple-cubic spanning-tree constant as a K3 L-value, checked numerically from its defining integral.

Pre-registered in briefs/PREREG_TE9_SPANNING_TREE_CHAIN_2026_12_11.md under the git tag PREREG_TAG.

Sources (text layer of arXiv PDFs; page numbers are PDF pages):
  S2  Guttmann-Rogers, arXiv:1207.2815
      p. 2-3  lambda_L = log q + (2 pi)^-d int log(1 - Lambda(k)) dk, q = 2d, Lambda = (1/d) sum cos k_i  (definition used here)
      p. 3    eq. (1): lambda_sq = 4G/pi (G Catalan's constant)                                      (control C1, C2)
      p. 20   eq. (49): lambda_sc = 1.673389302970196732283...                                       (H0)
      p. 20   lambda_sc = 24 sqrt(6)/pi^3 L(f, 3), resting on ref. [34] "In progress" (p. 28)       (H1, with S3)
      p. 21   f = 1/2 sum_{n,k} (n^2 - 6k^2) q^(n^2+6k^2) - (2n^2 - 3k^2) q^(2n^2+3k^2), and an eta-quotient form (C7)
      p. 15   lambda_bcc = 64/pi^3 L(eta(4 tau)^6, 3)                                                (mutated form h)
  S3  Bertin-Feaver-Fuselier-Lalin-Manes, arXiv:1208.6240
      p. 5    Thm 3.1: m(P6) = 24 sqrt(24)/(2 pi^3) L(g24, 3) = 2 |det T(Y6)|^(3/2)/(4 pi^3) L(T(Y6), 3)
      p. 6    |det T(Y6)| = 24
      p. 9    m(P6) = 24 sqrt(6)/pi^3 * 1/2 sum' [(m^2-6k^2)/(m^2+6k^2)^3 + (3k^2-2m^2)/(3k^2+2m^2)^3]
  S6  Bertin-Lecacheux, arXiv:2112.09592, p. 2: T(Y6) = [2 0 12]
  S9  Guttmann, arXiv:1004.1435, p. 4: P(0;1)_sc = (2 pi)^-3 int dk/(1 - Lambda_sc) = (sqrt3 - 1)/(32 pi^3) [Gamma(1/24) Gamma(11/24)]^2
      (the Borwein-Zucker form; control C3)

P_k = x + 1/x + y + 1/y + z + 1/z - k. By S2's definition with q = 6, lambda_sc = m(6 - S) = m(P6) (m(-P) = m(P)).
For k >= 6, Jensen in the third variable gives m(P_k) = pi^-2 int_[0,pi]^2 arccosh(k/2 - cos a - cos b) da db, written
arccosh(1 + u) = log1p(u + sqrt(u (u + 2))), u = (k/2 - 3) + 2 sin^2(a/2) + 2 sin^2(b/2), to avoid cancellation at the
corner a = b = 0 (k = 6). That step and the series m(P_k) = log k - sum_l c_2l / (2 l k^(2l)) (k > 6) are classical and
written from memory; both are validated by controls C1, C5 and C6.

Hypotheses (tier L in S3/S5, and S2 p. 20; tested here numerically, tier N):
  H1  m(P6) = 24 sqrt(6)/pi^3 * L(f, 3), with m(P6) from the defining integral and L(f, 3) from S2's q-series of f.
  H0  m(P6) agrees with S2's printed decimal 1.673389302970196732283 (truncated or rounded at the printed digits).

L-values: Lambda(s) = (sqrt(N)/(2 pi))^s Gamma(s) L(F, s) = sum_n a_n [G_s(n, A) + eps G_{3-s}(n, 1/A)],
G_s(n, A) = (sqrt(N)/(2 pi n))^s Gamma(s, 2 pi n A / sqrt(N)); eps is the sign for which Lambda(3) does not depend on A
(A = 1 against A = 5/4), the other sign must disagree. N = 24 for f, N = 16 for h.

Modes:
  --self-test       controls; none computes m(P6), none prints L(f, 3) or compares it with anything but itself.
  --dry-run --out F the full --run code path with k = 8 and h in place of f (no tag needed; nothing about f's L-value).
  --run --out FILE  the target; refuses (exit 2) unless the tag exists and this file is byte-identical to its copy there.
Exit codes: 0 ran, controls behaved; 1 a control misbehaved (verdicts void); 2 refused; 3 internal error.
Tier N: numerical agreement with a digit margin, never a proof. Producer = verifier.
"""
import argparse
import json
import os
import subprocess
import sys
from fractions import Fraction as Fr
from math import comb, gcd, isqrt

import mpmath as mp

PREREG_TAG = "prereg/te9-spanning-tree-chain-2026-12-11"
REL = "k3_astro/te9/spanning_tree_chain.py"
WORK_DPS = 80
CONFIRM = mp.mpf(10) ** -40          # confirmed iff relative residual < 10^-40
PREC_GATE = mp.mpf(10) ** -60        # every precision check must be below this
MUT_FLOOR = mp.mpf(10) ** -3         # a mutated identity must miss by more than this
NMAX = 400                           # q-expansion length
PSLQ_MAXC, PSLQ_TOL_DIGITS = 10**6, 60
SCHEMES = {"A": (4, (0, Fr(1, 8), Fr(1, 2), 1)), "B": (3, (0, Fr(1, 16), Fr(1, 4), Fr(3, 4), 1))}  # inner ratio, outer split (x pi)

# printed constants
H1_COEF = (24, 6)                    # 24 sqrt(6) / pi^3            (S2 p. 20; S3 p. 9; S5 p. 11)
DET_T_Y6 = 24                        # |det T(Y6)|                  (S3 p. 6)
GRAM_T_Y6 = ((2, 0), (0, 12))        # T(Y6) = [2 0 12]             (S6 p. 2)
H0_DECIMAL = "1.673389302970196732283"  # lambda_sc                 (S2 p. 20, eq. (49))
LEVEL_F, LEVEL_H = 24, 16


# ---------------------------------------------------------------- q-expansions (exact integers)
def theta_f(nmax=NMAX):
    """S2 p. 21: f = 1/2 sum_{x,y in Z} (x^2 - 6y^2) q^(x^2+6y^2) - (2x^2 - 3y^2) q^(2x^2+3y^2)."""
    a = [0] * (nmax + 1)
    for x in range(-isqrt(nmax) - 1, isqrt(nmax) + 2):
        for y in range(-isqrt(nmax // 3) - 1, isqrt(nmax // 3) + 2):   # covers both forms (6y^2 and 3y^2 <= nmax)
            n = x * x + 6 * y * y
            if 0 < n <= nmax:
                a[n] += x * x - 6 * y * y
            n = 2 * x * x + 3 * y * y
            if 0 < n <= nmax:
                a[n] -= 2 * x * x - 3 * y * y
    assert all(v % 2 == 0 for v in a)
    return [v // 2 for v in a]


def mul(a, b, n):
    c = [0] * (n + 1)
    for i, x in enumerate(a[: n + 1]):
        if x:
            for j in range(n + 1 - i):
                if b[j]:
                    c[i + j] += x * b[j]
    return c


def inv(a, n):
    assert a[0] == 1
    b = [0] * (n + 1)
    b[0] = 1
    for k in range(1, n + 1):
        b[k] = -sum(a[i] * b[k - i] for i in range(1, k + 1))
    return b


def eta_poly(m, n):
    """prod_{j>=1} (1 - q^(m j)) to order n."""
    p = [0] * (n + 1)
    p[0] = 1
    j = 1
    while m * j <= n:
        q = p[:]
        for i in range(m * j, n + 1):
            q[i] -= p[i - m * j]
        p = q
        j += 1
    return p


def eta_quotient(spec, n):
    res = [0] * (n + 1)
    res[0] = 1
    for m, r in spec.items():
        base = eta_poly(m, n)
        if r < 0:
            base, r = inv(base, n), -r
        for _ in range(r):
            res = mul(res, base, n)
    off = sum(m * r for m, r in spec.items())
    assert off % 24 == 0
    return res, off // 24


def eta_f(n=NMAX):
    """S2 p. 21, the eta-quotient form of f (four terms)."""
    terms = [(-1, {1: 2, 4: 7, 6: 3, 2: -4, 8: -2}),
             (1, {1: 4, 4: 3, 6: 5, 8: 2, 2: -4, 3: -2, 12: -2}),
             (2, {2: 7, 8: 2, 12: 3, 1: -2, 4: -4}),
             (1, {1: 2, 2: 3, 8: 4, 12: 5, 4: -4, 6: -2, 24: -2})]
    tot = [0] * (n + 1)
    for c, spec in terms:
        s, off = eta_quotient(spec, n)
        for i in range(n + 1 - off):
            tot[i + off] += c * s[i]
    return tot


def form_h(n=NMAX):
    """eta(4 tau)^6 (S2 p. 15; S7): q-offset 6*4/24 = 1."""
    s, off = eta_quotient({4: 6}, n)
    out = [0] * (n + 1)
    for i in range(n + 1 - off):
        out[i + off] = s[i]
    return out


def multiplicative(a):
    n = len(a) - 1
    return all(a[m * k] == a[m] * a[k] for m in range(2, n + 1) for k in range(2, n // m + 1) if gcd(m, k) == 1)


def Lambda(a, N, s, A, eps, k=3):
    sN = mp.sqrt(N)
    tot = mp.mpf(0)
    for n in range(1, len(a)):
        if a[n]:
            G1 = (sN / (2 * mp.pi * n)) ** s * mp.gammainc(s, 2 * mp.pi * n * A / sN)
            G2 = (sN / (2 * mp.pi * n)) ** (k - s) * mp.gammainc(k - s, 2 * mp.pi * n / (A * sN))
            tot += a[n] * (G1 + eps * G2)
    return tot


def L3(a, N):
    """L(F, 3) with eps fixed by split independence. Returns (value or None, eps, split agreements, ok)."""
    out = {}
    for eps in (1, -1):
        l1 = Lambda(a, N, 3, mp.mpf(1), eps)
        l2 = Lambda(a, N, 3, mp.mpf(5) / 4, eps)
        out[eps] = (l1, abs(l1 - l2) / abs(l1))
    good = [e for e in (1, -1) if out[e][1] < PREC_GATE]
    bad = [e for e in (1, -1) if out[e][1] > MUT_FLOOR]
    ok = len(good) == 1 and len(bad) == 1
    eps = good[0] if good else None
    val = out[eps][0] * (2 * mp.pi / mp.sqrt(N)) ** 3 / mp.gamma(3) if eps else None
    return val, eps, {str(e): mp.nstr(out[e][1], 5) for e in (1, -1)}, ok


# ---------------------------------------------------------------- integrals over [0, pi]^2 with a corner at (0, 0)
def corner_quad(F, scheme):
    """pi^-2 int_[0,pi]^2 F(a, b) da db; inner split geometrically at the scale a. Returns (value, error bound)."""
    ratio, outer = SCHEMES[scheme]
    inner_errs = []

    def inner(a):
        pts = [mp.mpf(0)]
        s = a
        while s < mp.pi:
            pts.append(s)
            s *= ratio
        pts.append(mp.pi)
        v, e = mp.quad(lambda b: F(a, b), pts, error=True)
        inner_errs.append(e)
        return v

    v, e = mp.quad(inner, [mp.pi * mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.pi * x for x in outer],
                   error=True)
    err = e + mp.pi * max(inner_errs)
    return v / mp.pi ** 2, err / mp.pi ** 2


def u_corner(a, b, k):
    return (mp.mpf(k) / 2 - 3) + 2 * mp.sin(a / 2) ** 2 + 2 * mp.sin(b / 2) ** 2


def m3_integrand(k):
    def F(a, b):
        u = u_corner(a, b, k)
        return mp.log1p(u + mp.sqrt(u * (u + 2)))     # arccosh(1 + u)
    return F


def m3(k, scheme):
    """m(P_k), k >= 6, from the defining integral (Jensen in one variable)."""
    return corner_quad(m3_integrand(k), scheme)


def m3_precise(k):
    """Both schemes; precision_ok iff both error bounds and the two-scheme difference are below the gate."""
    vA, eA = m3(k, "A")
    vB, eB = m3(k, "B")
    d = abs(vA - vB) / abs(vA)
    return {"value": vA, "err_A": eA / abs(vA), "err_B": eB / abs(vA), "two_scheme_rel": d,
            "precision_ok": bool(eA / abs(vA) < PREC_GATE and eB / abs(vA) < PREC_GATE and d < PREC_GATE)}


def c2l(l):
    """Constant term of S^(2l), S = x+1/x+y+1/y+z+1/z: binom(2l,l) sum_j binom(l,j)^2 binom(2j,j) (from memory; C5)."""
    return comb(2 * l, l) * sum(comb(l, j) ** 2 * comb(2 * j, j) for j in range(l + 1))


def c2l_brute(l):
    """Constant term of S^(2l) by direct expansion of the Laurent polynomial (no formula used)."""
    steps = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    poly = {(0, 0, 0): 1}
    for _ in range(2 * l):
        nxt = {}
        for (x, y, z), c in poly.items():
            for dx, dy, dz in steps:
                key = (x + dx, y + dy, z + dz)
                nxt[key] = nxt.get(key, 0) + c
        poly = nxt
    return poly.get((0, 0, 0), 0)


def m3_series(k):
    """m(P_k) = log k - sum_l c_2l / (2 l k^(2l)), k > 6, summed until the terms fall below 10^-(dps+5)."""
    k = mp.mpf(k)
    tot = mp.log(k)
    tol = mp.mpf(10) ** -(mp.mp.dps + 5)
    l = 1
    while True:
        t = mp.mpf(c2l(l)) / (2 * l * k ** (2 * l))
        tot -= t
        if t < tol:
            break
        l += 1
    return tot, l


def watson_sc(scheme):
    """S9 p. 4: P(0;1)_sc = (2 pi)^-3 int dk / (1 - (1/3) sum cos) = 3 pi^-2 int_[0,pi]^2 da db / sqrt(u (u + 2))."""
    def F(a, b):
        u = u_corner(a, b, 6)
        return 1 / mp.sqrt(u * (u + 2))
    v, e = corner_quad(F, scheme)
    return 3 * v, 3 * e


def lambda_sq_1d():
    """S2 eq. (1) after Jensen: lambda_sq = pi^-1 int_0^pi arccosh(2 - cos a) da."""
    v, e = mp.quad(lambda a: mp.log1p(2 * mp.sin(a / 2) ** 2 + mp.sqrt(2 * mp.sin(a / 2) ** 2 * (2 * mp.sin(a / 2) ** 2 + 2))),
                   [0, mp.pi / 2, mp.pi], error=True)
    return v / mp.pi, e / mp.pi


def lambda_sq_2d(scheme):
    """S2 eq. (1) as printed: (4 pi^2)^-1 int_[-pi,pi]^2 log(4 - 2 cos a - 2 cos b) = pi^-2 int_[0,pi]^2 log(4 sin^2(a/2) + 4 sin^2(b/2))."""
    return corner_quad(lambda a, b: mp.log(4 * mp.sin(a / 2) ** 2 + 4 * mp.sin(b / 2) ** 2), scheme)


def watson_bz(mutated=False):
    s3 = mp.sqrt(3)
    c = (s3 + 1) if mutated else (s3 - 1)
    return c / (32 * mp.pi ** 3) * (mp.gamma(mp.mpf(1) / 24) * mp.gamma(mp.mpf(11) / 24)) ** 2


def rel(x, y):
    return abs(x - y) / abs(y)


def h0_agrees(v):
    """Agreement with the printed decimal D under truncation (D <= v < D + ulp) or rounding (|v - D| <= ulp/2)."""
    D = mp.mpf(H0_DECIMAL)
    ulp = mp.mpf(10) ** -(len(H0_DECIMAL.split(".")[1]))
    return bool((D <= v < D + ulp) or abs(v - D) <= ulp / 2), mp.nstr(v - D, 5)


# ---------------------------------------------------------------- controls (none computes m(P6); L(f,3) never printed)
def controls():
    out, ok, aux = {}, {}, {}
    G4 = 4 * mp.catalan / mp.pi
    v, e = lambda_sq_1d()
    out["C1_lambda_sq_1d"] = {"rel": mp.nstr(rel(v, G4), 5), "err": mp.nstr(e, 5)}
    ok["C1"] = bool(rel(v, G4) < PREC_GATE and e < PREC_GATE)
    for sc in ("A", "B"):
        v, e = lambda_sq_2d(sc)
        out[f"C2_lambda_sq_2d_{sc}"] = {"rel": mp.nstr(rel(v, G4), 5), "err": mp.nstr(e / G4, 5)}
        ok[f"C2_{sc}"] = bool(rel(v, G4) < PREC_GATE and e / G4 < PREC_GATE)
    W = watson_bz()
    wv = {}
    for sc in ("A", "B"):
        v, e = watson_sc(sc)
        wv[sc] = v
        out[f"C3_watson_{sc}"] = {"rel": mp.nstr(rel(v, W), 5), "err": mp.nstr(e / W, 5)}
        ok[f"C3_{sc}"] = bool(rel(v, W) < PREC_GATE and e / W < PREC_GATE)
    out["C3_two_scheme_rel"] = mp.nstr(rel(wv["A"], wv["B"]), 5)
    Wm = watson_bz(mutated=True)
    out["C4_mutated_watson_rel"] = mp.nstr(rel(wv["A"], Wm), 5)
    ok["C4"] = bool(rel(wv["A"], Wm) > MUT_FLOOR)
    ok["C5"] = all(c2l(l) == c2l_brute(l) for l in range(1, 7))
    out["C5_c2l_vs_brute_l_le_6"] = ok["C5"]
    s8, nterms = m3_series(8)
    q8 = m3_precise(8)
    out["C6_m_P8"] = {"quad_vs_series_rel": mp.nstr(rel(q8["value"], s8), 5), "series_terms": nterms,
                      "err_A": mp.nstr(q8["err_A"], 5), "err_B": mp.nstr(q8["err_B"], 5),
                      "two_scheme_rel": mp.nstr(q8["two_scheme_rel"], 5)}
    ok["C6"] = bool(rel(q8["value"], s8) < PREC_GATE and q8["precision_ok"])
    aux["m_P8"] = q8
    a = theta_f()
    ok["C7_theta_eq_eta"] = a == eta_f()
    ok["C7_mult_f"] = multiplicative(a)
    h = form_h()
    ok["C7_mult_h"] = multiplicative(h)
    out["C7"] = {"f_theta_equals_eta_quotient_n_le_%d" % NMAX: ok["C7_theta_eq_eta"],
                 "f_multiplicative": ok["C7_mult_f"], "h_multiplicative": ok["C7_mult_h"], "f_a1_a12": a[1:13]}
    Lf, epsf, splf, okf = L3(a, LEVEL_F)
    Lh, epsh, splh, okh = L3(h, LEVEL_H)
    out["C8_sign_f_N24"] = {"eps": epsf, "split_rel": splf}
    out["C8_sign_h_N16"] = {"eps": epsh, "split_rel": splh}
    ok["C8_f"], ok["C8_h"] = okf, okh
    det = GRAM_T_Y6[0][0] * GRAM_T_Y6[1][1] - GRAM_T_Y6[0][1] * GRAM_T_Y6[1][0]
    # 2 |det|^(3/2) / 4 == 24 sqrt(6), i.e. squares: (|det|^3) / 4 == 24^2 * 6
    ok["C9"] = bool(det == DET_T_Y6 and Fr(DET_T_Y6 ** 3, 4) == H1_COEF[0] ** 2 * H1_COEF[1])
    out["C9_printed_constants"] = {"det_S6_gram": det, "S3_det": DET_T_Y6, "2|det|^(3/2)/4 == 24 sqrt6": ok["C9"]}
    vec = [q8["value"], mp.sqrt(6) / mp.pi ** 3 * Lf, mp.log(2), mp.log(3)] if Lf is not None else None
    r = None
    if vec:
        with mp.workdps(PSLQ_TOL_DIGITS + 10):
            r = mp.pslq(vec, maxcoeff=PSLQ_MAXC, maxsteps=10**6, tol=mp.mpf(10) ** -PSLQ_TOL_DIGITS)
    out["C10_negative_k8_pslq"] = r
    ok["C10"] = bool(vec is not None and r is None and q8["precision_ok"])
    out["checks"] = ok
    aux.update({"Lf": Lf, "Lh": Lh, "Lf_ok": okf, "Lh_ok": okh})
    return out, all(ok.values()), aux


def self_test():
    mp.mp.dps = WORK_DPS
    out, ok, _ = controls()
    out["all_ok"] = bool(ok)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
    return 0 if ok else 1


# ---------------------------------------------------------------- guard and run
def repo_root():
    return subprocess.run(["git", "-C", os.path.dirname(os.path.abspath(__file__)), "rev-parse", "--show-toplevel"],
                          capture_output=True, text=True, check=True).stdout.strip()


def guard():
    root = repo_root()
    r = subprocess.run(["git", "-C", root, "rev-parse", "--verify", "-q", PREREG_TAG + "^{commit}"], capture_output=True, text=True)
    if r.returncode:
        print(f"REFUSED: tag {PREREG_TAG} does not exist"); sys.exit(2)
    tagged = subprocess.run(["git", "-C", root, "rev-parse", f"{PREREG_TAG}:{REL}"], capture_output=True, text=True)
    here = subprocess.run(["git", "-C", root, "hash-object", os.path.join(root, REL)], capture_output=True, text=True)
    if tagged.returncode or tagged.stdout.strip() != here.stdout.strip():
        print("REFUSED: this script differs from the copy at the pre-registration tag"); sys.exit(2)
    return r.stdout.strip(), tagged.stdout.strip()


def verdict(lhs, rhs, prec_ok):
    if not prec_ok:
        return {"verdict": "non évaluable (précision)"}
    r = rel(lhs, rhs)
    return {"rel_residual": mp.nstr(r, 5), "verdict": "confirmé" if r < CONFIRM else "non confirmé"}


def run(out_path, dry=False):
    """dry=True: same code path with k = 8 and h in place of f, no tag required (pre-tag rehearsal)."""
    if dry:
        tag_commit, blob, k, main_form, mut_form = "DRY-RUN", "DRY-RUN", 8, "h", "h"
    else:
        tag_commit, blob = guard()
        k, main_form, mut_form = 6, "f", "h"
    mp.mp.dps = WORK_DPS
    cert = {"certificate": "K3_ASTRO_TE9_SPANNING_TREE_CHAIN" + ("_DRY_RUN" if dry else ""), "prereg_tag": PREREG_TAG,
            "prereg_commit": tag_commit, "script_blob": blob, "work_dps": WORK_DPS, "confirm_rel": "1e-40",
            "precision_gate": "1e-60", "mutated_floor": "1e-3", "k": k, "main_form": main_form, "mutated_form": mut_form}

    def dump(step):
        cert["last_step_written"] = step
        json.dump(cert, open(out_path, "w"), ensure_ascii=False, indent=1, default=str)
        print(f"--- {step} written", flush=True)

    c, ok, aux = controls()
    cert["controls"] = c
    cert["controls_ok"] = bool(ok)
    dump("controls")
    mk = m3_precise(k)
    cert["m_P%d" % k] = {"value_60": mp.nstr(mk["value"], 60), "err_A": mp.nstr(mk["err_A"], 5),
                         "err_B": mp.nstr(mk["err_B"], 5), "two_scheme_rel": mp.nstr(mk["two_scheme_rel"], 5),
                         "precision_ok": mk["precision_ok"]}
    dump("m_P%d" % k)
    Lmain, Lmain_ok = (aux["Lf"], aux["Lf_ok"]) if main_form == "f" else (aux["Lh"], aux["Lh_ok"])
    Lmut, Lmut_ok = (aux["Lf"], aux["Lf_ok"]) if mut_form == "f" else (aux["Lh"], aux["Lh_ok"])
    coef = H1_COEF[0] * mp.sqrt(H1_COEF[1]) / mp.pi ** 3
    cert["L_values"] = {f"L({main_form},3)_60": mp.nstr(Lmain, 60) if Lmain is not None else None,
                        f"L({mut_form},3)_60": mp.nstr(Lmut, 60) if Lmut is not None else None}
    dump("L_values")
    H = {"H1": verdict(mk["value"], coef * Lmain, mk["precision_ok"] and Lmain_ok) if Lmain is not None
         else {"verdict": "non évaluable (précision)"}}
    agree, diff = h0_agrees(mk["value"])
    H["H0"] = {"printed": H0_DECIMAL, "difference": diff,
               "verdict": ("concorde avec la décimale imprimée" if agree else "ne concorde pas")
               if mk["precision_ok"] else "non évaluable (précision)"}
    m1 = rel(mk["value"], coef * Lmut) if Lmut is not None else None
    mut = {"H1_with_%s_rel" % mut_form: mp.nstr(m1, 5) if m1 is not None else None,
           "ok": bool(m1 is not None and m1 > MUT_FLOOR and Lmut_ok)}
    cert["mutated_target_controls"] = mut
    cert["hypotheses"] = H
    cert["verdicts_void"] = not (ok and mut["ok"])
    cert["tier"] = "N (numerical agreement with digit margin), producer = verifier"
    dump("final")
    print(json.dumps({"hypotheses": H, "mutated": mut, "controls_ok": ok}, ensure_ascii=False, indent=1, default=str))
    return 0 if (ok and mut["ok"]) else 1


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--self-test", action="store_true")
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--run", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    try:
        if a.self_test:
            return self_test()
        if not a.out:
            print("REFUSED: --run and --dry-run need --out"); return 2
        return run(a.out, dry=a.dry_run)
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001
        print("INTERNAL ERROR:", repr(e)); return 3


if __name__ == "__main__":
    sys.exit(main())
