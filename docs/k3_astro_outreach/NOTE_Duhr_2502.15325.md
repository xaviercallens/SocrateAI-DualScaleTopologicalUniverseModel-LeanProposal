# Draft note to C. Duhr (arXiv:2502.15325) — NOT SENT

**Subject:** The equal-mass banana operator as a member of the Cooper/Gorodetsky family (exact and Lean 4 checks)

Dear Professor Duhr,

Your eq. (5.7) gives T = H ⊕ ⟨12⟩ for the equal-mass three-loop banana family. Your paper prints no Picard–Fuchs operator,
so we took the operator from your ref. [39], Bloch–Kerr–Vanhove eq. (2.2.2), and checked:

- **Membership in the family.** It is a symmetric square. After t = 1/z and y = z·F it is the member (10, 4, 64, 0) of
  Gorodetsky's eq. (1.7), the Domb numbers (checked term by term to order 60).
- **Integrality.** Unlike the Apéry case, its order-2 partner has integer coefficients, and an integral holomorphic solution
  to order 60.

We tried to recompute the lattice from the monodromy, to cross-check H ⊕ ⟨12⟩ rather than quote it. Our pipeline, written for
families with two rational finite singular points and a non-MUM point at infinity, refused this family because ∞ is a second
MUM point. Your value is therefore quoted, not cross-checked, in our note (ARTICLE_DRAFT).

If you have a preferred route to the lattice from the operator in this two-MUM-point situation, we would be glad to
implement it, with its controls, in the open repository.

With best regards,
[owner]
