#!/usr/bin/env python3
"""TE-10: the Frobenius trace on T(Y6), counted on the elliptic fibration, against the Hecke eigenvalues of f.

Pre-registered in briefs/PREREG_TE10_FROBENIUS_Y6_2026_12_11.md under the git tag PREREG_TAG.

Y_k = Apery-Fermi K3: s^2 (x+y)(x+z)(y+z) + (s^2 - k s + 1) x y z = 0 in P^2 x P^1 (1208.6240 eq. (2.5), p. 4). It is the
pull-back, by u = (s^2 - k s + 1)/s^2, of Beauville's rational elliptic surface (x+y)(x+z)(y+z) + u x y z = 0 (fibres I6 at
u = inf, I3 at u = 0, I2 at u = 1, I1 at u = -8; 1208.6240 p. 5).

Model (written from memory, validated by controls S1 and S2): the Tate normal form with a 6-torsion point,
    y^2 + (1 - c) x y - (c^2 + c) y = x^3 - (c^2 + c) x^2,   Delta = c^6 (c + 1)^3 (9c + 1),   u = (c + 1)/c,
pulled back by c = s^2/(1 - k s). With t = 1 - k s, c4' = t^4 c4(c), c6' = t^6 c6(c) are polynomials of degree <= 8, <= 12 and
Delta' = s^12 (s^2 - k s + 1)^3 (9 s^2 - k s + 1)(1 - k s)^2 has degree 22 (an I2 fibre at s = inf): a minimal K3 model
y^2 = x^3 - 27 c4' x - 54 c6'.

Trace formula (derived, written from memory, validated by control S3 against a printed table). Let every singular fibre be
multiplicative. For a fibre F_s of the Kodaira resolution, #F_s(F_p) = p + 1 - a_s + p f_s, where a_s is the trace of the
Weierstrass cubic (+1 split, -1 non-split, 0 smooth-or-additive convention: a_s = p + 1 - #cubic) and f_s the number of
Frobenius-fixed non-identity components. Then Tr(Frob | H^2) = 2p - sum_s a_s + p sum_s f_s. NS tensor Q is the trivial lattice
(rank 2 + sum (m_nu - 1)) plus r more classes, with r = 20 - 2 - sum (m_nu - 1). Hence
    a_p(T) = - sum_{s in P^1(F_p)} a_s - p * (trace of Frobenius on the r extra classes),
which is  - sum_s a_s  for r = 0 (k = 6)  and  - sum_s a_s - p  for r = 1 with a rational section (k = 3, control S3).

Hypotheses (tier N, a finite set of primes is not an isomorphism of Galois representations):
  HT1  a_p(T(Y6)) = a_p(f)              for every good prime 5 <= p <= 397
  HT2  a_p(T(Y6)) = (-3/p) a_p(f)       for every good prime 5 <= p <= 397   (Schutt's level-24 row, 1208.6240 p. 10)
  where f is the weight-3 form of Guttmann-Rogers 1207.2815 p. 21 (the 'coef. of L_Q(sqrt-6)(phi, s)' row of 1208.6240 p. 10).
  Third outcome, fixed in advance: neither. Then only this list of quadratic characters may be tried, none other:
  d in (-1, 2, -2, 3, -3, 6, -6), eps_p = a_p(T)/a_p(f) = (d/p) on the primes where a_p(f) != 0 and a_p(T) = 0 where a_p(f) = 0.

Modes:
  --self-test       controls; none computes the sum for k = 6 over any prime.
  --dry-run --out F the full --run code path on k = 3 against the printed level-15 table (no tag needed).
  --run --out FILE  the target; refuses (exit 2) unless the tag exists and this file is byte-identical to its copy there.
Exit codes: 0 ran, controls behaved; 1 a control misbehaved (verdicts void); 2 refused; 3 internal error.
Tier N. Producer = verifier.
"""
import argparse
import json
import os
import subprocess
import sys
from math import gcd, isqrt

import sympy as sp

PREREG_TAG = "prereg/te10-frobenius-y6-2026-12-11"
REL = "k3_astro/te10/frobenius_trace_y6.py"
P_MIN, P_MAX = 5, 397
NMAX = 400
D_LIST = (-1, 2, -2, 3, -3, 6, -6)

# printed constants (1208.6240, PDF p. 10, rows indexed by p = 2 3 5 7 11 13 17 19 23 29 31)
PRIMES_PRINTED = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
ROW_L24_SCHUTT = (2, -3, -2, -10, 10, 0, 0, 0, 0, -50, 38)       # 'newform of level 24'
ROW_L24_COEF = (-2, 3, 2, -10, -10, 0, 0, 0, 0, 50, 38)          # 'coef. of L_Q(sqrt-6)(phi, s)'
ROW_L15 = (-1, 3, -5, 0, 0, 0, 14, -22, -34, 0, 2)               # 'newform of level 15' (equal to the coef. row)
RANK_PRINTED = {6: 0, 3: 1}                                      # 1208.6240 p. 6: 'For k = 6 ... rank = 0', 'For k = 3 ... rank = 1'
RHO_SINGULAR = 20                                                # singular K3 (1208.6240 p. 3); T(Y6) = [2 0 12] has rank 2 (2112.09592 p. 2)

s_, k_, c_ = sp.symbols("s k c")


# ---------------------------------------------------------------- the model (exact)
def _kubert():
    b = c_ ** 2 + c_
    a1, a2, a3, a4, a6 = 1 - c_, -b, -b, 0, 0
    b2 = a1 ** 2 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 ** 2 + 4 * a6
    c4 = sp.expand(b2 ** 2 - 24 * b4)
    c6 = sp.expand(-b2 ** 3 + 36 * b2 * b4 - 216 * b6)
    return c4, c6


_C4C, _C6C = _kubert()
_T = 1 - k_ * s_
C4P = sp.expand(sp.cancel(_C4C.subs(c_, s_ ** 2 / _T) * _T ** 4))
C6P = sp.expand(sp.cancel(_C6C.subs(c_, s_ ** 2 / _T) * _T ** 6))
DELTA_FORM = sp.expand(s_ ** 12 * (s_ ** 2 - k_ * s_ + 1) ** 3 * (9 * s_ ** 2 - k_ * s_ + 1) * (1 - k_ * s_) ** 2)


def model(kk):
    """Integer coefficient lists (low degree first) of A = -27 c4', B = -54 c6' at k = kk."""
    A = [int(x) for x in sp.Poly(-27 * C4P.subs(k_, kk), s_).all_coeffs()[::-1]]
    B = [int(x) for x in sp.Poly(-54 * C6P.subs(k_, kk), s_).all_coeffs()[::-1]]
    return A + [0] * (9 - len(A)), B + [0] * (13 - len(B))


def structure(kk):
    """Exact facts about the fibration at k = kk: degrees, discriminant, fibre types, rank, bad primes."""
    f = {}
    f["deg_c4"], f["deg_c6"] = sp.Poly(C4P.subs(k_, kk), s_).degree(), sp.Poly(C6P.subs(k_, kk), s_).degree()
    f["discriminant_identity_symbolic_in_k"] = bool(sp.expand((C4P ** 3 - C6P ** 2) / 1728 - DELTA_FORM) == 0)
    D = DELTA_FORM.subs(k_, kk)
    fl = [(sp.Poly(fac, s_), m) for fac, m in sp.factor_list(D)[1] if sp.Poly(fac, s_).degree() > 0]
    f["finite_factors"] = [(str(p.as_expr()), m) for p, m in fl]
    degD = sp.Poly(D, s_).degree()
    f["deg_discriminant"], f["valuation_at_infinity"] = degD, 24 - degD
    f["euler_sum"] = sum(p.degree() * m for p, m in fl) + (24 - degD)
    f["sum_m_minus_1"] = sum(p.degree() * (m - 1) for p, m in fl) + (24 - degD - 1 if 24 - degD > 0 else 0)
    f["rank_exact"] = RHO_SINGULAR - 2 - f["sum_m_minus_1"]
    c4 = sp.Poly(C4P.subs(k_, kk), s_)
    f["c4_resultants"] = [int(sp.resultant(p.as_expr(), c4.as_expr(), s_)) for p, _ in fl]
    f["c4_nonzero_at_infinity"] = int(c4.coeff_monomial(s_ ** 8)) != 0
    f["multiplicative"] = all(r != 0 for r in f["c4_resultants"]) and f["c4_nonzero_at_infinity"]
    # primes at which the configuration of singular fibres degenerates: pairwise resultants, discriminants, leading and
    # constant coefficients (roots at 0 or inf), c4' resultants, and 2, 3 (c4, c6 conversion and the model's constants)
    bad = {2, 3}
    polys = [p for p, _ in fl]
    for i, p in enumerate(polys):
        if p.degree() >= 2:
            bad |= set(sp.factorint(abs(int(sp.discriminant(p.as_expr(), s_)))))
        bad |= set(sp.factorint(abs(int(p.LC()))))
        bad |= set(sp.factorint(abs(int(p.eval(0))))) if int(p.eval(0)) != 0 else set()
        for q in polys[i + 1:]:
            r = int(sp.resultant(p.as_expr(), q.as_expr(), s_))
            bad |= set(sp.factorint(abs(r))) if r != 0 else set()
    for r in f["c4_resultants"]:
        bad |= set(sp.factorint(abs(r))) if r != 0 else set()
    bad |= set(sp.factorint(abs(int(c4.coeff_monomial(s_ ** 8))))) if int(c4.coeff_monomial(s_ ** 8)) != 0 else set()
    f["bad_primes"] = sorted(p for p in bad if p != 1)
    return f


# ---------------------------------------------------------------- point counts (exact integers)
def ev(P, x, p):
    r = 0
    for c in reversed(P):
        r = (r * x + c) % p
    return r


def chi_table(p):
    ch = [-1] * p
    ch[0] = 0
    for x in range(1, p):
        ch[x * x % p] = 1
    return ch


def a_weier(A, B, p, sv, ch):
    """Trace of the Weierstrass cubic y^2 = x^3 + A x + B at s = sv (None = infinity), singular cubics included."""
    Av, Bv = (A[8] % p, B[12] % p) if sv is None else (ev(A, sv, p), ev(B, sv, p))
    return -sum(ch[(x * x * x + Av * x + Bv) % p] for x in range(p))


def trace_sum(A, B, p):
    """- sum over s in P^1(F_p) of a_s."""
    ch = chi_table(p)
    return -(sum(a_weier(A, B, p, sv, ch) for sv in range(p)) + a_weier(A, B, p, None, ch))


def plane_count(kk, p, sv):
    pts = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
    return sum(1 for (x, y, z) in pts if (sv * sv * (x + y) * (x + z) * (y + z) + (sv * sv - kk * sv + 1) * x * y * z) % p == 0)


def singular_s(kk, p):
    return {sv for sv in range(p) if sv == 0 or (sv * sv - kk * sv + 1) % p == 0 or (9 * sv * sv - kk * sv + 1) % p == 0
            or (1 - kk * sv) % p == 0}


# ---------------------------------------------------------------- the form f (exact)
def theta_f(nmax=NMAX):
    """1207.2815 p. 21: f = 1/2 sum_{x,y} (x^2 - 6y^2) q^(x^2+6y^2) - (2x^2 - 3y^2) q^(2x^2+3y^2)."""
    a = [0] * (nmax + 1)
    for x in range(-isqrt(nmax) - 1, isqrt(nmax) + 2):
        for y in range(-isqrt(nmax // 3) - 1, isqrt(nmax // 3) + 2):
            n = x * x + 6 * y * y
            if 0 < n <= nmax:
                a[n] += x * x - 6 * y * y
            n = 2 * x * x + 3 * y * y
            if 0 < n <= nmax:
                a[n] -= 2 * x * x - 3 * y * y
    assert all(v % 2 == 0 for v in a)
    return [v // 2 for v in a]


def multiplicative(a):
    n = len(a) - 1
    return all(a[m * k] == a[m] * a[k] for m in range(2, n + 1) for k in range(2, n // m + 1) if gcd(m, k) == 1)


def kron(d, p):
    """(d/p) for an odd prime p not dividing d."""
    r = pow(d % p, (p - 1) // 2, p)
    return 1 if r == 1 else -1 if r == p - 1 else 0


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % r for r in range(2, isqrt(q) + 1))]


# ---------------------------------------------------------------- controls (none sums the k = 6 trace over any prime)
def controls():
    out, ok = {}, {}
    st = {kk: structure(kk) for kk in (3, 6, 7)}
    out["S1_structure"] = {str(kk): {k: v for k, v in st[kk].items() if k != "c4_resultants"} for kk in st}
    ok["S1_degrees"] = all(st[kk]["deg_c4"] <= 8 and st[kk]["deg_c6"] <= 12 and st[kk]["deg_discriminant"] == 22 for kk in st)
    ok["S1_identity"] = all(st[kk]["discriminant_identity_symbolic_in_k"] for kk in st)
    ok["S1_euler_24"] = all(st[kk]["euler_sum"] == 24 for kk in st)
    ok["S1_multiplicative"] = all(st[kk]["multiplicative"] for kk in st)
    ok["S1_rank_matches_print"] = all(st[kk]["rank_exact"] == RANK_PRINTED[kk] for kk in (3, 6))
    ok["S1_bad_primes_k6"] = st[6]["bad_primes"] == [2, 3]
    ok["S1_bad_primes_k3"] = st[3]["bad_primes"] == [2, 3, 5]
    # S2: the Weierstrass model is the Jacobian of the plane-cubic fibre, on smooth fibres (k = 7 and k = 3, not k = 6)
    mism, nfib = 0, 0
    for kk in (7, 3):
        A, B = model(kk)
        for p in (11, 13, 17):
            ch = chi_table(p)
            bad = singular_s(kk, p)
            for sv in range(p):
                if sv in bad:
                    continue
                nfib += 1
                mism += int(plane_count(kk, p, sv) != p + 1 - a_weier(A, B, p, sv, ch))
    out["S2_model_vs_cubic"] = {"smooth_fibres_compared": nfib, "mismatches": mism}
    ok["S2"] = bool(nfib > 0 and mism == 0)
    # S3: k = 3 against the printed level-15 row: - sum a_s - p equals a_p(f15) exactly, for every good prime
    A3, B3 = model(3)
    res, mut_res = {}, {}
    for p in (q for q in PRIMES_PRINTED if q not in st[3]["bad_primes"]):
        ap = ROW_L15[PRIMES_PRINTED.index(p)]
        t = trace_sum(A3, B3, p)
        res[p] = t - p - ap
        mut_res[p] = t - p + ap
    out["S3_k3_residuals_zero"] = res
    ok["S3_positive"] = bool(res) and all(v == 0 for v in res.values())
    # S4: mutated, the printed row with its sign flipped must miss wherever a_p != 0
    nz = [p for p in res if ROW_L15[PRIMES_PRINTED.index(p)] != 0]
    ok["S4_mutated_misses"] = bool(nz) and all(mut_res[p] != 0 for p in nz)
    # S5: the form f: multiplicative, CM at inert primes, Weil bound, printed rows
    a = theta_f()
    ok["S5_multiplicative"] = multiplicative(a)
    ps = [q for q in primes_upto(NMAX) if q >= 5]
    ok["S5_cm_zeros"] = all(a[q] == 0 for q in ps if kron(-6, q) == -1)
    ok["S5_weil"] = all(abs(a[q]) <= 2 * q for q in ps)
    ok["S5_printed_coef_row"] = all(a[p] == v for p, v in zip(PRIMES_PRINTED, ROW_L24_COEF))
    ok["S5_printed_schutt_row_is_twist"] = all(a[p] * kron(-3, p) == v for p, v in zip(PRIMES_PRINTED, ROW_L24_SCHUTT) if p >= 5)
    # S6: the two hypotheses are distinguishable: primes where (-3/p) = -1 and a_p(f) != 0
    dist = [q for q in ps if kron(-3, q) == -1 and a[q] != 0]
    out["S6_primes_where_HT1_and_HT2_differ_first"] = dist[:6]
    ok["S6"] = bool(dist) and dist[0] == 5
    real = make_plan(False, a, st)
    out["S7_real_plan"] = {"k": real["k"], "rank_correction": real["rank"], "n_primes": len(real["primes"]),
                          "first": real["primes"][:3], "last": real["primes"][-3:], "bad": real["bad"]}
    ok["S7_real_plan"] = bool(real["k"] == 6 and real["rank"] == 0 and real["primes"][0] == 5 and real["primes"][-1] == 397
                              and real["bad"] == [2, 3] and all(q in real["ref"] for q in real["primes"]))
    out["checks"] = ok
    return out, all(ok.values()), {"a": a, "structure": st}


def self_test():
    out, ok, _ = controls()
    out["all_ok"] = bool(ok)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
    return 0 if ok else 1


# ---------------------------------------------------------------- the plan: the only place where --run and --dry-run differ
def make_plan(dry, a, structures):
    """Parameters of a run. dry: k = 3 against the printed level-15 row. real: k = 6 against f, primes 5..397 minus the bad set."""
    if dry:
        kk, cm_d, rank, every = 3, -15, 1, 3
        bad = set(structures[3]["bad_primes"])
        ref = {p: ROW_L15[PRIMES_PRINTED.index(p)] for p in PRIMES_PRINTED if p not in bad}
    else:
        kk, cm_d, rank, every = 6, -6, 0, 10
        bad = set(structures[6]["bad_primes"])
        ref = {q: a[q] for q in primes_upto(P_MAX) if q >= P_MIN and q not in bad}
    return {"k": kk, "cm_d": cm_d, "rank": rank, "every": every, "bad": sorted(bad), "primes": sorted(ref), "ref": ref}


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


def run(out_path, dry=False):
    """dry=True: same code path on k = 3 against the printed level-15 row, no tag required."""
    tag_commit, blob = ("DRY-RUN", "DRY-RUN") if dry else guard()
    cert = {"certificate": "K3_ASTRO_TE10_FROBENIUS_Y6" + ("_DRY_RUN" if dry else ""), "prereg_tag": PREREG_TAG,
            "prereg_commit": tag_commit, "script_blob": blob, "P_range": [P_MIN, P_MAX], "d_list": list(D_LIST)}

    def dump(step):
        cert["last_step_written"] = step
        json.dump(cert, open(out_path, "w"), ensure_ascii=False, indent=1, default=str)
        print(f"--- {step} written", flush=True)

    c, ok, aux = controls()
    cert["controls"] = c
    cert["controls_ok"] = bool(ok)
    dump("controls")
    plan = make_plan(dry, aux["a"], aux["structure"])
    kk, cm_d, rank, ref, primes = plan["k"], plan["cm_d"], plan["rank"], plan["ref"], plan["primes"]
    cert.update({"k": kk, "rank_correction_per_p": rank, "cm_discriminant_d": cm_d, "bad_primes": plan["bad"],
                 "rank_exact": aux["structure"][kk]["rank_exact"]})
    dump("plan")
    A, B = model(kk)
    table = {}
    for i, p in enumerate(primes):
        t = trace_sum(A, B, p)
        table[p] = {"minus_sum_a_s": t, "a_p_T": t - rank * p, "a_p_ref": ref[p]}
        if (i + 1) % plan["every"] == 0:
            cert["traces"] = {str(q): v for q, v in table.items()}
            dump(f"traces up to p={p}")
    cert["traces"] = {str(q): v for q, v in table.items()}
    dump("traces")
    apT = {p: v["a_p_T"] for p, v in table.items()}
    # run-time controls: Weil bound; CM zeros at inert primes (verdicts are void if either breaks)
    inert = [p for p in apT if kron(cm_d, p) == -1]
    weil = all(abs(apT[p]) <= 2 * p for p in apT)
    cm_zero = all(apT[p] == 0 for p in inert)
    cert["run_controls"] = {"weil_bound": weil, "cm_zeros_at_inert_primes": cm_zero, "inert_primes_checked": len(inert),
                            "nonzero_at_inert": [p for p in inert if apT[p] != 0]}
    cert["verdicts_void"] = not (ok and weil and cm_zero)
    ht1 = [p for p in apT if apT[p] != ref[p]]
    ht2 = [p for p in apT if apT[p] != kron(-3, p) * ref[p]]
    # the scan over the fixed list of characters is always computed; by the pre-registration it is read only if HT1 and HT2 both fail
    fits = {str(d): all(apT[p] == kron(d, p) * ref[p] for p in apT) for d in D_LIST}
    H = {"HT1_untwisted": {"primes_checked": len(apT), "n_mismatches": len(ht1), "mismatching_primes": ht1[:40],
                           "verdict": "confirmé" if not ht1 else "non confirmé"},
         "HT2_twisted_by_-3": {"n_mismatches": len(ht2), "mismatching_primes": ht2[:40],
                               "verdict": "confirmé" if not ht2 else "non confirmé"},
         "character_scan_read_only_if_both_fail": {"tried": list(D_LIST), "characters_that_fit_all_primes": [d for d, v in fits.items() if v]}}
    cert["hypotheses"] = H
    cert["tier"] = "N (finite set of primes), producer = verifier"
    dump("final")
    print(json.dumps({"hypotheses": H, "run_controls": cert["run_controls"], "controls_ok": ok,
                      "verdicts_void": cert["verdicts_void"]}, ensure_ascii=False, indent=1, default=str))
    return 0 if (ok and not cert["verdicts_void"]) else 1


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
