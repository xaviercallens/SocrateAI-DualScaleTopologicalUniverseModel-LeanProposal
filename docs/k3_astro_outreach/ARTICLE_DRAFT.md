# Machine-checked symmetric-square structure of the K3 periods in post-Minkowskian black-hole scattering

*A companion note to Brammer–Frellesvig–Morales–Wilhelm (arXiv:2505.10274), Klemm–Nega–Sauer–Plefka (arXiv:2401.07899),
Vanhove (arXiv:2612.06116), Duhr (arXiv:2502.15325) and Bloch–Kerr–Vanhove (arXiv:1406.2664).*

**DRAFT, NOT SUBMITTED, NOT SENT.** Author line, affiliation and venue are the owner's to fill. Every number in this draft is
read from a certificate in `k3_astro/certificates/` or from a Lean declaration named in place. Producer = verifier throughout,
and no third party has reviewed the computations.

---

## Abstract

At four and five post-Minkowskian orders, the Feynman integrals of 2 → 2 black-hole scattering involve the periods of two
one-parameter families of K3 surfaces. A third K3 family underlies the three-loop equal-mass banana integral. All three
families have third-order Picard–Fuchs operators that are symmetric squares of second-order ones.

We collect the printed operators, transcribe them from page images, and cross-check them where two sources print the same
operator. We then show that all three are, up to an explicit gauge factor and change of variable, members of a single
four-parameter family of operators (Gorodetsky's eq. (1.7)). Two of these memberships are classical: Apéry and Domb.

For this family, a Lean 4 library already proves that every member is P₂·Sym²(L₂) for an explicit L₂. We state and prove in
Lean 4 the specialisations to the two black-hole K3 operators, together with two negative controls. All proofs depend only
on the axioms `propext`, `Classical.choice` and `Quot.sound`.

We also check, in exact arithmetic, the claims made about the two Calabi–Yau threefold operators of the 5PM classification:
- the Hadamard-product structure;
- the Riemann P-symbols;
- self-adjointness;
- integrality to finite order.

We record one convention mismatch, in the printed self-adjointness factor. Nothing in this note concerns the physics of the
scattering problem.

## 1. Where the operators are printed

The two K3 sectors of BFMW §3.2 are identified through leading-singularity integrals, eqs. (3.15) and (3.26). For the
Picard–Fuchs operators, BFMW cite their references [77, 78, 82] and [81]. The operators are printed in:

| Sector | Operator | Printed in |
|---|---|---|
| K3 of 4PM, which reappears at 5PM 1SF (diagrams 4, 5, 6) and 2SF (diagrams 38, 39) | (2θ − 1)³ + z²(2θ + 1)³ − 4zθ(4θ² + 1), with z = x² | KNSP eq. (8), p. 4; Vanhove eq. (54), p. 34, in x |
| second K3, 5PM 2SF, diagram 40 | the Apéry operator θ³ − z(2θ+1)(17θ²+17θ+5) + z²(θ+1)³ | KNSP eq. (14), p. 5 = Vanhove eq. (68), p. 38 |
| equal-mass three-loop banana (T = H ⊕ ⟨12⟩, Duhr eq. (5.7)) | t²(t−4)(t−16)∂³ + 6t(t²−15t+32)∂² + (7t²−68t+64)∂ + t − 4 | BKV eq. (2.2.2), p. 9 |

Vanhove's (54) is the pull-back of KNSP's (8) under z = x², with y_KNSP = x·y₍₅₄₎. This is checked exactly
(`K3_ASTRO_SYMSQUARE.json`), and it confirms the two transcriptions against each other.

## 2. One family, three members

Gorodetsky (arXiv:2102.11839, eq. (1.7)) writes the family as

  L(a,b,c,d) = θ³ − z(2θ+1)(aθ² + aθ + b) + z²(c(θ+1)³ + d(θ+1)).

By the Almkvist–van Straten criterion (W ≡ 0), every member is a symmetric square. Solving for the parameters, rather than
assuming them, gives:

| Operator | (a, b, c, d) | Gauge and change of variable |
|---|---|---|
| 4PM K3 (KNSP (8)) | (2, 1, 4, 0) | y = z^{1/2}·F, then z = 2w |
| Apéry (diagram 40) | (17, 5, 1, 0) | none |
| banana (BKV) | (10, 4, 64, 0) | t = 1/z, y = z·F |

- **Classical memberships.** Gorodetsky's table (p. 2) lists (17, 5, 1) as the Apéry numbers and (10, 4, 64) as the Domb
  numbers. We confirm both series term by term to N = 60.
- **The 4PM K3 is the degenerate member c = a².** Its θ³-coefficient, (1 − 2w)², has a double root.
- **The forced order-2 partners.**
  - The Apéry partner equals Vanhove's eq. (69) exactly.
  - The partner of (54) equals Vanhove's eq. (55) exactly.
  - The partner of KNSP's (8) equals the Legendre operator θ² − z(θ+½)² only after the gauge y ↦ z^{1/4}·y. The
    identification L⁽³⁾ = Sym²(L⁽²⁾) at KNSP p. 4 therefore holds up to that factor; Vanhove's Table 2 caption states this
    allowance ("up to … algebraic rescaling of the period").

**Integrality** (`K3_ASTRO_INTEGRALITY.json`), checked to N = 60, in each operator's template variable with unit first term:

| Operator | Order-3 series | Order-2 partner series |
|---|---|---|
| banana | integral | integral |
| Apéry | integral | not integral (5/2 at n = 1) |
| 4PM K3 | not integral | not integral |

Integrality depends on the normalisation of the variable. It is an attribute of the instance, not an invariant of the surface.

## 3. Lean 4 formalisation

**Library.** SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal: Lean v4.34.0-rc2, Mathlib v4.34.0-rc2.

- **The general result.** `Agora/Sequences/PartnerOperators.lean` proves the θ-form identities `partner_res3` …
  `partner_res0`, which give L₃ = P₂·Sym²(L₂) for every member of the family. Each identity is a polynomial identity over
  ℚ[z].
- **The statements.** Ten statements, frozen in `Statements.lean` by the annotated tag `k3-astro-statements-freeze-2026-12-09`
  (owner-validated on 2026-12-09).
- **The proofs.** They are in `k3_astro/K3AstroProofs.lean`:

| Lean statement | Content |
|---|---|
| `Statement_K3n2_operator` | the member (17, 5, 1, 0) is, θ by θ, the printed Apéry operator: (1 − 34z + z²)θ³ + (−51z + 3z²)θ² + (−27z + 3z²)θ + (−5z + z²) |
| `Statement_K3n2_partner` | its partner is Vanhove's (69): (1 − 34z + z²)θ² + (−17z + z²)θ + (−(5/2)z + (1/4)z²) |
| `Statement_K3n2_symSquare`, `Statement_K3n1_symSquare` | the four residual identities hold for both K3 operators |
| `Statement_K3n1_operator`, `Statement_K3n1_partner` | the same for (2, 1, 4, 0); partner P₂ = (1 − 2w)² |
| `Statement_negative_control_D3_plus_1` | ∂³ + 1 is the symmetric square of no monic second-order operator with polynomial coefficients |
| `Statement_negative_control_perturbed_Apery` | Apéry + z·θ admits no θ-form partner |

**What the Lean layer does not contain:**
- the gauge and change of variable for the 4PM K3, which are checked in SymPy only;
- the Almkvist–van Straten criterion itself;
- anything about periods, monodromy or geometry.

The formal statements certify the algebra of the operators as transcribed. They do not certify that these operators are the
Picard–Fuchs operators of the scattering integrals; that is the cited works' result.

## 4. The two Calabi–Yau operators of the 5PM classification

`K3_ASTRO_CY3.json` (exact arithmetic) covers L1⁽⁴⁾ (KNSP (10) = Vanhove (70)) and L2⁽⁴⁾ (KNSP (17) = Vanhove (72)).

- **Hadamard structure.** The holomorphic period of L1⁽⁴⁾ is Σ C(2n,n)⁴ zⁿ, the coefficientwise square of the Legendre
  period in w = 2⁸z. Checked to order 50.
- **Riemann schemes.** They are computed exactly and agree with the P-symbols (A1) and (A2) of KNSP.
- **Self-adjointness (KNSP eq. (6)).**
  - Both operators satisfy L*∘c = c∘L, with c fixed by ∂c/c = 2a₃/(n+1): c ∝ z³(1 − 2⁸z) and c ∝ z³(1 − 2¹⁰z) respectively.
  - **Convention mismatch.** The factor printed for L1⁽⁴⁾, c(z) = 16/(z³(1 − 2⁸z)), satisfies the identity with the two
    sides' composition reversed, c∘L* = L∘c, and is (up to a constant) the reciprocal of the rule's c. The K3 example
    (eq. (8), c = 4/(z(1 − z)²)) behaves the same way.
  - We read this as a convention for c, not an error in the operators. We would be glad to be corrected if we have misread
    the adjoint convention.
- **Integrality.** Holomorphic period, mirror map and genus-0 instanton numbers are integral to order 50 for both operators.
  Here κ is an input: κ = 4 for L2⁽⁴⁾ as stated in KNSP, and κ = 16 for L1⁽⁴⁾, fixed before computing. With κ = 1 the numbers
  are already integral, so integrality does not test κ.
- **Not checked:** χ = 80 and γ for L2⁽⁴⁾, which need analytic continuation to the conifold point.

## 5. Not done

- **Transcendental lattices.** Our monodromy-lattice pipeline was written for families with two rational finite singular
  points and a non-MUM point at infinity. After disclosed generalisations (loop routes, a MUM point at infinity, algebraic
  loci), with the original families still giving 2n = 14 and 20:
  - **banana: resolved, by two independent paths.**
    - Path 1: the order-2 partner, symmetric-squared, recognised at 60 digits.
    - Path 2: the order-3 operator with certified ball arithmetic (ore_algebra), each rational recognised inside its ball.

    Both give the same result:
    - after an explicit rational conjugation, τ ↦ τ+1 and two W₃-type involutions on U ⊕ ⟨12⟩, generating Γ₀(6)+3. This is
      BKV's Γ₁(6)⁺³, since (ℤ/6)ˣ = {±1};
    - at both MUM points, the orbit of the cusp vector spans a sublattice of **index 4** in U ⊕ ⟨12⟩, with form
      **2·(U ⊕ ⟨24⟩)**, and the two paths give the same sublattice;
    - W₂ does not preserve it, so Γ₀(6)⁺ is not the monodromy group.

    The operator-side U ⊕ ⟨24⟩ and Duhr's H ⊕ ⟨12⟩ therefore agree. Duhr's lattice belongs to the weighted complete-intersection family with the same periods
    (his §5.1). For the toric hypersurface family, BKV give H ⊕ ⟨6⟩, which is rationally (U ⊕ ⟨12⟩) scaled by ½; there the same
    orbit lattice has index 16 in the binary-form model. Duhr's equal-mass Σ₁ is exactly the restriction of his Σ₄ (checked). In the same model, the full group and its Fricke subgroup
    give index 1 (n = 6, 7, 10). Lean 4 statements for the integer part are proposed and not yet validated. T = H ⊕ ⟨12⟩ itself
    stays quoted.
  - **Apéry.** The monodromy is computed, but its entries in the Frobenius basis are not rational, so the lattice is not
    read off.
  - **4PM K3.** Not treated: it has a single MUM-type finite point.
- **No monodromy group is computed.**
- **Nothing about observables.**

## 6. Independent re-derivation

A second agent, given only this note and the source PDFs, re-derived the claims of §§1–4 in SageMath, without access to the
first checkers (`k3_astro/independent/verify_k3_astro.sage`, `INDEPENDENT_VERIFICATION.json`).

- **Confirmed:** C0 to C7. This covers the (54)/(8) pull-back, Sym² for the four K3 operators, the forced partners, the family
  memberships with the parameters derived, the Apéry and Domb series to order 60, the Hadamard period to order 50, the
  self-adjointness reading including the reciprocal-c observation, and the first instanton numbers (integral to order 50).
- **Negative controls:** five, all refuted as designed.
- **Not re-checked:** the Riemann schemes, χ and γ, and the Lean layer.

This is a second system and a second agent, not an external human review.

**Normalisation remark.** The family is closed under z ↦ λz, which sends (a, b, c, d) to (λa, λb, λ²c, λ²d). The parameters
(2, 1, 4, 0) of the 4PM K3 therefore reflect the choice z = 2w; at z = w they are (1, 1/2, 1, 0).

## 7. Reproducing

```
python3 k3_astro/check_k3_astro_symsquare.py      # exit 0
python3 k3_astro/check_k3_astro_integrality.py    # exit 0
python3 k3_astro/check_k3_astro_cy3.py            # exit 0
k3_astro/build_k3_astro.sh                        # Lean: Statements.lean + proofs, prints #print axioms
```

Sources, page numbers and sha256 are listed in `papers/foundations/k3_astro_pf_extracts.md`.

---
Generated-by: Claude Opus 5.5 (draft) | Verified-by: the checkers and Lean build named above | Reviewed-by: T0 N
