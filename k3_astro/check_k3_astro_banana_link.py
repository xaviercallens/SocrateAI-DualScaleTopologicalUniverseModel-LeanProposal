#!/usr/bin/env python3
"""
check_k3_astro_banana_link.py — ties the COMPUTED banana monodromy to the modular model, exactly.

Inputs (no numerics here):
  * the three exact Sym^2 monodromy generators of the banana operator, as recognised and exactly verified by
    k3_astro/check_k3_astro_lattice.py (certificate K3_ASTRO_LATTICE.json, block sym2_generators_flag_coordinates):
    N0 (loop around z = 0), N(1/16), N(1/4);
  * the model of check_k3_astro_orbit_lattice_model.py: T_6 = U + <12> with Gamma_0(6)^+ acting.

What is established, by exact rational linear algebra:
  1. LINK. There are two elliptic involutions e1, e2 of Atkin-Lehner type W_3 in Gamma_0(6)+3 and an invertible rational
     matrix P with   P N0 = M(T^s) P,  P N(1/16) = -M(e1) P,  P N(1/4) = -M(e2) P   (s = +1 or -1; M = action on T_6;
     the sign -1 is central: a local monodromy with exponents (0, 1/2, 1) is a reflection, det -1, read not assumed).
     So the computed monodromy group is conjugate, as a group of 3x3 matrices, to <T, e1, e2> acting on U + <12>.
     The intertwiner space is checked to be one-dimensional. The pairs (e1, e2) are searched, not typed.
  2. LATTICE. The orbit lattice of the cusp vector under <T, e1, e2> equals the orbit lattice under the whole
     Gamma_0(6)+3 computed in the model (index 4 in U + <12>, form 2 (U + <24>)). Since P carries the operator-side
     cusp vector to a multiple of the model's, the operator-side orbit lattice is that lattice up to homothety.
  3. GROUP. Every Schreier generator of Gamma_0(6) (a provably generating set) and a W_3 is written as an explicit word in
     T, e1, e2 (bounded search; each word is re-multiplied). Hence <T, e1, e2> = Gamma_0(6)+3 projectively; the inclusion
     "subset" holds by construction. Together with 1, the computed monodromy group is conjugate to Gamma_0(6)+3, which is
     what Bloch-Kerr-Vanhove state (Gamma_1(6)^{+3}).

Negative controls: the same search with one generator replaced by an involution of Gamma_0(6)+2 type, or with a tampered
N(1/4), must find NO intertwiner.

Exit 0 iff the expectations hold. Certificate: k3_astro/certificates/K3_ASTRO_BANANA_LINK.json (deterministic).

Tier: exact, given the recognised generators (whose recognition from 60-digit numerics and exact relation checks belong to
check_k3_astro_lattice.py). Producer = verifier. That U + <12> is the transcendental lattice is Duhr's statement (Tier L).

Generated-by: Claude Fable 5.2 | Verified-by: controls in this file | Reviewed-by: T0 N
"""
import importlib.util
import itertools
import json
import os
import sys
from fractions import Fraction as Fr
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
LAT = os.path.join(HERE, "certificates", "K3_ASTRO_LATTICE.json")
MODEL = os.path.join(HERE, "certificates", "K3_ASTRO_ORBIT_LATTICE_MODEL.json")
CERT = os.path.join(HERE, "certificates", "K3_ASTRO_BANANA_LINK.json")
FAILS = []

spec = importlib.util.spec_from_file_location("olm", os.path.join(HERE, "check_k3_astro_orbit_lattice_model.py"))
olm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(olm)
N_LEVEL = 6
T2 = ((1, 1), (0, 1))
T2inv = ((1, -1), (0, 1))


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def tr(A):
    return A[0][0] + A[1][1] + A[2][2]


def transpose(A):
    return [[A[j][i] for j in range(3)] for i in range(3)]


def nullspace(rows, ncols):
    a = [list(map(Fr, r)) for r in rows]
    piv_cols, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(a)) if a[i][c] != 0), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        a[r] = [v / a[r][c] for v in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c] != 0:
                a[i] = [vi - a[i][c] * vr for vi, vr in zip(a[i], a[r])]
        piv_cols.append(c)
        r += 1
        if r == len(a):
            break
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [Fr(0)] * ncols
        v[fc] = Fr(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = -a[i][fc]
        basis.append(v)
    return basis


def intertwiners(Ns, Ms):
    """All P with P N_i = M_i P for every i (as a basis of 3x3 matrices)."""
    rows = []
    for N, M in zip(Ns, Ms):
        for i in range(3):
            for j in range(3):
                row = [Fr(0)] * 9
                for k in range(3):
                    row[3 * i + k] += N[k][j]          # (P N)_{ij} = sum_k P_{ik} N_{kj}
                    row[3 * k + j] -= M[i][k]          # (M P)_{ij} = sum_k M_{ik} P_{kj}
                rows.append(row)
    return [[v[0:3], v[3:6], v[6:9]] for v in nullspace(rows, 9)]


def w3_involutions(K):
    out = []
    for a in range(-K, K + 1):
        for c in range(-K, K + 1):
            if c == 0 or (1 + 3 * a * a) % (2 * c):
                continue
            b = -(1 + 3 * a * a) // (2 * c)
            e = ((3 * a, b), (6 * c, -3 * a))
            assert olm.det2(e) == 3
            out.append(e)
    return out


def in_lattice(v, basis):
    """Is the integer vector v an integer combination of the basis (3 independent integer vectors)?"""
    Binv = olm.mat_inv3([[basis[j][i] for j in range(3)] for i in range(3)])
    return all(sum(Binv[i][j] * v[j] for j in range(3)).denominator == 1 for i in range(3))


def same_lattice(b1, b2):
    return all(in_lattice(v, b2) for v in b1) and all(in_lattice(v, b1) for v in b2)


def normalise(g):
    d = 0
    for row in g:
        for v in row:
            d = gcd(d, abs(v))
    g = tuple(tuple(v // d for v in row) for row in g)
    first = next(v for row in g for v in row if v != 0)
    return g if first > 0 else tuple(tuple(-v for v in row) for row in g)


def words_for(targets, letters, bound=600, max_states=400000):
    """Breadth-first search in PGL2: express each target as a word in the letters. Entries bounded (pruning)."""
    start = normalise(((1, 0), (0, 1)))
    seen = {start: ""}
    frontier = [start]
    todo = {normalise(t): name for name, t in targets.items()}
    found = {}
    while frontier and todo and len(seen) < max_states:
        new = []
        for g in frontier:
            for name, l in letters.items():
                h = normalise(olm.mul(g, l))
                if h in seen or max(abs(v) for row in h for v in row) > bound:
                    continue
                seen[h] = (seen[g] + " " + name).strip()
                new.append(h)
                if h in todo:
                    found[todo.pop(h)] = seen[h]
        frontier = new
    return found, sorted(todo.values())


def search_link(N0, N1, N2, involutions):
    f_model = (0, 1, 0)
    # Local monodromy at a point with exponents (0, 1/2, 1) is a REFLECTION (determinant -1), whereas the action of an
    # elliptic element of order 2 on quadratic forms has determinant +1: the two differ by the central sign -1, which
    # does not change any lattice. The sign is read from the determinants, not assumed.
    sgn_inv = {}
    for e in involutions:
        M = [[Fr(v) for v in row] for row in olm.form_action(e, N_LEVEL)]
        sgn_inv[e] = olm.det3(M)
    d1, d2 = olm.det3(N1), olm.det3(N2)
    if d1 != d2 or d1 not in (1, -1):
        return [], f_model
    Me = {e: [[(d1 * sgn_inv[e]) * Fr(v) for v in row] for row in olm.form_action(e, N_LEVEL)] for e in involutions}
    hits = []
    t_n = (tr(mm(N0, N1)), tr(mm(N0, N2)), tr(mm(N1, N2)), tr(mm(mm(N0, N1), N2)))
    for sgn, Tm in ((+1, T2), (-1, T2inv)):
        M0 = [[Fr(v) for v in row] for row in olm.form_action(Tm, N_LEVEL)]
        c1 = [e for e in involutions if tr(mm(M0, Me[e])) == t_n[0]]
        c2 = [e for e in involutions if tr(mm(M0, Me[e])) == t_n[1]]
        for e1, e2 in itertools.product(c1, c2):
            if tr(mm(Me[e1], Me[e2])) != t_n[2] or tr(mm(mm(M0, Me[e1]), Me[e2])) != t_n[3]:
                continue
            Ps = intertwiners([N0, N1, N2], [M0, Me[e1], Me[e2]])
            if len(Ps) == 1 and olm.det3(Ps[0]) != 0:
                hits.append({"s": sgn, "e1": e1, "e2": e2, "P": Ps[0]})
    return hits, f_model


def main():
    write = "--no-write" not in sys.argv
    lat = json.load(open(LAT))
    ban = lat["results"]["k3astro_banana_domb"]
    gens = ban.get("sym2_generators_flag_coordinates")
    if not gens:
        print("FAIL  K3_ASTRO_LATTICE.json has no captured generators; run check_k3_astro_lattice.py first")
        return 2
    F = lambda M: [[Fr(v) for v in row] for row in M]
    N0 = F(gens["N0_cusp_as_in_U1_stage3"])
    loci = sorted(gens["loci"], key=lambda s: Fr(s))
    N1, N2 = F(gens["loci"][loci[0]]), F(gens["loci"][loci[1]])
    I3 = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
    expect(mm(N1, N1) == I3 and mm(N2, N2) == I3, f"captured generators at {loci} are exact involutions")

    invs = w3_involutions(12)
    hits, f_model = search_link(N0, N1, N2, invs)
    expect(len(hits) >= 1, f"LINK: an intertwiner exists (searched {len(invs)} W_3-type involutions; {len(hits)} pair(s) found)")
    cert = {"certificate": "K3_ASTRO_BANANA_LINK", "checker": "k3_astro/check_k3_astro_banana_link.py",
            "inputs": {"generators_from": "k3_astro/certificates/K3_ASTRO_LATTICE.json", "loci": loci},
            "tier": "exact rational linear algebra on recognised generators; producer = verifier"}
    if not hits:
        cert["verdict"] = "FAILED: no intertwiner"
        if write:
            json.dump(cert, open(CERT, "w"), indent=1, sort_keys=True)
        print("verdict:", cert["verdict"])
        return 1
    hits.sort(key=lambda h: (sum(abs(v) for row in h["e1"] + h["e2"] for v in row), -h["s"]))
    h = hits[0]
    P = h["P"]
    Tm = T2 if h["s"] == 1 else T2inv
    # cusp vectors correspond
    ker = nullspace([[N0[i][j] - I3[i][j] for j in range(3)] for i in range(3)], 3)
    expect(len(ker) == 1, "operator side: the cusp-fixed space is a line")
    Pf = [sum(P[i][j] * ker[0][j] for j in range(3)) for i in range(3)]
    expect(Pf[0] == 0 and Pf[2] == 0 and Pf[1] != 0, "P sends the operator-side cusp vector to a multiple of the model's f = Y^2")
    # invariant form: P^T G_T P is invariant under N0, N1, N2
    G = [[Fr(olm.bil(u, v, N_LEVEL)) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    Gp = mm(mm(transpose(P), G), P)
    expect(all(mm(mm(transpose(N), Gp), N) == Gp for N in (N0, N1, N2)),
           "the pull-back of the form of U + <12> by P is invariant under the three computed generators")

    # LATTICE: orbit lattice of f under <T, e1, e2> versus under all of Gamma_0(6)+3 (model certificate)
    mats = [olm.form_action(Tm, N_LEVEL), olm.form_action(h["e1"], N_LEVEL), olm.form_action(h["e2"], N_LEVEL)]
    basis = olm.orbit_lattice(mats, N_LEVEL)
    model = json.load(open(MODEL))
    ref = next(g for g in model["levels"]["6"]["groups"] if g["atkin_lehner_added"] == [3])
    full = next(g for g in model["levels"]["6"]["groups"] if g["atkin_lehner_added"] == [2, 3, 6])
    same_as_w3 = same_lattice(basis, ref["basis_in_T_coordinates_x_y_z"])
    expect(same_as_w3,
           "LATTICE: orbit lattice under <T, e1, e2> == orbit lattice under Gamma_0(6)+3 "
           f"(index {ref['index_in_T']} in U + <12>, form {ref['content']} * (U + <{ref['U_splitting_of_primitive']['d']}>))")
    expect(ref["U_splitting_of_primitive"]["d"] == abs(ban["stage3"]["det"]),
           f"its primitive form U + <{ref['U_splitting_of_primitive']['d']}> is the operator-side result (|det| = {abs(ban['stage3']['det'])})")
    expect(not same_lattice(basis, full["basis_in_T_coordinates_x_y_z"]) and abs(olm.det3([list(b) for b in basis])) == 4,
           "and it is NOT all of U + <12>: index 4")

    # GROUP: bounded word search
    gens0, _ = olm.gamma0_generators(N_LEVEL)
    # distinct PROJECTIVE targets only (g and -g, or two Schreier generators equal up to sign, are one element)
    targets, seen_proj = {}, set()
    for name, g in [(f"gamma0_gen_{i}", g) for i, g in enumerate(gens0)] + [("W3", olm.atkin_lehner(N_LEVEL, 3))]:
        if normalise(g) not in seen_proj:
            seen_proj.add(normalise(g))
            targets[name] = g
    letters = {"T": T2, "t": T2inv, "a": h["e1"], "b": h["e2"]}
    found, missing = {}, sorted(targets)
    for bound in (40, 80, 160, 320):
        f2, missing = words_for({k: targets[k] for k in missing}, letters, bound=bound, max_states=600000)
        found.update(f2)
        if not missing:
            break
    group_equal = not missing
    expect(group_equal, f"GROUP: all {len(targets)} distinct projective generators of Gamma_0(6)+3 (Schreier generators of "
           f"Gamma_0(6) and a W_3) are words in T, e1, e2, so <T, e1, e2> = Gamma_0(6)+3"
           + ("" if group_equal else f"; NOT found within the search bound: {missing}"))
    # verify each word by multiplying it out
    for name, word in found.items():
        g = ((1, 0), (0, 1))
        for letter in word.split():
            g = olm.mul(g, letters[letter])
        expect(normalise(g) == normalise(targets[name]), f"      word for {name} re-multiplied: {word}")

    # negative controls
    bad_invs = []
    for a in range(-12, 13):
        for c in range(-12, 13):
            if c and (1 + 2 * a * a) % (3 * c) == 0:      # W_2-type: [[2a, b], [6c, -2a]], det 2
                b = -(1 + 2 * a * a) // (3 * c)
                e = ((2 * a, b), (6 * c, -2 * a))
                if olm.det2(e) == 2:
                    bad_invs.append(e)
    hits_bad, _ = search_link(N0, N1, N2, bad_invs)
    expect(not hits_bad, f"negative: no intertwiner with W_2-type involutions ({len(bad_invs)} searched)")
    N2t = [row[:] for row in N2]
    N2t[0][1] += 1
    hits_t, _ = search_link(N0, N1, N2t, invs)
    expect(not hits_t, "negative: no intertwiner after tampering one entry of N(1/4)")

    cert.update({
        "link": {"s_in_T_power": h["s"], "e1": [list(r) for r in h["e1"]], "e2": [list(r) for r in h["e2"]],
                 "P": [[str(v) for v in row] for row in P], "number_of_admissible_pairs_in_search_box": len(hits),
                 "search_box": "W_3-type involutions [[3a, b], [6c, -3a]] with |a|, |c| <= 12"},
        "lattice": {"orbit_basis_under_T_e1_e2": [list(b) for b in basis],
                    "equals_Gamma0_6_plus_3_orbit_lattice": same_as_w3,
                    "index_in_U_plus_12": ref["index_in_T"], "content": ref["content"],
                    "primitive_form": f"U + <{ref['U_splitting_of_primitive']['d']}>"},
        "group": {"words": {k: found[k] for k in sorted(found)}, "not_found_within_bound": missing,
                  "equal_to_Gamma0_6_plus_3": group_equal,
                  "letters": "T = tau+1, t = its inverse, a = e1, b = e2 (projective, left to right product)"},
        "statement": ("The computed Sym^2 monodromy of the banana operator is conjugate by the explicit matrix P to the "
                      "action of <T, e1, e2> = Gamma_0(6)+3 on Duhr's lattice U + <12>; the orbit lattice of "
                      "the cusp vector is the index-4 sublattice with form 2 (U + <24>). The operator-side 'U + <24>' "
                      "and Duhr's 'U + <12>' therefore agree; 24 is not a transcendental-lattice discriminant."),
    })
    cert["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", cert["verdict"])
    if write:
        with open(CERT, "w") as fh:
            json.dump(cert, fh, indent=1, sort_keys=True)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
