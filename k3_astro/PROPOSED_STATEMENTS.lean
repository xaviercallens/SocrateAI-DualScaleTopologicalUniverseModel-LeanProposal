/-
  k3_astro/PROPOSED_STATEMENTS.lean
  ════════════════════════════════════════════════════════════════════════════════

  DRAFT — NOT FROZEN — SUBMITTED FOR HUMAN VALIDATION (K3-Astro pivot, December 2026).

  SUPERSEDED for the first eight (2026-12-09, second answer): the owner validated ALL eight statements and
  both definitions; they now live verbatim in the root `Statements.lean` (proofs: `k3_astro/K3AstroProofs.lean`).
  This file keeps the history and, at its end, ROUND 2 proposals (banana), not yet validated.

  Earlier owner's review, 2026-12-09: `Statement_K3n2_operator` (2′), `Statement_K3n2_partner` (2″) and
  `Statement_negative_control_D3_plus_1` (N1) VALIDATED and proved (first in a file since folded into `k3_astro/K3AstroProofs.lean`);
  the other five proposals and the two vocabulary definitions are left unvalidated (owner's choice).

  This file proposes STATEMENTS only. Every proposal is a `def … : Prop`, not a theorem, so the
  file asserts nothing and contains no `sorry` and no `axiom`. It is not imported by `Agora.lean`
  or by any library target, and the lakefile is unchanged; compile it on its own with
      lake env lean k3_astro/PROPOSED_STATEMENTS.lean
  Once a human has validated (or amended) a statement, it receives a proof only then. Where validated
  statements are frozen is the owner's decision: the plan names `Statements.lean`, but no such file
  exists on origin/main (3cddac4). No existing module is modified by this file.

  WHICH "SYMMETRIC-SQUARE THEOREM" IS APPLIED. The θ-form one of
  `Agora/Sequences/PartnerOperators.lean` (at origin/main 3cddac4): `partner_res3`, `partner_res2`,
  `partner_res1`, `partner_res0`, which hold for EVERY `CooperRecurrenceParams`. The D-form API of
  `Agora/SymSquare.lean` (`IsSymSquareOf`) needs monic operators with polynomial coefficients; the
  monic forms of both K3 operators below have genuinely rational coefficients (the E-006 trap noted
  in PartnerOperators.lean), so it is used only for the negative control.

  CONSEQUENCE, stated up front: both positive statements are instances of results that hold on the
  whole template. They record that the two operators ARE template instances (with the parameters
  computed by `k3_astro/check_k3_astro_symsquare.py`); they select nothing.

  What is NOT in Lean, and stays exact-SymPy only (certificate
  `k3_astro/certificates/K3_ASTRO_SYMSQUARE.json`):
    · that the printed operators equal the template instances below — for K3 no. 1 this needs the
      gauge y = z^(1/2)·F and the change of variable z = 2w, neither of which is formalized;
    · the Almkvist–van Straten criterion itself (W ≡ 0) for the printed operators;
    · every Riemann scheme, and anything about monodromy (Tier L only).

  Sources of the operators: `papers/foundations/k3_astro_pf_extracts.md`.

  Generated-by: Claude Opus 5.5 | Verified-by: lake env lean (well-typedness only) | Reviewed-by: T0 N
  ════════════════════════════════════════════════════════════════════════════════
-/

import Agora.SymSquare
import Agora.Sequences.PartnerOperators

namespace K3Astro.Proposed

open Polynomial
open Agora.Sequences
open Agora.Sequences.Partner
open Agora.SymSquare

/-! ## Shared vocabulary -/

/-- The four θ-form residual identities of `PartnerOperators.lean`, for an arbitrary order-3 θ-form
    operator `c3·θ³ + c2·θ² + c1·θ + c0` and an arbitrary order-2 partner `P2·θ² + P1·θ + P0`
    (coefficients to the left of θ, in `ℚ[z]`). This is the shape that `partner_res3` …
    `partner_res0` establish for `(cooperC3 p, …, cooperC0 p)` and `(partnerP2 p, …, partnerP0 p)`.
    Proposed as a new definition: it only names the conjunction already proved there. -/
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

/-- PROPOSED STATEMENT 1 (K3 no. 1, symmetric square, θ-form). Expected to follow from
    `partner_res3/2/1/0 k3n1_params`; no proof is supplied here. -/
def Statement_K3n1_symSquare : Prop := ThetaSymSquareInstance k3n1_params

/-- PROPOSED STATEMENT 1′ (K3 no. 1, the operator explicitly). The template instance is the
    θ-form operator `(1−4w+4w²)θ³ + (−6w+12w²)θ² + (−4w+12w²)θ + (−w+4w²)`, i.e. the KNSP
    operator after the gauge and rescaling above (that last link is SymPy-only). -/
def Statement_K3n1_operator : Prop :=
  cooperC3 k3n1_params = 1 - 4 * X + 4 * X ^ 2 ∧
  cooperC2 k3n1_params = -6 * X + 12 * X ^ 2 ∧
  cooperC1 k3n1_params = -4 * X + 12 * X ^ 2 ∧
  cooperC0 k3n1_params = -X + 4 * X ^ 2

/-- PROPOSED STATEMENT 1″ (K3 no. 1, the partner explicitly):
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

/-- PROPOSED STATEMENT 2 (K3 no. 2, symmetric square, θ-form). Expected to follow from
    `partner_res3/2/1/0 k3n2_params`; no proof is supplied here. -/
def Statement_K3n2_symSquare : Prop := ThetaSymSquareInstance k3n2_params

/-- PROPOSED STATEMENT 2′ (K3 no. 2 is the printed Apéry operator, θ by θ):
    θ³: `1 − 34z + z²`; θ²: `−51z + 3z²`; θ¹: `−27z + 3z²`; θ⁰: `−5z + z²` — the expansion of
    KNSP (14) / Vanhove (68). Unlike 1′, no step of this link is outside Lean. -/
def Statement_K3n2_operator : Prop :=
  cooperC3 k3n2_params = 1 - 34 * X + X ^ 2 ∧
  cooperC2 k3n2_params = -51 * X + 3 * X ^ 2 ∧
  cooperC1 k3n2_params = -27 * X + 3 * X ^ 2 ∧
  cooperC0 k3n2_params = -5 * X + X ^ 2

/-- PROPOSED STATEMENT 2″ (the partner is Vanhove's eq. (69), p. 38, coefficient by coefficient):
    θ² − (z/2)(68θ² + 34θ + 5) + z²(θ + ½)² has θ²: `1 − 34z + z²`, θ¹: `−17z + z²`,
    θ⁰: `−(5/2)z + (1/4)z²`. -/
def Statement_K3n2_partner : Prop :=
  partnerP2 k3n2_params = 1 - 34 * X + X ^ 2 ∧
  partnerP1 k3n2_params = -17 * X + X ^ 2 ∧
  partnerP0 k3n2_params = -(C (5 / 2 : ℚ)) * X + C (1 / 4 : ℚ) * X ^ 2

/-! ## Negative controls -/

/-- PROPOSED NEGATIVE CONTROL N1 (an order-3 operator with W ≢ 0). `D³ + 1` (DiffOp3 with
    b = 0, c = 0, d = 1) is not the symmetric square of ANY monic order-2 operator with
    polynomial coefficients. For monic operators the partner is forced (b = 3p, c = 2p²+p′+4q),
    so this is the exact Lean counterpart of the Almkvist–van Straten value W = 2 computed by the
    script. Expected to be provable from `symSquare`'s definition (3p = 0, 4q = 0, then 0 ≠ 1). -/
def Statement_negative_control_D3_plus_1 : Prop :=
  ¬ ∃ L2 : DiffOp2, IsSymSquareOf ⟨0, 0, 1⟩ L2

/-- PROPOSED NEGATIVE CONTROL N2 (the θ-form encoding can fail). The Apéry operator with `z·θ`
    added (θ¹-coefficient `−27z + 3z² + z`) has NO θ-form partner satisfying the four residual
    identities: the first three force P2, P1, P0, and the fourth then fails. The script finds
    W ≠ 0 for the same operator. Weaker than N1 in one respect, stated so it is not over-read:
    failing the θ-form residuals is a statement about this encoding, not by itself the absence of
    every order-2 partner. -/
def Statement_negative_control_perturbed_Apery : Prop :=
  ¬ ∃ P2 P1 P0 : Polynomial ℚ,
    ThetaResiduals (cooperC3 k3n2_params) (cooperC2 k3n2_params)
      (cooperC1 k3n2_params + X) (cooperC0 k3n2_params) P2 P1 P0

/-! ## ROUND 2 PROPOSALS (2026-12-09) — the banana K3. VALIDATED by the owner the same day; now in `Statements.lean`. -/

/-- Template parameters of the banana operator: `(a, b, c, d) = (10, 4, 64, 0)`.
    -- Source: computed by `k3_astro/check_k3_astro_symsquare.py` from Bloch–Kerr–Vanhove
    arXiv:1406.2664 eq. (2.2.2), p. 9, after t = 1/z and the gauge y = z·F (SymPy only);
    Gorodetsky arXiv:2102.11839 v2 p. 2, entry "(α) Domb numbers" (10, 4, 64). -/
def banana_params : CooperRecurrenceParams := ⟨10, 4, 64, 0⟩

/-- PROPOSED STATEMENT 3′ (banana, the template instance θ by θ):
    θ³: `1 − 20z + 64z²`; θ²: `−30z + 192z²`; θ¹: `−18z + 192z²`; θ⁰: `−4z + 64z²`. -/
def Statement_banana_operator : Prop :=
  cooperC3 banana_params = 1 - 20 * X + 64 * X ^ 2 ∧
  cooperC2 banana_params = -30 * X + 192 * X ^ 2 ∧
  cooperC1 banana_params = -18 * X + 192 * X ^ 2 ∧
  cooperC0 banana_params = -4 * X + 64 * X ^ 2

/-- PROPOSED STATEMENT 3″ (banana, symmetric square in θ-form, with its partner explicitly):
    `P2 = 1 − 20z + 64z²`, `P1 = −10z + 64z²`, `P0 = −2z + 16z²` — the partner has INTEGER coefficients
    (unlike Apéry's), matching the integral partner series of `check_k3_astro_integrality.py` (PASS(60)). -/
def Statement_banana_symSquare : Prop :=
  ThetaSymSquareInstance banana_params ∧
  partnerP2 banana_params = 1 - 20 * X + 64 * X ^ 2 ∧
  partnerP1 banana_params = -10 * X + 64 * X ^ 2 ∧
  partnerP0 banana_params = -2 * X + 16 * X ^ 2

end K3Astro.Proposed
