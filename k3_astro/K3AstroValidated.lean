/-
  k3_astro/K3AstroValidated.lean
  ════════════════════════════════════════════════════════════════════════════════

  The three K3-Astro statements VALIDATED by the owner on 2026-12-09 (AskUserQuestion, option
  "2′, 2″ et N1 seulement (Recommandé)"), with proofs. Each statement is copied verbatim from its
  draft in `k3_astro/PROPOSED_STATEMENTS.lean` (`Statement_K3n2_operator`, `Statement_K3n2_partner`,
  `Statement_negative_control_D3_plus_1`), unfolded so that the theorem's type shows its content.

  Not imported by `Agora.lean` or by any library target; the lakefile is unchanged (the directive
  forbids modifying existing modules). Where frozen statements live is still the owner's decision —
  the plan's `Statements.lean` does not exist on origin/main. Compile on its own:
      lake env lean k3_astro/K3AstroValidated.lean

  What these prove, and what not:
    · `k3n2_operator`: the template instance (17, 5, 1, 0) of `PartnerOperators.lean` has, θ by θ,
      the coefficients of the Apéry operator as printed in KNSP arXiv:2401.07899 eq. (14) and Vanhove
      arXiv:2612.06116 eq. (68). This puts the transcription in the kernel; that the printed operator
      is the Picard–Fuchs operator of the diagram-40 K3 is the sources' claim (Tier L).
    · `k3n2_partner`: the template partner at (17, 5, 1, 0) is Vanhove's eq. (69), coefficient by
      coefficient. Together with `partner_res0..3` this gives L₃ = P₂ · Sym²(L₂) in θ-form for the
      printed operator — a property every template instance has (E-004), so it selects nothing.
    · `negative_control_D3_plus_1`: `D³ + 1` is the symmetric square of no monic order-2 operator
      with polynomial coefficients — the kernel counterpart of the Almkvist–van Straten value W = 2.
    Nothing about physics.

  Generated-by: Claude Opus 5.5 | Verified-by: lake env lean + #print axioms (see the PR) | Reviewed-by: T0 N
  ════════════════════════════════════════════════════════════════════════════════
-/

import Agora.SymSquare
import Agora.Sequences.PartnerOperators

namespace K3Astro.Validated

open Polynomial
open Agora.Sequences
open Agora.Sequences.Partner
open Agora.SymSquare

/-- Template parameters of K3 no. 2 (the Apéry operator): `(a, b, c, d) = (17, 5, 1, 0)`.
    -- Source: computed by `k3_astro/check_k3_astro_symsquare.py` from KNSP arXiv:2401.07899 eq. (14),
    p. 5, = Vanhove arXiv:2612.06116 eq. (68), p. 38; also Gorodetsky arXiv:2102.11839 v2 p. 2,
    entry "(γ) Apéry numbers" (17, 5, 1). Same definition as `K3Astro.Proposed.k3n2_params`. -/
def k3n2_params : CooperRecurrenceParams := ⟨17, 5, 1, 0⟩

/-- Validated statement 2′: the template instance is the printed Apéry operator, θ by θ. -/
theorem k3n2_operator :
    cooperC3 k3n2_params = 1 - 34 * X + X ^ 2 ∧
    cooperC2 k3n2_params = -51 * X + 3 * X ^ 2 ∧
    cooperC1 k3n2_params = -27 * X + 3 * X ^ 2 ∧
    cooperC0 k3n2_params = -5 * X + X ^ 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  simp [cooperC3, cooperC2, cooperC1, cooperC0, k3n2_params, map_ofNat] <;> ring

/-- Validated statement 2″: the template partner is Vanhove's eq. (69),
    θ² − (z/2)(68θ² + 34θ + 5) + z²(θ + ½)². -/
theorem k3n2_partner :
    partnerP2 k3n2_params = 1 - 34 * X + X ^ 2 ∧
    partnerP1 k3n2_params = -17 * X + X ^ 2 ∧
    partnerP0 k3n2_params = -(C (5 / 2 : ℚ)) * X + C (1 / 4 : ℚ) * X ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;>
  simp [partnerP2, partnerP1, partnerP0, k3n2_params, map_ofNat] <;> ring

/-- Validated negative control N1: `D³ + 1` (`DiffOp3` with b = 0, c = 0, d = 1) is not
    `symSquare` of any `DiffOp2`. -/
theorem negative_control_D3_plus_1 : ¬ ∃ L2 : DiffOp2, IsSymSquareOf ⟨0, 0, 1⟩ L2 := by
  rintro ⟨⟨p, q⟩, h⟩
  simp only [IsSymSquareOf, symSquare, DiffOp3.mk.injEq] at h
  obtain ⟨hb, hc, hd⟩ := h
  have hp : p = 0 := by
    have : (3 : Polynomial ℚ) * p = 0 := hb.symm
    rcases mul_eq_zero.mp this with h3 | h3
    · exact absurd h3 (by norm_num)
    · exact h3
  subst hp
  have hq : q = 0 := by
    have : (4 : Polynomial ℚ) * q = 0 := by simpa using hc.symm
    rcases mul_eq_zero.mp this with h4 | h4
    · exact absurd h4 (by norm_num)
    · exact h4
  subst hq
  simp at hd

end K3Astro.Validated
