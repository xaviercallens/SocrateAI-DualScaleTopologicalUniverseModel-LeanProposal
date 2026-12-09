# Independent re-derivation of the claims of docs/k3_astro_outreach/ARTICLE_DRAFT.md
# Written without reading the authors' checkers. Operators transcribed from page images.
# Run: sage verify_k3_astro.sage   -> writes INDEPENDENT_VERIFICATION.json next to this file.
import json, os, sys

R = PolynomialRing(QQ, 'z'); z = R.gen(); K = FractionField(R); zK = K(z)
TT = PolynomialRing(QQ, 'T'); T = TT.gen()

# ---------- differential operators in d/dz: list [c0,...,cN] = sum c_i D^i ----------
def norm(L):
    L = [K(c) for c in L]
    while len(L) > 1 and L[-1] == 0: L.pop()
    return L
def dk(f, k):
    for _ in range(k): f = f.derivative()
    return f
def compose(A, B):
    A = norm(A); B = norm(B); res = [K(0)]*(len(A)+len(B))
    for i, a in enumerate(A):
        if a == 0: continue
        for j, b in enumerate(B):
            for k in range(i+1):
                res[i-k+j] += a*binomial(i, k)*dk(b, k)
    return norm(res)
def add(A, B):
    n = max(len(A), len(B)); A = list(A)+[0]*(n-len(A)); B = list(B)+[0]*(n-len(B))
    return norm([a+b for a, b in zip(A, B)])
def scal(c, A): return norm([K(c)*a for a in A])
def monic(L): L = norm(L); return [c/L[-1] for c in L]
def is_zero(L): return all(c == 0 for c in norm(L))
THETA = [K(0), zK]
def theta_poly_op(P):  # P in QQ[T] -> operator P(theta)
    res = [K(0)]; pw = [K(1)]
    for i, c in enumerate(list(P)):
        res = add(res, scal(c, pw)); pw = compose(THETA, pw)
    return res
def thetaform_to_op(TF):  # TF: dict j -> P_j(T), meaning sum z^j P_j(theta)
    res = [K(0)]
    for j, P in TF.items():
        res = add(res, scal(zK**j, theta_poly_op(P)))
    return res
def adjoint(L):  # L* = sum (-D)^i o a_i
    res = [K(0)]
    for i, a in enumerate(norm(L)):
        res = add(res, scal((-1)**i, compose([K(0)]*i+[K(1)], [a])))
    return res
def opstr(L): return [str(c) for c in norm(L)]

# ---------- symmetric square from scratch ----------
# For y'' = -b1 y' - b0 y: forms in basis (y^2, y y', y'^2); derive, then solve linear relation.
def Dform(v, b1, b0):
    al, be, ga = v
    # d(y^2)=2yy'; d(yy')=y'^2 - b1 yy' - b0 y^2; d(y'^2)= -2 b1 y'^2 - 2 b0 y y'
    return (al.derivative() - be*b0,
            be.derivative() + 2*al - be*b1 - 2*ga*b0,
            ga.derivative() + be - 2*ga*b1)
def sym2(L2):
    L2 = monic(L2); b0, b1 = L2[0], L2[1]
    v = [(K(1), K(0), K(0))]
    for _ in range(3): v.append(Dform(v[-1], b1, b0))
    M = matrix(K, [list(v[0]), list(v[1]), list(v[2])]).transpose()
    sol = M.solve_right(vector(K, list(v[3])))  # v3 = s0 v0 + s1 v1 + s2 v2
    return [-sol[0], -sol[1], -sol[2], K(1)]
def forced_partner(L3):
    L3 = monic(L3); a1, a2 = L3[1], L3[2]
    b1 = a2/3
    S0 = sym2([K(0), b1, K(1)]); S1 = sym2([K(1), b1, K(1)])
    lin = S1[1]-S0[1]  # coefficient of b0 in a1 (expected constant 4)
    assert lin.derivative() == 0
    b0 = (a1 - S0[1])/lin
    P = [b0, b1, K(1)]
    resid = add(sym2(P), scal(-1, L3))
    return P, is_zero(resid), [str(c) for c in resid], str(lin)

# ---------- theta-form helpers ----------
def tf_clean(TF): return {j: TT(P) for j, P in TF.items() if TT(P) != 0}
def op_to_thetaform(L):  # L with polynomial coeffs in z
    TF = {}
    for k, c in enumerate(norm(L)):
        c = R(c); ff = prod([T - i for i in range(k)]) if k > 0 else TT(1)
        for m, cm in enumerate(list(c)):
            if cm != 0: TF[m-k] = TF.get(m-k, TT(0)) + cm*ff
    return tf_clean(TF)
def tf_gauge(TF, al):  # operator on F where y = z^al F, left factor z^-al removed
    return tf_clean({j: P(T+al) for j, P in TF.items()})
def tf_invert(TF):  # z -> 1/z: theta -> -theta
    return tf_clean({-j: P(-T) for j, P in TF.items()})
def tf_scale(TF, lam):  # z = lam*w
    return tf_clean({j: lam**j*P for j, P in TF.items()})
def tf_shift(TF):
    m = min(TF); return {j-m: P for j, P in TF.items()}
def tf_str(TF): return {str(j): str(P) for j, P in sorted(TF.items())}
def holo_series(TF, N):
    u = [QQ(1)]
    for n in range(1, N+1):
        s = sum(TF[j](n-j)*u[n-j] for j in TF if j >= 1 and n-j >= 0)
        u.append(-s/TF[0](n))
    return u

out = {}
def rec(key, claim, method, verdict, **kw):
    d = {"claim": claim, "method": method, "verdict": verdict}; d.update(kw); out[key] = d

# ---------- transcriptions (from page images) ----------
KNSP8 = tf_clean({0: (2*T-1)**3, 1: -4*T*(4*T**2+1), 2: (2*T+1)**3})          # KNSP (8), z = x^2
APERY = tf_clean({0: T**3, 1: -(2*T+1)*(17*T**2+17*T+5), 2: (T+1)**3})          # KNSP (14) = Vanhove (68)
L1_4 = tf_clean({0: T**4, 1: -2**8*(T+QQ(1)/2)**4})                               # KNSP (10) = Vanhove (70)
L2_4 = tf_clean({0: T**4, 3: -2**30*(T+QQ(1)/2)**4,
                 1: -2**4*(192*T**4+128*T**3+112*T**2+48*T+7),
                 2: 2**14*(192*T**4+256*T**3+208*T**2+64*T+7)})                    # KNSP (17) = Vanhove (72)
V54 = [K(4*(2*z**2-1))/(z*(z**2-1)**2), K(19*z**4-16*z**2+1)/(z**2*(z**2-1)**2),
       K(3*(3*z**2-1))/(z*(z**2-1)), K(1)]                                         # Vanhove (54), variable x (named z here)
V55 = [K(1)/(z**2-1), K(3*z**2-1)/(z*(z**2-1)), K(1)]                              # Vanhove (55), variable x
V69 = tf_clean({0: T**2, 1: -QQ(1)/2*(68*T**2+34*T+5), 2: (T+QQ(1)/2)**2})        # Vanhove (69)
BKV = [K(z-4), K(7*z**2-68*z+64), K(6*z*(z**2-15*z+32)), K(z**2*(z-4)*(z-16))]     # BKV (2.2.2), variable t (named z)
LEG = tf_clean({0: T**2, 1: -(T+QQ(1)/2)**2})

# ---------- C0: transcription consistency (54) vs (8) under z=x^2, y_KNSP = x*y54 ----------
# z^j P(theta_z) with theta_z = theta_x/2, z = x^2 ; then gauge y = x F
tf54 = tf_gauge(tf_clean({2*j: P(T/2) for j, P in KNSP8.items()}), 1)
ok0 = is_zero(add(monic(thetaform_to_op(tf54)), scal(-1, monic(V54))))
rec("C0_transcription_54_vs_8", "Vanhove (54) is the pull-back of KNSP (8) under z=x^2 with y_KNSP = x*y54",
    "theta-form substitution theta_z=theta_x/2, z^j->x^{2j}, gauge by x; compare monic d/dx forms", "CONFIRMED" if ok0 else "REFUTED")

# ---------- C1 / C2: symmetric squares and forced partners ----------
ops3 = {"KNSP8": monic(thetaform_to_op(KNSP8)), "Vanhove54": monic(V54),
        "Apery14": monic(thetaform_to_op(APERY)), "BKV222": monic(BKV)}
partners = {}; c1 = {}
for name, L in ops3.items():
    P, ok, resid, lin = forced_partner(L); partners[name] = P
    c1[name] = {"is_sym2": ok, "partner_monic_coeffs_[b0,b1,1]": opstr(P), "a1_linear_coeff_in_b0": lin}
rec("C1_sym_squares", "KNSP (8), Vanhove (54), Apery KNSP (14), BKV (2.2.2) are each Sym^2 of a 2nd-order operator (monic, i.e. up to left factor)",
    "monic L3; forced partner b1=a2/3, b0 from a1 (Sym^2 built from scratch by reducing D^k(y^2) mod y''=-b1y'-b0y); test Sym^2(partner)==L3 exactly",
    "CONFIRMED" if all(v["is_sym2"] for v in c1.values()) else "REFUTED", details=c1)

eq55 = is_zero(add(partners["Vanhove54"], scal(-1, monic(V55))))
eq69 = is_zero(add(partners["Apery14"], scal(-1, monic(thetaform_to_op(V69)))))
leg_plain = is_zero(add(partners["KNSP8"], scal(-1, monic(thetaform_to_op(LEG)))))
leg_g = is_zero(add(partners["KNSP8"], scal(-1, monic(thetaform_to_op(tf_gauge(LEG, -QQ(1)/4))))))
# tf_gauge(LEG,-1/4): operator annihilating z^{1/4} * (Legendre solutions)
rec("C2_forced_partners", "partner(54)=(55) exactly; partner(Apery)=Vanhove (69) exactly; partner(KNSP 8)=Legendre only after y -> z^{1/4} y",
    "compare monic d/dz forms exactly", "CONFIRMED" if (eq55 and eq69 and (not leg_plain) and leg_g) else "REFUTED",
    partner54_eq_55=eq55, partnerApery_eq_69=eq69, partnerKNSP8_eq_Legendre_ungauged=leg_plain,
    partnerKNSP8_eq_z14_gauged_Legendre=leg_g, partnerKNSP8_theta_form=tf_str(op_to_thetaform(scal(lcm([c.denominator() for c in partners["KNSP8"]]), partners["KNSP8"]))))

# ---------- C3: Gorodetsky family, parameters derived ----------
def fit_family(TF):
    TF = tf_shift(TF)
    P0 = TF[0]; lc = P0.leading_coefficient(); TF = {j: P/lc for j, P in TF.items()}
    if TF[0] != T**3 or set(TF) - {0, 1, 2}: return None, tf_str(TF)
    A, B, C, D = var('A B C D')
    P1 = TF.get(1, TT(0)); P2 = TF.get(2, TT(0))
    e1 = (P1 + (2*T+1)*(A*T**2+A*T+B)); e2 = (P2 - C*(T+1)**3 - D*(T+1))
    eqs = [SR(e1).expand().coefficient(SR(T), i) == 0 for i in range(4)] + \
          [SR(e2).expand().coefficient(SR(T), i) == 0 for i in range(4)]
    s = solve(eqs, A, B, C, D, solution_dict=True)
    if not s: return None, tf_str(TF)
    s = s[0]; return tuple(QQ(s[v]) for v in (A, B, C, D)), tf_str(TF)
def triple_root(P):
    r = [(rt, m) for rt, m in P.roots(QQ) if m == P.degree()]
    return r[0][0] if r else None
res3 = {}
# Apery: no transformation
pA, _ = fit_family(APERY); res3["Apery"] = {"params": str(pA), "gauge_alpha": "0", "scale": "1"}
# BKV: t = 1/z, then gauge alpha = triple root of new P0
tfB = tf_shift(tf_invert(op_to_thetaform(BKV)))
alB = triple_root(tfB[0]); tfBg = tf_shift(tf_gauge(tfB, alB))
pB, sB = fit_family(tfBg); res3["BKV"] = {"params": str(pB), "gauge_alpha(y=z^alpha F)": str(alB), "scale": "1", "theta_form": sB}
# KNSP (8): gauge alpha = triple root of P0, then z = lam w with lam=2
alK = triple_root(KNSP8[0]); tfKg = tf_gauge(KNSP8, alK)
pK1, _ = fit_family(tfKg); pK2, sK2 = fit_family(tf_scale(tfKg, 2))
res3["KNSP8"] = {"params_z=w": str(pK1), "params_z=2w": str(pK2), "gauge_alpha(y=z^alpha F)": str(alK), "theta_form_z=2w": sK2}
okC3 = (pA == (17, 5, 1, 0) and alB == 1 and pB == (10, 4, 64, 0) and alK == QQ(1)/2 and pK2 == (2, 1, 4, 0))
rec("C3_gorodetsky_family", "Apery=(17,5,1,0) untransformed; BKV=(10,4,64,0) after t=1/z, y=z F; KNSP8=(2,1,4,0) after y=z^{1/2}F, z=2w",
    "theta-form transforms; gauge exponent derived as the triple root of the theta^0 coefficient (forces P0 = theta^3); (a,b,c,d) solved from linear equations, residual terms checked absent. Note family is closed under z->lam z: (a,b,c,d)->(lam a,lam b,lam^2 c,lam^2 d), so the scale 2 is a choice, not forced",
    "CONFIRMED" if okC3 else "REFUTED", details=res3)

# ---------- C4: series ----------
N4 = 60
def gor(a, b, c, d): return tf_clean({0: T**3, 1: -(2*T+1)*(a*T**2+a*T+b), 2: c*(T+1)**3+d*(T+1)})
uA = holo_series(gor(17, 5, 1, 0), N4); uD = holo_series(gor(10, 4, 64, 0), N4)
apery = [sum(binomial(n, k)**2*binomial(n+k, k)**2 for k in range(n+1)) for n in range(N4+1)]
domb = [sum(binomial(n, k)**2*binomial(2*k, k)*binomial(2*n-2*k, n-k) for k in range(n+1)) for n in range(N4+1)]
okA = uA == apery; okD = uD == domb
# also: series of transformed BKV / KNSP8 equal those of the fitted member (consistency)
rec("C4_series", "holomorphic series of (17,5,1,0) = Apery numbers; of (10,4,64,0) = Domb numbers",
    "recurrence from theta-form, u0=1, exact rationals, compared term by term", "CONFIRMED" if (okA and okD) else "REFUTED",
    N=N4, apery_match=okA, domb_match=okD, first_terms_apery=[str(x) for x in uA[:5]], first_terms_domb=[str(x) for x in uD[:5]])

# ---------- C5 ----------
N5 = 50
u1 = holo_series(L1_4, N5); ok5 = u1 == [binomial(2*n, n)**4 for n in range(N5+1)]
rec("C5_L1_4_period", "holomorphic period of L1^(4) = sum C(2n,n)^4 z^n", "recurrence, exact", "CONFIRMED" if ok5 else "REFUTED",
    N=N5, first_terms=[str(x) for x in u1[:4]])

# ---------- C6: self-adjointness eq. (6): L* o c = (-1)^{n+1} c o L, L monic order n+1 ----------
def sa_report(L, c, sign):
    L = monic(L); Ls = adjoint(L)
    lhs = compose(Ls, [c]); rhs = scal(sign, compose([c], L))
    rev_l = compose([c], Ls); rev_r = scal(sign, compose(L, [c]))
    return {"Lstar_o_c_eq_sign_c_o_L": is_zero(add(lhs, scal(-1, rhs))),
            "c_o_Lstar_eq_sign_L_o_c": is_zero(add(rev_l, scal(-1, rev_r)))}
L1m = monic(thetaform_to_op(L1_4)); L2m = monic(thetaform_to_op(L2_4)); L8m = monic(thetaform_to_op(KNSP8))
c_print_L1 = K(16)/(z**3*(1-2**8*z)); c_recip_L1 = K(z**3*(1-2**8*z))
c_print_8 = K(4)/(z*(1-z)**2); c_recip_8 = K(z*(1-z)**2)
c_L2 = K(z**3*(1-2**10*z))
rule = lambda L, c, N: (c.derivative()/c == 2*L[N-1]/N)
c6 = {
 "L1_4_printed": dict(sa_report(L1m, c_print_L1, 1), dlog_rule=bool(rule(L1m, c_print_L1, 4))),
 "L1_4_reciprocal": dict(sa_report(L1m, c_recip_L1, 1), dlog_rule=bool(rule(L1m, c_recip_L1, 4))),
 "KNSP8_printed(sign -1)": dict(sa_report(L8m, c_print_8, -1), dlog_rule=bool(rule(L8m, c_print_8, 3))),
 "KNSP8_reciprocal(sign -1)": dict(sa_report(L8m, c_recip_8, -1), dlog_rule=bool(rule(L8m, c_recip_8, 3))),
 "L2_4_z3(1-2^10z)": dict(sa_report(L2m, c_L2, 1), dlog_rule=bool(rule(L2m, c_L2, 4))),
}
okC6 = (not c6["L1_4_printed"]["Lstar_o_c_eq_sign_c_o_L"] and c6["L1_4_printed"]["c_o_Lstar_eq_sign_L_o_c"]
        and c6["L1_4_reciprocal"]["Lstar_o_c_eq_sign_c_o_L"]
        and not c6["KNSP8_printed(sign -1)"]["Lstar_o_c_eq_sign_c_o_L"] and c6["KNSP8_printed(sign -1)"]["c_o_Lstar_eq_sign_L_o_c"]
        and c6["KNSP8_reciprocal(sign -1)"]["Lstar_o_c_eq_sign_c_o_L"] and c6["L2_4_z3(1-2^10z)"]["Lstar_o_c_eq_sign_c_o_L"])
rec("C6_self_adjointness", "printed c for L1^(4) (and for KNSP 8) fails L*oc=(-1)^{n+1} coL but satisfies the reversed coL* = (-1)^{n+1} Loc; reciprocal c satisfies eq.(6); L2^(4) works with c=z^3(1-2^10 z)",
    "L monic in d/dz, L* = sum (-D)^i a_i, exact operator identities; sign (-1)^{n+1} read from eq.(6) image (+1 for order 4, -1 for order 3)",
    "CONFIRMED" if okC6 else "REFUTED", details=c6)

# ---------- C7: instanton numbers ----------
def instantons(TF, kappa, N):
    # Frobenius: sum_n u_n(e) z^{n+e}, u_0=1, e^4=0; f_k = coeff of e^k
    E = PolynomialRing(QQ, 'e').quotient(PolynomialRing(QQ, 'e').gen()**4, 'e'); e = E.gen()
    u = [E(1)]
    for n in range(1, N+1):
        acc = E(0)
        for j in TF:
            if j >= 1 and n-j >= 0:
                acc += E(TF[j](PolynomialRing(QQ, 'e').gen() + (n-j))) * u[n-j]
        u.append(-acc * E(TF[0](PolynomialRing(QQ, 'e').gen() + n))**(-1))
    S = PowerSeriesRing(QQ, 'z', default_prec=N+1); zz = S.gen()
    f = [S([u[n].lift()[k] for n in range(N+1)], prec=N+1) for k in range(3)]
    th = lambda g: zz*g.derivative()
    g1 = f[1]/f[0]; g2 = f[2]/f[0]
    h = (g1 + th(g2))/(1 + th(g1))
    Kz = (1 + th(h))/(1 + th(g1))
    qz = zz*exp(g1)                       # q = exp(varpi1/varpi0)
    zq = qz.reverse()                     # z(q)
    Kq = Kz(zq)                           # Y/kappa as series in q
    integral_mirror = all(c in ZZ for c in list(zq)) and all(c in ZZ for c in list(qz))
    nd = {}
    for m in range(1, N+1):
        rest = kappa*Kq[m] - sum(d**3*nd[d] for d in divisors(m) if d < m)
        nd[m] = rest/m**3
    return nd, list(f[0])[:4], integral_mirror
N7 = 50
nd2, p2, im2 = instantons(L2_4, 4, N7)
nd1, p1, im1 = instantons(L1_4, 16, N7)
int2 = all(v in ZZ for v in nd2.values()); int1 = all(v in ZZ for v in nd1.values())
first2 = [str(nd2[d]) for d in (1, 2, 3)]; first1 = [str(nd1[d]) for d in (1, 2, 3)]
ok7 = int2 and int1 and first2 == ['-640', '-27680', '-2158720'] and first1 == ['512', '9728', '416256']
rec("C7_instantons", "genus-0 instanton numbers integral to order >=20; L2^(4) kappa=4: -640,-27680,-2158720; L1^(4) kappa=16: 512,9728,416256",
    "Frobenius basis varpi_k = sum_j log^j/j! f_{k-j} (f_0(0)=1,f_{k>0}(0)=0); q = exp(varpi1/varpi0) (no sign twist); Y = kappa*theta_q^2(varpi2/varpi0) = kappa + sum_d n_d d^3 q^d/(1-q^d); Moebius-type inversion",
    "CONFIRMED" if ok7 else "REFUTED", N=N7,
    L2_4={"n_1..5": [str(nd2[d]) for d in range(1, 6)], "all_integral": int2, "mirror_map_integral": im2, "period_first": [str(x) for x in p2]},
    L1_4={"n_1..5": [str(nd1[d]) for d in range(1, 6)], "all_integral": int1, "mirror_map_integral": im1, "period_first": [str(x) for x in p1]})

# ---------- negative controls (must come out failing) ----------
APERY_BAD = tf_clean({0: T**3, 1: -(2*T+1)*(18*T**2+17*T+5), 2: (T+1)**3})
_, okbad, _, _ = forced_partner(monic(thetaform_to_op(APERY_BAD)))
APERY_PLUS = tf_clean({0: T**3, 1: -(2*T+1)*(17*T**2+17*T+5) + T, 2: (T+1)**3})
_, okplus, _, _ = forced_partner(monic(thetaform_to_op(APERY_PLUS)))
uDbad = holo_series(gor(10, 4, 63, 0), N4)
L1_bad = tf_clean({0: T**4, 1: -2**8*(T+QQ(1)/2)**4 + T})
nd_bad, _, _ = instantons(L1_bad, 16, 8); intbad = all(v in ZZ for v in nd_bad.values())
c_bad = K(z**3*(1-2**9*z)); sabad = sa_report(L1m, c_bad, 1)["Lstar_o_c_eq_sign_c_o_L"]
ctrl = {"NC1_Apery_17theta2->18theta2_is_sym2": okbad, "NC2_Apery_plus_z*theta_is_sym2": okplus,
        "NC3_(10,4,63,0)_series_eq_Domb": uDbad == domb,
        "NC4_L1_4_plus_z*theta_instantons_integral_to_8": intbad,
        "NC5_L1_4_with_c=z^3(1-2^9z)_selfadjoint": sabad}
for k, v in sorted(ctrl.items()):
    rec(k, "negative control (perturbed input): " + k, "same code path as the corresponding claim, perturbed data",
        "REFUTED" if not v else "CONFIRMED", expected_verdict="REFUTED", control_passed=(not v))
path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv and sys.argv[0] else '.', "INDEPENDENT_VERIFICATION.json")
with open(path, "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True, default=lambda o: int(o) if o in ZZ else str(o)); fh.write("\n")
for k in sorted(out): print(k, out[k]["verdict"])
