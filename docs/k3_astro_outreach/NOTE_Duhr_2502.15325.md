# Draft note to C. Duhr (arXiv:2502.15325) — NOT SENT

**Subject:** The equal-mass banana operator as a member of the Cooper/Gorodetsky family (exact and Lean 4 checks)

Dear Professor Duhr,

Your eq. (5.7) gives T = H ⊕ ⟨12⟩ for the equal-mass three-loop banana family. Your paper prints no Picard–Fuchs operator,
so we took the operator from your ref. [39], Bloch–Kerr–Vanhove eq. (2.2.2), and checked:

- **Membership in the family.** It is a symmetric square. After t = 1/z and y = z·F it is the member (10, 4, 64, 0) of
  Gorodetsky's eq. (1.7), the Domb numbers (checked term by term to order 60).
- **Integrality.** Unlike the Apéry case, its order-2 partner has integer coefficients, and an integral holomorphic solution
  to order 60.

We also recomputed a lattice from the monodromy of the order-2 partner: the orbit lattice of the cusp-invariant vector in
Sym², in a pipeline that reproduces U ⊕ ⟨14⟩ and U ⊕ ⟨20⟩ for two Cooper families. For this family we find, after an explicit
integral splitting, **U ⊕ ⟨24⟩**, not your H ⊕ ⟨12⟩.

The two are compatible if the orbit lattice is an index-4 sublattice of H ⊕ ⟨12⟩ whose form is divisible by 2 (for example
U(2) ⊕ ⟨48⟩). Our identification of the orbit lattice with T relies on a Γ₀(n)⁺ framework, whereas Bloch–Kerr–Vanhove quote
Γ₁(6)⁺³. We have not resolved this, and our note records it as open.

Would you expect the monodromy-orbit lattice to be a proper sublattice of T here? Or do you see an error in our reading?

With best regards,
[owner]
