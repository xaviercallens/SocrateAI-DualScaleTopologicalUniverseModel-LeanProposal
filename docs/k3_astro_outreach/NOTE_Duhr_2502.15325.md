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

This is consistent with your remark below eq. (4.23) that the monodromy group need not equal Γ₀(n)⁺. In the same model, the full
group, or its Fricke subgroup +6, gives index 1.

**What is quoted and what is checked.** Your T = H ⊕ ⟨12⟩ is quoted, not re-derived. We show compatibility, the index and the
group. Lean 4 statements for the integer part (the recognised matrices, the invariant form, the change of basis to
U ⊕ ⟨24⟩, and the index-4 embedding) are proposed and not yet validated.

With best regards,
[owner]
