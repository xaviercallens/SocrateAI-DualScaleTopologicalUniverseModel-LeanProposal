#!/usr/bin/env python3
"""TE-7c: is the constant Omega of arXiv:2610.38725 (one-loop cosmological box) built from a K3 period at a CM point?

Pre-registered in briefs/PREREG_TE7C_OMEGA_2026_12_10.md under the git tag PREREG_TAG. Modes:

  python3 omega_k3_period.py --self-test   controls of the machinery on inputs UNRELATED to Omega (allowed before the tag)
  python3 omega_k3_period.py --run --out FILE.json
                                           the experiment E1-E3; refuses (exit 2) unless the tag exists and this file is
                                           byte-identical to the copy at the tag

Exit codes: 0 every step ran and every control behaved as declared; 1 a control did not behave (the verdicts are then
void); 2 refused (tag missing, or the script differs from the tagged copy); 3 internal error.

Inputs typed here are copied from the pre-registration, which copies them from the pinned TeX lines of 2610.38725
(appB_box.tex:232 for Omega's printed digits, eq:Omegahyp and eq:Sseries for the formula). Numerical identifications are
tier N (PSLQ with a digit margin), never proofs. Producer = verifier.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys

import mpmath as mp

PREREG_TAG = "prereg/te7c-omega-2026-12-10-amend1"   # amendment 1: see the pre-registration, section "Amendement 1"
REL = "k3_astro/te7c/omega_k3_period.py"
OMEGA_PRINTED = "21.4444295139357745195031667653426556"     # appB_box.tex:232, 36 significant digits
HEIGHT = 10**6            # PSLQ coefficient bound
FIT_DPS = 150             # digits used to find a relation
CONFIRM_DPS = 300         # digits at which a found relation must still hold (margin >= 100 digits beyond the fit)
WORK_DPS = 340


# ---------------------------------------------------------------- series
def hyp2f1_series(a, b, c, z, tol):
    s, t, n = mp.mpf(0), mp.mpf(1), 0
    while True:
        s += t
        t = t * (a + n) * (b + n) / ((c + n) * (n + 1)) * z
        n += 1
        if abs(t) < tol and n > 5:
            return s


def quartic_frobenius(x, tol):
    """Pi0 = sum c_n x^n, Pi1 = Pi0 log x + sum c_n 4(H_{4n} - H_n) x^n, c_n = (4n)!/(n!)^4:
    the Frobenius pair at x = 0 of theta^3 - 4x(4theta+1)(4theta+2)(4theta+3) (toolbox target quartic_mirror).
    Amendment 1: refuses any x outside (0, 1/256), where the series diverges (the first run hung there)."""
    if not (0 < x < mp.mpf(1)/256):
        raise ValueError(f"quartic_frobenius: x = {mp.nstr(x, 10)} outside (0, 1/256)")
    p0, p1r = mp.mpf(0), mp.mpf(0)
    c, H4, H1, n = mp.mpf(1), mp.mpf(0), mp.mpf(0), 0
    xn = mp.mpf(1)
    while True:
        p0 += c * xn
        p1r += c * 4 * (H4 - H1) * xn
        # advance to n+1
        c = c * (4*n+1) * (4*n+2) * (4*n+3) * (4*n+4) / mp.mpf(n+1)**4
        H4 += mp.mpf(1)/(4*n+1) + mp.mpf(1)/(4*n+2) + mp.mpf(1)/(4*n+3) + mp.mpf(1)/(4*n+4)
        H1 += mp.mpf(1)/(n+1)
        n += 1
        xn *= x
        if abs(c * xn) * (1 + 4*(H4 - H1)) < tol and n > 5:
            return p0, p0 * mp.log(x) + p1r


def s_of_x(x, tol):
    """tau = Pi1/(2 pi i Pi0) = i*s on 0 < x < 1/256; returns s > 0."""
    p0, p1 = quartic_frobenius(x, tol)
    return -p1 / (2 * mp.pi * p0)


def S_series(j, a, b, tol):
    """S_j(a,b) of eq:Sseries, 2610.38725:
    sum_{m,n>=0} (1)_{m+2n} (j+1)_{m+n} (2j+1)_m (1/2)_n / ([(j+3/2)_{m+n}]^2 (1)_n) * a^m b^n / (m! n!)."""
    j = mp.mpf(j)
    def direct(m, n):
        return (mp.rf(1, m+2*n) * mp.rf(j+1, m+n) * mp.rf(2*j+1, m) * mp.rf(mp.mpf(1)/2, n)
                / (mp.rf(j+mp.mpf(3)/2, m+n)**2 * mp.rf(1, n)) * a**m * b**n / (mp.factorial(m) * mp.factorial(n)))
    total, n = mp.mpf(0), 0
    row_start = direct(0, 0)
    while True:
        t, m, row = row_start, 0, mp.mpf(0)
        while True:
            row += t
            # ratio m -> m+1 at fixed n
            t = t * (m+2*n+1) * (j+1+m+n) * (2*j+1+m) / ((j+mp.mpf(3)/2+m+n)**2) * a / (m+1)
            m += 1
            if abs(t) < tol and m > 5:
                break
        total += row
        if abs(row) < tol and n > 5:
            break
        # ratio n -> n+1 at m = 0
        row_start = (row_start * (2*n+1) * (2*n+2) * (j+1+n) * (mp.mpf(1)/2+n)
                     / ((j+mp.mpf(3)/2+n)**2 * (n+1)) * b / (n+1))
        n += 1
    return total


def S_term_check(j, a, b):
    """compare the two recurrences with the direct formula at a few (m,n); returns max relative error."""
    j = mp.mpf(j)
    def direct(m, n):
        return (mp.rf(1, m+2*n) * mp.rf(j+1, m+n) * mp.rf(2*j+1, m) * mp.rf(mp.mpf(1)/2, n)
                / (mp.rf(j+mp.mpf(3)/2, m+n)**2 * mp.rf(1, n)) * a**m * b**n / (mp.factorial(m) * mp.factorial(n)))
    worst = mp.mpf(0)
    for (M, N) in ((0, 0), (3, 0), (0, 4), (5, 7), (11, 2)):
        t = direct(0, 0)
        for n in range(N):
            t = t * (2*n+1) * (2*n+2) * (j+1+n) * (mp.mpf(1)/2+n) / ((j+mp.mpf(3)/2+n)**2 * (n+1)) * b / (n+1)
        for m in range(M):
            t = t * (m+2*N+1) * (j+1+m+N) * (2*j+1+m) / ((j+mp.mpf(3)/2+m+N)**2) * a / (m+1)
        worst = max(worst, abs(t / direct(M, N) - 1))
    return worst


def roundtrip_x(s0, tol):
    """Amendment 1: solve s(x) = s0 with a bracketing solver inside (0, 1/256), after an explicit sign check."""
    lo, hi = mp.mpf(1)/20000, mp.mpf(1)/5000
    f = lambda x: s_of_x(x, tol) - s0
    flo, fhi = f(lo), f(hi)
    if flo * fhi >= 0:
        raise ValueError("roundtrip_x: no sign change on the bracket [1/20000, 1/5000]")
    return mp.findroot(f, (lo, hi), solver="anderson")


# ---------------------------------------------------------------- rationality test
def rational_square(s, fit=FIT_DPS, confirm=CONFIRM_DPS, height=HEIGHT):
    """Is s^2 rational with numerator and denominator <= height? Returns (verdict, p, q, residual_at_confirm)."""
    with mp.workdps(fit):
        rel = mp.pslq([mp.mpf(1), +s**2], maxcoeff=height, maxsteps=10**6)
    if rel is None:
        return "non identifié", None, None, None
    a, b = rel
    if b == 0:
        return "non identifié", None, None, None
    with mp.workdps(confirm + 20):
        res = abs(a + b * s**2)
    ok = res < mp.mpf(10)**(-confirm)
    p, q = -a, b
    if q < 0:
        p, q = -p, -q
    return ("identifié" if ok else "non identifié (relation non confirmée)"), int(p), int(q), mp.nstr(res, 5)


# ---------------------------------------------------------------- self-test (unrelated inputs only)
def self_test():
    mp.mp.dps = WORK_DPS
    tol = mp.mpf(10)**(-(WORK_DPS - 10))
    out = {}
    v, p, q, _ = rational_square(mp.sqrt(mp.mpf(7)/3))
    out["pslq_positive_sqrt(7/3)"] = (v, p, q)
    ok1 = v == "identifié" and (p, q) == (7, 3)
    v2, *_ = rational_square(mp.pi)
    out["pslq_negative_pi"] = v2
    ok2 = v2.startswith("non identifié")
    z = mp.mpf(1)/5
    d = abs(hyp2f1_series(mp.mpf(1)/3, mp.mpf(2)/5, mp.mpf(7)/4, z, tol) - mp.hyp2f1(mp.mpf(1)/3, mp.mpf(2)/5, mp.mpf(7)/4, z))
    out["hyp2f1_series_vs_mpmath_at_1/5_(params 1/3,2/5;7/4)"] = mp.nstr(d, 5)
    ok3 = d < mp.mpf(10)**(-300)
    x = mp.mpf(1)/1000
    p0, _ = quartic_frobenius(x, tol)
    d4 = abs(p0 - mp.hyp3f2(mp.mpf(1)/4, mp.mpf(1)/2, mp.mpf(3)/4, 1, 1, 256*x))
    out["quartic_Pi0_vs_3F2_at_x=1/1000"] = mp.nstr(d4, 5)
    ok4 = d4 < mp.mpf(10)**(-300)
    w = S_term_check(0, mp.mpf(1)/7, mp.mpf(1)/11)
    out["S_series_recurrences_vs_direct_(a,b)=(1/7,1/11)"] = mp.nstr(w, 5)
    ok5 = w < mp.mpf(10)**(-300)
    x0 = roundtrip_x(mp.sqrt(2), tol)
    v6, p6, q6, _ = rational_square(s_of_x(x0, tol))
    out["roundtrip_s0^2=2"] = (v6, p6, q6, mp.nstr(x0, 20))
    ok6 = v6 == "identifié" and (p6, q6) == (2, 1)
    try:
        quartic_frobenius(mp.mpf(1)/200, tol)
        ok7 = False
    except ValueError:
        ok7 = True
    out["radius_guard_raises_at_1/200"] = ok7
    out["all_ok"] = bool(ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and ok7)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out["all_ok"] else 1


# ---------------------------------------------------------------- guard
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


# ---------------------------------------------------------------- experiment
def run(out_path):
    tag_commit, blob = guard()
    mp.mp.dps = WORK_DPS
    tol = mp.mpf(10)**(-(WORK_DPS - 10))
    cert = {"certificate": "K3_ASTRO_TE7C_OMEGA", "prereg_tag": PREREG_TAG, "prereg_commit": tag_commit,
            "script_blob": blob, "work_dps": WORK_DPS, "fit_dps": FIT_DPS, "confirm_dps": CONFIRM_DPS, "height": HEIGHT}
    controls_ok = True

    def dump(step):
        cert["last_step_written"] = step
        json.dump(cert, open(out_path, "w"), ensure_ascii=False, indent=1)
        print(f"--- {step} written", flush=True)

    # E1 positive control: recompute Omega from eq:Omegahyp
    F = hyp2f1_series(mp.mpf(1)/8, mp.mpf(3)/8, mp.mpf(1), mp.mpf(1)/9, tol)
    S0 = S_series(0, mp.mpf(1)/4, mp.mpf(1)/16, tol)
    omega = 2*mp.pi**3/mp.sqrt(3) * F**2 - 4*mp.pi*S0
    diff = abs(omega - mp.mpf(OMEGA_PRINTED))
    e1 = diff < mp.mpf("5e-35")
    cert["E1"] = {"omega_computed_60": mp.nstr(omega, 60), "omega_printed": OMEGA_PRINTED,
                  "abs_diff": mp.nstr(diff, 5), "threshold": "5e-35",
                  "verdict": "contrôle positif réussi" if e1 else "contrôle positif ÉCHOUÉ: arrêt"}
    print(json.dumps(cert["E1"], ensure_ascii=False, indent=1), flush=True)
    if not e1:
        controls_ok = False
        cert["stopped_after"] = "E1"
        dump("E1")
        return 1
    dump("E1")

    # E2: [2F1(1/8,3/8;1;1/9)]^2 versus the quartic-mirror holomorphic period at x = 1/2304 (expected from Clausen, not pinned)
    p0_target, _ = quartic_frobenius(mp.mpf(1)/2304, tol)
    d2 = abs(F**2 - p0_target)
    p0_neg, _ = quartic_frobenius(mp.mpf(1)/2305, tol)
    d2n = abs(F**2 - p0_neg)
    e2_neg_ok = d2n > mp.mpf("1e-10")
    controls_ok &= bool(e2_neg_ok)
    cert["E2"] = {"abs_diff_at_1/2304": mp.nstr(d2, 5),
                  "verdict": "identifié" if d2 < mp.mpf(10)**(-CONFIRM_DPS) else "non identifié",
                  "negative_control_abs_diff_at_1/2305": mp.nstr(d2n, 5),
                  "negative_control_behaved": bool(e2_neg_ok)}
    print(json.dumps(cert["E2"], ensure_ascii=False, indent=1), flush=True)
    dump("E2")

    # E3: CM test at x = 1/2304 through the period ratio s, s^2 rational of height <= HEIGHT
    s_t = s_of_x(mp.mpf(1)/2304, tol)
    v, p, q, res = rational_square(s_t)
    cert["E3"] = {"s_60": mp.nstr(s_t, 60), "verdict": v, "s2": (f"{p}/{q}" if p is not None else None), "residual": res}
    print(json.dumps(cert["E3"], ensure_ascii=False, indent=1), flush=True)
    dump("E3_target")
    negs = {}
    for xs in ("1/2000", "1/3000"):
        num, den = xs.split("/")
        sn = s_of_x(mp.mpf(int(num))/int(den), tol)
        vn, pn, qn, rn = rational_square(sn)
        negs[xs] = {"verdict": vn, "s2": (f"{pn}/{qn}" if pn is not None else None)}
    cert["E3"]["negative_controls"] = negs
    cert["E3"]["negative_controls_behaved"] = all(n["verdict"].startswith("non identifié") for n in negs.values())
    dump("E3_negative_controls")
    # internal code-path control (not an independent CM point): pick s0^2 = 2, solve s(x0) = s0, re-test
    s0 = mp.sqrt(2)
    x0 = roundtrip_x(s0, tol)
    v0, p0_, q0_, _ = rational_square(s_of_x(x0, tol))
    cert["E3"]["internal_roundtrip_control"] = {"s0^2": "2", "x0_30": mp.nstr(x0, 30), "verdict": v0,
                                                "s2": (f"{p0_}/{q0_}" if p0_ is not None else None),
                                                "note": "code-path control only; no CM point established by a source is used"}
    rt_ok = v0 == "identifié" and (p0_, q0_) == (2, 1)
    controls_ok &= bool(cert["E3"]["negative_controls_behaved"] and rt_ok)
    cert["controls_ok"] = bool(controls_ok)
    cert["tier"] = "N (numerical identification with digit margin), producer = verifier"
    dump("final")
    print(json.dumps(cert, ensure_ascii=False, indent=1))
    return 0 if controls_ok else 1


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
