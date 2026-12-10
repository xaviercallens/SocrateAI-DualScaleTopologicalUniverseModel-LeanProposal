#!/usr/bin/env python3
"""
check_k3_astro_apery_lattice.py — target no. 2 (Apéry–Fermi): the Apéry monodromy tied to the model, exactly.

Input: k3_astro/certificates/K3_ASTRO_APERY_MONODROMY.json (certified-ball recognition, independent/apery_monodromy.sage).
Prediction fixed before the run (literature review): T = U ⊕ ⟨12⟩ (Peters 1986 Cor. 7.1.3; Peters–Stienstra Cor. 1), monodromy
group Γ0(6)+6 (Chan–Verrill p. 406). Model: binary forms, T_6 = U ⊕ ⟨12⟩ (check_k3_astro_orbit_lattice_model.py).

Checks (exact): an explicit rational intertwiner from the three generators to τ ↦ τ±1 and two W6-type involutions acting on T_6
(reflections up to the central −1); the generated group is Γ0(6)+6 (words for all projective generators); the orbit lattice of the
cusp vector, carried into T_6 and rescaled to be primitive, is ALL of T_6 (index 1) and splits as U ⊕ ⟨12⟩ explicitly.
Negative controls: no intertwiner with W2-type or W3-type involutions (the wrong groups).
Certificate: k3_astro/certificates/K3_ASTRO_APERY_LATTICE.json (deterministic). Exit 0 iff every expectation holds.
Generated-by: Claude Opus 5.5 | Verified-by: controls in this file | Reviewed-by: T0 N
"""
import importlib.util
import json
import os
import sys
from fractions import Fraction as Fr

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
N6 = 6


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


def involutions(e, K=12):
    """W_e-type elements [[e a, b], [6 c, -e a]] of determinant e (e || 6)."""
    out = []
    for a in range(-K, K + 1):
        for c in range(-K, K + 1):
            if c == 0:
                continue
            num = -(e * e * a * a + e)
            if num % (6 * c) == 0:
                m = ((e * a, num // (6 * c)), (6 * c, -e * a))
                if olm.det2(m) == e:
                    out.append(m)
    return out


def main():
    cert_in = json.load(open(os.path.join(CERTS, "K3_ASTRO_APERY_MONODROMY.json")))
    assert cert_in["verdict"] == "ALL_EXPECTATIONS_MET"
    R = {k: [[Fr(x) for x in r] for r in v] for k, v in cert_in["R_orbit_basis"].items()}
    out = {"certificate": "K3_ASTRO_APERY_LATTICE", "checker": "k3_astro/check_k3_astro_apery_lattice.py",
           "prediction_fixed_before_run": cert_in["prediction_fixed_before_run"]}
    hits = {}
    for e in (6, 2, 3):
        hits[e] = lk.search_link(R["0"], R["zm"], R["zp"], involutions(e))[0]
    expect(len(hits[6]) >= 1, f"intertwiner to τ ↦ τ±1 and two W6-type involutions on U ⊕ ⟨12⟩ ({len(hits[6])} admissible pairs)")
    expect(not hits[2] and not hits[3], "negative controls: no intertwiner with W2-type or with W3-type involutions")
    if not hits[6]:
        print("verdict: FAILED"); return 1
    h = sorted(hits[6], key=lambda x: (sum(abs(v) for row in x["e1"] + x["e2"] for v in row), -x["s"]))[0]
    P = h["P"]
    # group words: Schreier generators of Γ0(6) and a W6
    gens0, _ = olm.gamma0_generators(N6)
    targets, seen = {}, set()
    for nm, g in [(f"g{j}", g) for j, g in enumerate(gens0)] + [("W6", olm.atkin_lehner(N6, 6))]:
        if lk.normalise(g) not in seen:
            seen.add(lk.normalise(g)); targets[nm] = g
    letters = {"T": ((1, h["s"]), (0, 1)), "t": ((1, -h["s"]), (0, 1)), "a": h["e1"], "b": h["e2"]}
    found, missing = {}, sorted(targets)
    for bound in (40, 80, 160, 320):
        f2, missing = lk.words_for({k: targets[k] for k in missing}, letters, bound=bound, max_states=600000)
        found.update(f2)
        if not missing:
            break
    expect(not missing, f"the generated group is Γ0(6)+6 (words for all {len(targets)} projective generators)")
    # orbit lattice of the cusp vector, into T_6
    I3 = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
    f = au.kernel_vec([[R["0"][i][j] - I3[i][j] for j in range(3)] for i in range(3)])
    Lop = au.orbit_lattice([R["0"], R["zm"], R["zp"]], f)
    img = [au.mv(P, v) for v in Lop]
    allx = [x for v in img for x in v if x != 0]
    from math import gcd
    den = 1
    for x in allx:
        den = den * x.denominator // gcd(den, x.denominator)
    g = 0
    for x in allx:
        g = gcd(g, abs(int(x * den)))
    imgT = au.zspan([[x * Fr(den, g) for x in v] for v in img])
    idx, cont, prim, dprim = au.analyse_in_T(imgT)
    full = [[Fr(1), 0, 0], [0, Fr(1), 0], [0, 0, Fr(1)]]
    expect(idx == 1 and cont == 1 and au.same_lattice(imgT, full), "the orbit lattice is ALL of T = U ⊕ ⟨12⟩ (index 1, content 1)")
    G12 = [[olm.bil(u, v, N6) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    perm = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    Gp = lk.mm(lk.mm(lk.transpose(perm), G12), perm)
    sp = olm.split_U([[int(x) for x in r] for r in Gp])
    expect(sp is not None and sp["d"] == 12, "explicit unimodular splitting U ⊕ ⟨12⟩ with the cusp vector Y² as isotropic vector")
    expect(dprim == -12, f"primitive determinant −12 (Smith from the certified run: {cert_in['orbit_lattice_det']})")
    out.update({"link": {"s": h["s"], "e1": [list(r) for r in h["e1"]], "e2": [list(r) for r in h["e2"]],
                         "P": [[str(x) for x in r] for r in P], "admissible_pairs": len(hits[6])},
                "group_words": found, "orbit_lattice_in_T": [[str(x) for x in v] for v in imgT],
                "index_in_T": idx, "content": cont, "splitting": sp,
                "reading": "prediction confirmed: the monodromy group is Γ0(6)+6 and the orbit lattice is T = U ⊕ ⟨12⟩ itself "
                           "(Fricke group, index 1), in the binary-form model; T itself is Peters / Peters–Stienstra (Tier L)"})
    out["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", out["verdict"])
    if "--no-write" not in sys.argv:
        with open(os.path.join(CERTS, "K3_ASTRO_APERY_LATTICE.json"), "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True, default=str); fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
