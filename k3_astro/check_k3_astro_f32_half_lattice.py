#!/usr/bin/env python3
"""
check_k3_astro_f32_half_lattice.py — target no. 5 (₃F₂(½,½,½), X_{2,2,2}): the monodromy tied to the model, exactly.

Input: k3_astro/certificates/K3_ASTRO_F32_HALF_MONODROMY.json (certified-ball recognition, independent/f32_half_monodromy.sage).
Prediction fixed before the run (F32_HALF_AUDIT.md, commit d75c2b8): group Γ0(4)+ (Klemm–Lerche–Mayr hep-th/9506112 table;
DHNT15 arXiv:1312.6434), T = H ⊕ ⟨8⟩ (DHNT15, M4-polarised); model T_4 = U ⊕ ⟨8⟩ (check_k3_astro_orbit_lattice_model.py);
orbit lattice index 1, primitive determinant −8.

Checks (exact): an explicit rational intertwiner from the two generators (loop around 0, loop around 1/64) to τ ↦ τ±1 and a
W4-type (Fricke) involution acting on T_4 (the reflection up to the central −1); the generated group is Γ0(4)+ (words for all
projective generators); the orbit lattice of the cusp vector, carried into T_4 and made primitive, is ALL of T_4 (index 1) and
splits as U ⊕ ⟨8⟩ explicitly.
Cross-check (conjugate model, τ ↦ 2τ): an intertwiner to Γ0(2) acting on T_2 = U ⊕ ⟨4⟩ with an elliptic involution of Γ0(2) also
exists; there the orbit lattice has index 4 and the same primitive form U ⊕ ⟨8⟩.
Negative controls: no intertwiner with the Fricke involutions W2 of level 2 (group Γ0(2)+, lattice U ⊕ ⟨4⟩), nor with the
Fricke involutions W8 of level 8 on T_8 = U ⊕ ⟨16⟩. The level-1 control planned in the prediction (SL2(Z) involutions on
T_1 = U ⊕ ⟨2⟩) is INVALID for this group, because Γ0(4)+ ≅ Γ0(2) ⊂ SL2(Z): it is kept, reported as a deviation, and checked
to be the same conjugate model (elliptic involutions of Γ0(2), same primitive determinant −8). (A "wrong type"
control at level 4 is vacuous: Γ0(4) has no elliptic involution; the count of candidates, 0, is recorded.)
Certificate: k3_astro/certificates/K3_ASTRO_F32_HALF_LATTICE.json (deterministic). Exit 0 iff every expectation holds.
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


def orbit_into_T(R, gens, P, n):
    I3 = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
    f = au.kernel_vec([[R["0"][i][j] - I3[i][j] for j in range(3)] for i in range(3)])
    Lop = au.orbit_lattice(gens, f)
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
    Gim = [[olm.bil(u, v, n) for v in imgT] for u in imgT]
    cont = 0
    for row in Gim:
        for x in row:
            cont = gcd(cont, abs(int(x)))
    prim = [[int(x) // cont for x in row] for row in Gim]
    return imgT, idx, cont, prim


def main():
    cert_in = json.load(open(os.path.join(CERTS, "K3_ASTRO_F32_HALF_MONODROMY.json")))
    assert cert_in["verdict"] == "ALL_EXPECTATIONS_MET"
    R = {k: [[Fr(x) for x in r] for r in v] for k, v in cert_in["R_orbit_basis"].items()}
    gens = [R["0"], R["x1"]]
    out = {"certificate": "K3_ASTRO_F32_HALF_LATTICE", "checker": "k3_astro/check_k3_astro_f32_half_lattice.py",
           "prediction_fixed_before_run": cert_in["prediction_fixed_before_run"]}
    hits = search(R["0"], R["x1"], involutions(4, 4), 4)
    expect(len(hits) >= 1, f"intertwiner to τ ↦ τ±1 and a W4-type (Fricke) involution on T_4 = U ⊕ ⟨8⟩ ({len(hits)} admissible)")
    neg = {"W2_level2": search(R["0"], R["x1"], involutions(2, 2), 2),
           "sl2_level1": search(R["0"], R["x1"], involutions(1, 1), 1),
           "W8_level8": search(R["0"], R["x1"], involutions(8, 8), 8)}
    cand = {"W2_level2": (2, 2), "sl2_level1": (1, 1), "W8_level8": (8, 8)}
    expect(not neg["W2_level2"], "negative control (wrong level): no intertwiner with level-2 Fricke involutions (Γ0(2)+, U ⊕ ⟨4⟩)")
    # Planned as a negative control in the prediction (commit d75c2b8), but INVALID for this group: Γ0(4)+ is conjugate to
    # Γ0(2) ⊂ SL2(Z), so level-1 intertwiners exist; they all use elliptic involutions of Γ0(2) (lower-left entry ±2). Recorded
    # as a deviation and as a third view of the same lattice, not deleted.
    lvl1 = {"intertwiners": len(neg["sl2_level1"])}
    if neg["sl2_level1"]:
        es = sorted({tuple(map(tuple, x["e"])) for x in neg["sl2_level1"]})
        h1 = sorted(neg["sl2_level1"], key=lambda x: (sum(abs(v) for row in x["e"] for v in row), -x["s"]))[0]
        _, idx1, cont1, prim1 = orbit_into_T(R, gens, h1["P"], 1)
        lvl1.update({"all_lower_left_entries_pm2": all(abs(e[1][0]) == 2 for e in es), "e": [list(r) for r in h1["e"]],
                     "index_in_T1": idx1, "content": cont1, "det_primitive": olm.det3(prim1)})
    expect(lvl1["intertwiners"] > 0 and lvl1.get("all_lower_left_entries_pm2") and lvl1.get("det_primitive") == -8,
           f"DEVIATION from the prediction: the planned level-1 negative control is invalid (Γ0(4)+ ≅ Γ0(2) ⊂ SL2(Z)); every level-1 "
           f"intertwiner uses an elliptic involution of Γ0(2), and gives the same primitive det −8 ({lvl1})")
    expect(not neg["W8_level8"], "negative control (wrong level): no intertwiner with level-8 Fricke involutions on T_8 = U ⊕ ⟨16⟩")
    vac = sum(1 for e in involutions(4, 1) if olm.is_integral(olm.form_action(e, 4)))
    expect(vac == 0, "a wrong-type control at level 4 is vacuous: Γ0(4) has no elliptic involution (0 candidates)")
    if not hits:
        print("verdict: FAILED"); return 1
    h = sorted(hits, key=lambda x: (sum(abs(v) for row in x["e"] for v in row), -x["s"]))[0]
    P = h["P"]
    gens0, _ = olm.gamma0_generators(4)
    targets, seen = {}, set()
    for nm, g in [(f"g{j}", g) for j, g in enumerate(gens0)] + [("W4", olm.atkin_lehner(4, 4))]:
        if lk.normalise(g) not in seen:
            seen.add(lk.normalise(g)); targets[nm] = g
    letters = {"T": ((1, h["s"]), (0, 1)), "t": ((1, -h["s"]), (0, 1)), "a": h["e"]}
    found, missing = {}, sorted(targets)
    for bound in (40, 80, 160, 320):
        f2, missing = lk.words_for({k: targets[k] for k in missing}, letters, bound=bound, max_states=600000)
        found.update(f2)
        if not missing:
            break
    expect(not missing, f"the generated group is Γ0(4)+ (words for all {len(targets)} projective generators)")
    imgT, idx, cont, prim = orbit_into_T(R, gens, P, 4)
    full = [[Fr(1), 0, 0], [0, Fr(1), 0], [0, 0, Fr(1)]]
    expect(idx == 1 and cont == 1 and au.same_lattice(imgT, full), "the orbit lattice is ALL of T_4 = U ⊕ ⟨8⟩ (index 1, content 1)")
    G8 = [[olm.bil(u, v, 4) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    perm = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    Gp = mm(mm(lk.transpose(perm), G8), perm)
    sp = olm.split_U([[int(x) for x in r] for r in Gp])
    expect(sp is not None and sp["d"] == 8, "explicit unimodular splitting U ⊕ ⟨8⟩ with the cusp vector Y² as isotropic vector")
    expect(cert_in["orbit_lattice_det"] == "-8", f"primitive determinant −8 on the operator side (certificate: {cert_in['orbit_lattice_det']})")
    # cross-check in the conjugate model: Γ0(2) on T_2 with an elliptic involution
    hits2 = search(R["0"], R["x1"], involutions(2, 1), 2)
    xc = {"intertwiners": len(hits2)}
    if hits2:
        h2 = sorted(hits2, key=lambda x: (sum(abs(v) for row in x["e"] for v in row), -x["s"]))[0]
        imgT2, idx2, cont2, prim2 = orbit_into_T(R, gens, h2["P"], 2)
        xc.update({"e": [list(r) for r in h2["e"]], "index_in_T2": idx2, "content": cont2, "det_primitive": olm.det3(prim2)})
    expect(bool(hits2) and xc.get("index_in_T2") == 4 and xc.get("det_primitive") == -8,
           f"cross-check (τ ↦ 2τ): Γ0(2) with an elliptic involution on T_2 = U ⊕ ⟨4⟩ also fits, index 4, primitive det −8 ({xc})")
    out.update({"link": {"s": h["s"], "e": [list(r) for r in h["e"]], "sign": h["sign"],
                         "P": [[str(x) for x in r] for r in P], "admissible": len(hits)},
                "negative_controls": {k: {"candidates_integral": sum(1 for e in involutions(*cand[k]) if olm.is_integral(olm.form_action(e, cand[k][0]))),
                                          "intertwiners": len(v)} for k, v in neg.items() if k != "sl2_level1"},
                "deviation_level1_control_invalid": lvl1,
                "wrong_type_level4_candidates": vac, "conjugate_model_level2": xc,
                "group_words": found, "orbit_lattice_in_T": [[str(x) for x in v] for v in imgT],
                "index_in_T": idx, "content": cont, "splitting": sp,
                "reading": "prediction confirmed: the monodromy group is Γ0(4)+ and the orbit lattice is T_4 = U ⊕ ⟨8⟩ itself "
                           "(Fricke group, index 1), in the binary-form model; T = H ⊕ ⟨8⟩ itself is DHNT15's statement (Tier L); "
                           "in the conjugate model Γ0(2) on U ⊕ ⟨4⟩ the same lattice appears with index 4"})
    out["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", out["verdict"])
    if "--no-write" not in sys.argv:
        with open(os.path.join(CERTS, "K3_ASTRO_F32_HALF_LATTICE.json"), "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True, default=str); fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
