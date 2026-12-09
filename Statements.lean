/-
  Statements.lean
  ════════════════════════════════════════════════════════════════════════════════

  The frozen-statements file named by `docs/RAPPORT_CLAUDE_CODE_2026-12.md` §0 and CLAUDE.md
  ("Énoncés gelés dans `Statements.lean`"). Created 2026-12-09 on the owner's instruction
  ("Crée le statements.lean et propose les gels des énoncés"). It did not exist before.

  CONTENT. The eight K3-Astro statements and the two new definitions (`ThetaResiduals`,
  `ThetaSymSquareInstance`), VALIDATED by the owner on 2026-12-09 ("Je valide les 8 énoncés et
  définitions nouvelles"). Declarations are copied verbatim from `k3_astro/PROPOSED_STATEMENTS.lean`
  (commit f790aa5 onward); only the namespace and docstrings differ.

  FREEZE STATUS: PROPOSED, NOT YET FROZEN. The freeze is the owner's act. Proposal:
    · the statement lock `k3_astro/STATEMENTS_LOCK_PROPOSED.json` (LeanMaster
      `tools/statement_lock.py`, which hashes every `def` here, body included, comments stripped);
    · an annotated git tag on the commit that adds this file, name proposed in
      `docs/PIVOT_K3_ASTRO_2026-12.md` §8.
  After the freeze, an agent may change proofs and docstrings, never a declaration here.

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

end K3Astro.Statements
