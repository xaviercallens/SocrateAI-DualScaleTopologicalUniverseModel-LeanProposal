# Draft note to S. Bloch, M. Kerr, P. Vanhove (arXiv:1406.2664) — NOT SENT

**Subject:** Exact checks of the three-banana Picard–Fuchs operator (2.2.2)

Dear colleagues,

We used your eq. (2.2.2) as the reference operator for the equal-mass three-loop banana K3 (T = H ⊕ ⟨12⟩ in Duhr's
2502.15325). In exact arithmetic:

- **Symmetric square.** The operator satisfies the Almkvist–van Straten condition, consistent with your p. 12 statement
  (after Verrill).
- **Membership in the family.** After t = 1/z and y = z·F it is the member (10, 4, 64, 0) of Gorodetsky's family, whose
  holomorphic series is the Domb numbers (to order 60).
- **Integrality.** The order-2 partner series is integral to order 60.
- **Detection of slips.** A one-symbol transcription slip (t − 4 → t − 5) is detected both ways: the operator is then no
  longer a symmetric square, and no longer a family member.

We also computed the monodromy, by two independent paths:
- the order-2 partner, symmetric-squared, recognised at 60 digits;
- your order-3 operator itself, with certified ball arithmetic (ore_algebra; base point t = 1), each rational recognised
  inside its ball.

**Results.**
- **Your monodromy group.** Both paths give, after an explicit rational conjugation, τ ↦ τ+1 and two W₃-type involutions,
  which generate Γ₀(6)+3 (explicit words for a generating set). This is your Γ₁(6)⁺³: (ℤ/6)ˣ = {±1}, so the two groups
  coincide in PSL₂.
- **The orbit lattice.** Inside the lattice U ⊕ ⟨12⟩ that Duhr gives for the equal-mass family, the orbit of the cusp vector
  spans a sublattice of index 4, with form 2·(U ⊕ ⟨24⟩). This holds at both MUM points (t = ∞ and t = 0), and the two paths
  give the same sublattice. W₂ does not preserve it.
- **Your H ⊕ ⟨6⟩ and Duhr's H ⊕ ⟨12⟩.** They concern two families with the same periods: your toric hypersurface, and
  Duhr's weighted complete intersection (his §5.1). Over ℚ, U ⊕ ⟨12⟩ ≅ (U ⊕ ⟨6⟩)(2). Relative to your H ⊕ ⟨6⟩, the orbit lattice above
  has index 16 (form 4·(U ⊕ ⟨24⟩)) in the natural binary-form model; that embedding is our model choice.
- **A control.** Perturbing your constant term t − 4 to t − 5 makes the recognition fail.

**What is quoted and what is checked.** Duhr's lattice and your Γ₁(6)⁺³ were inputs to compare with, not assumptions. Lean 4
statements for the integer part are proposed and not yet validated.

With best regards,
[owner]
