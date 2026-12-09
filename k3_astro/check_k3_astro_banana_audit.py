#!/usr/bin/env python3
"""
check_k3_astro_banana_audit.py — piste A (2026-12-09): the banana lattice audit, from TWO independent monodromy computations.

Inputs (exact rationals; no numerics here):
  path 1  K3_ASTRO_LATTICE.json, block sym2_generators_flag_coordinates: N0 (loop around z = 0, i.e. t = oo), N(1/16), N(1/4),
          from K3-DarkMatter's U1 pipeline on the ORDER-2 partner, symmetric-squared (check_k3_astro_lattice.py);
  path 2  K3_ASTRO_BANANA_SECOND_PATH.json: R0 (loop around t = 0, i.e. z = oo), R4, R16, from certified ball
          transition matrices of the ORDER-3 operator itself (k3_astro/independent/banana_second_path.sage).
  model   check_k3_astro_orbit_lattice_model.py: T = U + <12> as binary forms, Gamma_0(6)^+ acting.

For each path: an explicit rational intertwiner P to the model (P N P^-1 = model action, up to the central sign of the
reflections), the group generated (= Gamma_0(6)+3, by explicit words for a generating set), and, for EACH of the two MUM
points (cusps), the Z-lattice spanned by the orbit of the cusp-fixed vector, carried into T by P and compared with T:
index, content (gcd of the restricted form), primitive form. Group comparisons: Gamma_1(6)^{+3} (BKV) and Gamma_0(6)^+.

Exit 0 iff every expectation holds. Certificate: k3_astro/certificates/K3_ASTRO_BANANA_AUDIT.json (deterministic).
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
OUT = os.path.join(CERTS, "K3_ASTRO_BANANA_AUDIT.json")
FAILS = []


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


olm = load("olm", "check_k3_astro_orbit_lattice_model.py")
lk = load("lk", "check_k3_astro_banana_link.py")
N6 = 6
I3 = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


def F(M):
    return [[Fr(v) for v in row] for row in M]


mm, tp = lk.mm, lk.transpose


def inv(M):
    return olm.mat_inv3(M)


def mv(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


def kernel_vec(M):
    k = lk.nullspace(M, 3)
    assert len(k) == 1
    return k[0]


def zspan(vecs):
    """Z-span of rational 3-vectors, as a reduced HNF basis (rational)."""
    d = 1
    for v in vecs:
        for x in v:
            d = d * Fr(x).denominator // gcd(d, Fr(x).denominator)
    basis = olm.hnf_rows([tuple(int(Fr(x) * d) for x in v) for v in vecs])
    return [[Fr(x, d) for x in b] for b in basis]


def orbit_lattice(gens, f):
    ops = gens + [inv(g) for g in gens]
    L = zspan([f])
    for _ in range(60):
        new = zspan(L + [mv(g, v) for g in ops for v in L])
        if new == L:
            return L
        L = new
    raise RuntimeError("no closure")


def in_lat(v, B):
    Binv = inv([[B[j][i] for j in range(3)] for i in range(3)])
    return all(Fr(x).denominator == 1 for x in mv(Binv, v))


def same_lattice(A, B):
    return all(in_lat(v, B) for v in A) and all(in_lat(v, A) for v in B)


def analyse_in_T(Lmodel):
    """Lmodel: basis (rows) of a lattice in T coordinates (x, y, z), assumed inside T. Index, content, primitive form."""
    B = [[Lmodel[j][i] for j in range(3)] for i in range(3)]
    idx = abs(olm.det3(B))
    G = [[Fr(olm.bil(u, v, N6)) for v in Lmodel] for u in Lmodel]
    c = 0
    for row in G:
        for x in row:
            assert x.denominator == 1
            c = gcd(c, abs(int(x)))
    prim = [[int(x) // c for x in row] for row in G]
    return idx, c, prim, olm.det3(prim)


def link(N_cusp, inv1, inv2):
    hits, _ = lk.search_link(N_cusp, inv1, inv2, lk.w3_involutions(12))
    return hits


def scale_to_T(Lop, P):
    """Carry an operator-side lattice into T by P and rescale by the rational c that makes the image primitive in T
    (largest c with c * P(L) inside T is not needed: we return the image and the scalar making its cusp vector Y^2)."""
    return [mv(P, v) for v in Lop]


def main():
    write = "--no-write" not in sys.argv
    c1 = json.load(open(os.path.join(CERTS, "K3_ASTRO_LATTICE.json")))["results"]["k3astro_banana_domb"]
    g1 = c1["sym2_generators_flag_coordinates"]
    p1 = {"cusp": F(g1["N0_cusp_as_in_U1_stage3"]), "a": F(g1["loci"]["1/16"]), "b": F(g1["loci"]["1/4"])}
    c2 = json.load(open(os.path.join(CERTS, "K3_ASTRO_BANANA_SECOND_PATH.json")))
    R = {k: F(v) for k, v in c2["R_orbit_basis"].items()}
    model = json.load(open(os.path.join(CERTS, "K3_ASTRO_ORBIT_LATTICE_MODEL.json")))
    Lam = [[Fr(x) for x in b] for b in next(g for g in model["levels"]["6"]["groups"] if g["atkin_lehner_added"] == [3])["basis_in_T_coordinates_x_y_z"]]
    cert = {"certificate": "K3_ASTRO_BANANA_AUDIT", "checker": "k3_astro/check_k3_astro_banana_audit.py",
            "tier": "exact rational algebra on recognised generators; model of T = U + <12> (Duhr eq. (5.7), Tier L)",
            "paths": {}}

    # path 2: the loop around t = oo (z = 0) is the inverse of a maximally unipotent product of the three loops
    prods = []
    for order in c2["maximally_unipotent_products"]:
        P_ = I3
        for k in order:
            P_ = mm(R[k], P_)
        prods.append((order, P_))
    expect(len(prods) >= 1, "path 2: a product of the three loops is maximally unipotent (loop around t = oo, z = 0)")

    results = {}
    for name, cusp_gen, a, b, other_cusp in (
            ("path1_U1_order2_sym2", p1["cusp"], p1["a"], p1["b"], None),
            ("path2_ore_algebra_order3", None, R["16"], R["4"], R["0"])):
        cands = [(p1["cusp"], "N0")] if name.startswith("path1") else \
                [(inv(Pm), f"({'*'.join(reversed(o))})^-1") for o, Pm in prods] + [(Pm, '*'.join(reversed(o))) for o, Pm in prods]
        hit, used = None, None
        for C, lab in cands:
            h = link(C, a, b)
            if h:
                hit, used, cusp_gen = h[0], lab, C
                break
        expect(hit is not None, f"{name}: explicit rational intertwiner to Gamma_0(6)+3 acting on U + <12> "
                                f"(cusp generator {used}, e1 = {hit['e1'] if hit else None}, e2 = {hit['e2'] if hit else None})")
        if hit is None:
            continue
        P = hit["P"]
        gens = [cusp_gen, a, b]
        # group = Gamma_0(6)+3 by words (the link certificate's routine)
        gens0, _ = olm.gamma0_generators(N6)
        targets, seen = {}, set()
        for nm, g in [(f"g{i}", g) for i, g in enumerate(gens0)] + [("W3", olm.atkin_lehner(N6, 3))]:
            if lk.normalise(g) not in seen:
                seen.add(lk.normalise(g))
                targets[nm] = g
        Tm = ((1, hit["s"]), (0, 1))
        letters = {"T": Tm, "t": ((1, -hit["s"]), (0, 1)), "a": hit["e1"], "b": hit["e2"]}
        found, missing = {}, sorted(targets)
        for bound in (40, 80, 160, 320):
            f2, missing = lk.words_for({k: targets[k] for k in missing}, letters, bound=bound, max_states=600000)
            found.update(f2)
            if not missing:
                break
        expect(not missing, f"{name}: the generated group is Gamma_0(6)+3 (words for all {len(targets)} projective generators)")
        # orbit lattices for both cusps, carried into T
        fz0 = kernel_vec([[cusp_gen[i][j] - I3[i][j] for j in range(3)] for i in range(3)])
        cusps = {"z=0 (t=oo)": fz0}
        if other_cusp is not None:
            cusps["z=oo (t=0)"] = kernel_vec([[other_cusp[i][j] - I3[i][j] for j in range(3)] for i in range(3)])
        else:
            # the loop around the other MUM point is a product of the three generators that is MAXIMALLY unipotent
            # ((P - 1)^3 = 0, (P - 1)^2 != 0); orders are searched, not assumed
            import itertools
            for order in itertools.permutations([("N0", cusp_gen), ("a", a), ("b", b)]):
                prod = mm(mm(order[0][1], order[1][1]), order[2][1])
                Nn = [[prod[i][j] - I3[i][j] for j in range(3)] for i in range(3)]
                N2 = mm(Nn, Nn)
                N3 = mm(N2, Nn)
                if all(N3[i][j] == 0 for i in range(3) for j in range(3)) and any(N2[i][j] for i in range(3) for j in range(3)):
                    cusps[f"other MUM point (maximally unipotent product {'*'.join(o[0] for o in order)})"] = kernel_vec(Nn)
                    break
        per = {}
        for cname, fv in cusps.items():
            Lop = orbit_lattice(gens, fv)
            img = [mv(P, v) for v in Lop]
            # rescale so that the image of the cusp vector is primitive in T (Y^2 for z = 0)
            fimg = mv(P, fv)
            d = 0
            nums = []
            for x in fimg:
                if x != 0:
                    nums.append(x)
            # smallest positive rational c such that c * img lies in T and the image lattice is primitive in T
            # (lattice-level: gcd of all coordinates of all basis vectors)
            allx = [x for v in img for x in v if x != 0]
            den = 1
            for x in allx:
                den = den * x.denominator // gcd(den, x.denominator)
            ints = [int(x * den) for x in allx]
            g = 0
            for x in ints:
                g = gcd(g, abs(x))
            cscale = Fr(den, g)
            imgT = [[x * cscale for x in v] for v in img]
            imgT = zspan(imgT)
            idx, cont, prim, dprim = analyse_in_T(imgT)
            per[cname] = {"lattice_in_T_xyz": [[str(x) for x in v] for v in imgT], "index_in_T": idx, "content": cont,
                          "primitive_gram": prim, "det_primitive": dprim,
                          "equals_model_Gamma0_6_plus_3_orbit_of_Y2": same_lattice(imgT, Lam)}
            print(f"      {name} / cusp {cname}: index {idx} in U + <12>, content {cont}, primitive det {dprim}")
        results[name] = {"cusp_generator": used, "e1": [list(r) for r in hit["e1"]], "e2": [list(r) for r in hit["e2"]],
                         "P": [[str(x) for x in row] for row in P], "words": found, "per_cusp": per}

    # verdicts
    r1 = results.get("path1_U1_order2_sym2", {}).get("per_cusp", {}).get("z=0 (t=oo)")
    r2 = results.get("path2_ore_algebra_order3", {}).get("per_cusp", {}).get("z=0 (t=oo)")
    expect(r1 is not None and r1["index_in_T"] == 4 and r1["content"] == 2 and r1["det_primitive"] == -24,
           "path 1, cusp z = 0: orbit lattice of index 4 in U + <12>, form 2 x (det -24)")
    expect(r2 is not None and r2["index_in_T"] == 4 and r2["content"] == 2 and r2["det_primitive"] == -24,
           "path 2 (independent), cusp z = 0: the same — index 4, content 2, det -24")
    o1 = [v for k, v in results.get("path1_U1_order2_sym2", {}).get("per_cusp", {}).items() if k.startswith("other MUM")]
    o2 = results.get("path2_ore_algebra_order3", {}).get("per_cusp", {}).get("z=oo (t=0)")
    expect(len(o1) == 1 and o2 is not None and (o1[0]["index_in_T"], o1[0]["content"], o1[0]["det_primitive"])
           == (o2["index_in_T"], o2["content"], o2["det_primitive"]) == (4, 2, -24),
           "second MUM point (z = oo): both paths give index 4, content 2, det -24 as well")
    expect(r1 is not None and r2 is not None and r1["lattice_in_T_xyz"] == r2["lattice_in_T_xyz"],
           "the two paths give the SAME sublattice of T (after the rescaling that makes it primitive in T)")
    # Gamma_0(6)^+ excluded: W2 does not preserve the z = 0 orbit lattice, which the monodromy preserves
    if r1 is not None:
        L1 = [[Fr(x) for x in v] for v in r1["lattice_in_T_xyz"]]
        W2 = olm.form_action(olm.atkin_lehner(N6, 2), N6)
        stable = all(in_lat(mv(W2, v), L1) for v in L1)
        expect(not stable, "Gamma_0(6)^+ is NOT the monodromy group: W2 moves the orbit lattice, which the monodromy preserves")
    cert["paths"] = results
    cert["groups"] = {
        "computed": "Gamma_0(6)+3 = <Gamma_0(6), W3> (projectively, both paths)",
        "BKV_Gamma_1(6)^{+3}": "same group in PSL2: (Z/6)^* = {+1, -1}, so Gamma_1(6) and Gamma_0(6) have the same image; "
                               "BKV's statement is confirmed",
        "Gamma_0(6)^+": "contains it with index 2 (adds W2); excluded as the monodromy group (W2 does not preserve the orbit lattice)"}
    cert["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", cert["verdict"])
    if write:
        with open(OUT, "w") as fh:
            json.dump(cert, fh, indent=1, sort_keys=True, default=str)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
