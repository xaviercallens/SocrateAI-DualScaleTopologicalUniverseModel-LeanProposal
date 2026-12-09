# Draft note to C. Duhr (arXiv:2502.15325) — NOT SENT

**Subject:** The equal-mass banana operator as a member of the Cooper/Gorodetsky family (exact and Lean 4 checks)

Dear Professor Duhr,

Your eq. (5.7) gives T = H ⊕ ⟨12⟩ for the equal-mass three-loop banana family. Your paper prints no Picard–Fuchs operator,
so we took the operator from your ref. [39], Bloch–Kerr–Vanhove eq. (2.2.2), and checked:

- **Membership in the family.** It is a symmetric square. After t = 1/z and y = z·F it is the member (10, 4, 64, 0) of
  Gorodetsky's eq. (1.7), the Domb numbers (checked term by term to order 60).
- **Integrality.** Unlike the Apéry case, its order-2 partner has integer coefficients, and an integral holomorphic solution
  to order 60.

We also recomputed a lattice from the monodromy of the order-2 partner: the lattice spanned by the orbit of the
cusp-invariant vector in Sym². For this family it is U ⊕ ⟨24⟩ after an explicit integral splitting. This agrees with your
H ⊕ ⟨12⟩:

- the computed monodromy is conjugate, by an explicit rational matrix, to Γ₀(6)+3 acting on U ⊕ ⟨12⟩;
- inside U ⊕ ⟨12⟩, the orbit of the cusp vector under Γ₀(6)+3 spans a sublattice of index 4 whose form is 2·(U ⊕ ⟨24⟩);
- under the full Γ₀(6)⁺, or under Γ₀(6)+6, the orbit spans all of U ⊕ ⟨12⟩.

So a monodromy-orbit computation sees your lattice only up to this index when the group is a proper non-Fricke subgroup of
Γ₀(n)⁺. It is an instance of your remark below eq. (4.23) that the monodromy group need not equal Γ₀(n)⁺. We thought the
explicit sublattice might be of use; the scripts and certificates are in the repository.

With best regards,
[owner]
