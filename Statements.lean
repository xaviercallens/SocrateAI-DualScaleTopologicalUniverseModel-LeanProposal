/-
  Statements.lean
  ════════════════════════════════════════════════════════════════════════════════

  The frozen-statements file named by `docs/RAPPORT_CLAUDE_CODE_2026-12.md` §0 and CLAUDE.md
  ("Énoncés gelés dans `Statements.lean`"). Created 2026-12-09 on the owner's instruction
  ("Crée le statements.lean et propose les gels des énoncés"). It did not exist before.

  CONTENT. The ten K3-Astro statements (eight validated in the first round, 3′ and 3″ — the banana —
  in the second round, same day) and the two new definitions (`ThetaResiduals`,
  `ThetaSymSquareInstance`), VALIDATED by the owner on 2026-12-09 ("Je valide les 8 énoncés et
  définitions nouvelles"). Declarations are copied verbatim from `k3_astro/PROPOSED_STATEMENTS.lean`
  (commit f790aa5 onward); only the namespace and docstrings differ.

  FREEZE STATUS (2026-12-09, owner's choice "Sur main après fusion + verrou du dépôt"): every declaration
  here is locked in the repository's `docs/statement_lock.json` (LeanMaster `tools/statement_lock.py`,
  `def` bodies included, comments stripped). The freeze is completed by the annotated tag
  `k3-astro-statements-freeze-2026-12-09` on the merge commit of PR #15 in `main` — the owner's act.
  After the freeze, an agent may change proofs and docstrings, never a declaration here.

  ROUND 4 (2026-12-10). Twelve integer lattice statements (PB-1..5, PB-N banana; PA-1..5, PA-N Apéry) and their
  27 matrix definitions, validated by the owner on 2026-12-10 ("Oui va pour 1, 2, 3 et 4", item 2), added in the
  namespaces `BananaLattice` / `AperyLattice` with PB_ / PA_ name prefixes. Locked in `docs/statement_lock.json`
  (39 additions, nothing changed). Their freeze is completed only by a new annotated tag set on the owner's yes;
  the 2026-12-09 tag covers the first fifteen declarations only.

  ROUND 5 (2026-12-10). Six quartic-mirror statements (PQ-1..5, PQ-N) and their 10 matrix definitions, validated by the
  owner on 2026-12-10, in namespace `QuarticLattice` (PQ_ prefix). Locked in `docs/statement_lock.json`; frozen only by a
  new annotated tag on the owner's yes.

  Statements are `def … : Prop`; proofs live in `k3_astro/K3AstroProofs.lean`. This file contains no
  `theorem`, no `sorry`, no `axiom`. It is not imported by `Agora.lean`; the lakefile is unchanged
  (build: `k3_astro/build_k3_astro.sh`).

  Scope (Elenchus tiers): every statement is a polynomial identity over ℚ about the Stream 1
  template of `Agora/Sequences/PartnerOperators.lean`. That these template instances ARE the
  Picard–Fuchs operators of the 4PM/5PM K3 surfaces is the literature's claim (Tier L) plus exact
  SymPy checks (Tier X, accepted by the owner without pre-registration, 2026-12-09). No physics.

  Generated-by: Claude Opus 5.5 | Verified-by: lake env lean + statement_lock | Reviewed-by: T0 Y (validation 2026-12-09)
  ════════════════════════════════════════════════════════════════════════════════
-/

import Agora.SymSquare
import Agora.Sequences.PartnerOperators
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

namespace K3Astro.Statements

open Polynomial
open Agora.Sequences
open Agora.Sequences.Partner
open Agora.SymSquare

/-! ## Shared vocabulary -/

/-- The four θ-form residual identities of `PartnerOperators.lean`, for an arbitrary order-3 θ-form
    operator `c3·θ³ + c2·θ² + c1·θ + c0` and an arbitrary order-2 partner `P2·θ² + P1·θ + P0`
    (coefficients to the left of θ, in `ℚ[z]`). This is the shape that `partner_res3` …
    `partner_res0` establish for `(cooperC3 p, …, cooperC0 p)` and `(partnerP2 p, …, partnerP0 p)`.
    New definition (validated by the owner 2026-12-09): it only names the conjunction already proved there. -/
def ThetaResiduals (c3 c2 c1 c0 P2 P1 P0 : Polynomial ℚ) : Prop :=
  c3 = P2 ∧ c2 = 3 * P1 ∧ c1 = thetaC P1 + 4 * P0 ∧ c0 = 2 * thetaC P0

/-- A template instance satisfies the θ-form symmetric-square identities with the partner
    `partnerP2/P1/P0` of PartnerOperators.lean. -/
def ThetaSymSquareInstance (p : CooperRecurrenceParams) : Prop :=
  ThetaResiduals (cooperC3 p) (cooperC2 p) (cooperC1 p) (cooperC0 p)
    (partnerP2 p) (partnerP1 p) (partnerP0 p)

/-! ## K3 no. 1 — the 4PM K3 (reappears at 5PM 1SF, diagrams 4, 5, 6; 2SF, diagrams 38, 39) -/

/-- Template parameters of K3 no. 1: `(a, b, c, d) = (2, 1, 4, 0)`.
    -- Source: computed, not transcribed — `k3_astro/check_k3_astro_symsquare.py` solves for them
    from KNSP arXiv:2401.07899 eq. (8), p. 4,
        (2θ−1)³ + z²(2θ+1)³ − 4zθ(4θ²+1),   z = x²,
    after the gauge y = z^(1/2)·F and the change of variable z = 2w. The same script checks that
    Vanhove arXiv:2612.06116 eq. (54), p. 34, is the pull-back of eq. (8) by z = x².
    Note: c = a², so the θ³-coefficient `1 − 4w + 4w²` is a square — one double singular point. -/
def k3n1_params : CooperRecurrenceParams := ⟨2, 1, 4, 0⟩

/-- STATEMENT 1 (K3 no. 1, symmetric square, θ-form). Expected to follow from
    `partner_res3/2/1/0 k3n1_params`; proof in `k3_astro/K3AstroProofs.lean`. -/
def Statement_K3n1_symSquare : Prop := ThetaSymSquareInstance k3n1_params

/-- STATEMENT 1′ (K3 no. 1, the operator explicitly). The template instance is the
    θ-form operator `(1−4w+4w²)θ³ + (−6w+12w²)θ² + (−4w+12w²)θ + (−w+4w²)`, i.e. the KNSP
    operator after the gauge and rescaling above (that last link is SymPy-only). -/
def Statement_K3n1_operator : Prop :=
  cooperC3 k3n1_params = 1 - 4 * X + 4 * X ^ 2 ∧
  cooperC2 k3n1_params = -6 * X + 12 * X ^ 2 ∧
  cooperC1 k3n1_params = -4 * X + 12 * X ^ 2 ∧
  cooperC0 k3n1_params = -X + 4 * X ^ 2

/-- STATEMENT 1″ (K3 no. 1, the partner explicitly):
    `P2 = (1−2w)²`, `P1 = −2w + 4w²`, `P0 = −w/2 + w²`. Its relation to the Legendre operator
    θ² − z(θ+½)² is a gauge (y ↦ z^(1/4)·y) plus the rescaling, checked in SymPy only. -/
def Statement_K3n1_partner : Prop :=
  partnerP2 k3n1_params = (1 - 2 * X) ^ 2 ∧
  partnerP1 k3n1_params = -2 * X + 4 * X ^ 2 ∧
  partnerP0 k3n1_params = -(C (1 / 2 : ℚ)) * X + X ^ 2

/-! ## K3 no. 2 — the 5PM 2SF K3 (diagram 40, even parity): the Apéry operator -/

/-- Template parameters of K3 no. 2: `(a, b, c, d) = (17, 5, 1, 0)`, no gauge, no rescaling.
    -- Source: computed by `k3_astro/check_k3_astro_symsquare.py` from the Apéry operator
        θ³ − z(2θ+1)(17θ²+17θ+5) + z²(θ+1)³,   z = x²,
    printed identically as KNSP arXiv:2401.07899 eq. (14), p. 5, and Vanhove arXiv:2612.06116
    eq. (68), p. 38. -/
def k3n2_params : CooperRecurrenceParams := ⟨17, 5, 1, 0⟩

/-- STATEMENT 2 (K3 no. 2, symmetric square, θ-form). Expected to follow from
    `partner_res3/2/1/0 k3n2_params`; proof in `k3_astro/K3AstroProofs.lean`. -/
def Statement_K3n2_symSquare : Prop := ThetaSymSquareInstance k3n2_params

/-- STATEMENT 2′ (K3 no. 2 is the printed Apéry operator, θ by θ):
    θ³: `1 − 34z + z²`; θ²: `−51z + 3z²`; θ¹: `−27z + 3z²`; θ⁰: `−5z + z²` — the expansion of
    KNSP (14) / Vanhove (68). Unlike 1′, no step of this link is outside Lean. -/
def Statement_K3n2_operator : Prop :=
  cooperC3 k3n2_params = 1 - 34 * X + X ^ 2 ∧
  cooperC2 k3n2_params = -51 * X + 3 * X ^ 2 ∧
  cooperC1 k3n2_params = -27 * X + 3 * X ^ 2 ∧
  cooperC0 k3n2_params = -5 * X + X ^ 2

/-- STATEMENT 2″ (the partner is Vanhove's eq. (69), p. 38, coefficient by coefficient):
    θ² − (z/2)(68θ² + 34θ + 5) + z²(θ + ½)² has θ²: `1 − 34z + z²`, θ¹: `−17z + z²`,
    θ⁰: `−(5/2)z + (1/4)z²`. -/
def Statement_K3n2_partner : Prop :=
  partnerP2 k3n2_params = 1 - 34 * X + X ^ 2 ∧
  partnerP1 k3n2_params = -17 * X + X ^ 2 ∧
  partnerP0 k3n2_params = -(C (5 / 2 : ℚ)) * X + C (1 / 4 : ℚ) * X ^ 2

/-! ## Negative controls -/

/-- NEGATIVE CONTROL N1 (an order-3 operator with W ≢ 0). `D³ + 1` (DiffOp3 with
    b = 0, c = 0, d = 1) is not the symmetric square of ANY monic order-2 operator with
    polynomial coefficients. For monic operators the partner is forced (b = 3p, c = 2p²+p′+4q),
    so this is the exact Lean counterpart of the Almkvist–van Straten value W = 2 computed by the
    script. Expected to be provable from `symSquare`'s definition (3p = 0, 4q = 0, then 0 ≠ 1). -/
def Statement_negative_control_D3_plus_1 : Prop :=
  ¬ ∃ L2 : DiffOp2, IsSymSquareOf ⟨0, 0, 1⟩ L2

/-- NEGATIVE CONTROL N2 (the θ-form encoding can fail). The Apéry operator with `z·θ`
    added (θ¹-coefficient `−27z + 3z² + z`) has NO θ-form partner satisfying the four residual
    identities: the first three force P2, P1, P0, and the fourth then fails. The script finds
    W ≠ 0 for the same operator. Weaker than N1 in one respect, stated so it is not over-read:
    failing the θ-form residuals is a statement about this encoding, not by itself the absence of
    every order-2 partner. -/
def Statement_negative_control_perturbed_Apery : Prop :=
  ¬ ∃ P2 P1 P0 : Polynomial ℚ,
    ThetaResiduals (cooperC3 k3n2_params) (cooperC2 k3n2_params)
      (cooperC1 k3n2_params + X) (cooperC0 k3n2_params) P2 P1 P0

/-! ## The banana K3 (T = U ⊕ ⟨12⟩ per Duhr eq. (5.7), Tier L) — statements 3′ and 3″, validated by the owner 2026-12-09 (second round). -/

/-- Template parameters of the banana operator: `(a, b, c, d) = (10, 4, 64, 0)`.
    -- Source: computed by `k3_astro/check_k3_astro_symsquare.py` from Bloch–Kerr–Vanhove
    arXiv:1406.2664 eq. (2.2.2), p. 9, after t = 1/z and the gauge y = z·F (SymPy only);
    Gorodetsky arXiv:2102.11839 v2 p. 2, entry "(α) Domb numbers" (10, 4, 64). -/
def banana_params : CooperRecurrenceParams := ⟨10, 4, 64, 0⟩

/-- STATEMENT 3′ (banana, the template instance θ by θ):
    θ³: `1 − 20z + 64z²`; θ²: `−30z + 192z²`; θ¹: `−18z + 192z²`; θ⁰: `−4z + 64z²`. -/
def Statement_banana_operator : Prop :=
  cooperC3 banana_params = 1 - 20 * X + 64 * X ^ 2 ∧
  cooperC2 banana_params = -30 * X + 192 * X ^ 2 ∧
  cooperC1 banana_params = -18 * X + 192 * X ^ 2 ∧
  cooperC0 banana_params = -4 * X + 64 * X ^ 2

/-- STATEMENT 3″ (banana, symmetric square in θ-form, with its partner explicitly):
    `P2 = 1 − 20z + 64z²`, `P1 = −10z + 64z²`, `P0 = −2z + 16z²` — the partner has INTEGER coefficients
    (unlike Apéry's), matching the integral partner series of `check_k3_astro_integrality.py` (PASS(60)). -/
def Statement_banana_symSquare : Prop :=
  ThetaSymSquareInstance banana_params ∧
  partnerP2 banana_params = 1 - 20 * X + 64 * X ^ 2 ∧
  partnerP1 banana_params = -10 * X + 64 * X ^ 2 ∧
  partnerP0 banana_params = -2 * X + 16 * X ^ 2

/-! ## Round 4 (2026-12-10): integer lattice statements, validated by the owner ("Oui va pour … 2", 2026-12-10)

Copied verbatim from `k3_astro/PROPOSED_BANANA_LATTICE.lean` (PB, generator `gen_proposed_banana_lattice.py`) and
`k3_astro/PROPOSED_APERY_LATTICE.lean` (PA, generator `gen_proposed_apery_lattice.py`); only the namespaces differ and every name carries a PB_ / PA_ prefix
(the statement lock keys declarations by short name; without the prefix ten banana/Apéry names would collide).
They certify the ARITHMETIC of matrices read from the certificates. That these matrices ARE the monodromy of the
operators (recognition in certified balls), that the model elements generate Γ₀(6)+3 / Γ₀(6)+6 (explicit words),
and that T is the transcendental lattice (Duhr; Peters–Stienstra) are NOT in Lean (Tier X / Tier L).
Not frozen until the owner's tag. -/

namespace BananaLattice

open Matrix

/-- Recognised monodromy around t = 0 (MUM point), orbit basis. -/
def PB_R0 : Matrix (Fin 3) (Fin 3) ℤ := !![1, -15, -36; 0, 5, 16; 0, -1, -3]
/-- Recognised monodromy around t = 4 (a reflection). -/
def PB_R4 : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 7; 1, 0, -7; 0, 0, 1]
/-- Recognised monodromy around t = 16 (a reflection). -/
def PB_R16 : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 1; 0, 1, 0; 1, -1, 0]
/-- Loop around t = ∞ (z = 0), the second MUM point: the product of the three loops in the order ['0', '4', '16'] (or its inverse,
    as the generator found), written out. -/
def PB_Rinf : Matrix (Fin 3) (Fin 3) ℤ := !![10, -18, -9; 5, -8, -3; -2, 3, 1]
/-- The invariant symmetric bilinear form, orbit basis (unique up to scale; signature (2,1), det −24). -/
def PB_formQ : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 4; 1, 0, -3; 4, -3, 0]
/-- Unimodular change of basis (columns f, e, w) splitting `PB_formQ` as U ⊕ ⟨24⟩. -/
def PB_splitQ : Matrix (Fin 3) (Fin 3) ℤ := !![1, -99, 69; 0, -11, 4; 0, 3, -1]

/-- Model of T = U ⊕ ⟨12⟩ (binary forms 6x·X² + 12z·XY + y·Y², norm 12z² − 2xy). -/
def PB_gramT : Matrix (Fin 3) (Fin 3) ℤ := !![0, -1, 0; -1, 0, 0; 0, 0, 12]
/-- Model action of τ ↦ τ + 1 on T. -/
def PB_actCusp : Matrix (Fin 3) (Fin 3) ℤ := !![1, 0, 0; 6, 1, 12; 1, 0, 1]
/-- Model action of the W₃-type involution e₁ = [[-15, 38], [-6, 15]] on T. -/
def PB_actE1 : Matrix (Fin 3) (Fin 3) ℤ := !![75, 2, 60; 2888, 75, 2280; -190, -5, -151]
/-- Model action of the W₃-type involution e₂ = [[-27, 61], [-12, 27]] on T. -/
def PB_actE2 : Matrix (Fin 3) (Fin 3) ℤ := !![243, 8, 216; 7442, 243, 6588; -549, -18, -487]
/-- The intertwiner (operator side → T), denominators cleared (factor 8). -/
def PB_interP : Matrix (Fin 3) (Fin 3) ℤ := !![1, -3, -3; 24, -98, -128; -2, 7, 8]
/-- The sublattice of T reached from the orbit lattice (columns; |det| = 4). -/
def PB_subL : Matrix (Fin 3) (Fin 3) ℤ := !![1, 0, 0; 0, 2, 0; 0, 1, 2]
/-- `PB_interP` in the basis of `PB_subL`, divided by 1 (a unimodular matrix: `PB_interP` maps ℤ³ onto 1·PB_subL·ℤ³). -/
def PB_interInSub : Matrix (Fin 3) (Fin 3) ℤ := !![1, -3, -3; 12, -49, -64; -7, 28, 36]
/-- Half of the form of T restricted to `PB_subL`. -/
def PB_gramSub : Matrix (Fin 3) (Fin 3) ℤ := !![0, -1, 0; -1, 6, 12; 0, 12, 24]
/-- Negative control: PB_R4 with one entry changed. -/
def PB_R4bad : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 8; 1, 0, -7; 0, 0, 1]

/-- PROPOSED PB-1: the recognised matrices satisfy the monodromy relations: PB_R4, PB_R16 involutions; PB_R0 and PB_Rinf maximally
    unipotent (cube of (R − 1) zero, square not zero). -/
def Statement_PB_monodromy_relations : Prop :=
  PB_R4 * PB_R4 = 1 ∧ PB_R16 * PB_R16 = 1 ∧ (PB_R0 - 1) ^ 3 = 0 ∧ (PB_R0 - 1) ^ 2 ≠ 0 ∧ (PB_Rinf - 1) ^ 3 = 0 ∧ (PB_Rinf - 1) ^ 2 ≠ 0

/-- PROPOSED PB-2: the bilinear form `PB_formQ` is invariant under the three generators. -/
def Statement_PB_form_invariant : Prop :=
  PB_R0ᵀ * PB_formQ * PB_R0 = PB_formQ ∧ PB_R4ᵀ * PB_formQ * PB_R4 = PB_formQ ∧ PB_R16ᵀ * PB_formQ * PB_R16 = PB_formQ

/-- PROPOSED PB-3: integral change of basis to U ⊕ ⟨24⟩. -/
def Statement_PB_split_U24 : Prop :=
  PB_splitQᵀ * PB_formQ * PB_splitQ = !![0, 1, 0; 1, 0, 0; 0, 0, 24] ∧ PB_splitQ.det = -1

/-- PROPOSED PB-4: the intertwiner conjugates the monodromy to Γ₀(6)+3 acting on T (reflections up to the central −1). -/
def Statement_PB_intertwining : Prop :=
  PB_interP * PB_Rinf = PB_actCusp * PB_interP ∧ PB_interP * PB_R16 = -(PB_actE1 * PB_interP) ∧ PB_interP * PB_R4 = -(PB_actE2 * PB_interP) ∧
  PB_actE1ᵀ * PB_gramT * PB_actE1 = PB_gramT ∧ PB_actE2ᵀ * PB_gramT * PB_actE2 = PB_gramT ∧ PB_actCuspᵀ * PB_gramT * PB_actCusp = PB_gramT

/-- PROPOSED PB-5: the image of the orbit lattice is 1·PB_subL, PB_subL has index 4 in T, and the form of T on PB_subL is twice
    `PB_gramSub`, of determinant −24 (i.e. 2·(U ⊕ ⟨24⟩) up to isometry). -/
def Statement_PB_index_four : Prop :=
  PB_interP = (1 : ℤ) • (PB_subL * PB_interInSub) ∧ PB_interInSub.det = 1 ∧ PB_subL.det = 4 ∧
  PB_subLᵀ * PB_gramT * PB_subL = (2 : ℤ) • PB_gramSub ∧ PB_gramSub.det = -24

/-- PROPOSED PB-N (negative control): a matrix that does not preserve the form — PB_R4 with one entry changed. -/
def Statement_PB_negative_form : Prop := PB_R4badᵀ * PB_formQ * PB_R4bad ≠ PB_formQ

end BananaLattice

namespace AperyLattice

open Matrix

/-- Recognised monodromy around z = 0 (MUM point), in a Z-basis of the orbit lattice. -/
def PA_A0 : Matrix (Fin 3) (Fin 3) ℤ := !![-359, -246, -450; 100, 66, 125; 236, 163, 296]
/-- Recognised monodromy around z = 17 − 12√2 (a reflection). -/
def PA_Am : Matrix (Fin 3) (Fin 3) ℤ := !![196, 125, 245; -78, -49, -98; -117, -75, -146]
/-- Recognised monodromy around z = 17 + 12√2 (a reflection). -/
def PA_Ap : Matrix (Fin 3) (Fin 3) ℤ := !![4, 5, 5; 0, 1, 0; -3, -5, -4]
/-- Loop around z = ∞ (second MUM point): product of the three loops in the order ['0', 'zm', 'zp'], later loops on the left. -/
def PA_Ainf : Matrix (Fin 3) (Fin 3) ℤ := !![-71, -54, -90; -26, -20, -33; 74, 57, 94]
/-- The invariant symmetric bilinear form on the orbit lattice, primitive (det −12). -/
def PA_formQ : Matrix (Fin 3) (Fin 3) ℤ := !![8, -7, 5; -7, -12, -12; 5, -12, 0]

/-- Model of T = U ⊕ ⟨12⟩ (binary forms 6x·X² + 12z·XY + y·Y², norm 12z² − 2xy). -/
def PA_gramT : Matrix (Fin 3) (Fin 3) ℤ := !![0, -1, 0; -1, 0, 0; 0, 0, 12]
/-- Model action of τ ↦ τ + 1 on T. -/
def PA_actCusp : Matrix (Fin 3) (Fin 3) ℤ := !![1, 0, 0; 6, 1, 12; 1, 0, 1]
/-- Model action of the W₆-type involution e₁ = [[0, 1], [-6, 0]] on T. -/
def PA_actE1 : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 0; 1, 0, 0; 0, 0, -1]
/-- Model action of the W₆-type involution e₂ = [[-12, 5], [-30, 12]] on T. -/
def PA_actE2 : Matrix (Fin 3) (Fin 3) ℤ := !![24, 25, 120; 25, 24, 120; -10, -10, -49]
/-- The intertwiner (orbit lattice → T), scaled to be integral and primitive. -/
def PA_interP : Matrix (Fin 3) (Fin 3) ℤ := !![-20, -13, -25; -19, -12, -24; 8, 5, 10]
/-- Basis of T (columns) splitting its form as U ⊕ ⟨12⟩. -/
def PA_splitT : Matrix (Fin 3) (Fin 3) ℤ := !![0, -1, 0; 1, -384, 96; 0, -8, 1]
/-- Negative control: PA_Am with one entry changed. -/
def PA_Ambad : Matrix (Fin 3) (Fin 3) ℤ := !![196, 125, 246; -78, -49, -98; -117, -75, -146]

/-- PROPOSED PA-1: monodromy relations: PA_Am, PA_Ap involutions of determinant −1; PA_A0 and PA_Ainf maximally unipotent. -/
def Statement_PA_monodromy_relations : Prop :=
  PA_Am * PA_Am = 1 ∧ PA_Ap * PA_Ap = 1 ∧ PA_Am.det = -1 ∧ PA_Ap.det = -1 ∧
  (PA_A0 - 1) ^ 3 = 0 ∧ (PA_A0 - 1) ^ 2 ≠ 0 ∧ (PA_Ainf - 1) ^ 3 = 0 ∧ (PA_Ainf - 1) ^ 2 ≠ 0

/-- PROPOSED PA-2: `PA_formQ` is invariant under the three generators and has determinant −12. -/
def Statement_PA_form_invariant : Prop :=
  PA_A0ᵀ * PA_formQ * PA_A0 = PA_formQ ∧ PA_Amᵀ * PA_formQ * PA_Am = PA_formQ ∧ PA_Apᵀ * PA_formQ * PA_Ap = PA_formQ ∧ PA_formQ.det = -12

/-- PROPOSED PA-3: the intertwiner conjugates the monodromy to Γ₀(6)+6 acting on T (reflections up to the central −1),
    and the three model elements preserve the form of T. -/
def Statement_PA_intertwining : Prop :=
  PA_interP * PA_A0 = PA_actCusp * PA_interP ∧ PA_interP * PA_Am = (-(PA_actE1 * PA_interP)) ∧ PA_interP * PA_Ap = (-(PA_actE2 * PA_interP)) ∧
  PA_actE1ᵀ * PA_gramT * PA_actE1 = PA_gramT ∧ PA_actE2ᵀ * PA_gramT * PA_actE2 = PA_gramT ∧ PA_actCuspᵀ * PA_gramT * PA_actCusp = PA_gramT

/-- PROPOSED PA-4 (index 1): the intertwiner is unimodular and carries `PA_formQ` to 1·(form of T); hence the orbit lattice
    with its primitive form is isometric to T = U ⊕ ⟨12⟩ (up to the sign/scale 1). -/
def Statement_PA_index_one : Prop :=
  PA_interP.det = 1 ∧ PA_interPᵀ * PA_gramT * PA_interP = (1 : ℤ) • PA_formQ

/-- PROPOSED PA-5: explicit splitting of T as U ⊕ ⟨12⟩. -/
def Statement_PA_split_U12 : Prop :=
  PA_splitTᵀ * PA_gramT * PA_splitT = !![0, 1, 0; 1, 0, 0; 0, 0, 12] ∧ PA_splitT.det = 1

/-- PROPOSED PA-N (negative control): PA_Am with one entry changed does not preserve the form. -/
def Statement_PA_negative_form : Prop := PA_Ambadᵀ * PA_formQ * PA_Ambad ≠ PA_formQ

end AperyLattice

/-! ## Round 5 (2026-12-10): quartic-mirror lattice statements PQ, validated by the owner ("Oui", 2026-12-10)

Copied verbatim from `k3_astro/PROPOSED_QUARTIC_LATTICE.lean` (generator `gen_proposed_quartic_lattice.py`); only the
namespace differs (names already carry the PQ_ prefix). Same scope as PB/PA: the ARITHMETIC of matrices read from the
certificates; that they ARE the monodromy (recognition in certified balls), that the model elements generate Γ₀(2)+
(explicit words), and that T = U ⊕ ⟨4⟩ is the transcendental lattice (Smith, after Batyrev) are NOT in Lean.
Not frozen until the owner's tag. -/

namespace QuarticLattice

open Matrix

/-- Recognised monodromy around x = 0 (MUM point), orbit basis. -/
def PQ_R0 : Matrix (Fin 3) (Fin 3) ℤ := !![1, 0, -4; 0, 0, -1; 0, 1, 2]
/-- Recognised monodromy around x = 1/256 (a reflection). -/
def PQ_R1 : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 3; 1, 0, -3; 0, 0, 1]
/-- Loop around x = ∞: R1 · R0 (loop 0 first), written out. -/
def PQ_Rinf : Matrix (Fin 3) (Fin 3) ℤ := !![0, 3, 5; 1, -3, -10; 0, 1, 2]
/-- The invariant symmetric bilinear form, primitive (det −4). -/
def PQ_formQ : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 1; 1, 0, -2; 1, -2, 0]

/-- Model of T = U ⊕ ⟨4⟩ (binary forms 2x·X² + 4z·XY + y·Y², norm 4z² − 2xy). -/
def PQ_gramT : Matrix (Fin 3) (Fin 3) ℤ := !![0, -1, 0; -1, 0, 0; 0, 0, 4]
/-- Model action of τ ↦ τ + 1 on T. -/
def PQ_actCusp : Matrix (Fin 3) (Fin 3) ℤ := !![1, 0, 0; 2, 1, 4; 1, 0, 1]
/-- Model action of the Fricke involution W₂ = [[0, 1], [-2, 0]] on T. -/
def PQ_actW2 : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 0; 1, 0, 0; 0, 0, -1]
/-- The intertwiner (orbit lattice → T). -/
def PQ_interP : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 1; -1, 0, 2; 0, 0, 1]
/-- Basis of T (columns) splitting its form as U ⊕ ⟨4⟩. -/
def PQ_splitT : Matrix (Fin 3) (Fin 3) ℤ := !![0, -1, 0; 1, -128, 32; 0, -8, 1]
/-- Negative control: R1 with one entry changed. -/
def PQ_R1bad : Matrix (Fin 3) (Fin 3) ℤ := !![0, 1, 4; 1, 0, -3; 0, 0, 1]

/-- PROPOSED PQ-1: R1 is an involution of determinant −1; R0 is maximally unipotent; the loop at ∞ has order exactly 4. -/
def Statement_PQ_monodromy_relations : Prop :=
  PQ_R1 * PQ_R1 = 1 ∧ PQ_R1.det = -1 ∧ (PQ_R0 - 1) ^ 3 = 0 ∧ (PQ_R0 - 1) ^ 2 ≠ 0 ∧
  PQ_Rinf = PQ_R1 * PQ_R0 ∧ PQ_Rinf ^ 4 = 1 ∧ PQ_Rinf ^ 2 ≠ 1

/-- PROPOSED PQ-2: `PQ_formQ` is invariant under both generators and has determinant −4. -/
def Statement_PQ_form_invariant : Prop :=
  PQ_R0ᵀ * PQ_formQ * PQ_R0 = PQ_formQ ∧ PQ_R1ᵀ * PQ_formQ * PQ_R1 = PQ_formQ ∧ PQ_formQ.det = -4

/-- PROPOSED PQ-3: the intertwiner conjugates R0 to the cusp translation and R1 to minus the Fricke involution W₂
    on T; both model elements preserve the form of T. -/
def Statement_PQ_intertwining : Prop :=
  PQ_interP * PQ_R0 = PQ_actCusp * PQ_interP ∧ PQ_interP * PQ_R1 = (-(PQ_actW2 * PQ_interP)) ∧
  PQ_actW2ᵀ * PQ_gramT * PQ_actW2 = PQ_gramT ∧ PQ_actCuspᵀ * PQ_gramT * PQ_actCusp = PQ_gramT

/-- PROPOSED PQ-4 (index 1): the intertwiner is unimodular and carries `PQ_formQ` to 1·(form of T). -/
def Statement_PQ_index_one : Prop :=
  PQ_interP.det = 1 ∧ PQ_interPᵀ * PQ_gramT * PQ_interP = (1 : ℤ) • PQ_formQ

/-- PROPOSED PQ-5: explicit splitting of T as U ⊕ ⟨4⟩. -/
def Statement_PQ_split_U4 : Prop :=
  PQ_splitTᵀ * PQ_gramT * PQ_splitT = !![0, 1, 0; 1, 0, 0; 0, 0, 4] ∧ PQ_splitT.det = 1

/-- PROPOSED PQ-N (negative control): R1 with one entry changed does not preserve the form. -/
def Statement_PQ_negative_form : Prop := PQ_R1badᵀ * PQ_formQ * PQ_R1bad ≠ PQ_formQ

end QuarticLattice

end K3Astro.Statements
