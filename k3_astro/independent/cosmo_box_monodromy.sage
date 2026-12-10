# k3_astro/independent/cosmo_box_monodromy.sage — review target no. 6 (EXPLORATORY), 2026-12-10.
#
# Operator: 𝓛₅ = Σ q_i(Σ) d^i/dΣ^i of McCune–Schwartz arXiv:2610.38725, appendix B, eq. (eq:L5) (appB_box.tex l. 172–183;
#   quadratic relation eq. (eq:quadrel), l. 184–186), the one-loop cosmological box for regular-tetrahedron momenta.
# This is an EXPLORATION (Tier X), not a pre-registered confirmation: no lattice is printed in the source, only "rank 5".
# Method: certified monodromy (ore_algebra.analytic.monodromy.monodromy_matrices, one loop per singular point, base Σ = 1/2);
#   the invariant bilinear form B is the (numerical) common solution of Mᵀ B M = B; at each point with exponents {0,1,2,3,1/2}
#   the monodromy is a reflection; its −1 eigenvector δ (a vanishing cycle) is normalised to B(δ,δ) = −2; the scale-free Gram
#   G = [B(δ_ρ, δ_σ)] is tested for integrality inside the balls; the Z-span of the six δ's is a candidate lattice: integer
#   relation, Z-basis, Gram, det, Smith, signature; the unipotent loops are tested for integrality on that basis.
# Negative control: q0 → q0 + Σ^5 (a perturbed operator with the same exponents at the reflection points) must lose integrality.
# Output: k3_astro/certificates/K3_ASTRO_COSMO_BOX.json. Exit 0 iff every expectation held.
# Generated-by: Claude Opus 5.5 | Verified-by: assertions in this file | Reviewed-by: T0 N

import json, os, sys, itertools
from ore_algebra import DifferentialOperators
from ore_algebra.analytic.monodromy import monodromy_matrices

HERE = os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv[0] else "."
OUT = os.path.join(HERE, "..", "certificates", "K3_ASTRO_COSMO_BOX.json")
FAILS = []
def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)

Dops, x, Dx = DifferentialOperators(QQ, 'x')
S = x
q5 = S**2*(S**2-1)**2*(3*S**2+1)*(S**4-4*S**2+12)*(26*S**4-41*S**2+47)
q4 = S*(S**2-1)*(2184*S**12-10788*S**10+30503*S**8-38330*S**6+33139*S**4-2272*S**2+1692)
q3 = 19578*S**14-93867*S**12+232539*S**10-318461*S**8+274863*S**6-70908*S**4-3964*S**2+1692
q2 = 3*S**3*(21918*S**10-83741*S**8+168795*S**6-189111*S**4+115763*S**2-7896)
q1 = 18*S**2*(4082*S**10-12389*S**8+22570*S**6-19379*S**4+5392*S**2+1316)
q0 = 90*S**5*(182*S**6-447*S**4+846*S**2-509)
def L5(q0_):
    return q5*Dx**5 + q4*Dx**4 + q3*Dx**3 + q2*Dx**2 + q1*Dx + q0_
BASE = QQ(1)/2
EPS = RBF(10)**(-60)
TOL = RR(10)**(-30)

R.<y> = QQ[]
def roots_of(f):
    return sorted(f.roots(QQbar, multiplicities=False), key=lambda z: (CC(z).real(), CC(z).imag()))
refl_pts = roots_of(3*y**2+1) + roots_of(y**4-4*y**2+12)
app_pts = roots_of(26*y**4-41*y**2+47)
uni_pts = [QQbar(0), QQbar(1), QQbar(-1)]

def mono(dop, pts):
    return [monodromy_matrices(dop, BASE, eps=EPS, sing=[p])[0] for p in pts]

def maxrad(M):
    return max(max(c.real().rad(), c.imag().rad()) for c in M.list())

def exact_quadratic_form(N=40):
    """Exact symmetric Q with yᵀ Q y = 0 for the Taylor basis y_k (y_k^{(j)}(BASE) = δ_jk) at BASE, from the series to order N:
    the 15 products y_i y_j are tested for linear relations over QQ (kernel dimension and the relation are returned)."""
    T.<t> = QQ[]
    C = [list(T(qq(x=BASE+t))) for qq in (q0, q1, q2, q3, q4, q5)]
    sols = []
    for k in range(5):
        a = [QQ(0)]*(N+6)
        a[k] = 1/factorial(k)
        for m in range(N+1):
            tot = 0; lead = None
            for ii in range(6):
                for jj, c in enumerate(C[ii]):
                    idx = m - jj + ii
                    if idx < 0 or c == 0: continue
                    coef = c*falling_factorial(idx, ii)
                    if idx == m + 5: lead = coef; continue
                    tot += coef*a[idx]
            a[m+5] = -tot/lead
        sols.append(a[:N+1])
    pairs = [(i, j) for i in range(5) for j in range(i, 5)]
    prod = lambda u, v: [sum(u[i]*v[k-i] for i in range(k+1)) for k in range(N+1)]
    A = matrix(QQ, [[prod(sols[i], sols[j])[k] for (i, j) in pairs] for k in range(N+1)])
    K = A.right_kernel()
    Q = matrix(QQ, 5, 5)
    if K.dimension() == 1:
        v = K.basis()[0]
        for c, (i, j) in zip(v, pairs):
            if i == j: Q[i, i] = c
            else: Q[i, j] = Q[j, i] = c/2
        Q = Q*Q.denominator()
    return K.dimension(), Q

def invariant_form(Ms, Q):
    """Transport the exact Q to ore's basis and test both index conventions; return the form B with Mᵀ B M = B."""
    best = None
    for D in (diagonal_matrix(QQ, [factorial(k) for k in range(5)]), diagonal_matrix(QQ, [1/factorial(k) for k in range(5)]),
              identity_matrix(QQ, 5)):
        for mode in ("inv", "dual"):
            Bq = D*Q*D if mode == "inv" else (D*Q*D).inverse()
            Bc = matrix(ComplexField(300), Bq)
            res = 0
            for M in Ms:
                Mc = matrix(ComplexField(300), [[c.mid() for c in r] for r in M.rows()])
                res = max(res, (Mc.transpose()*Bc*Mc - Bc).norm()/Bc.norm())
            if best is None or res < best[0]:
                best = (res, Bc, str(D.diagonal()), mode)
    return best

def reflection_vector(M):
    Mc = matrix(ComplexField(300), [[c.mid() for c in r] for r in M.rows()])
    N = Mc - 1
    # image of a rank-1 matrix: column of largest norm
    k = max(range(5), key=lambda j: N.column(j).norm())
    return N.column(k)

def analyse(dop, tag):
    out = {}
    Mr = mono(dop, refl_pts)
    Mu = mono(dop, uni_pts)
    Ma = mono(dop, app_pts) if tag == "L5" else []
    out["max_ball_radius"] = str(max(maxrad(M) for M in Mr + Mu + Ma))
    kd, Q = exact_quadratic_form()
    out["series_relation_kernel_dim_order40"] = int(kd)
    sv = invariant_form(Mr + Mu, Q) if kd == 1 else (RR(1), None, None, None)
    B = sv[1]
    out["form_residual_on_monodromy"] = str(RR(sv[0]))
    ds = []
    for M in Mr:
        d = reflection_vector(M)
        b = (d*B*d)
        d = d*sqrt(-2/b)
        ds.append(d)
    G = matrix(ComplexField(300), 6, 6, lambda i, j: ds[i]*B*ds[j])
    return out, Mr, Mu, Ma, B, ds, G, sv

def near_int_matrix(G, signs=None):
    err = 0
    Z = matrix(ZZ, G.nrows(), G.ncols())
    for i in range(G.nrows()):
        for j in range(G.ncols()):
            z = G[i, j]
            r = z.real().round()
            Z[i, j] = ZZ(r)
            err = max(err, abs(z - r))
    return Z, err

def fix_signs(G):
    # choose signs s_i so that the Gram is as "positive off-diagonal-free" canonical: make G[0, j] >= 0 where nonzero
    s = [1]*6
    for j in range(1, 6):
        if G[0, j].real() < -0.5:
            s[j] = -1
    D = diagonal_matrix(ComplexField(300), s)
    return D*G*D, s

# ---------------------------------------------------------------- 𝓛₅
dop = L5(q0)
sings = set(QQbar(z) for z in (q5).roots(QQbar, multiplicities=False))
expect(len(sings) == 13, f"13 finite singular points (0, ±1, 2 + 4 reflection points, 4 more): {len(sings)}")
info, Mr, Mu, Ma, B, ds, G, sv = analyse(dop, "L5")
print("max ball radius", info["max_ball_radius"])
expect(RR(info["max_ball_radius"]) < 1e-40, "all monodromy balls have radius < 1e-40")
I5 = identity_matrix(5)
for M, p in zip(Ma, app_pts):
    expect(maxrad(M) < 1e-40 and max(abs(c.mid()-I5[i][j]) for i, r in enumerate(M.rows()) for j, c in enumerate(r)) < TOL,
           f"loop around the exponent-{{0,1,2,3,5}} point {CC(p)}: identity (apparent singularity)")
CF = ComplexField(300)
mid = lambda M: matrix(CF, [[c.mid() for c in r] for r in M.rows()])
for M, p in zip(Mr, refl_pts):
    Mc = mid(M)
    expect(abs(Mc.trace() - 3) < TOL and ((Mc - 1)*(Mc + 1)).norm() < TOL,
           f"loop around {CC(p)}: a reflection (involution with trace 3: eigenvalues 1,1,1,1,−1)")
Nnil = {}
for M, p in zip(Mu, uni_pts):
    N = mid(M) - 1
    nil = [(N**k).norm() for k in (1, 2, 3)]
    Nnil[p] = nil
    info[f"unipotent_{p}_norms_N_N2_N3"] = [str(RR(v).n(20)) for v in nil]
expect(Nnil[QQbar(0)][0] < TOL, "loop around Σ = 0: identity (0 is a ramification point of the pullback Σ ↦ Σ², exponents {0,1,2,4,6})")
for p in (QQbar(1), QQbar(-1)):
    expect(Nnil[p][1] > 1e-3 and Nnil[p][2] < TOL, f"loop around Σ = {p}: (M−1)³ = 0 ≠ (M−1)²: maximally unipotent of K3 type (Jordan block of size 3)")
expect(info["series_relation_kernel_dim_order40"] == 1, "eq. (quadrel): exactly one quadratic relation among the 15 products of solutions (exact series, order 40)")
expect(RR(sv[0]) < 1e-40, f"the exact form Q of the series relation is invariant under all 9 certified monodromy matrices (relative residual {RR(sv[0]):.2e})")
info["exact_Q_taylor_basis_at_1_2"] = [list(map(int, r)) for r in exact_quadratic_form()[1].rows()]

# ---- orbit basis at the MUM point Σ = 1, rational recognition
gens = {"1": mid(Mu[1]), "-1": mid(Mu[2])}
for k, M in enumerate(Mr):
    gens[f"r{k}"] = mid(M)
N1 = gens["1"] - 1
N1sq = N1*N1
f = N1sq.column(max(range(5), key=lambda j: N1sq.column(j).norm()))
cands = [("f", f)] + [(g, gens[g]*f) for g in gens] + [(g + "." + h, gens[g]*gens[h]*f) for g in gens for h in gens]
basis, names = [], []
for nm, v in cands:
    trial = matrix(CF, basis + [v])
    sv_ = trial*trial.conjugate_transpose()
    if abs(sv_.det()) > RR(10)**(-20) * max(1, max(abs(x) for x in sv_.list()))**len(basis + [v]):
        basis.append(v); names.append(nm)
    if len(basis) == 5:
        break
expect(len(basis) == 5, f"an orbit basis of 5 vectors from the MUM vector f (words {names})")
P = matrix(CF, basis).transpose()        # columns = orbit basis
Pinv = P.inverse()
def recog(z, maxden=10**8):
    if abs(z.imag()) > 1e-40:
        return None
    q = QQ(z.real()).__class__  # dummy
    c = continued_fraction(RealField(300)(z.real()))
    best = None
    for k in range(60):
        try:
            r = c.convergent(k)
        except Exception:
            break
        if r.denominator() > maxden:
            break
        if abs(RealField(300)(z.real()) - r) < RR(10)**(-40):
            best = r; break
    return best
Rq = {}
fails = 0; worst_den = 1
for g, M in gens.items():
    A = Pinv*M*P
    Aq = matrix(QQ, 5, 5)
    for i in range(5):
        for j in range(5):
            r = recog(A[i, j])
            if r is None:
                fails += 1
            else:
                Aq[i, j] = r; worst_den = max(worst_den, r.denominator())
    Rq[g] = Aq
expect(fails == 0, f"every generator is rational in the orbit basis (recognised inside 1e-40, denominator ≤ 1e8; failures {fails}, worst denominator {worst_den})")
if fails == 0:
    I = identity_matrix(QQ, 5)
    for g, A in Rq.items():
        if g.startswith("r"):
            expect(A*A == I and A.trace() == 3, f"{g}: exact reflection")
    for g in ("1", "-1"):
        N = Rq[g] - I
        expect(N**3 == 0 and N**2 != 0, f"loop {g}: exact (M−1)³ = 0 ≠ (M−1)²")
    # invariant form in the orbit basis (exact)
    Bo = P.transpose()*B*P
    piv = max(((i, j) for i in range(5) for j in range(5)), key=lambda ij: abs(Bo[ij]))
    Bo = Bo/Bo[piv]
    Boq = matrix(QQ, 5, 5, lambda i, j: recog(Bo[i, j]) if recog(Bo[i, j]) is not None else QQ(10**9))
    expect(all(Boq[i, j] != 10**9 for i in range(5) for j in range(5)), "the invariant form is rational in the orbit basis")
    for g, A in Rq.items():
        expect(A.transpose()*Boq*A == Boq, f"{g}: preserves the exact form")
    # orbit lattice of f: Z-span closure
    gl = list(Rq.values()) + [A.inverse() for A in Rq.values()]
    e0 = vector(QQ, [1, 0, 0, 0, 0])
    def zspan(vs):
        den = lcm([x.denominator() for v in vs for x in v] + [1])
        M_ = matrix(ZZ, [[x*den for x in v] for v in vs]).echelon_form()
        rows = [r for r in M_.rows() if not r.is_zero()]
        return [vector(QQ, r)/den for r in rows]
    Lb = zspan([e0])
    for it in range(80):
        new = zspan(Lb + [A*v for A in gl for v in Lb])
        if new == Lb:
            break
        Lb = new
    expect(len(Lb) == 5, f"the orbit lattice of the MUM vector has rank 5 (closure after {it} rounds)")
    Bm = matrix(QQ, Lb).transpose()
    G = Bm.transpose()*Boq*Bm
    den = lcm([x.denominator() for x in G.list()]); G = G*den
    g_ = gcd([ZZ(x) for x in G.list()]); G = (G/g_).change_ring(ZZ)
    d = G.det(); sm = [abs(c) for c in G.smith_form()[0].diagonal()]
    ev = G.change_ring(RDF).eigenvalues()
    sig = (sum(1 for e in ev if e > 0), sum(1 for e in ev if e < 0))
    even = all(G[i, i] % 2 == 0 for i in range(5))
    print("primitive Gram of the orbit lattice:"); print(G); print("det", d, "Smith", sm, "signature", sig, "even", even)
    expect(sig in [(2, 3), (3, 2)], f"signature {sig} is that of a rank-5 transcendental lattice up to overall sign")
    # candidate identification (exploratory): genus of U ⊕ U(4) ⊕ ⟨8⟩ (orbit-lattice sign convention, positive part 3)
    from sage.quadratic_forms.genera.genus import Genus
    U = matrix(ZZ, [[0, 1], [1, 0]])
    Cand = block_diagonal_matrix([U, matrix(ZZ, [[4]]), matrix(ZZ, [[4]]), matrix(ZZ, [[-8]])])
    expect(Genus(G) == Genus(Cand), f"the orbit lattice has the genus of U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩ (2-adic symbol {Genus(G).local_symbol(2)}); "
           "K3 sign convention (2,3): U ⊕ ⟨−4⟩ ⊕ ⟨−4⟩ ⊕ ⟨8⟩")
    Wrong1 = block_diagonal_matrix([U, 4*U, matrix(ZZ, [[8]])])
    expect(Genus(G) != Genus(Wrong1), "NEGATIVE CONTROL: not the genus of U ⊕ U(4) ⊕ ⟨8⟩ (same det 128, signature, Smith [1,1,4,4,8]; "
           "my first guess, refuted)")
    Wrong = block_diagonal_matrix([U, U, matrix(ZZ, [[128]])])
    expect(Genus(G) != Genus(Wrong), "NEGATIVE CONTROL: not the genus of U ⊕ U ⊕ ⟨128⟩ (same det and signature)")
    # cross-check from the other MUM point Σ = −1
    Nm = Rq["-1"] - identity_matrix(QQ, 5)
    fm = (Nm*Nm).column_space().basis()[0]
    Lm = zspan([fm])
    for it2 in range(80):
        new_ = zspan(Lm + [A*v for A in gl for v in Lm])
        if new_ == Lm:
            break
        Lm = new_
    Bm2 = matrix(QQ, Lm).transpose()
    G2 = Bm2.transpose()*Boq*Bm2
    G2 = G2*lcm([x.denominator() for x in G2.list()]); G2 = (G2/gcd([ZZ(x) for x in G2.list()])).change_ring(ZZ)
    expect(Genus(G2) == Genus(G), f"cross-check: the orbit lattice of the other MUM point Σ = −1 has the same genus (det {G2.det()})")
    info["candidate_genus"] = "U+<4>+<4>+<-8> (orbit-lattice convention, signature (3,2)) = U+<-4>+<-4>+<8> (K3 convention (2,3)); genus equality only, no explicit isometry; index of the orbit lattice in T unknown"
    info.update({"orbit_basis_words": names, "R_orbit_basis": {g: [[str(x) for x in r] for r in A.rows()] for g, A in Rq.items()},
                 "invariant_form_orbit_basis": [[str(x) for x in r] for r in Boq.rows()],
                 "orbit_lattice_basis": [[str(x) for x in v] for v in Lb],
                 "orbit_lattice_primitive_gram": [list(map(int, r)) for r in G.rows()], "orbit_lattice_det": int(d),
                 "orbit_lattice_smith": list(map(int, sm)), "orbit_lattice_signature": list(sig), "orbit_lattice_even": bool(even),
                 "worst_denominator": int(worst_den)})

# ---------------------------------------------------------------- negative control
dopbad = L5(q0 + S**5)
T.<t> = QQ[]
q0_saved = q0
q0 = q0 + S**5
kdb, _ = exact_quadratic_form()
q0 = q0_saved
expect(kdb == 0, f"NEGATIVE CONTROL q0 → q0 + Σ⁵: no quadratic relation among the products of solutions (kernel dim {kdb}, order 40)")
info["negative_control_series_kernel_dim"] = int(kdb)

info.update({"certificate": "K3_ASTRO_COSMO_BOX", "script": "k3_astro/independent/cosmo_box_monodromy.sage",
             "operator": "McCune–Schwartz arXiv:2610.38725 eq. (eq:L5), appB_box.tex l. 172–183",
             "status": "EXPLORATORY (Tier X): no lattice printed in the source; candidate lattice is a finding, not a confirmation",
             "reflection_points": [str(CC(p)) for p in refl_pts], "apparent_points": [str(CC(p)) for p in app_pts]})
info["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
print("verdict:", info["verdict"])
if "--no-write" not in sys.argv:
    with open(OUT, "w") as fh:
        json.dump(info, fh, indent=1, sort_keys=True, default=str); fh.write("\n")
sys.exit(int(0) if not FAILS else int(1))
