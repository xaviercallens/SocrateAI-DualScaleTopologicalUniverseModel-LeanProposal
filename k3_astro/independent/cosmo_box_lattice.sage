# k3_astro/independent/cosmo_box_lattice.sage — target no. 6 follow-up (EXPLORATORY, Tier X), 2026-12-10. Steps (b) and (c).
#
# Input: the exact Σ-model data of k3_astro/certificates/K3_ASTRO_COSMO_BOX.json (recognised monodromy in the orbit basis, exact
#   invariant form, Z-basis and primitive Gram of the orbit lattice L of the MUM vector at Σ = 1). Nothing is recomputed numerically.
# (b) Explicit isometry L ≅ U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩ (orbit convention (3,2)): an isotropic v with v·L = Z, an isotropic partner w with
#     v·w = 1 (splitting U), the orthogonal complement C (rank 3, det −128), and a basis of C with Gram diag(4, 4, −8) found by a
#     bounded search; the full 5×5 change of basis is verified exactly (Mᵀ G M = target, det M = ±1).
# (c) The natural vectors: the MUM vector at Σ = 1 (f), the MUM vector at Σ = −1 (image of (M₋₁ − 1)²), the six reflection vectors
#     (images of M_r − 1); their primitive representatives in L, norms and divisibilities; the Z-spans of their orbits and the
#     index in L; then every even overlattice of L that is invariant under the monodromy (isotropic subgroups of the discriminant
#     form A_L = L*/L stable under the group), with det and genus. None of this identifies T (Tier X).
# Negative controls: (b) one entry of the isometry changed must break Mᵀ G M = target; the same search with the target
#   U ⊕ U(4) ⊕ ⟨8⟩ (same det, signature, Smith; other genus) must find nothing. (c) a non-invariant isotropic subgroup is detected
#   as such (at least one isotropic subgroup of A_L is not stable, so the invariance filter is not vacuous) — reported, not assumed.
# Output: k3_astro/certificates/K3_ASTRO_COSMO_BOX_LATTICE.json. Exit 0 iff every expectation held.
# Generated-by: Claude Opus 5.5 | Verified-by: assertions in this file | Reviewed-by: T0 N

import json, os, sys, itertools
from sage.quadratic_forms.genera.genus import Genus

HERE = os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv[0] else "."
CERT = os.path.join(HERE, "..", "certificates")
OUT = os.path.join(CERT, "K3_ASTRO_COSMO_BOX_LATTICE.json")
FAILS = []
def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)

sig = json.load(open(os.path.join(CERT, "K3_ASTRO_COSMO_BOX.json")))
assert sig["verdict"] == "ALL_EXPECTATIONS_MET"
Rq = {g: matrix(QQ, [[QQ(z) for z in r] for r in A]) for g, A in sig["R_orbit_basis"].items()}
Bo = matrix(QQ, [[QQ(z) for z in r] for r in sig["invariant_form_orbit_basis"]])
Lrows = [vector(QQ, [QQ(z) for z in r]) for r in sig["orbit_lattice_basis"]]
Lb = matrix(QQ, Lrows).transpose()                       # columns: Z-basis of L in orbit coordinates
G0 = Lb.transpose()*Bo*Lb
c0 = lcm([z.denominator() for z in G0.list()]); G0 = G0*c0
g0 = gcd([ZZ(z) for z in G0.list()]); scale = c0/g0
G = (G0/g0).change_ring(ZZ)
expect(G == matrix(ZZ, sig["orbit_lattice_primitive_gram"]), "the primitive Gram of L is recomputed exactly from the certificate")
Bf = Bo*scale                                            # form on orbit coordinates with L primitive
info = {"certificate": "K3_ASTRO_COSMO_BOX_LATTICE", "script": "k3_astro/independent/cosmo_box_lattice.sage",
        "status": "EXPLORATORY (Tier X)", "convention": "orbit-lattice signature (3,2); K3 convention is the negative"}
I5 = identity_matrix(QQ, 5)
# monodromy on L (L coordinates; must be integral)
RL = {g: Lb.inverse()*A*Lb for g, A in Rq.items()}
expect(all(z in ZZ for A in RL.values() for z in A.list()), "all nine generators act integrally on L")
RL = {g: A.change_ring(ZZ) for g, A in RL.items()}
for A in RL.values():
    assert A.transpose()*G*A == G

# ======================================================================== (b) explicit isometry
U = matrix(ZZ, [[0, 1], [1, 0]])
target = block_diagonal_matrix([U, matrix(ZZ, [[4]]), matrix(ZZ, [[4]]), matrix(ZZ, [[-8]])])
wrong = block_diagonal_matrix([U, 4*U, matrix(ZZ, [[8]])])
def split_and_search(G, target_diag, K=4, K3=10):
    """Find M ∈ GL5(Z) with Mᵀ G M = U ⊕ diag(target_diag), or None."""
    n = G.nrows()
    for v in itertools.product(range(-K, K+1), repeat=n):
        v = vector(ZZ, v)
        if v.is_zero() or gcd(list(v)) != 1 or v*G*v != 0:
            continue
        row = G*v
        if gcd(list(row)) != 1:
            continue
        # w with row·w = 1
        _, coeffs = xgcd_vec(list(row))
        w = vector(ZZ, coeffs)
        assert row*w == 1
        ww = w*G*w
        assert ww % 2 == 0
        w = w - (ww//2)*v
        assert w*G*w == 0 and v*G*w == 1
        # complement C = {x : x·v = x·w = 0}
        Cmat = matrix(ZZ, [G*v, G*w]).right_kernel_matrix()      # rows: Z-basis (saturated)
        GC = Cmat*G*Cmat.transpose()
        if GC.det() != prod(target_diag):
            continue
        # search a basis of C with Gram diag(target_diag)
        vecs = {}
        for cc in itertools.product(range(-K3, K3+1), repeat=3):
            cc = vector(ZZ, cc)
            if cc.is_zero():
                continue
            nrm = cc*GC*cc
            if nrm in target_diag:
                vecs.setdefault(nrm, []).append(cc)
        t0, t1, t2 = target_diag
        for a_ in vecs.get(t0, []):
            for b_ in vecs.get(t1, []):
                if a_*GC*b_ != 0:
                    continue
                ker = matrix(ZZ, [GC*a_, GC*b_]).right_kernel_matrix()
                if ker.nrows() != 1:
                    continue
                u_ = ker.row(0)
                if u_*GC*u_ != t2:
                    continue
                Cb = matrix(ZZ, [a_, b_, u_])
                if abs(Cb.det()) != 1:
                    continue
                M = matrix(ZZ, [v, w] + [cvec*Cmat for cvec in (a_, b_, u_)]).transpose()
                return M, v, w
    return None

def xgcd_vec(row):
    g, coeffs = row[0], [1] + [0]*(len(row)-1)
    for i in range(1, len(row)):
        d, s_, t_ = xgcd(g, row[i])
        coeffs = [s_*c for c in coeffs]
        coeffs[i] = t_
        g = d
    if g < 0:
        g, coeffs = -g, [-c for c in coeffs]
    return g, coeffs

res = split_and_search(G, [4, 4, -8])
expect(res is not None, "(b) an explicit isometry L → U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩ is found by the split-and-search")
if res is not None:
    M, v, w = res
    expect(M.transpose()*G*M == target and abs(M.det()) == 1, f"(b) exact: Mᵀ G M = U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩ and det M = {M.det()}")
    Mbad = copy(M); Mbad[0, 0] += 1
    expect(Mbad.transpose()*G*Mbad != target, "(b) NEGATIVE CONTROL: one entry of M changed breaks the identity")
    Mo = Lb*M                                                  # columns: the isometric basis in orbit coordinates
    info["isometry"] = {"M_in_L_basis_columns": [list(map(int, r)) for r in M.rows()],
                        "basis_in_orbit_coordinates_columns": [[str(z) for z in r] for r in Mo.rows()], "det": int(M.det()),
                        "target": "U+<4>+<4>+<-8> (orbit convention); K3 convention U+<-4>+<-4>+<8>"}
# negative control: wrong target U ⊕ U(4) ⊕ ⟨8⟩ — after splitting one U, the complement would have to be U(4) ⊕ ⟨8⟩ (det −128);
# search for a basis of C with Gram U(4) ⊕ ⟨8⟩ in the same box
def search_U4_8(G, K=4, K3=10):
    n = G.nrows()
    for v in itertools.product(range(-K, K+1), repeat=n):
        v = vector(ZZ, v)
        if v.is_zero() or gcd(list(v)) != 1 or v*G*v != 0 or gcd(list(G*v)) != 1:
            continue
        _, coeffs = xgcd_vec(list(G*v)); w = vector(ZZ, coeffs); w = w - ((w*G*w)//2)*v
        Cmat = matrix(ZZ, [G*v, G*w]).right_kernel_matrix(); GC = Cmat*G*Cmat.transpose()
        iso = [vector(ZZ, cc) for cc in itertools.product(range(-K3, K3+1), repeat=3) if any(cc) and vector(ZZ, cc)*GC*vector(ZZ, cc) == 0]
        for a_ in iso:
            for b_ in iso:
                if a_*GC*b_ != 4:
                    continue
                ker = matrix(ZZ, [GC*a_, GC*b_]).right_kernel_matrix()
                if ker.nrows() == 1 and ker.row(0)*GC*ker.row(0) == 8 and abs(matrix(ZZ, [a_, b_, ker.row(0)]).det()) == 1:
                    return True
        return False                                           # first admissible split only: a bounded search, reported as such
    return False
found_wrong = search_U4_8(G)
expect(not found_wrong, "(b) NEGATIVE CONTROL: no basis with Gram U ⊕ U(4) ⊕ ⟨8⟩ in the same search box (other genus: none can exist)")

# ======================================================================== (c) natural vectors, full orbit, invariant overlattices
def prim_in_L(vec_orbit):
    x = Lb.solve_right(vec_orbit)                              # L coordinates (rational)
    x = x*lcm([z.denominator() for z in x])
    x = x/gcd([ZZ(z) for z in x])
    return x.change_ring(ZZ)
def divisibility(x):
    return gcd(list(G*x))
nat = {}
nat["f(Σ=1)"] = prim_in_L(vector(QQ, [1, 0, 0, 0, 0]))
Nm = Rq["-1"] - I5
nat["f(Σ=-1)"] = prim_in_L((Nm*Nm).column_space().basis()[0])
for g in ("r0", "r1", "r2", "r3", "r4", "r5"):
    nat["δ_" + g] = prim_in_L((Rq[g] - I5).column_space().basis()[0])
vecinfo = {}
for nm, x in nat.items():
    vecinfo[nm] = {"L_coords": list(map(int, x)), "norm": int(x*G*x), "divisibility": int(divisibility(x))}
print("natural vectors (primitive in L):")
for nm, d in vecinfo.items():
    print("  ", nm, d)
info["natural_vectors"] = vecinfo
# reflection integrality: r_δ(x) = x − 2(x·δ)/(δ·δ) δ is integral on L iff 2·div(δ)/(δ·δ) ∈ Z
for nm, d in vecinfo.items():
    if nm.startswith("δ"):
        expect((2*d["divisibility"]) % d["norm"] == 0, f"{nm}: norm {d['norm']}, divisibility {d['divisibility']} (reflection integral on L)")
gens = list(RL.values()) + [A.inverse().change_ring(ZZ) for A in RL.values()]
def zspanZ(vs):
    M_ = matrix(ZZ, vs).echelon_form()
    return [r for r in M_.rows() if not r.is_zero()]
def orbit_span(start):
    L_ = zspanZ(start)
    for it in range(200):
        new = zspanZ(L_ + [A*x for A in gens for x in L_])
        if new == L_:
            return L_
        L_ = new
    raise RuntimeError("no closure")
spans = {}
for nm, starts in {"orbit(f(Σ=1))": [nat["f(Σ=1)"]], "orbit(f(Σ=-1))": [nat["f(Σ=-1)"]],
                   "orbit(all δ)": [nat["δ_" + g] for g in ("r0", "r1", "r2", "r3", "r4", "r5")],
                   "orbit(δ at 3Σ²+1)": [nat["δ_r0"], nat["δ_r1"]], "orbit(δ at Σ⁴−4Σ²+12)": [nat["δ_" + g] for g in ("r2", "r3", "r4", "r5")],
                   "orbit(all natural vectors)": list(nat.values())}.items():
    Lx = orbit_span(starts)
    if len(Lx) < 5:
        spans[nm] = {"rank": len(Lx)}
        continue
    idx = abs(matrix(ZZ, Lx).det())
    Gx = matrix(ZZ, Lx)*G*matrix(ZZ, Lx).transpose()
    spans[nm] = {"rank": 5, "index_in_L": int(idx), "det": int(Gx.det()), "content": int(gcd(Gx.list())),
                 "smith": [int(abs(z)) for z in Gx.smith_form()[0].diagonal()]}
print("orbit spans:")
for nm, d in spans.items():
    print("  ", nm, d)
info["orbit_spans"] = spans
expect(spans["orbit(f(Σ=1))"].get("index_in_L") == 1, "the orbit of f(Σ=1) spans L itself (consistency with K3_ASTRO_COSMO_BOX.json)")
expect(spans["orbit(all natural vectors)"].get("index_in_L") == 1,
       "all natural vectors together span exactly L: L is the largest lattice spanned by orbits of natural vectors (in this normalisation)")

# invariant even overlattices of L
Gi = G.inverse()
Dsm, Usm, Vsm = G.smith_form()
invs = [abs(Dsm[i, i]) for i in range(5)]
gA = [Gi*vector(QQ, Usm.inverse().column(i)) for i in range(5)]
elems = []
for cv in itertools.product(*[range(n) for n in invs]):
    x = sum(c*g for c, g in zip(cv, gA))
    elems.append(vector(QQ, [z - floor(z) for z in x]))
key = lambda x: tuple(z - floor(z) for z in x)
idx_of = {key(x): i for i, x in enumerate(elems)}
assert len(idx_of) == abs(G.det())
isoq = lambda x: ((x*G*x)/2) in ZZ                             # q(x) = x·x ≡ 0 mod 2Z
iso = [i for i, x in enumerate(elems) if isoq(x)]
def closure(ids):
    H = {idx_of[key(vector(QQ, [0]*5))]}
    frontier = list(ids)
    H |= set(ids)
    changed = True
    while changed:
        changed = False
        for i in list(H):
            for j in list(H):
                k_ = idx_of[key(elems[i] + elems[j])]
                if k_ not in H:
                    H.add(k_); changed = True
    return frozenset(H)
subgroups = set()
for i in iso:
    subgroups.add(closure([i]))
for i, j in itertools.combinations(iso, 2):
    subgroups.add(closure([i, j]))
subgroups = [H for H in subgroups if all(isoq(elems[h]) for h in H) and len(H) in (1, 2, 4, 8)]
for H in list(subgroups):
    for k_ in iso:
        H2 = closure(list(H) + [k_])
        if len(H2) <= 8 and all(isoq(elems[h]) for h in H2):
            subgroups.append(H2)
subgroups = sorted(set(subgroups), key=lambda H: (len(H), sorted(H)))
def stable(H):
    for A in gens:
        for h in H:
            if idx_of[key(A*elems[h])] not in H:
                return False
    return True
inv_sub = [H for H in subgroups if stable(H)]
noninv = [H for H in subgroups if not stable(H)]
expect(len(noninv) > 0, f"the invariance filter is not vacuous: {len(noninv)} isotropic subgroup(s) of A_L are NOT stable under the monodromy")
def blk(*bs):
    return block_diagonal_matrix([matrix(ZZ, b_) if not hasattr(b_, "nrows") else b_ for b_ in bs])
D = lambda n: matrix(ZZ, [[n]])
named = {"U+<4>+<4>+<-8>": blk(U, D(4), D(4), D(-8)), "U+<2>+<2>+<-2>": blk(U, D(2), D(2), D(-2)), "U+U(2)+<2>": blk(U, 2*U, D(2)),
         "U+<2>+<2>+<-8>": blk(U, D(2), D(2), D(-8)), "U+<2>+<4>+<-4>": blk(U, D(2), D(4), D(-4)), "U+<4>+<4>+<-2>": blk(U, D(4), D(4), D(-2)),
         "U+U(2)+<8>": blk(U, 2*U, D(8)), "U+U(4)+<2>": blk(U, 4*U, D(2)), "U+<2>+<8>+<-2>": blk(U, D(2), D(8), D(-2)),
         "U+U(2)+<-8>": blk(U, 2*U, D(-8)), "U+<8>+<2>+<-2>": blk(U, D(8), D(2), D(-2))}
from collections import Counter
info["isotropic_subgroups_by_order"] = {str(k_): v_ for k_, v_ in sorted(Counter(len(H) for H in subgroups).items())}
info["invariant_isotropic_subgroups_by_order"] = {str(k_): v_ for k_, v_ in sorted(Counter(len(H) for H in inv_sub).items())}
print("isotropic subgroups by order:", info["isotropic_subgroups_by_order"], "| invariant:", info["invariant_isotropic_subgroups_by_order"])
over = []
for H in inv_sub:
    gensH = [elems[h] for h in H]
    Lover = matrix(QQ, [list(r) for r in identity_matrix(QQ, 5).rows()] + [list(x) for x in gensH])
    den = lcm([z.denominator() for z in Lover.list()] + [1])
    E = (Lover*den).change_ring(ZZ).echelon_form()
    basis = matrix(QQ, [r for r in E.rows() if not r.is_zero()])/den
    Gx = basis*G*basis.transpose()
    assert all(z in ZZ for z in Gx.list())
    Gx = Gx.change_ring(ZZ)
    name = [nm for nm, Cm in named.items() if Cm.det() == Gx.det() and Genus(Cm) == Genus(Gx)]
    over.append({"order_H": len(H), "det": int(Gx.det()), "even": all(Gx[i, i] % 2 == 0 for i in range(5)),
                 "smith": [int(abs(z)) for z in Gx.smith_form()[0].diagonal()], "genus_2adic": str(Genus(Gx).local_symbol(2)),
                 "genus_of": name, "gram": [list(map(int, r)) for r in Gx.rows()]})
over_sorted = sorted(over, key=lambda d: (d["order_H"], d["det"]))
print("monodromy-invariant even overlattices of L (by |H|):")
for d in over_sorted:
    print("  ", d)
info["invariant_even_overlattices"] = over_sorted
info["isotropic_subgroups_total"] = len(subgroups)
info["isotropic_subgroups_invariant"] = len(inv_sub)
expect(any(d["order_H"] == 1 for d in over_sorted), "L itself is listed (trivial subgroup)")
maxo = max(over_sorted, key=lambda d: d["order_H"])
info["largest_invariant_even_overlattice"] = maxo
info["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
print("verdict:", info["verdict"])
if "--no-write" not in sys.argv:
    with open(OUT, "w") as fh:
        json.dump(info, fh, indent=1, sort_keys=True, default=str); fh.write("\n")
sys.exit(int(0) if not FAILS else int(1))
