#!/usr/bin/env python3
"""
check_k3_astro_banana_unequal.py — review target no. 3: transcendental lattices of the three-loop banana with UNEQUAL masses.

Inputs (Tier L, typed from the TeX sources, file and line pinned below; no value from memory):
  Duhr et al. arXiv:2502.15325 (P18): Σ4 (bananas_2.tex l. 39-46, eq:Sigma_ban), its text "det Σ = −3" (l. 48);
    three equal masses Σ2a, R2a, its stated det (l. 79) and the printed R2aᵀΣ2aR2a (l. 70-82); four masses R4 and the printed R4ᵀΣ4R4 (l. 139-158);
    Table 3 "all different: H ⊕ H ⊕ A2(−3)" (conclusions.tex l. 49).
  Duhr–Maggio et al. arXiv:2502.15326 (P19): Σ31 (bananas.tex l. 67-72; footnote l. 65: sign of the middle block differs).
  Duhr–Maggio–Porkert–Semper–Stawinski arXiv:2507.23061 (P21): Σ = antidiag-1 ⊕ S, S = −(J − I) (geometry.tex l. 83-93).
Checks (exact integer arithmetic): every printed change of basis is in GL(n, Z) and gives the printed Gram matrix; determinants,
signatures and Smith invariants; explicit isometries Σ31 ≅ H ⊕ H(3) and P21-Σ ≅ Σ4(−1).
Negative controls: H ⊕ H ⊕ A2(−3) (Table 3) has |det| 27, so it is NOT isometric to Σ4 (|det| 3); a corrupted R4 fails.
Certificate: k3_astro/certificates/K3_ASTRO_BANANA_UNEQUAL.json (deterministic). Exit 0 iff every expectation holds.
Generated-by: Claude Opus 5.5 | Verified-by: controls in this file | Reviewed-by: T0 N
"""
import json
import os
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
FAILS = []


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


M = lambda rows: sp.Matrix(rows)
H = M([[0, 1], [1, 0]])


def dsum(*blocks):
    return sp.diag(*blocks)


def antidiag_embed(outer, inner):
    """Gram with outer hyperbolic pair on first/last basis vectors and `inner` in the middle (the papers' layout)."""
    n = inner.shape[0] + 2
    G = sp.zeros(n, n)
    G[0, n - 1] = G[n - 1, 0] = outer
    G[1:n - 1, 1:n - 1] = inner
    return G


def signature(G):
    ev = G.eigenvals()
    pos = sum(m for v, m in ev.items() if sp.re(sp.N(v, 50)) > 0)
    neg = sum(m for v, m in ev.items() if sp.re(sp.N(v, 50)) < 0)
    return int(pos), int(neg)


def smith(G):
    from sympy.matrices.normalforms import smith_normal_form
    D = smith_normal_form(G, domain=sp.ZZ)
    return sorted(abs(int(D[i, i])) for i in range(D.shape[0]))


def is_gl_z(R):
    return all(x.is_integer for x in R) and abs(R.det()) == 1


def main():
    out = {"certificate": "K3_ASTRO_BANANA_UNEQUAL", "checker": "k3_astro/check_k3_astro_banana_unequal.py"}
    J4 = sp.ones(4, 4)
    I4 = sp.eye(4)
    A2m1 = M([[-2, 1], [1, -2]])
    # ---- P18, four different masses ---------------------------------------------------------------
    S4 = antidiag_embed(1, J4 - I4)                                              # bananas_2.tex l. 39-46
    R4 = M([[1, 0, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0], [0, 1, -1, 0, 0, 0],
            [0, 0, -1, 0, 1, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1]])        # l. 141-146
    G4_printed = M([[0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0], [0, 0, -2, 1, 0, 0],
                    [0, 0, 1, -2, 0, 0], [0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0]])  # l. 152-157
    expect(is_gl_z(R4) and R4.det() == 1, "P18: R4 ∈ GL(6,Z), det R4 = 1 (as printed)")
    expect(R4.T * S4 * R4 == G4_printed, "P18: R4ᵀ Σ4 R4 equals the printed Gram matrix")
    P = sp.zeros(6, 6)
    for i, j in enumerate([0, 5, 1, 4, 2, 3]):
        P[j, i] = 1
    expect(P.T * G4_printed * P == dsum(H, H, A2m1), "the printed Gram matrix is H ⊕ H ⊕ A2(−1) (basis permutation)")
    d4 = S4.det()
    expect(d4 == 3, f"det Σ4 = {d4} (= +3; the text, l. 48, writes −3: sign slip, |det| agrees)")
    expect(signature(S4) == (2, 4), f"signature of Σ4 = {signature(S4)} = (2, 4), a K3 transcendental lattice of rank 6")
    expect(smith(S4) == [1, 1, 1, 1, 1, 3], f"Smith invariants of Σ4 {smith(S4)}: discriminant group Z/3")
    T27 = dsum(H, H, 3 * A2m1)
    expect(abs(T27.det()) == 27 and smith(T27) != smith(S4),
           "NEGATIVE CONTROL: Table 3's H ⊕ H ⊕ A2(−3) has |det| 27 and discriminant group Z/3 ⊕ Z/9 ≠ Z/3: not isometric to Σ4")
    Rbad = R4.copy()
    Rbad[1, 2] = 2
    expect(Rbad.T * S4 * Rbad != G4_printed, "NEGATIVE CONTROL: R4 with one entry changed does not give the printed Gram matrix")
    # ---- P21, four unequal masses (independent paper) ---------------------------------------------
    S21 = antidiag_embed(1, -(J4 - I4))                                          # geometry.tex l. 83-93
    D = sp.diag(1, 1, 1, 1, 1, -1)
    expect(D.T * (-S4) * D == S21, "P21: Σ = Dᵀ(−Σ4)D with D = diag(1,1,1,1,1,−1): P21's lattice is Σ4(−1), sign convention only")
    expect(abs(S21.det()) == 3 and signature(S21) == (4, 2), "P21: |det| 3, signature (4, 2) (overall sign opposite to P18)")
    # ---- three equal masses --------------------------------------------------------------------------
    S2a = M([[0, 0, 0, 1], [0, 6, 3, 0], [0, 3, 0, 0], [1, 0, 0, 0]])           # bananas_2.tex l. 70
    R2a = M([[1, 0, 0, 0], [0, 0, -1, 0], [0, -1, 1, 0], [0, 0, 0, 1]])         # l. 74-75
    G2a_printed = M([[0, 0, 0, 1], [0, 0, 3, 0], [0, 3, 0, 0], [1, 0, 0, 0]])   # l. 80
    expect(is_gl_z(R2a) and R2a.T * S2a * R2a == G2a_printed, "P18: R2a ∈ GL(4,Z) and R2aᵀ Σ2a R2a = printed = H ⊕ H(3)")
    expect(R2a.det() == -1, "P18: det R2a = −1 (the text, l. 79, writes det R2a = 1: slip, R2a is still in GL(4,Z))")
    S31 = M([[0, 0, 0, 1], [0, -6, -3, 0], [0, -3, 0, 0], [1, 0, 0, 0]])      # 2502.15326 bananas.tex l. 67-72
    E = sp.diag(1, 1, -1, 1)
    G31 = (R2a * E).T * S31 * (R2a * E)
    expect(is_gl_z(R2a * E) and G31 == G2a_printed,
           "P19: Σ31 ≅ H ⊕ H(3) explicitly via R2a·diag(1,1,−1,1) ∈ GL(4,Z) (the middle-block sign is absorbed)")
    expect(S31.det() == 9 and smith(S31) == [1, 1, 3, 3] and signature(S31) == (2, 2),
           f"Σ31: det 9, Smith {smith(S31)}, signature {signature(S31)}")
    out.update({
        "inputs": {"P18": "arXiv:2502.15325 bananas_2.tex l.39-48, 70-82, 139-158; conclusions.tex l.49",
                   "P19": "arXiv:2502.15326 bananas.tex l.65-72", "P21": "arXiv:2507.23061 geometry.tex l.83-93"},
        "four_masses": {"det_Sigma4": int(d4), "signature": list(signature(S4)), "smith": smith(S4),
                        "isometric_to": "H+H+A2(-1)", "table3_A2(-3)": "excluded: |det| 27, Smith " + str(smith(T27)),
                        "P21": "Sigma4(-1), sign convention"},
        "three_equal_masses": {"Sigma2a_and_Sigma31": "H+H(3)", "det": 9, "smith": smith(S31),
                               "det_R2a": int(R2a.det()), "isometry_Sigma31": [list(map(int, r)) for r in (R2a * E).tolist()]},
        "reading": "P18's text derivation (R4) and P21 agree: H ⊕ H ⊕ A2(−1) up to overall sign; P18's Table 3 entry A2(−3) "
                   "is inconsistent with its own Gram matrix (determinant 27 vs 3); the text's det Σ = −3 is a sign slip (+3). "
                   "Three equal masses: H ⊕ H(3) confirmed explicitly for both papers (the text's det R2a = 1 is a slip: −1).",
        "tier": "exact integer arithmetic on printed matrices (Tier L inputs); producer = verifier"})
    out["verdict"] = "ALL_EXPECTATIONS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", out["verdict"])
    if "--no-write" not in sys.argv:
        with open(os.path.join(HERE, "certificates", "K3_ASTRO_BANANA_UNEQUAL.json"), "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
