#!/usr/bin/env python3
"""TE-8: Samart's banana identities (arXiv:1511.07947v2), checked numerically from the Bessel moment alone.

Pre-registered in briefs/PREREG_TE8_SAMART_BANANA_2026_12_11.md under the git tag PREREG_TAG.

Source of I(t) (the only route used here): Bloch-Kerr-Vanhove, arXiv:1406.2664, Theorem 2.1.1, eq. (2.1.3), printed p. 7,
with all masses m_i = 1:
      I(t) = 2^3 * int_0^oo x I0(sqrt(t) x) K0(x)^4 dx,   t < 16,
I0 being the power series (2.1.5), so that for t < 0, I0(sqrt(t) x) = J0(sqrt(|t|) x). The value at t = 16 is the monotone
limit t -> 16- (declared step of this protocol, not printed). The modular route (Samart eq. (29), BKV Thm 2.3.2) is NOT used.

Hypotheses (Samart, tier L, printed and proved there; tested here numerically, tier N):
  H1  (Thm 1, eq. (1), p. 1-2):  I(1) = 12 pi / sqrt(15) * L(f, 2),  f = eta^3(3t)eta^3(5t) + eta^3(t)eta^3(15t)
  H2  (Thm 2, eq. (2), p. 2):    I(-32) + I(16) = 36 pi / sqrt(12) * L(g, 2),  g = eta^3(2t)eta^3(6t)
  H3a (Thm 2, eq. (3), p. 2):    I(16) = 2 I(4)
  H3b (Thm 2, eq. (3), p. 2):    I(16) = 8 (I(-2) - I(-32))
  H3c (consequence of eq. (3)):  2 I(4) = 8 (I(-2) - I(-32))       (does not involve I(16))

L-values: Lambda(s) = (sqrt(N)/(2 pi))^s Gamma(s) L(F, s) = sum_n a_n [G_s(n, A) + eps * G_{k-s}(n, 1/A)],
G_s(n, A) = (sqrt(N)/(2 pi n))^s Gamma(s, 2 pi n A / sqrt(N)), k = 3. eps in {+1, -1} is the sign for which Lambda(2) does not
depend on the split parameter A (A = 1 against A = 5/4); the other sign must disagree.

Tail of the Bessel moment beyond A (t > 0, sqrt(t) = s rational): integrand ~ C x^(-3/2) e^(-(4-s) x) sum_k c_k x^(-k),
C = sqrt(2) pi^(3/2) / sqrt(s), with c_k exact rationals from the classical asymptotic series of I0 and K0, coefficients
+-((2k-1)!!)^2 / (k! 8^k) (written from memory; validated by the tail control of --self-test), integrated term by term (incomplete Gamma; x^(-k-1/2)/(k+1/2) when s = 4), summed up to
the smallest term. Irrational s or t <= 0: the tail is bounded by 2 pi^2 e^(-delta A) / (delta A), delta = 4 - s (t > 0) or 4
(t <= 0), from I0(y) <= e^y, |J0| <= 1, K0(x) <= sqrt(pi/(2x)) e^(-x); the bound must be below the working precision.

Modes:
  --self-test       controls that touch none of I(1), I(4), I(16) as compared to anything, I(-2), I(-32) (see the prereg).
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

import mpmath as mp

PREREG_TAG = "prereg/te8-samart-banana-2026-12-11-amend1"  # amendment 1 (2026-12-11); original tag kept
REL = "k3_astro/te8/samart_banana.py"
WORK_DPS = 80
CONFIRM = mp.mpf(10) ** -40          # confirmed iff relative residual < 10^-40
PREC_GATE = mp.mpf(10) ** -60        # every precision check must be below this
MUT_FLOOR = mp.mpf(10) ** -3         # a mutated identity must miss by more than this
A_POS, A_POS2, A_NONPOS = 100, 120, 60
KMAX = 300
NMAX = 400
PSLQ_MAXC, PSLQ_TOL_DIGITS = 10**6, 60

# printed constants of the hypotheses (Samart 1511.07947v2, p. 1-2)
H1_C = (12, 15)    # 12 pi / sqrt(15)
H2_C = (36, 12)    # 36 pi / sqrt(12)
H3_A, H3_B = 2, 8
I0_ZETA3 = 7       # I(0) = 7 zeta(3), p. 1
BESSEL_NORM = 8    # 2^3 in BKV (2.1.3)
LEVEL_F, LEVEL_G, WEIGHT = 15, 12, 3


def F2m(x):
    return mp.mpf(x.numerator) / x.denominator


# ---------------------------------------------------------------- asymptotic series of the Bessel functions (exact)
def u(k):
    n = 1
    for j in range(1, 2 * k, 2):
        n *= j
    f = 1
    for j in range(1, k + 1):
        f *= j
    return Fr(n * n, f * 8 ** k)


U = [u(k) for k in range(KMAX + 1)]


def conv(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(KMAX + 1)]


_K4 = None


def K4():
    global _K4
    if _K4 is None:
        ks = [(-1) ** k * U[k] for k in range(KMAX + 1)]
        k2 = conv(ks, ks)
        _K4 = conv(k2, k2)
    return _K4


def tail_series(sq, A):
    """Tail int_A^oo of BESSEL_NORM x I0(s x) K0(x)^4, s = sq rational in (0, 4]. Returns (value, smallest term, k_stop)."""
    s = F2m(sq)
    d = 4 - s
    C = mp.sqrt(2) * mp.pi ** 1.5 / mp.sqrt(s) * BESSEL_NORM / 8
    k4 = K4()
    tot, mins = mp.mpf(0), None
    for k in range(KMAX + 1):
        ck = F2m(sum(U[j] * sq ** (-j) * k4[k - j] for j in range(k + 1)))
        if d == 0:
            J = mp.mpf(A) ** (-k - mp.mpf(1) / 2) / (k + mp.mpf(1) / 2)
        else:
            J = d ** (k + mp.mpf(1) / 2) * mp.gammainc(-k - mp.mpf(1) / 2, d * A)
        term = ck * J
        if mins is not None and abs(term) > mins:
            return C * tot, C * mins, k
        mins = abs(term) if mins is None else min(mins, abs(term))
        tot += term
    return C * tot, C * mins, KMAX


def integrand(t):
    if t > 0:
        s = mp.sqrt(t)
        return lambda x: BESSEL_NORM * x * mp.besseli(0, s * x) * mp.besselk(0, x) ** 4
    if t == 0:
        return lambda x: BESSEL_NORM * x * mp.besselk(0, x) ** 4
    s = mp.sqrt(-t)
    return lambda x: BESSEL_NORM * x * mp.besselj(0, s * x) * mp.besselk(0, x) ** 4


def rational_sqrt(t):
    t = Fr(t)
    from math import isqrt
    n, d = t.numerator, t.denominator
    if n > 0 and isqrt(n) ** 2 == n and isqrt(d) ** 2 == d:
        return Fr(isqrt(n), isqrt(d))
    return None


def I(t, A=None, bulk_cache=None):
    """I(t) from the Bessel moment. Returns dict with value, quad error estimate, tail data."""
    t = Fr(t)
    if t > 16:
        raise ValueError("t > 16 is outside BKV (2.1.3)")
    f = integrand(t)
    if t > 0:
        A = A or A_POS
        pts = [0, mp.mpf(1) / 2, 1, 2, 4, 8, 16, 32, 64, 100]
        pts = [p for p in pts if p < A] + [A]
    else:
        A = A or A_NONPOS
        pts = [0, mp.mpf(1) / 2] + list(range(1, A + 1))
    key = (t, A)
    if bulk_cache is not None and key in bulk_cache:
        bulk, err = bulk_cache[key]
    else:
        bulk, err = mp.quad(f, pts, error=True, maxdegree=10)
        if bulk_cache is not None:
            bulk_cache[key] = (bulk, err)
    sq = rational_sqrt(t) if t > 0 else None
    if sq is not None:
        tail, tail_err, kstop = tail_series(sq, A)
        mode = "series"
    else:
        delta = (4 - mp.sqrt(t)) if t > 0 else mp.mpf(4)
        tail, tail_err, kstop = mp.mpf(0), 2 * mp.pi ** 2 * mp.exp(-delta * A) / (delta * A), None
        mode = "bound"
    val = bulk + tail
    return {"t": str(t), "A": A, "value": val, "quad_err": err, "tail": tail, "tail_err": tail_err,
            "tail_mode": mode, "k_stop": kstop,
            "precision_ok": bool(abs(err) / abs(val) < PREC_GATE and abs(tail_err) / abs(val) < PREC_GATE)}


# ---------------------------------------------------------------- modular forms and L-values
def eta_cube_prod(m, nmax):
    c = [0] * (nmax + 1)
    c[0] = 1
    for n in range(1, nmax // m + 1):
        for _ in range(3):
            for i in range(nmax, m * n - 1, -1):
                c[i] -= c[i - m * n]
    return c


def mul(a, b, nmax):
    r = [0] * (nmax + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(0, nmax + 1 - i):
                if b[j]:
                    r[i + j] += x * b[j]
    return r


def shift(a, k, nmax):
    return ([0] * k + a)[:nmax + 1]


def form_f(nmax=NMAX):
    """eta^3(3t)eta^3(5t) + eta^3(t)eta^3(15t): q-exponents 3*3/24 + 3*5/24 = 1 and 3/24 + 3*15/24 = 2."""
    a = shift(mul(eta_cube_prod(3, nmax), eta_cube_prod(5, nmax), nmax), 1, nmax)
    b = shift(mul(eta_cube_prod(1, nmax), eta_cube_prod(15, nmax), nmax), 2, nmax)
    return [x + y for x, y in zip(a, b)]


def form_g(nmax=NMAX):
    """eta^3(2t)eta^3(6t): q-exponent 3*2/24 + 3*6/24 = 1."""
    return shift(mul(eta_cube_prod(2, nmax), eta_cube_prod(6, nmax), nmax), 1, nmax)


def Lambda(a, N, s, A, eps, k=WEIGHT):
    sN = mp.sqrt(N)
    tot = mp.mpf(0)
    for n in range(1, len(a)):
        if a[n] == 0:
            continue
        G1 = (sN / (2 * mp.pi * n)) ** s * mp.gammainc(s, 2 * mp.pi * n * A / sN)
        G2 = (sN / (2 * mp.pi * n)) ** (k - s) * mp.gammainc(k - s, 2 * mp.pi * n / (A * sN))
        tot += a[n] * (G1 + eps * G2)
    return tot


def L2(a, N):
    """L(F, 2) with the sign fixed by split independence. Returns (value, eps, split agreements for both signs)."""
    out = {}
    for eps in (1, -1):
        l1 = Lambda(a, N, 2, mp.mpf(1), eps)
        l2 = Lambda(a, N, 2, mp.mpf(5) / 4, eps)
        out[eps] = (l1, abs(l1 - l2) / abs(l1))
    good = [e for e in (1, -1) if out[e][1] < PREC_GATE]
    bad = [e for e in (1, -1) if out[e][1] > MUT_FLOOR]
    ok = len(good) == 1 and len(bad) == 1
    eps = good[0] if good else None
    val = out[eps][0] * (2 * mp.pi / mp.sqrt(N)) ** 2 / mp.gamma(2) if eps else None
    return val, eps, {str(e): mp.nstr(out[e][1], 5) for e in (1, -1)}, ok


def multiplicative(a):
    from math import gcd
    n = len(a) - 1
    for m in range(2, n + 1):
        for k in range(2, n // m + 1):
            if gcd(m, k) == 1 and a[m * k] != a[m] * a[k]:
                return False
    return True


def rel(x, y):
    return abs(x - y) / abs(y)


# ---------------------------------------------------------------- controls (none compares a target value to anything)
def controls(cache):
    out, ok = {}, {}
    # positive: normalisation and sign, I(0) = 7 zeta(3) (Samart p. 1)
    i0 = I(0, bulk_cache=cache)
    r0 = rel(i0["value"], I0_ZETA3 * mp.zeta(3))
    out["positive_I0_vs_7zeta3_rel"] = mp.nstr(r0, 5)
    ok["positive_I0"] = bool(r0 < CONFIRM and i0["precision_ok"])
    with mp.workdps(PSLQ_TOL_DIGITS + 10):
        rel0 = mp.pslq([i0["value"], mp.zeta(3)], maxcoeff=PSLQ_MAXC, maxsteps=10**6, tol=mp.mpf(10) ** -PSLQ_TOL_DIGITS)
    out["positive_pslq_I0_zeta3"] = rel0
    ok["positive_pslq"] = rel0 is not None and abs(rel0[1]) == I0_ZETA3 * abs(rel0[0]) and abs(rel0[0]) == 1
    # mutated: a wrong normalisation 2^2 instead of 2^3 must miss
    rm = rel(i0["value"] / 2, I0_ZETA3 * mp.zeta(3))
    out["mutated_norm_2pow2_rel"] = mp.nstr(rm, 5)
    ok["mutated_norm"] = bool(rm > MUT_FLOOR)
    # machinery: the K0 inequality used by the tail bound, sqrt(2x/pi) e^x K0(x) < 1
    kb = {str(x): mp.nstr(mp.sqrt(2 * x / mp.pi) * mp.exp(x) * mp.besselk(0, x), 10)
          for x in (mp.mpf(1) / 10, mp.mpf(1), mp.mpf(10), mp.mpf(60))}
    out["K0_bound_ratio"] = kb
    ok["K0_bound"] = all(mp.mpf(v) < 1 for v in kb.values())
    # L-machinery: split independence for exactly one sign; Hecke multiplicativity of the eta products
    af, ag = form_f(), form_g()
    out["f_q_expansion_head"] = af[:16]
    out["g_q_expansion_head"] = ag[:16]
    Lf, ef, sf, okf = L2(af, LEVEL_F)
    Lg, eg, sg, okg = L2(ag, LEVEL_G)
    out["f_split_rel_by_sign"], out["f_sign"] = sf, ef
    out["g_split_rel_by_sign"], out["g_sign"] = sg, eg
    ok["L_split_f"], ok["L_split_g"] = okf, okg
    ok["multiplicative_f"], ok["multiplicative_g"] = multiplicative(af), multiplicative(ag)
    # tail method against direct quadrature, at t = (31/8)^2 (not a target; tail ~ 1e-7 of the total)
    t_v = Fr(31, 8) ** 2
    ser, ser_err, kst = tail_series(Fr(31, 8), A_POS)
    direct, derr = mp.quad(integrand(t_v), [A_POS, 200, 400, 800, mp.inf], error=True, maxdegree=10)
    rt = rel(ser, direct)
    out["tail_validation_t"] = str(t_v)
    out["tail_validation_series_vs_quad_rel"] = mp.nstr(rt, 5)
    out["tail_validation_k_stop"] = kst
    ok["tail_validation"] = bool(rt < PREC_GATE and abs(derr) / abs(direct) < PREC_GATE)
    # t = 16: two cutoffs; only their relative difference is reported
    a1 = I(16, A=A_POS, bulk_cache=cache)
    mid, merr = mp.quad(integrand(16), [A_POS, 110, A_POS2], error=True, maxdegree=10)
    ser2, ser2_err, k2 = tail_series(Fr(4), A_POS2)
    d16 = abs((a1["value"] - a1["tail"] + mid + ser2) - a1["value"]) / abs(a1["value"])
    out["t16_two_cutoff_rel"] = mp.nstr(d16, 5)
    out["t16_k_stop"] = [a1["k_stop"], k2]
    ok["t16_cutoffs"] = bool(d16 < PREC_GATE and a1["precision_ok"])
    # negative: t = 2, not in Samart's lists of singular values (p. 1, Sec. 6); no relation expected
    i2 = I(2, bulk_cache=cache)
    vec = [i2["value"], mp.pi / mp.sqrt(LEVEL_F) * Lf, mp.pi / mp.sqrt(LEVEL_G) * Lg, mp.zeta(3)]
    with mp.workdps(PSLQ_TOL_DIGITS + 10):
        r2 = mp.pslq(vec, maxcoeff=PSLQ_MAXC, maxsteps=10**6, tol=mp.mpf(10) ** -PSLQ_TOL_DIGITS)
    out["negative_t2_pslq"] = r2
    ok["negative_t2"] = bool(r2 is None and i2["precision_ok"])
    out["checks"] = ok
    return out, all(ok.values()), {"Lf": Lf, "Lg": Lg, "I16_A100": a1, "mid_100_120": mid, "tail_120": ser2}


def self_test():
    mp.mp.dps = WORK_DPS
    cache = {}
    out, ok, _ = controls(cache)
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


def run(out_path):
    tag_commit, blob = guard()
    mp.mp.dps = WORK_DPS
    cert = {"certificate": "K3_ASTRO_TE8_SAMART_BANANA", "prereg_tag": PREREG_TAG, "prereg_commit": tag_commit,
            "script_blob": blob, "work_dps": WORK_DPS, "confirm_rel": "1e-40", "precision_gate": "1e-60",
            "mutated_floor": "1e-3", "cutoffs": [A_POS, A_POS2, A_NONPOS]}

    def dump(step):
        cert["last_step_written"] = step
        json.dump(cert, open(out_path, "w"), ensure_ascii=False, indent=1, default=str)
        print(f"--- {step} written", flush=True)

    cache = {}
    c, ok, aux = controls(cache)
    cert["controls"] = c
    cert["controls_ok"] = bool(ok)
    dump("controls")
    vals = {}
    for t in (1, 4, -2, -32):
        d = I(t, bulk_cache=cache)
        vals[t] = d
        cert.setdefault("values", {})[str(t)] = {"value_60": mp.nstr(d["value"], 60), "quad_err": mp.nstr(d["quad_err"], 5),
                                                 "tail_mode": d["tail_mode"], "tail_err": mp.nstr(d["tail_err"], 5),
                                                 "precision_ok": d["precision_ok"]}
        dump(f"I({t})")
    i16 = aux["I16_A100"]
    v16b = i16["value"] - i16["tail"] + aux["mid_100_120"] + aux["tail_120"]  # amendment 1: tail_series value, already unpacked
    d16 = abs(v16b - i16["value"]) / abs(i16["value"])
    p16 = bool(i16["precision_ok"] and d16 < PREC_GATE)
    cert["values"]["16"] = {"value_60": mp.nstr(i16["value"], 60), "two_cutoff_rel": mp.nstr(d16, 5), "precision_ok": p16}
    Lf, Lg = aux["Lf"], aux["Lg"]
    cert["L_values"] = {"L(f,2)_60": mp.nstr(Lf, 60), "L(g,2)_60": mp.nstr(Lg, 60)}
    dump("values")
    P = {t: vals[t]["precision_ok"] for t in vals}
    rhs1 = H1_C[0] * mp.pi / mp.sqrt(H1_C[1]) * Lf
    rhs2 = H2_C[0] * mp.pi / mp.sqrt(H2_C[1]) * Lg
    V = {t: vals[t]["value"] for t in vals}
    V[16] = i16["value"]
    H = {
        "H1": verdict(V[1], rhs1, P[1]),
        "H2": verdict(V[-32] + V[16], rhs2, P[-32] and p16),
        "H3a": verdict(V[16], H3_A * V[4], p16 and P[4]),
        "H3b": verdict(V[16], H3_B * (V[-2] - V[-32]), p16 and P[-2] and P[-32]),
        "H3c": verdict(H3_A * V[4], H3_B * (V[-2] - V[-32]), P[4] and P[-2] and P[-32]),
    }
    # mutated target controls, pre-registered: swap f and g on the right-hand sides
    m1 = rel(V[1], H1_C[0] * mp.pi / mp.sqrt(H1_C[1]) * Lg)
    m2 = rel(V[-32] + V[16], H2_C[0] * mp.pi / mp.sqrt(H2_C[1]) * Lf)
    mut = {"H1_with_g_rel": mp.nstr(m1, 5), "H2_with_f_rel": mp.nstr(m2, 5),
           "ok": bool(m1 > MUT_FLOOR and m2 > MUT_FLOOR)}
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
    g.add_argument("--run", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    try:
        if a.self_test:
            return self_test()
        if not a.out:
            print("REFUSED: --run needs --out"); return 2
        return run(a.out)
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001
        print("INTERNAL ERROR:", repr(e)); return 3


if __name__ == "__main__":
    sys.exit(main())
