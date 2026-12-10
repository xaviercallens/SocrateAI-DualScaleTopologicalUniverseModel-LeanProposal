# Draft note to A. McCune and M. D. Schwartz (arXiv:2610.38725) — NOT SENT

**Subject:** Certified monodromy of your order-5 operator 𝓛₅, and an open-source toolbox for K3 periods

Dear Dr McCune, dear Professor Schwartz,

Your appendix B prints the fifth-order operator 𝓛₅ (eq:L5) for the one-loop cosmological box with regular-tetrahedron
momenta, together with the quadratic relation Π₁Π₂ + Π₃Π₄ + Π₅² = 0 (eq:quadrel). Section 6 says that the transcendental
lattice has rank 5 and defers a fuller treatment to a separate paper. We ran your operator through a monodromy-to-lattice
pipeline. The results below may be useful for that paper, and the tool is open source if you would like to use it on the
order-6 and order-8 operators.

**What we checked exactly (SymPy, rational arithmetic).**
- 𝓛₅ is Fuchsian everywhere. Σ = ±1 are points of maximal unipotent monodromy of K3 type, with exponents {0,0,0,1,2}.
- The six roots of (3Σ²+1)(Σ⁴−4Σ²+12) have exponents {0,1,2,3,½}, of reflection type. This matches your (Σ−Σc)^{1/2}
  remark.
- The four roots of 26Σ⁴−41Σ²+47 are apparent singularities.
- The Fuchs relation holds.
- Your quadratic relation is recovered: there is exactly one linear relation, of rank 5, among the 15 products of a local
  basis. We checked this to order 70 in the series, which is evidence and not a proof.
- 𝓛₅ is odd under Σ ↦ −Σ, so it is the pull-back by Σ ↦ s = Σ² of an operator 𝓛ₛ of order 5 with 8 singular points. We
  give 𝓛ₛ explicitly.

**What we computed with certified numerics (ore_algebra ball arithmetic, then exact recognition).**
- **Monodromy.** All monodromy matrices are recognised as exact rationals strictly inside their balls (radii below 10⁻⁴²).
  In the s-model, in the orbit basis of the MUM vector, they are integer matrices.
- **Invariant form.** The invariant form is unique up to scale. It agrees with the form read off your quadratic relation, so
  (eq:quadrel) is recovered by two independent routes.
- **Orbit lattice.** The lattice L spanned by the monodromy orbit of the MUM vector is even, of rank 5, signature (2,3),
  |det| 128. We give an explicit integral isometry L ≅ U ⊕ ⟨−4⟩ ⊕ ⟨−4⟩ ⊕ ⟨8⟩, with a determinant-1 change of basis.
- **Candidates for T.** L has exactly five monodromy-invariant even overlattices (L itself, three of |det| 32 and one of
  |det| 8). Assume (i) that the MUM vector, in this normalisation, is an integral class of T, and (ii) that T carries the form
  of L at this scale. Then T is one of these five.

**What this does not show.** None of this identifies T. Assumptions (i) and (ii) are not proved, and no source we found
prints T for the box. Your paper gives only the rank, so the index of L in T is unknown. The recognition of the
monodromy matrices is certified numerics followed by exact recognition, not a theorem. We make no statement about the
physics of the wavefunction.

**The toolbox.** The pipeline is now a reusable, MIT-licensed toolbox: https://github.com/xaviercallens/k3-period-toolbox. From an operator written in a
small spec file, it computes:
- the Riemann scheme;
- integrality of the series;
- the certified monodromy;
- the orbit lattice, its genus and its invariant overlattices;
- optional Lean 4 statements for the integer arithmetic.

Your 𝓛₅ is one of its worked examples. Before release, it reproduces the lattices of four other K3 families with
published transcendental lattices: the equal-mass banana, the Apéry–Fermi family, the quartic mirror and
₃F₂(½,½,½). If the order-6 operator for equal opposite edges, or the order-8 operator for generic momenta, is available in
machine-readable form, we would be glad to run it. A rank-6 family could also decide between the five candidates above.

**A question.** 𝓛₅ has reflection monodromy, with local exponents 0, 1, 2, 3, ½, at two pairs of points:
- the roots of Σ⁴ − 4Σ² + 12;
- Σ = ±i/√3, the roots of 3Σ² + 1.

Appendix B, after (eq:quadrel), reports the (Σ − Σ_c)^{5/2} branch of the discontinuity of V₄ at the first pair. Both pairs are
among the singular points of your systems in `anc/box_line/singular_points.json`. Does the discontinuity of V₄ also branch at
Σ = ±i/√3, or does the residue vanish there?

**A side observation about Ω (numerical; pre-registered before it was run).**
- (eq:Omegahyp) writes the first term of Ω as (2π³/√3)[₂F₁(1/8, 3/8; 1; 1/9)]². By Clausen's formula, this square is
  ₃F₂(¼, ½, ¾; 1, 1; 1/9), which is the holomorphic period Σ (4n)!/(n!)⁴ xⁿ of the mirror-quartic K3 family at x = 1/2304. We
  checked this equality to 330 digits.
- The period ratio at that point is τ = Π₁/(2πi Π₀) = i√(3/2): PSLQ found 2τ² + 3 = 0 at 150 digits, and the relation still
  holds at 320 digits. So x = 1/2304 appears to be a CM point of that family. If it is, the first term of Ω should have a
  closed form in Gamma values (Chowla–Selberg). We have not derived it.
- This is a numerical identification, not a proof. It concerns the mirror-quartic family, not the rank-5 K3 of 𝓛₅, and we
  have not looked at the S₀ term.
- The protocol, the script and the certificate are in the repository (`briefs/PREREG_TE7C_OMEGA_2026_12_10.md`,
  `k3_astro/certificates/K3_ASTRO_TE7C_OMEGA.json`).

With best regards,
[owner]

---
Sources inside the repository: `k3_astro/COSMO_BOX_EXPLORATION.md`; certificates `K3_ASTRO_COSMO_BOX_RIEMANN.json`,
`K3_ASTRO_COSMO_BOX.json`, `K3_ASTRO_COSMO_BOX_S_MODEL.json`, `K3_ASTRO_COSMO_BOX_S_MONODROMY.json` and
`K3_ASTRO_COSMO_BOX_LATTICE.json`. The certificates use the orbit convention of signature (3,2); the note above states every
lattice in the K3 convention of signature (2,3), which is the negation.

Generated-by: Claude Opus 5.5 | Verified-by: certificates above (producer = verifier) | Reviewed-by: T0 N
