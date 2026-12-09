# K3-Astro — Picard–Fuchs extracts (Tier L), December 2026

Step 1 of the K3-Astro pivot directive. Every extract below names:

- the source, its arXiv version and its sha256;
- the PDF page and the printed page;
- how the extract was taken.

Prose is quoted from `pdftotext -layout` output. Formulas were transcribed from page images rendered with `pdftoppm`, not from
`pdftotext`, which drops exponents.

> **What the directive asked for, and what the sources contain.** The directive asked for verbatim extracts of the order-3
> Picard–Fuchs operators of:
> - the two K3 surfaces of arXiv:2505.10274, at §3.2.1 p. 24 and §3.2.2 p. 28;
> - the K3 with transcendental lattice U ⊕ ⟨12⟩ of arXiv:2502.15325.
>
> **None of these three operators is printed in those two papers.**
> - **2505.10274** prints leading-singularity integrals, eqs. (3.15), (3.18) and (3.26). For the operators it refers to its
>   refs. [77, 78, 82] and [81]. A search of the whole text for θ- and d/dx-operator notation finds none: the one hit, on p. 7,
>   is the first-order system ∂ₓI = A I.
> - **2502.15325** gives the transcendental lattice H ⊕ ⟨12⟩ of the equal-mass three-loop banana family (eq. (5.7)), but no
>   operator.
>
> The operators were therefore taken from two further sources, which this file pins:
> - **Klemm–Nega–Sauer–Plefka, arXiv:2401.07899.** This is ref. [81] of 2505.10274, the reference it cites for both K3 sectors.
> - **Bloch–Kerr–Vanhove, arXiv:1406.2664.** This is ref. [39] of 2502.15325, one of the references Duhr cites for the
>   equal-mass banana.
>
> Vanhove's review arXiv:2612.06116 prints the same two K3 operators again, and is used as an independent transcription.
> The attributions in the directive are corrected here and not silently replaced (K3-DarkMatter standing rule 4).

## Sources

The sha256 is of the PDF served by `https://arxiv.org/pdf/<id>` on 2026-12-08/09; it is the latest version, given in the
Version column. The Licence column gives the licence shown on the arXiv abstract page.

| Key | arXiv | Version | Authors, title | Licence | sha256 | PDF in repo? |
|---|---|---|---|---|---|---|
| BFMW | 2505.10274 | v2 ("matches journal version") | Brammer, Frellesvig, Morales, Wilhelm — *Classification of Feynman integral geometries for black-hole scattering at 5PM order* | arXiv non-exclusive | `1db1ed23c0fc792de1700e5fcd43aab6f5f852e76c897dcb20f401bc89ffaf2b` | no — owner's decision 2026-12-09: not committed |
| V | 2612.06116 | v1 (2026-12-03) | Vanhove — *From Scattering Amplitudes to Geometry: Periods and Feynman Integrals in Classical Gravity* (review, lectures) | CC BY 4.0 | `72ab06aae74657a12a2556b141462bc1e452214c62fdce8644421e49b2400b44` | yes, `2612_06116.pdf` |
| D | 2502.15325 | v1 | Duhr — *Modular forms for three-loop banana integrals* | arXiv non-exclusive | `2bbb357dc00a3d7021db772171acf709a9cb89e44e42b6a6bcf5df016b44f9d5` | no — owner's decision 2026-12-09: not committed |
| KNSP | 2401.07899 | v3 | Klemm, Nega, Sauer, Plefka — *Calabi-Yau periods for black hole scattering in classical general relativity* | CC BY 4.0 | `5d955c0b154529a4fa81ba13b4c98b4ae5c089687c7addb253ab9bd3038382a4` | yes, `2401_07899.pdf` |
| BKV | 1406.2664 | v3 | Bloch, Kerr, Vanhove — *A Feynman integral via higher normal functions* | arXiv non-exclusive | `f731f239365f71e7d1c9fddfac9438f4ace3731d6d54959ff358c565c417246f` | no — owner's decision 2026-12-09: not committed |

- **Where the PDFs are.** All five are on the VM at `/mnt/disks/disk-socrateai-local-1/k3_astro_sources_2026-12/`.
- **Which are committed.** Only the two CC BY PDFs are in this public repository. The other three are distributed by arXiv under
  its non-exclusive licence, which grants no redistribution right; the owner decided on 2026-12-09 not to commit them (AskUserQuestion, recommended option).
- **Journal references.** The directive says "JHEP 2025" for BFMW and D. Neither arXiv page shows a journal reference; BFMW's
  comment field says only "matches journal version". The journal references are therefore **not verified** here.
- **Page numbers.** "PDF p." counts PDF pages from 1. "printed p." is the number printed on the page.
  - BFMW and D: printed p. = PDF p. − 1.
  - V, KNSP and BKV: the two agree.

## 1. K3 no. 1 — the 4PM K3 (BFMW §3.2.1)

### 1a. BFMW: the operator is cited, not printed

- **§3.2.1 heading.** "3.2.1 The 3-loop K3 surface at 1SF and 2SF orders" (printed p. 24, PDF p. 25).
- **Printed p. 25 (PDF p. 26), after eq. (3.15):**
  > "Notably, in this representation we find exactly the same degree-6 polynomial as in the three-loop analysis of ref. [82],
  > thus confirming that the geometry is the same. Similarly, we also verified that the integrals are annihilated by the same
  > irreducible third-order Picard–Fuchs operator; see refs. [77, 78, 82]."
- **Eq. (3.15), printed p. 25 (PDF p. 26), from the page image:** the leading singularity is
  ∝ (x/|q|) ∫ dt₁dt₂ / √P₆(t₁,t₂), with
  P₆(t₁,t₂) = t₂²(t₁² − 1)²(x² − 1)² − 4x²t₁²(t₂² + 1)².
- **Printed p. 28 (PDF p. 29):**
  > "For all of the previous integrals, we verified that the associated third-order Picard–Fuchs operator is equal to the
  > operator annihilating the three-loop integral over the K3 surface [77, 78, 82], thus confirming that the geometry is the
  > same."

### 1b. KNSP: the operator, printed (p. 4, eq. (8)), transcribed from the page image

> "It is interesting to observe, that all K3 operators appearing in all five graphs at ϵ = 0 are related to the same K3
> operator also appearing in the 4PM-1SF sector (graph K3.0). This operator is conveniently expressed as"

  **𝓛₁⁽³⁾ = (2θ − 1)³ + z²(2θ + 1)³ − 4zθ(4θ² + 1)**   (8)

> "with θ = z d/dz, z = x². Self-adjointness of 𝓛₁⁽³⁾ is guaranteed through c(z) = 4/(z(1 − z)²) from (6) […] GT and the
> representation theory of the monodromy groups [48, 68, 69] imply that 𝓛⁽³⁾ = Sym²(𝓛⁽²⁾), where 𝓛⁽²⁾ is the PF op of an
> elliptic curve. In our case, it is the Legendre curve Y = X(X − 1)(X − z) with monodromy group Γ₀(4) and
> 𝓛₁⁽²⁾ = θ² − z(θ + ½)²."

KNSP's graphs K3.1–K3.5 are a different numbering from BFMW's topologies 4, 5, 6, 38, 39. V Table 2 (§1c) maps the two.

### 1c. V: the same operator in the physical variable x (p. 34, eq. (54); p. 35, eq. (55)), from the page images

  **𝓛_K3 := d³/dx³ + 3 (3x² − 1)/(x(x² − 1)) d²/dx² + (19x⁴ − 16x² + 1)/(x²(x² − 1)²) d/dx + 4 (2x² − 1)/(x(x² − 1)²)**   (54)

> Fig. 5 caption, p. 34: "𝓛_K3: sing. at 0 (ord.3), ±1 (ord.2), ∞"

> p. 35: "In fact, the K3 operator 𝓛_K3 in (54) is a symmetric square 𝓛_K3 = Sym² 𝓛₂ of the second order differential operator"

  **𝓛₂ = d²/dx² + (3x² − 1)/(x(x² − 1)) d/dx + 1/(x² − 1)**   (55)

> p. 35, footnote b: "If L = d²/dx² + a₁(x) d/dx + a₀(x) its symmetric square is Sym²L = d³/dx³ + 3a₁(x) d²/dx² +
> (2a₁(x)² + da₁(x)/dx + 4a₀(x)) d/dx + 4a₁(x)a₀(x) + 2 da₀(x)/dx"

V's footnote formula is the formula of `Agora/SymSquare.lean` `symSquare` (b = 3p, c = 2p² + p′ + 4q, d = 4qp + 2q′), with
a₁ = p and a₀ = q. That is agreement between a source and our encoding, Tier L; it is not a proof of either.

> V Table 2 (p. 38), row "K3 (4PM)": PF order 3, variable z = x², quadratic origin Sym²(𝓛₁⁽²⁾), "3-loop K3 sector [98];
> reappears at 5PM 1SF, diags. 4, 5, 6, and 5PM 2SF, diags. 38, 39 [11]". Its [11] is BFMW.

> Table 2 caption: "𝓛₁⁽²⁾ = θ_z² − z(θ_z + ½)² is the Picard–Fuchs operator of the Legendre elliptic pencil
> Y² = X(X − 1)(X − z) (monodromy Γ₀(4)); 𝓛₂⁽²⁾ is a different elliptic pencil, given in (69). […] The operator
> identifications are understood up to the indicated changes of variable, multiplication by nonzero rational functions, and
> algebraic rescaling of the period."

## 2. K3 no. 2 — the second K3, 5PM 2SF, diagram 40 (BFMW §3.2.2)

### 2a. BFMW: the operator is cited, not printed

- **§3.2.2 heading.** "3.2.2 A second K3 surface at 2SF order" (printed p. 28, PDF p. 29).
- **Printed p. 28 (PDF p. 29):**
  > "In ref. [130], it was already suggested that the even-parity sector for this topology would lie beyond polylogarithms,
  > and it was afterwards investigated via differential equations in ref. [81], where an irreducible third-order Picard–Fuchs
  > operator was found."
- **Eq. (3.26), printed p. 29 (PDF p. 30), from the page image:** the leading singularity is
  ∝ (x²/(x² − 1)) ∫ dt₁dt₂ / √[(x(1 + t₁)(t₁ + t₂²) − (1 + x²)t₁t₂)² − 4x²t₁²t₂²].
- **Printed p. 29 (PDF p. 30):**
  > "However, it corresponds to a different K3 surface than the 4PM geometry which made an appearance in sec. 3.2.1 for multiple
  > 5PM 1SF integral topologies; see refs. [64, 81] for details."

### 2b. KNSP: the operator, printed (p. 5, eq. (14)), from the page image

> "For instance, for the graph K3' in fig. 1 we find among the nine MIs a K3 block that leads with z = x², removing an
> apparent singularity at z = 1 and normalizing the corresponding MIs by z/(1−z) to the famous Apèry operator"

  **𝓛_A⁽³⁾ = θ³ + z²(θ + 1)³ − z(2θ + 1)(17θ² + 17θ + 5)**   (14)

> "The smooth K3 of Picard rank 19 was described in [87] as the resolution of the affine equation
> 1 − (1 − XY)Z − zXYZ(1 − X)(1 − Y)(1 − Z) = 0." ([87] = Beukers–Peters.)

### 2c. V: the same operator and its order-2 partner (p. 38, eqs. (68), (69)), from the page image

  **𝓛_A⁽³⁾ = θ_z³ − z(2θ_z + 1)(17θ_z² + 17θ_z + 5) + z²(θ_z + 1)³,   z = x²**   (68)

> "which is precisely the classical Apéry operator for the irrationality of ζ(3). After monic normalization, it equals
> Sym²(𝓛₂⁽²⁾) with [107]"

  **𝓛₂⁽²⁾ = θ_z² − (z/2)(68θ_z² + 34θ_z + 5) + z²(θ_z + ½)²**   (69)

> "Its smooth model is the Beukers-Peters K3 surface [106], of Picard rank 19."

> V Table 2, row "K3′ (5PM)": PF order 3, z = x², Sym²(𝓛₂⁽²⁾) (Beukers–Peters/Apéry K3 [106]), "5PM 2SF, diag. 40 [11],
> even parity".

V's diagram-40 integral, eq. (76) p. 39, is BFMW's (3.26). (pdftotext loses the square on t₂; the page image shows it.)

## 3. The K3 with T = U ⊕ ⟨12⟩ — the equal-mass three-loop banana

### 3a. D: the lattice, no operator (printed p. 32, PDF p. 33, eq. (5.7))

> "The bilinear relation (5.3) reduces to Π⁽¹⁾(z)ᵀ Σ₁ Π⁽¹⁾(z) = 0, with Σ₁ = ((0,0,1),(0,12,0),(1,0,0)). (5.7)
> We see that the transcendental lattice in the equal-mass case is T = H ⊕ ⟨12⟩. This is not really a surprise, because it is
> well known that the maximal cuts of the equal-mass banana integrals are products of maximal cuts of the sunrise integral
> [39, 40, 58, 99, 115], and we see that we immediately recover this result from our analysis. In particular, we conclude that
> the periods and the mirror map admit a modular parametrisation, as expected."

D writes H for U. Its ref. [39] is BKV.

### 3b. D: the modular group for T = U ⊕ ⟨2n⟩, and its caveat (printed p. 21, PDF p. 22)

> "M_K3(N) = Γ₀(n)⁺\H, (4.23) with N = E₈(−1)^⊕2 ⊕ H ⊕ ⟨−2n⟩."

> "We know that the monodromy group G̃_M⁺ of our family is a finite-index subgroup of Õ⁺(T), and so via eq. (4.15) we can
> identify a subgroup Γ̃_M⁺ ⊆ Γ₀(n)⁺ such that, ϕ_{n,3}(Γ̃_M⁺) = G̃_M⁺. However we do not necessarily have equality between
> Γ̃_M⁺ and Γ₀(n)⁺."

### 3c. BKV: the operator, printed (p. 9, eq. (2.2.2)), from the page image

> "Theorem 2.2.1. — The three-loop banana integral I(t) = ∫_{xᵢ≥0} 1/((1 + Σxᵢ)(1 + Σxᵢ⁻¹) − t) ∏ dxᵢ/xᵢ satisfies the
> inhomogeneous Picard-Fuchs equation 𝓛_t³ I(t) = −24 with the Picard-Fuchs operator 𝓛_t³ given by"

  **𝓛_t³ := t²(t − 4)(t − 16) d³/dt³ + 6t(t² − 15t + 32) d²/dt² + (7t² − 68t + 64) d/dt + t − 4**   (2.2.2)

> p. 4: "The associated graph hypersurface X_Q(t) := {(1 + Σxᵢ)(1 + Σxᵢ⁻¹) − t = 0} leads to a family of K3 surfaces with
> (generic) Picard number 19, over the modular curve P¹ \ {0, 4, 16, ∞} ≅ Y₁(6)⁺³."

> p. 12: "We now use the fact showed in [Ve, theorem 3], and reviewed in §3.2, that Picard-Fuchs operator is a symmetric square
> of the sunset Picard-Fuch operator."

> p. 27: "The fibres R²_var(π_Q)_*ℤ =: H²_var(X_t) have monodromy group isomorphic to Γ₁(6)⁺³."

BKV prints no order-2 operator in the variable t.

The identification of BKV's family with D's equal-mass case rests on D citing [39] for that case. The two variable conventions
were not compared: D uses zᵢ = mᵢ²/p², BKV uses t. That link is Tier C.

## 4. Monodromy groups, as quoted (Tier L; not computed, not reconciled)

| Operator | Group quoted | Where | Of what |
|---|---|---|---|
| K3 no. 1 partner (Legendre) | Γ₀(4) | KNSP p. 4; V Table 2 caption p. 38 | the elliptic pencil, not the K3 |
| K3 no. 2 partner 𝓛₂⁽²⁾ | none quoted in V or KNSP | — | — |
| banana K3, BKV family | Γ₁(6)⁺³ | BKV pp. 4, 27 | H²_var of the K3 family |
| K3 with T = U ⊕ ⟨2n⟩ (n = 6 for U ⊕ ⟨12⟩) | contained in Γ₀(n)⁺, equality "not necessarily" | D p. 21 (PDF p. 22) | moduli space / monodromy of the family |

---
Generated-by: Claude Opus 5.5 (extraction; formulas from page images) | Verified-by: `k3_astro/check_k3_astro_symsquare.py`
cross-checks the transcriptions where two sources print the same operator (KNSP (8) ↔ V (54); KNSP (14) ↔ V (68)); the banana
operator has one source | Reviewed-by: T0 N
