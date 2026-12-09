#!/usr/bin/env python3
"""
check_k3_astro_integrality.py — K3-Astro, a quantity that DIFFERS between template instances.

W == 0 holds on the whole Stream 1 template, so it selects nothing (E-004). Integrality of the holomorphic
solutions does vary across the template: Stream 1 proves that the s7 partner series is integral and that the
s10 and s18 partner series are not (Agora/Sequences/PartnerIntegrality.lean: s10_partner_two_not_integral,
s18_partner_two_not_integral). This script applies the same two sequences to the three K3-Astro instances
found by check_k3_astro_symsquare.py.

RULE, fixed before the run (no pre-registration tag exists; see docs/PIVOT_K3_ASTRO_2026-12.md):
  * the variable is the TEMPLATE variable of each instance (for K3 no. 1: w = z/2 after the gauge
    y = z^(1/2) F; for the banana: z = 1/t after y = z F; for Apéry: z itself);
  * u_0 = 1 for the order-3 series (Cooper recurrence, refs/cooper_sequences.md), a_0 = 1 for the order-2
    partner series (the recurrence of PartnerIntegrality.lean `partnerPair`, transcribed and re-derived
    below from the partner operator of PartnerOperators.lean);
  * report PASS(N) with N stated, or the first non-integral index. No expected value is fixed in advance
    for the three K3-Astro instances. Integrality depends on the normalisation (z -> mu z changes it), so
    it is a property of the instance in this variable, not an intrinsic invariant of the surface; the
    printed-variable reading is reported beside it for K3 no. 1.

Also: the order-3 series of (17,5,1,0) and (10,4,64,0) are compared term by term with the closed forms printed
in Gorodetsky arXiv:2102.11839 v2, p. 2 table, entries "(γ) Apéry numbers" sum C(n,k)^2 C(n+k,k)^2 and
"(α) Domb numbers" sum C(n,k)^2 C(2k,k) C(2n-2k,n-k) — i.e. template membership of these two is classical.

Controls: s7 partner PASS(N) and s10, s18 partners non-integral at n = 2 (agreeing with the Lean theorems);
s7, s10, s18 order-3 series PASS(N); a deliberately wrong partner recurrence (b/2 replaced by b) is refused by
the cross-check with the operator.

Exact arithmetic (fractions.Fraction); deterministic; writes k3_astro/certificates/K3_ASTRO_INTEGRALITY.json
unless --no-write; exit 0 iff every expectation holds.

Generated-by: Claude Opus 5.5 | Verified-by: controls in this file | Reviewed-by: T0 N
"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "certificates", "K3_ASTRO_INTEGRALITY.json")
N = 60
FAILS = []


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


def cooper_u(p, n_max):
    """(n+1)^3 u_{n+1} = (2n+1)(a n^2 + a n + b) u_n - n (c n^2 + d) u_{n-1}, u_{-1} = 0, u_0 = 1."""
    a, b, c, d = map(Fr, p)
    u = [Fr(1)]
    prev = Fr(0)
    for n in range(n_max):
        nxt = ((2 * n + 1) * (a * n * n + a * n + b) * u[n] - n * (c * n * n + d) * prev) / Fr(n + 1) ** 3
        prev = u[n]
        u.append(nxt)
    return u


def partner_a(p, n_max, wrong=False):
    """PartnerIntegrality.lean partnerPair: a_0 = 1, a_1 = b/2,
    (k+2)^2 a_{k+2} = a_{k+1} (2a(k+1)^2 + a(k+1) + b/2) - a_k (c k^2 + c k + (c+d)/4)."""
    a, b, c, d = map(Fr, p)
    hb = b if wrong else b / 2
    s = [Fr(1), hb]
    for k in range(n_max - 1):
        s.append((s[k + 1] * (2 * a * (k + 1) ** 2 + a * (k + 1) + hb)
                  - s[k] * (c * k * k + c * k + (c + d) / 4)) / Fr(k + 2) ** 2)
    return s[: n_max + 1]


def apply_partner_operator(p, s):
    """Residual of (P2 θ² + P1 θ + P0) Σ s_n z^n with P2 = 1-2az+cz², P1 = -az+cz², P0 = -(b/2)z + ((c+d)/4)z²
    (PartnerOperators.lean partnerP2/P1/P0), coefficient by coefficient; all zero iff s solves the operator."""
    a, b, c, d = map(Fr, p)
    res = []
    for n in range(len(s)):
        r = Fr(n * n) * s[n]
        if n >= 1:
            m = n - 1
            r += (-2 * a * m * m - a * m - b / 2) * s[m]
        if n >= 2:
            m = n - 2
            r += (c * m * m + c * m + (c + d) / 4) * s[m]
        res.append(r)
    return res


def apply_cooper_operator(p, u):
    """Residual of θ³ - z(2θ+1)(aθ²+aθ+b) + z²(c(θ+1)³+d(θ+1)) on Σ u_n z^n."""
    a, b, c, d = map(Fr, p)
    res = []
    for n in range(len(u)):
        r = Fr(n) ** 3 * u[n]
        if n >= 1:
            m = n - 1
            r -= (2 * m + 1) * (a * m * m + a * m + b) * u[m]
        if n >= 2:
            m = n - 2
            r += (c * (m + 1) ** 3 + d * (m + 1)) * u[m]
        res.append(r)
    return res


def integrality(seq):
    bad = next((i for i, v in enumerate(seq) if v.denominator != 1), None)
    return {"verdict": f"PASS({len(seq) - 1})" if bad is None else "NOT_INTEGRAL",
            "order_checked": len(seq) - 1, "first_nonintegral_index": bad,
            "value_there": None if bad is None else str(seq[bad]),
            "first_terms": [str(v) for v in seq[:6]]}


INSTANCES = {
    "K3_no1_4PM": {"params": (2, 1, 4, 0), "variable": "w = z/2, after y = z^(1/2) F (z = x^2, KNSP eq. (8))"},
    "K3_no2_Apery": {"params": (17, 5, 1, 0), "variable": "z = x^2 (KNSP eq. (14))"},
    "K3_banana_U+<12>": {"params": (10, 4, 64, 0), "variable": "z = 1/t, after y = z F (BKV eq. (2.2.2))"},
}
CONTROLS = {"s7": (13, 4, -27, 3), "s10": (6, 2, -64, 4), "s18": (14, 6, 192, -12)}


def main():
    write = "--no-write" not in sys.argv
    cert = {"certificate": "K3_ASTRO_INTEGRALITY", "checker": "k3_astro/check_k3_astro_integrality.py",
            "N": N, "rule": "template variable; u_0 = 1 (order 3), a_0 = 1 (order-2 partner); PASS(N) or first "
                            "non-integral index; integrality is normalisation-dependent, not intrinsic",
            "tier": "exact arithmetic, producer = verifier; finite order only"}

    print("== recurrences checked against the operators they come from")
    for name, p in list(CONTROLS.items()) + [(k, v["params"]) for k, v in INSTANCES.items()]:
        expect(all(r == 0 for r in apply_cooper_operator(p, cooper_u(p, N))), f"{name}: order-3 series solves the template operator")
        expect(all(r == 0 for r in apply_partner_operator(p, partner_a(p, N))), f"{name}: partner series solves the partner operator")
    expect(any(r != 0 for r in apply_partner_operator((13, 4, -27, 3), partner_a((13, 4, -27, 3), N, wrong=True))),
           "negative: a mistyped partner recurrence (b instead of b/2) does not solve the operator")

    print("== Stream 1 controls (must agree with PartnerIntegrality.lean)")
    ctl = {}
    for name, p in CONTROLS.items():
        ctl[name] = {"params": list(p), "order3": integrality(cooper_u(p, N)), "partner": integrality(partner_a(p, N))}
        expect(ctl[name]["order3"]["first_nonintegral_index"] is None, f"{name}: order-3 series integral, PASS({N})")
    expect(ctl["s7"]["partner"]["first_nonintegral_index"] is None, f"s7 partner integral, PASS({N})")
    expect(ctl["s10"]["partner"]["first_nonintegral_index"] == 2, "s10 partner non-integral at n = 2 (= s10_partner_two_not_integral)")
    expect(ctl["s18"]["partner"]["first_nonintegral_index"] == 2, "s18 partner non-integral at n = 2 (= s18_partner_two_not_integral)")
    cert["stream1_controls"] = ctl

    print("== the three K3-Astro instances (recorded, no expected value)")
    res = {}
    for name, spec in INSTANCES.items():
        p = spec["params"]
        res[name] = {"params": list(p), "variable": spec["variable"],
                     "order3": integrality(cooper_u(p, N)), "partner": integrality(partner_a(p, N))}
        for k in ("order3", "partner"):
            r = res[name][k]
            print(f"      {name} {k}: {r['verdict']}"
                  + ("" if r["first_nonintegral_index"] is None else f" (first non-integral n = {r['first_nonintegral_index']}, value {r['value_there']})"))
    # K3 no. 1 in the printed variable z = 2w (after the gauge): coefficients scale by 2^-n
    u1 = cooper_u((2, 1, 4, 0), N)
    a1 = partner_a((2, 1, 4, 0), N)
    res["K3_no1_4PM"]["printed_variable_z"] = {
        "order3": integrality([v / Fr(2) ** n for n, v in enumerate(u1)]),
        "partner": integrality([v / Fr(2) ** n for n, v in enumerate(a1)])}
    cert["instances"] = res

    print("== classical identification (Gorodetsky 2102.11839 v2, p. 2 table)")
    apery = [sum(comb(n, k) ** 2 * comb(n + k, k) ** 2 for k in range(n + 1)) for n in range(N + 1)]
    domb = [sum(comb(n, k) ** 2 * comb(2 * k, k) * comb(2 * n - 2 * k, n - k) for k in range(n + 1)) for n in range(N + 1)]
    expect(cooper_u((17, 5, 1, 0), N) == [Fr(v) for v in apery], f"(17,5,1,0) series = (γ) Apéry numbers, PASS({N})")
    expect(cooper_u((10, 4, 64, 0), N) == [Fr(v) for v in domb], f"(10,4,64,0) series = (α) Domb numbers, PASS({N})")
    cert["classical"] = {"(17,5,1,0)": "Gorodetsky p. 2 (γ) Apéry numbers; agrees term by term to N",
                         "(10,4,64,0)": "Gorodetsky p. 2 (α) Domb numbers; agrees term by term to N",
                         "(2,1,4,0)": "not in Gorodetsky's p. 2 sporadic table (c = a^2: degenerate case)"}

    print("== POST HOC (added after seeing the results above): smallest rescaling making the series integral")
    MUS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]
    post = {}
    for name, p in list(CONTROLS.items()) + [(k, v["params"]) for k, v in INSTANCES.items()]:
        post[name] = {}
        for kind, seq in (("order3", cooper_u(p, N)), ("partner", partner_a(p, N))):
            mu = next((m for m in MUS if all((v * Fr(m) ** n).denominator == 1 for n, v in enumerate(seq))), None)
            post[name][kind] = mu
            print(f"      {name} {kind}: smallest mu in {MUS} with mu^n * coefficient integral to N: {mu}")
    expect(post["s10"]["partner"] == 2 and post["s18"]["partner"] == 2 and post["s10"]["order3"] == 1,
           "post hoc: least rescaling 1 (s7), 2 (s10), 2 (s18) for the partner — reproduces K3_CRITERIA.md C3 "
           "note (AM-2, D8': reported as an attribute, never a gate; PASS(160) there)")
    cert["post_hoc_rescaling"] = {
        "_what": ("Added AFTER the main results were seen. mu^n * coefficient for the smallest mu in the list "
                  "giving integrality to order N (finite evidence, PASS(N), not a proof). mu = 1 means integral "
                  "as normalised. Partner integrality is normalisation-dependent; this reproduces the K3-DarkMatter "
                  "K3_CRITERIA.md C3 note (AM-2, D8'), where the constant is an attribute, never a gate. "
                  "No ranking is drawn. Pre-existing prose nit, not edited: PartnerOperators.lean docstring of "
                  "s18_P2 ('s7 is the ONLY one ... integral') omits the normalisation."),
        "mu_list": MUS, "values": post}

    cert["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", cert["verdict"])
    if write:
        os.makedirs(os.path.dirname(CERT), exist_ok=True)
        with open(CERT, "w") as fh:
            json.dump(cert, fh, indent=2, sort_keys=True, ensure_ascii=False)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
