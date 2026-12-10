# Draft note to C. Duhr (arXiv:2502.15325) — NOT SENT

**Subject:** The equal-mass banana operator as a member of the Cooper/Gorodetsky family (exact and Lean 4 checks)

Dear Professor Duhr,

Your eq. (5.7) gives T = H ⊕ ⟨12⟩ for the equal-mass three-loop banana family. Your paper prints no Picard–Fuchs operator,
so we took the operator from your ref. [39], Bloch–Kerr–Vanhove eq. (2.2.2), and checked:

- **Membership in the family.** It is a symmetric square. After t = 1/z and y = z·F it is the member (10, 4, 64, 0) of
  Gorodetsky's eq. (1.7), the Domb numbers (checked term by term to order 60).
- **Integrality.** Unlike the Apéry case, its order-2 partner has integer coefficients, and an integral holomorphic solution
  to order 60.

We also recomputed a lattice from the monodromy, by two independent paths:
- the order-2 partner, symmetric-squared, continued numerically and recognised at 60 digits;
- the order-3 operator itself, with certified ball arithmetic (ore_algebra), each rational recognised inside its ball.

**Result.** The two paths agree, at both MUM points (z = 0 and z = ∞):
- the monodromy group is Γ₀(6)+3, the group BKV call Γ₁(6)⁺³. We show this with an explicit rational conjugation to τ ↦ τ+1
  and two W₃-type involutions acting on U ⊕ ⟨12⟩, and explicit words for a generating set;
- in your U ⊕ ⟨12⟩, the lattice spanned by the orbit of the cusp vector has **index 4**, and the form restricted to it is
  **2·(U ⊕ ⟨24⟩)**. At z = 0 it is the orbit lattice of Y² under Γ₀(6)+3;
- W₂ does not preserve it, so the full Γ₀(6)⁺ is not the monodromy group.

A remark on the two lattices in the literature: Bloch–Kerr–Vanhove (and Verrill) give H ⊕ ⟨6⟩ for the toric hypersurface
family, and your H ⊕ ⟨12⟩ concerns the weighted complete-intersection family with the same periods (§5.1). We checked that
your Σ₁ is exactly the restriction of Σ₄ to the equal-mass locus, and that U ⊕ ⟨12⟩ ≅ (U ⊕ ⟨6⟩)(2) over ℚ, as expected for two
families with the same periods. So we read no contradiction between the two. With respect to the toric family's H ⊕ ⟨6⟩, the
same orbit lattice has index 16. A small point: the Σ₄ printed in (5.5) has signature (2, 4) and determinant +3, while the text
says det Σ = −3.

**Unequal masses (your §§5.3–5.6 and Table 3).** We also checked the printed Gram matrices of the unequal-mass cases in exact
integer arithmetic:
- **Four different masses.** Your R₄ is in GL(6, ℤ) with det 1, and R₄ᵀΣ₄R₄ is exactly the printed Gram matrix of
  H ⊕ H ⊕ A₂(−1), as your text says. The intersection matrix of arXiv:2507.23061, eq. (3.13), is Σ₄(−1), so only the overall
  sign differs.
- **Table 3.** The entry for "all different" in Table 3 reads **H ⊕ H ⊕ A₂(−3)**. That lattice has |det| 27 and discriminant
  group ℤ/3 ⊕ ℤ/9, whereas Σ₄ has |det| 3 and ℤ/3. We read this as a typo in the table, and your text's A₂(−1) as the intended
  lattice.
- **Three equal masses.** H ⊕ H(3) is confirmed: R₂ₐᵀΣ₂ₐR₂ₐ is exactly as printed. A small point: det R₂ₐ = −1, not 1 as the
  text says, but R₂ₐ is still in GL(4, ℤ), so nothing changes. The Σ₃₁ of arXiv:2502.15326 maps to the same H ⊕ H(3) by
  R₂ₐ·diag(1, 1, −1, 1).

This is consistent with your remark below eq. (4.23) that the monodromy group need not equal Γ₀(n)⁺. In the same model, the full
group, or its Fricke subgroup +6, gives index 1.

**What is quoted and what is checked.** Your T = H ⊕ ⟨12⟩ is quoted, not re-derived. We show compatibility, the index and the
group. Lean 4 statements for the integer part (the recognised matrices, the invariant form, the change of basis to
U ⊕ ⟨24⟩, and the index-4 embedding) are proved in Lean 4. They depend only on the standard axioms propext, Classical.choice and
Quot.sound. They certify the arithmetic of the matrices, not that the matrices are the monodromy. The unequal-mass checks are
exact Python on your printed matrices; there is no Lean for them yet.

**Added 2026-12-10, an open-source toolbox.** The pipeline used for these checks is now a reusable, MIT-licensed
toolbox: https://github.com/xaviercallens/k3-period-toolbox. From a Picard–Fuchs operator written in a small spec file, it computes the Riemann scheme,
integrality of the series, the certified monodromy (ore_algebra balls, then exact recognition), the orbit lattice, its genus
and its invariant overlattices, and optional Lean 4 statements for the integer arithmetic. Before release it reproduces, with
no mismatch, our earlier certificates for five families: four with a published transcendental lattice, including the
equal-mass banana, and one cosmological operator. Its outputs are byte-identical across runs. It does not
identify a transcendental lattice on its own: it checks hypotheses supplied in the spec, and its recognition step is
certified numerics, not a theorem. If you have operators you would like run through it, we would be glad to do so.

With best regards,
[owner]
