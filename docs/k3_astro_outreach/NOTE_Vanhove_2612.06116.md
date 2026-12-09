# Draft note to P. Vanhove (arXiv:2612.06116) — NOT SENT

**Subject:** A machine-checked pass over Table 2 of "From Scattering Amplitudes to Geometry"

Dear Professor Vanhove,

Your review made it possible to locate and cross-check the operators of the 4PM and 5PM classification. We went through
Table 2 in exact arithmetic, and through the K3 rows in Lean 4.

- **K3 (4PM).**
  - The forced order-2 partner of (54) is exactly your (55), so 𝓛_K3 = Sym² 𝓛₂ holds as printed.
  - (54) is the pull-back of KNSP's (8) by z = x², with y_KNSP = x·y₍₅₄₎.
  - Your Fig. 5 singular points 0, ±1, ∞ match the computed scheme.
- **K3′ (5PM).**
  - (68) is (as you note) the Apéry operator.
  - Its partner is exactly (69).
  - Both are now Lean 4 theorems about the member (17, 5, 1, 0) of Gorodetsky's family.
- **Footnote b (p. 35).** Your Sym² formula is the one encoded in our Lean `symSquare`.
- **CY₃ (5PM), (70).** The Hadamard-square statement holds; the period is Σ C(2n,n)⁴ zⁿ (checked to order 50).
- **CY′₃ (5PM), (72).** It agrees with KNSP (17). The Riemann scheme agrees with KNSP (A2), and the integrality of mirror map
  and instanton numbers holds to order 50.

The banana operator of Bloch–Kerr–Vanhove (2.2.2) is the Domb member of the same family. The note
(ARTICLE_DRAFT) records what we could not do: in particular, we did not recompute any transcendental lattice.

Would a Lean 4 file of these operator identities be useful as a supplementary artifact for the lecture notes?

With best regards,
[owner]
