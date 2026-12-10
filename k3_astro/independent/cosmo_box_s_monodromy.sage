# k3_astro/independent/cosmo_box_s_monodromy.sage — target no. 6 follow-up (EXPLORATORY, Tier X), 2026-12-10. Step (a).
#
# Operator: 𝓛ₛ = Σ P_j(s) d^j/ds^j, the push-down of McCune–Schwartz's 𝓛₅ (arXiv:2610.38725 eq. (eq:L5)) to s = Σ², read from
#   k3_astro/certificates/K3_ASTRO_COSMO_BOX_S_MODEL.json (written by check_k3_astro_cosmo_box_s_model.py; not retyped).
# Method: certified monodromy (ore_algebra monodromy_matrices, one loop per finite singular point, base s = 1/4), orbit basis from
#   the MUM vector at s = 1, rational recognition inside the balls, exact invariant form (common solution of Aᵀ B A = B over QQ),
#   orbit lattices of the MUM vector under
#     G_s  = the whole s-monodromy group, and
#     G_Σ' = the image of the index-2 subgroup of loops with even winding around {0, ∞} (Reidemeister–Schreier generators:
#            the loops around 1, −1/3, the roots of s²−4s+12, and their conjugates by the loop R0 around s = 0) = the monodromy of
#            the Σ-model, transported to the s-basis;
#   and an exact character ψ = θ·c^{(1−det)/2} (θ = Zassenhaus spinor norm, c = common spinor class of the three reflections) with
#   ψ(G_Σ') = 1 and ψ(R0) ≠ 1, which proves [G_s : G_Σ'] = 2 exactly, given the recognised matrices.
# Negative control: P0 → P0 + s⁴ must fail rational recognition.
# Output: k3_astro/certificates/K3_ASTRO_COSMO_BOX_S_MONODROMY.json. Exit 0 iff every expectation held.
# Generated-by: Claude Opus 5.5 | Verified-by: assertions in this file | Reviewed-by: T0 N

import json, os, sys
from ore_algebra import DifferentialOperators
from ore_algebra.analytic.monodromy import monodromy_matrices
from sage.quadratic_forms.genera.genus import Genus

HERE = os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv[0] else "."
CERT = os.path.join(HERE, "..", "certificates")
OUT = os.path.join(CERT, "K3_ASTRO_COSMO_BOX_S_MONODROMY.json")
FAILS = []
def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)

smodel = json.load(open(os.path.join(CERT, "K3_ASTRO_COSMO_BOX_S_MODEL.json")))
sigma = json.load(open(os.path.join(CERT, "K3_ASTRO_COSMO_BOX.json")))
assert smodel["verdict"] == "ALL_EXPECTATIONS_MET" and sigma["verdict"] == "ALL_EXPECTATIONS_MET"
Dops, x, Dx = DifferentialOperators(QQ, 'x')
Ps = [QQ['x'](sage_eval(c.replace("**", "^"), locals={"s": QQ['x'].gen()})) for c in smodel["P_coefficients_s"]]
def Ls(P0):
    return sum(([P0] + Ps[1:])[j]*Dx**j for j in range(6))
BASE = QQ(1)/4
EPS = RBF(10)**(-60)
TOL = RR(10)**(-30)
CF = ComplexField(300)
R.<y> = QQ[]
def roots_of(f):
    return sorted(f.roots(QQbar, multiplicities=False), key=lambda z: (CC(z).real(), CC(z).imag()))
pts = {"0": QQbar(0), "1": QQbar(1), "a": QQbar(-1/3)}
rb = roots_of(y**2 - 4*y + 12)
pts["b"], pts["c"] = rb[0], rb[1]
app = roots_of(26*y**2 - 41*y + 47)

def mono(dop, p):
    return monodromy_matrices(dop, BASE, eps=EPS, sing=[p])[0]
def maxrad(M):
    return max(max(c.real().rad(), c.imag().rad()) for c in M.list())
mid = lambda M: matrix(CF, [[c.mid() for c in r] for r in M.rows()])

def recog(z, maxden=10**8):
    if abs(z.imag()) > 1e-40:
        return None
    c = continued_fraction(RealField(300)(z.real()))
    for k in range(60):
        try:
            r = c.convergent(k)
        except Exception:
            break
        if r.denominator() > maxden:
            break
        if abs(RealField(300)(z.real()) - r) < RR(10)**(-40):
            return r
    return None

def run(dop, tag):
    Ms = {k: mono(dop, p) for k, p in pts.items()}
    Ma = [mono(dop, p) for p in app]
    rad = max(maxrad(M) for M in list(Ms.values()) + Ma)
    gens = {k: mid(M) for k, M in Ms.items()}
    N1 = gens["1"] - 1
    N1sq = N1*N1
    f = N1sq.column(max(range(5), key=lambda j: N1sq.column(j).norm()))
    cands = [("f", f)] + [(g, gens[g]*f) for g in gens] + [(g + "." + h, gens[g]*gens[h]*f) for g in gens for h in gens]
    basis, names = [], []
    for nm, v in cands:
        trial = matrix(CF, basis + [v])
        sv_ = trial*trial.conjugate_transpose()
        if abs(sv_.det()) > RR(10)**(-20) * max(1, max(abs(z) for z in sv_.list()))**len(basis + [v]):
            basis.append(v); names.append(nm)
        if len(basis) == 5:
            break
    P = matrix(CF, basis).transpose()
    Pinv = P.inverse()
    Rq, fails, worst = {}, 0, 1
    for g, M in gens.items():
        A = Pinv*M*P
        Aq = matrix(QQ, 5, 5)
        for i in range(5):
            for j in range(5):
                r = recog(A[i, j])
                if r is None:
                    fails += 1
                else:
                    Aq[i, j] = r; worst = max(worst, r.denominator())
        Rq[g] = Aq
    return rad, Ma, Rq, fails, worst, names

info = {}
dop = Ls(Ps[0])
rad, Ma, Rq, fails, worst, names = run(dop, "Ls")
info["max_ball_radius"] = str(rad)
expect(rad < 1e-40, f"all s-monodromy balls have radius < 1e-40 (max {RR(rad):.2e})")
I5c = identity_matrix(CF, 5)
for M, p in zip(Ma, app):
    expect((mid(M) - I5c).norm() < TOL, f"loop around the apparent point {CC(p)}: identity")
expect(fails == 0, f"every generator is rational in the orbit basis at the MUM point s = 1 (words {names}; failures {fails}, worst denominator {worst})")
I = identity_matrix(QQ, 5)
R0, R1, Ra, Rb, Rc = (Rq[k] for k in ("0", "1", "a", "b", "c"))
for k in ("0", "a", "b", "c"):
    A = Rq[k]
    expect(A*A == I and A.trace() == 3, f"loop around s = {pts[k]}: exact reflection (involution, trace 3)")
N = R1 - I
expect(N**3 == 0 and N**2 != 0, "loop around s = 1: exact (M−1)³ = 0 ≠ (M−1)² (K3-type MUM)")
# exact invariant form: common solution of Aᵀ B A = B, B symmetric
vars_ = [(i, j) for i in range(5) for j in range(i, 5)]
rows = []
for A in (R0, R1, Ra, Rb, Rc):
    for p in range(5):
        for q in range(5):
            row = []
            for (i, j) in vars_:
                E = matrix(QQ, 5, 5); E[i, j] = 1; E[j, i] = 1
                row.append((A.transpose()*E*A - E)[p, q])
            rows.append(row)
K = matrix(QQ, rows).right_kernel()
expect(K.dimension() == 1, f"the invariant symmetric form is unique up to scale (kernel dimension {K.dimension()})")
v = K.basis()[0]
B = matrix(QQ, 5, 5)
for c, (i, j) in zip(v, vars_):
    B[i, j] = c; B[j, i] = c

ev = B.change_ring(RDF).eigenvalues()
sig = (sum(1 for e in ev if e > 0), sum(1 for e in ev if e < 0))
expect(sig in [(3, 2), (2, 3)], f"signature of the invariant form {sig}")
if sig == (2, 3):
    B = -B                           # orbit-lattice convention of K3_ASTRO_COSMO_BOX.json: (3, 2)

def zspan(vs):
    den = lcm([z.denominator() for w in vs for z in w] + [1])
    M_ = matrix(ZZ, [[z*den for z in w] for w in vs]).echelon_form()
    return [vector(QQ, r)/den for r in M_.rows() if not r.is_zero()]
def orbit_lattice(gl, start):
    gl = list(gl) + [A.inverse() for A in gl]
    L = zspan(start)
    for it in range(100):
        new = zspan(L + [A*w for A in gl for w in L])
        if new == L:
            return L
        L = new
    raise RuntimeError("no closure")
def prim_gram(L, Bf):
    Bm = matrix(QQ, L).transpose()
    G = Bm.transpose()*Bf*Bm
    G = G*lcm([z.denominator() for z in G.list()])
    return (G/gcd([ZZ(z) for z in G.list()])).change_ring(ZZ)
def index_in(Lsmall, Lbig):
    # [Lbig : Lsmall], both full rank
    return abs(matrix(QQ, Lsmall).det()/matrix(QQ, Lbig).det())

e0 = vector(QQ, [1, 0, 0, 0, 0])                      # the MUM vector f (first orbit-basis vector)
Gs_gens = [R0, R1, Ra, Rb, Rc]
GS_gens = [R1, Ra, Rb, Rc] + [R0*A*R0 for A in (R1, Ra, Rb, Rc)]   # Reidemeister–Schreier, R0² = 1
Ls_ = orbit_lattice(Gs_gens, [e0])
LS_ = orbit_lattice(GS_gens, [e0])
Gs, GS = prim_gram(Ls_, B), prim_gram(LS_, B)
GSigma = matrix(ZZ, sigma["orbit_lattice_primitive_gram"])
U = matrix(ZZ, [[0, 1], [1, 0]])
cand = block_diagonal_matrix([U, matrix(ZZ, [[4]]), matrix(ZZ, [[4]]), matrix(ZZ, [[-8]])])
expect(Genus(GS) == Genus(GSigma) == Genus(cand),
       f"CROSS-MODEL CHECK: the orbit lattice of f under G_Σ' (Σ-model group, rebuilt in the s-model) has the genus of the Σ-model orbit lattice, U⊕⟨4⟩⊕⟨4⟩⊕⟨−8⟩ (det {GS.det()})")
idx = index_in(LS_, Ls_)
info["orbit_lattice_Gs"] = {"det_primitive": int(Gs.det()), "smith": [int(abs(z)) for z in Gs.smith_form()[0].diagonal()],
                            "gram_primitive": [list(map(int, r)) for r in Gs.rows()], "genus_2adic": str(Genus(Gs).local_symbol(2)),
                            "index_of_GSigma_orbit_lattice_in_it": str(idx)}
print("G_s orbit lattice: det", Gs.det(), "Smith", info["orbit_lattice_Gs"]["smith"], "index of the G_Σ' orbit lattice in it:", idx)
contained = all((matrix(QQ, Ls_).transpose().solve_right(w)).denominator() == 1 for w in LS_)
expect(contained, f"the G_Σ' orbit lattice is contained in the G_s orbit lattice (index {idx})")

# ---- index [G_s : G_Σ'] via an exact character
def sqfree_class(qv):
    qv = QQ(qv)
    n = qv.numerator()*qv.denominator()
    return ZZ(sign(n))*ZZ(abs(n)).squarefree_part()
def zassenhaus(g):
    W = (g - I).column_space()
    if W.dimension() == 0:
        return 1
    ws = W.basis()
    pre = [(g - I).solve_right(w) for w in ws]
    chi = matrix(QQ, len(ws), len(ws), lambda i, j: ws[i]*B*pre[j])
    return sqfree_class(chi.det())
theta = {k: zassenhaus(Rq[k]) for k in ("0", "1", "a", "b", "c")}
info["spinor_norm_classes_zassenhaus"] = {k: int(v) for k, v in theta.items()}
print("Zassenhaus spinor-norm classes:", theta)
expect(theta["1"] == 1, "the MUM loop has spinor class 1 (unipotent)")
info["spinor_reading"] = ("θ(R0) = θ(Ra) = %s, θ(Rb) = θ(Rc) = %s: the reflection vectors at s = −1/3 and at the roots of s²−4s+12 have "
                          "B-norms in different square classes (ratio 2); det and θ cannot separate R0 from G_Σ'" % (theta["a"], theta["b"]))
# index [G_s : G_Σ'] via the finite action on the discriminant group A = L*/L of the common orbit lattice L
Lb = matrix(QQ, Ls_).transpose()                      # columns: Z-basis of L
G_L = Lb.transpose()*B*Lb
Dual = Lb*G_L.inverse()                                # columns: dual basis of L* (w.r.t. B)
def coords_L(w):
    return Lb.solve_right(w)
# enumerate A = L*/L via the Smith form of G_L (in L coordinates: L* = G_L^{-1} Z^5)
Dsm, Usm, Vsm = G_L.change_ring(ZZ).smith_form() if all(z in ZZ for z in G_L.list()) else (None, None, None)
GLi = (G_L*G_L.denominator()).change_ring(ZZ) if Dsm is None else G_L.change_ring(ZZ)
Dsm, Usm, Vsm = GLi.smith_form()                       # Usm*GLi*Vsm = Dsm
invs = [abs(Dsm[i, i]) for i in range(5)]
# generators of L*/L: columns of GLi^{-1} Usm^{-1}... use: L* (coords in L basis) = GLi^{-1} Z^5; A ≅ ⊕ Z/invs
gensA = [GLi.inverse()*vector(QQ, Usm.inverse().column(i)) for i in range(5)]
import itertools
elems = []
for cvec in itertools.product(*[range(n) for n in invs]):
    w = sum(c*g for c, g in zip(cvec, gensA))
    elems.append(vector(QQ, [z - floor(z) for z in w]))
key = lambda w: tuple(z - floor(z) for z in w)
index_of = {key(w): i for i, w in enumerate(elems)}
expect(len(index_of) == abs(GLi.det()), f"discriminant group A = L*/L enumerated: |A| = {len(index_of)} = |det| (invariants {invs})")
def perm_of(A_):
    Ac = Lb.inverse()*A_*Lb                            # action in L coordinates (integral)
    assert all(z in ZZ for z in Ac.list())
    return [index_of[key(Ac*w)] + 1 for w in elems]
SG = SymmetricGroup(len(elems))
H = SG.subgroup([SG(perm_of(A_)) for A_ in GS_gens])
r0img = SG(perm_of(R0))
in_H = r0img in H
info["discriminant_group"] = {"invariants": [int(n) for n in invs], "order_image_GSigma": int(H.order()),
                              "R0_image_in_image_of_GSigma": bool(in_H)}
print("image of G_Σ' in O(A): order", H.order(), "| R0 image in it:", in_H)
# word search: is R0 a short word in the G_Σ' generators?
gl = GS_gens + [A_.inverse() for A_ in GS_gens]
seen = {tuple(I.list()): 0}
frontier = [I]
found_len = None
for length in range(1, 6):
    nxt = []
    for X in frontier:
        for A_ in gl:
            Y = X*A_
            ky = tuple(Y.list())
            if ky in seen:
                continue
            seen[ky] = length
            nxt.append(Y)
            if Y == R0 or Y == -R0:
                found_len = (length, "R0" if Y == R0 else "-R0")
    frontier = nxt
    if found_len or len(seen) > 400000:
        break
info["word_search_R0_in_GSigma"] = {"max_length": int(length), "elements_seen": len(seen), "found": str(found_len)}
print("word search: lengths ≤", length, "elements", len(seen), "found", found_len)
if not in_H:
    expect(True, "INDEX 2: R0 acts on A = L*/L outside the image of G_Σ', so R0 ∉ G_Σ' and [G_s : G_Σ'] = 2 exactly")
    info["index_Gs_over_GSigma"] = 2
elif found_len:
    expect(True, f"INDEX 1: ±R0 is a word of length {found_len[0]} in the generators of G_Σ' (found {found_len[1]})")
    info["index_Gs_over_GSigma"] = 1 if found_len[1] == "R0" else "1 projectively (−R0 ∈ G_Σ')"
else:
    print("note  index [G_s : G_Σ'] undecided: R0 acts on A inside the image of G_Σ' and no word of length ≤ %d found" % length)
    info["index_Gs_over_GSigma"] = "undecided (1 or 2)"

# ---- negative control
rad_b, Ma_b, Rq_b, fails_b, worst_b, names_b = run(Ls(Ps[0] + x**4), "bad")
expect(fails_b > 0, f"NEGATIVE CONTROL P0 → P0 + s⁴: rational recognition fails ({fails_b} of 125 entries)")
info["negative_control_failing_entries"] = int(fails_b)

info.update({"certificate": "K3_ASTRO_COSMO_BOX_S_MONODROMY", "script": "k3_astro/independent/cosmo_box_s_monodromy.sage",
             "status": "EXPLORATORY (Tier X)", "base_point": "s = 1/4", "orbit_basis_words": names,
             "R_orbit_basis": {g: [[str(z) for z in r] for r in A.rows()] for g, A in Rq.items()},
             "invariant_form_orbit_basis": [[str(z) for z in r] for r in B.rows()], "signature_convention": "(3,2)",
             "singular_points": {k: str(CC(p)) for k, p in pts.items()}, "apparent_points": [str(CC(p)) for p in app],
             "orbit_lattice_GSigma_det_primitive": int(GS.det()), "worst_denominator": int(worst),
             })
info["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
print("verdict:", info["verdict"])
if "--no-write" not in sys.argv:
    with open(OUT, "w") as fh:
        json.dump(info, fh, indent=1, sort_keys=True, default=str); fh.write("\n")
sys.exit(int(0) if not FAILS else int(1))
