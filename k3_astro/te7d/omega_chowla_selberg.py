#!/usr/bin/env python3
"""TE-7d: does the first term of Omega (arXiv:2610.38725) have a closed form in Gamma values (Chowla-Selberg type)?

Pre-registered in briefs/PREREG_TE7D_OMEGA_CS_2026_12_10.md under the git tag PREREG_TAG.
Target: F = 2F1(1/8, 3/8; 1; 1/9), whose square times 2 pi^3 / sqrt 3 is Omega's first term (eq:Omegahyp); TE-7c identified
F^2 with the mirror-quartic period at a CM point, tau = i sqrt(3/2) (field Q(sqrt -6), discriminant -24), tier N.

Test, for every fundamental discriminant d in D_LIST, with h = h(d), w = number of units, chi_d the Kronecker symbol and
G_d = prod over 1 <= a < |d| with chi_d(a) = +1 of Gamma(a/|d|):
      y(d, m2) = F^(2h) * pi^(m2/2) / G_d^w,   m2 in [-20h, 20h],
is y algebraic of degree <= DEG with integer coefficients <= MAXC (mpmath.findpoly at FIT_DPS digits), and does the
polynomial still vanish at CONFIRM_DPS digits (relative residual < 10^-(CONFIRM_DPS - 50))?

Modes:
  --self-test       machinery on unrelated inputs, and the two controls (positive: 2F1(1/2,1/2;1;1/2), expected at d = -4;
                    negative: 2F1(1/8,3/8;1;1/10), expected nowhere). Allowed before the tag: none touches the target.
  --run --out FILE  the target; refuses (exit 2) unless the tag exists and this file is byte-identical to its copy there.
Exit codes: 0 ran, controls behaved; 1 a control misbehaved (verdicts void); 2 refused; 3 internal error.
Tier N: numerical identification with a digit margin, never a proof. Producer = verifier.
"""
import argparse
import json
import math
import os
import subprocess
import sys

import mpmath as mp

PREREG_TAG = "prereg/te7d-omega-chowla-selberg-2026-12-10"
REL = "k3_astro/te7d/omega_chowla_selberg.py"
D_LIST = [-3, -4, -7, -8, -11, -15, -19, -20, -23, -24]
DEG, MAXC = 8, 10**8
WORK_DPS, FIT_DPS, CONFIRM_DPS = 460, 150, 400
SKIPPED = {"outside_cauchy_bound": 0, "pslq_value_error": 0}


# ---------------------------------------------------------------- arithmetic
def kronecker(d, n):
    """Kronecker symbol (d/n), n > 0."""
    if n == 1:
        return 1
    res = 1
    while n % 2 == 0:
        n //= 2
        if d % 2 == 0:
            return 0
        res *= 1 if d % 8 in (1, 7) else -1
    # Jacobi (d/n), n odd
    a, m, t = d % n, n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if m % 8 in (3, 5):
                t = -t
        a, m = m, a
        if a % 4 == 3 and m % 4 == 3:
            t = -t
        a %= m
    return res * (t if m == 1 else 0)


def class_number(d):
    """Number of reduced primitive positive definite forms (a,b,c), b^2 - 4ac = d."""
    h = 0
    a = 1
    while 3 * a * a <= -d:
        for b in range(-a + 1, a + 1):
            if (b * b - d) % (4 * a):
                continue
            c = (b * b - d) // (4 * a)
            if c < a or math.gcd(math.gcd(a, b), c) != 1:
                continue
            if b < 0 and (a == c):
                continue
            h += 1
        a += 1
    return h


def units(d):
    return 6 if d == -3 else 4 if d == -4 else 2


def G(d):
    n = -d
    return mp.fprod(mp.gamma(mp.mpf(a) / n) for a in range(1, n) if kronecker(d, a) == 1)


# ---------------------------------------------------------------- search
def scan(F, dlist=D_LIST):
    hits = []
    for d in dlist:
        h, w = class_number(d), units(d)
        Gd = G(d)
        base = F ** (2 * h) / Gd ** w
        for m2 in range(-20 * h, 20 * h + 1):
            y = base * mp.pi ** (mp.mpf(m2) / 2)
            # Cauchy bound: a nonzero root of an integer polynomial with coefficients <= MAXC lies in
            # [1/(1+MAXC), 1+MAXC]; outside it y cannot be such a root (and findpoly's PSLQ underflows there).
            if not (mp.mpf(1) / (1 + MAXC) <= abs(y) <= 1 + MAXC):
                SKIPPED["outside_cauchy_bound"] += 1
                continue
            with mp.workdps(FIT_DPS):
                try:
                    poly = mp.findpoly(+y, DEG, maxcoeff=MAXC)
                except ValueError:
                    SKIPPED["pslq_value_error"] += 1
                    continue
            if not poly:
                continue
            with mp.workdps(CONFIRM_DPS + 20):
                val = mp.polyval(poly, y)
                scale = mp.fsum(abs(c) * abs(y) ** (len(poly) - 1 - i) for i, c in enumerate(poly))
                rel = abs(val) / scale
            ok = rel < mp.mpf(10) ** (-(CONFIRM_DPS - 50))
            hits.append({"d": d, "h": h, "w": w, "pi_exponent": f"{m2}/2", "poly_high_to_low": [int(c) for c in poly],
                         "confirmed": bool(ok), "relative_residual": mp.nstr(rel, 5), "y_40": mp.nstr(y, 40)})
    return hits


def hyp2f1(a, b, c, z):
    return mp.hyp2f1(a, b, c, z)


def values():
    q = mp.mpf
    return {"target": hyp2f1(q(1) / 8, q(3) / 8, 1, q(1) / 9),
            "positive_control": hyp2f1(q(1) / 2, q(1) / 2, 1, q(1) / 2),
            "negative_control": hyp2f1(q(1) / 8, q(3) / 8, 1, q(1) / 10)}


def controls():
    mp.mp.dps = WORK_DPS
    v = values()
    pos = scan(v["positive_control"])
    neg = scan(v["negative_control"])
    pos_conf = [x for x in pos if x["confirmed"]]
    neg_conf = [x for x in neg if x["confirmed"]]
    pos_ok = any(x["d"] == -4 for x in pos_conf)  # other fields may also hit (Gamma multiplication formulas); reported
    neg_ok = not neg_conf
    return {"positive_control": {"value_40": mp.nstr(v["positive_control"], 40), "confirmed_hits": pos_conf,
                                 "unconfirmed_hits": len(pos) - len(pos_conf), "behaved": pos_ok},
            "negative_control": {"value_40": mp.nstr(v["negative_control"], 40), "confirmed_hits": neg_conf,
                                 "unconfirmed_hits": len(neg) - len(neg_conf), "behaved": neg_ok}}, pos_ok and neg_ok


# ---------------------------------------------------------------- self-test
def self_test():
    mp.mp.dps = WORK_DPS
    out = {}
    with mp.workdps(FIT_DPS):
        p = mp.findpoly(mp.sqrt(2) + mp.sqrt(3), DEG, maxcoeff=MAXC)
    out["findpoly_sqrt2+sqrt3"] = p
    ok1 = p is not None and [abs(int(c)) for c in p] == [1, 0, 10, 0, 1]
    with mp.workdps(FIT_DPS):
        p2 = mp.findpoly(mp.pi, DEG, maxcoeff=MAXC)
    out["findpoly_pi"] = p2
    ok2 = not p2
    hs = {d: class_number(d) for d in D_LIST}
    out["class_numbers"] = hs
    chis = {d: [kronecker(d, a) for a in range(1, -d)] for d in (-3, -4, -8, -24)}
    out["kronecker_rows"] = chis
    ok3 = all(sum(r) == 0 for r in chis.values())  # an odd character sums to 0 over a period
    c, ok4 = controls()
    out.update(c)
    out["skipped"] = dict(SKIPPED)
    out["all_ok"] = bool(ok1 and ok2 and ok3 and ok4)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
    return 0 if out["all_ok"] else 1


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


def run(out_path):
    tag_commit, blob = guard()
    mp.mp.dps = WORK_DPS
    cert = {"certificate": "K3_ASTRO_TE7D_OMEGA_CS", "prereg_tag": PREREG_TAG, "prereg_commit": tag_commit, "script_blob": blob,
            "work_dps": WORK_DPS, "fit_dps": FIT_DPS, "confirm_dps": CONFIRM_DPS, "degree": DEG, "maxcoeff": MAXC,
            "d_list": D_LIST}
    def dump(step):
        cert["last_step_written"] = step
        json.dump(cert, open(out_path, "w"), ensure_ascii=False, indent=1, default=str)
        print(f"--- {step} written", flush=True)
    c, ok = controls()
    cert["controls"] = c
    cert["controls_ok"] = bool(ok)
    dump("controls")
    F = values()["target"]
    hits = scan(F)
    conf = [x for x in hits if x["confirmed"]]
    cert["target"] = {"F_60": mp.nstr(F, 60), "confirmed_hits": conf, "unconfirmed_hits": len(hits) - len(conf),
                      "verdict": "identifié" if conf else "non identifié",
                      "fields_identified": sorted({x["d"] for x in conf}),
                      "expected_field_declared": -24}
    cert["skipped"] = dict(SKIPPED)
    cert["tier"] = "N (numerical identification with digit margin), producer = verifier"
    dump("final")
    print(json.dumps(cert["target"], ensure_ascii=False, indent=1, default=str))
    return 0 if ok else 1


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
