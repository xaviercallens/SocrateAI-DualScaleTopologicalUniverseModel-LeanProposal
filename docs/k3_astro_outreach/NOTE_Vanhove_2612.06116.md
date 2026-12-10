# Draft note to P. Vanhove (arXiv:2612.06116) — NOT SENT

**Subject:** An exact-arithmetic and Lean 4 pass over Table 2 of "From Scattering Amplitudes to Geometry"

Dear Professor Vanhove,

Your review made it possible to locate and cross-check the operators of the 4PM and 5PM classification. We went through
Table 2 in exact arithmetic, and through the algebra of its K3 rows in Lean 4. Each item below says which of three kinds of
statement it is:
- **[Lean]** a theorem checked by the Lean 4 kernel, using only the axioms propext, Classical.choice and Quot.sound. It
  certifies the algebra of the operators *as transcribed*, nothing about periods or physics;
- **[exact]** an exact rational or symbolic computation, possibly to a finite order N, written PASS(N);
- **[not checked]**.

- **K3 (4PM).**
  - [exact] The forced order-2 partner of (54) is exactly your (55), so 𝓛_K3 = Sym² 𝓛₂ holds as printed.
  - [exact] (54) is the pull-back of KNSP's (8) by z = x², with y_KNSP = x·y₍₅₄₎.
  - [exact] Your Fig. 5 singular points 0, ±1, ∞ match the computed Riemann scheme.
  - [Lean] After the gauge y = z^{1/2}F and z = 2w (that step is exact computation, not Lean), the operator is the member
    (2, 1, 4, 0) of Gorodetsky's family, and its θ-coefficients and order-2 partner are as stated.
- **K3′ (5PM).**
  - [exact] (68) is (as you note) the Apéry operator.
  - [Lean] It is, θ by θ, the member (17, 5, 1, 0) of Gorodetsky's family, and its order-2 partner is exactly your (69).
- **Footnote b (p. 35).** [Lean] Your Sym² formula is the one encoded in our Lean `symSquare`, whose formula is validated in
  Lean on two independent examples.
- **CY₃ (5PM), (70).** [exact] The Hadamard-square statement holds: the period is Σ C(2n,n)⁴ zⁿ, PASS(50).
- **CY′₃ (5PM), (72).**
  - [exact] It agrees with KNSP (17).
  - [exact] The Riemann scheme agrees with KNSP (A2).
  - [exact] Mirror map and genus-0 instanton numbers are integral, PASS(50), with κ = 4 taken from KNSP as an input:
    integrality does not test κ.
  - [not checked] χ = 80 and γ: they need analytic continuation to the conifold point. We make no claim about them.
- **The banana operator of Bloch–Kerr–Vanhove (2.2.2)**, which is the Domb member of the same family.
  - [exact, two independent paths, one of them with certified ball arithmetic] Its monodromy group is Γ₀(6)+3 (your
    Γ₁(6)⁺³, re-derived).
  - [exact] The lattice spanned by the monodromy orbit of the cusp vector is the index-4 sublattice, with form
    2·(U ⊕ ⟨24⟩), of the lattice U ⊕ ⟨12⟩ that Duhr gives (Duhr's lattice itself is quoted, not re-derived).
  - Lean 4 statements for the integer part of this are proposed and not yet validated, so none of it is marked [Lean] here.
    Details are in the note to Bloch, Kerr and you.

The companion note (ARTICLE_DRAFT) lists everything that was not done.

Would a Lean 4 file of these operator identities be useful as a supplementary artifact for the lecture notes?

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
