#!/usr/bin/env python3
"""
check_k3_astro_quartic_lattice.py — target no. 4 (quartic mirror): the monodromy tied to the model, exactly.

Input: k3_astro/certificates/K3_ASTRO_QUARTIC_MONODROMY.json (certified-ball recognition, independent/quartic_monodromy.sage).
Prediction fixed before the run (QUARTIC_MIRROR_AUDIT.md, commit e11cc64): group Γ0(2)+ (Klemm–Lerche–Mayr hep-th/9506112 table;
Smith arXiv:0705.3658), T = U ⊕ ⟨4⟩ (Smith, Prop. 78912isom); model T_2 = U ⊕ ⟨4⟩ (check_k3_astro_orbit_lattice_model.py).

Checks (exact): an explicit rational intertwiner from the two generators (loop around 0, loop around 1/256) to τ ↦ τ±1 and a
W2-type involution acting on T_2 (the reflection up to the central −1); the generated group is Γ0(2)+ (words for all projective
generators); the orbit lattice of the cusp vector, carried into T_2 and rescaled to be primitive, is ALL of T_2 (index 1) and
splits as U ⊕ ⟨4⟩ explicitly.
Negative controls: no intertwiner with the det-1 elliptic involutions of Γ0(2) (wrong type: the group would be Γ0(2)), nor with
the involutions of SL2(Z) acting on T_1 = U ⊕ ⟨2⟩ (wrong level).
Certificate: k3_astro/certificates/K3_ASTRO_QUARTIC_LATTICE.json (deterministic). Exit 0 iff every expectation holds.
Generated-by: Claude Opus 5.5 | Verified-by: controls in this file | Reviewed-by: T0 N
"""
import importlib.util
import json
import os
import sys
from fractions import Fraction as Fr
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(HERE, "certificates")
FAILS = []


def load(name, f):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, f))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


olm = load("olm", "check_k3_astro_orbit_lattice_model.py")
lk = load("lk", "check_k3_astro_banana_link.py")
au = load("au", "check_k3_astro_banana_audit.py")
mm, tr = lk.mm, lk.tr


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


def involutions(n, e, K=12):
    """Elements [[e a, b], [n c, -e a]] of determinant e (trace 0): W_e-type for e || n, elliptic of order 2 if e = 1."""
    out = []
    for a in range(-K, K + 1):
        for c in range(-K, K + 1):
            if c == 0:
                continue
            num = -(e * e * a * a + e)
            if num % (n * c) == 0:
                m = ((e * a, num // (n * c)), (n * c, -e * a))
                if olm.det2(m) == e:
                    out.append(m)
    return out


def search(R0, R1, invs, n):
    """Intertwiners P with P R0 = M(T^s) P and P R1 = sign * M(e) P on T_n (sign read from determinants)."""
    d1 = olm.det3(R1)
    hits = []
    for s in (1, -1):
        M0 = [[Fr(v) for v in row] for row in olm.form_action(((1, s), (0, 1)), n)]
        for e in invs:
            Me0 = olm.form_action(e, n)
            if not olm.is_integral(Me0):
                continue
            sg = d1 * olm.det3([[Fr(v) for v in row] for row in Me0])
            Me = [[sg * Fr(v) for v in row] for row in Me0]
            if tr(mm(M0, Me)) != tr(mm(R0, R1)) or tr(Me) != tr(R1):
                continue
            Ps = lk.intertwiners([R0, R1], [M0, Me])
            if len(Ps) == 1 and olm.det3(Ps[0]) != 0:
                hits.append({"s": s, "e": e, "P": Ps[0], "sign": sg})
    return hits


def smith_klm_link(N=16):
    """Smith arXiv:0705.3658 K3_Surf_JPDSmith.tex l. 2229 prints, for X_36 ≅ F_λ/C4², the operator
    (λ⁴−1)D³ + 6λ³D² + 7λ²D + λ (D = d/dλ). Check: g = λ⁻¹ Σ_{n<N} (4n)!/n!⁴ (256 λ⁴)⁻ⁿ, the KLM holomorphic period at
    x = 1/(256 λ⁴) with gauge λ⁻¹, is annihilated up to the truncation term alone (exact rational arithmetic). PASS(N)."""
    import sympy as sp
    lam = sp.symbols("lam")
    g = lam ** -1 * sum(sp.factorial(4 * n) / sp.factorial(n) ** 4 * sp.Rational(1, 256) ** n * lam ** (-4 * n) for n in range(N))
    Lg = sp.expand((lam ** 4 - 1) * sp.diff(g, lam, 3) + 6 * lam ** 3 * sp.diff(g, lam, 2) + 7 * lam ** 2 * sp.diff(g, lam) + lam * g)
    terms = sp.Poly(sp.expand(Lg * lam ** (4 * N + 10)), lam).terms()
    powers = sorted(m[0] - (4 * N + 10) for m, c in terms)
    return powers


def main():
    cert_in = json.load(open(os.path.join(CERTS, "K3_ASTRO_QUARTIC_MONODROMY.json")))
    assert cert_in["verdict"] == "ALL_EXPECTATIONS_MET"
    R = {k: [[Fr(x) for x in r] for r in v] for k, v in cert_in["R_orbit_basis"].items()}
    out = {"certificate": "K3_ASTRO_QUARTIC_LATTICE", "checker": "k3_astro/check_k3_astro_quartic_lattice.py",
           "prediction_fixed_before_run": cert_in["prediction_fixed_before_run"]}
    pw = smith_klm_link(16)
    expect(pw == [-4 * 16], f"Smith's operator (λ) and KLM's (x = 1/(256 λ⁴), gauge λ⁻¹): only the truncation term λ^{pw} remains, PASS(16)")
    hits = search(R["0"], R["x1"], involutions(2, 2), 2)
    expect(len(hits) >= 1, f"intertwiner to τ ↦ τ±1 and a W2-type involution on U ⊕ ⟨4⟩ ({len(hits)} admissible)")
    neg_type = search(R["0"], R["x1"], involutions(2, 1), 2)
    neg_level = search(R["0"], R["x1"], involutions(1, 1), 1)
    expect(not neg_type, "negative control (wrong type): no intertwiner with the det-1 elliptic involutions of Γ0(2)")
    expect(not neg_level, "negative control (wrong level): no intertwiner with SL2(Z) involutions on T_1 = U ⊕ ⟨2⟩")
    if not hits:
        print("verdict: FAILED"); return 1
    h = sorted(hits, key=lambda x: (sum(abs(v) for row in x["e"] for v in row), -x["s"]))[0]
    P = h["P"]
    gens0, _ = olm.gamma0_generators(2)
    targets, seen = {}, set()
    for nm, g in [(f"g{j}", g) for j, g in enumerate(gens0)] + [("W2", olm.atkin_lehner(2, 2))]:
        if lk.normalise(g) not in seen:
            seen.add(lk.normalise(g)); targets[nm] = g
    letters = {"T": ((1, h["s"]), (0, 1)), "t": ((1, -h["s"]), (0, 1)), "a": h["e"]}
    found, missing = {}, sorted(targets)
    for bound in (40, 80, 160, 320):
        f2, missing = lk.words_for({k: targets[k] for k in missing}, letters, bound=bound, max_states=600000)
        found.update(f2)
        if not missing:
            break
    expect(not missing, f"the generated group is Γ0(2)+ (words for all {len(targets)} projective generators)")
    # orbit lattice of the cusp vector, into T_2
    I3 = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
    f = au.kernel_vec([[R["0"][i][j] - I3[i][j] for j in range(3)] for i in range(3)])
    Lop = au.orbit_lattice([R["0"], R["x1"]], f)
    img = [au.mv(P, v) for v in Lop]
    allx = [x for v in img for x in v if x != 0]
    den = 1
    for x in allx:
        den = den * x.denominator // gcd(den, x.denominator)
    g = 0
    for x in allx:
        g = gcd(g, abs(int(x * den)))
    imgT = au.zspan([[x * Fr(den, g) for x in v] for v in img])
    B = [[imgT[j][i] for j in range(3)] for i in range(3)]
    idx = abs(olm.det3(B))
    full = [[Fr(1), 0, 0], [0, Fr(1), 0], [0, 0, Fr(1)]]
    Gim = [[olm.bil(u, v, 2) for v in imgT] for u in imgT]
    cont = 0
    for row in Gim:
        for x in row:
            cont = gcd(cont, abs(int(x)))
    expect(idx == 1 and cont == 1 and au.same_lattice(imgT, full), "the orbit lattice is ALL of T = U ⊕ ⟨4⟩ (index 1, content 1)")
    G4 = [[olm.bil(u, v, 2) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    perm = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    Gp = mm(mm(lk.transpose(perm), G4), perm)
    sp = olm.split_U([[int(x) for x in r] for r in Gp])
    expect(sp is not None and sp["d"] == 4, "explicit unimodular splitting U ⊕ ⟨4⟩ with the cusp vector Y² as isotropic vector")
    expect(cert_in["orbit_lattice_det"] == "-4", f"primitive determinant −4 on the operator side (certificate: {cert_in['orbit_lattice_det']})")
    out.update({"link": {"s": h["s"], "e": [list(r) for r in h["e"]], "sign": h["sign"],
                         "P": [[str(x) for x in r] for r in P], "admissible": len(hits)},
                "negative_controls": {"det1_elliptic_level2": {"candidates_integral": sum(1 for e in involutions(2, 1) if olm.is_integral(olm.form_action(e, 2))), "intertwiners": len(neg_type)},
                                      "sl2_involutions_level1": {"candidates_integral": sum(1 for e in involutions(1, 1) if olm.is_integral(olm.form_action(e, 1))), "intertwiners": len(neg_level)}},
                "smith_klm_operator_link": "x = 1/(256 λ⁴), gauge λ⁻¹, PASS(16) (Smith tex l. 2229)",
                "group_words": found, "orbit_lattice_in_T": [[str(x) for x in v] for v in imgT],
                "index_in_T": idx, "content": cont, "splitting": sp,
                "reading": "prediction confirmed: the monodromy group is Γ0(2)+ and the orbit lattice is T = U ⊕ ⟨4⟩ itself "
                           "(Fricke group, index 1), in the binary-form model; T itself is Smith's statement (Tier L)"})
    out["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", out["verdict"])
    if "--no-write" not in sys.argv:
        with open(os.path.join(CERTS, "K3_ASTRO_QUARTIC_LATTICE.json"), "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True, default=str); fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
