/-
  k3_astro/K3AstroProofs.lean — proofs of the ten K3-Astro statements of `Statements.lean`.

  Each theorem's type is exactly a `Statement_*` of `K3Astro.Statements`, so a statement cannot be
  weakened here: changing one means changing `Statements.lean`, which the statement lock detects.
  Build: `k3_astro/build_k3_astro.sh` (compiles `Statements.lean` first, then this file; lakefile
  unchanged). Axioms: see the build script's `#print axioms` output.

  Generated-by: Claude Opus 5.5 | Verified-by: Lean kernel (producer = verifier; no third-party review) | Reviewed-by: T0 N
-/

import Statements

namespace K3Astro.Proofs

open Polynomial
open Agora.Sequences
open Agora.Sequences.Partner
open Agora.SymSquare
open K3Astro.Statements

theorem K3n1_symSquare : Statement_K3n1_symSquare :=
  ⟨partner_res3 _, partner_res2 _, partner_res1 _, partner_res0 _⟩

theorem K3n2_symSquare : Statement_K3n2_symSquare :=
  ⟨partner_res3 _, partner_res2 _, partner_res1 _, partner_res0 _⟩

theorem K3n1_operator : Statement_K3n1_operator := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  simp [cooperC3, cooperC2, cooperC1, cooperC0, k3n1_params, map_ofNat] <;> ring

theorem K3n2_operator : Statement_K3n2_operator := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  simp [cooperC3, cooperC2, cooperC1, cooperC0, k3n2_params, map_ofNat] <;> ring

theorem K3n1_partner : Statement_K3n1_partner := by
  refine ⟨?_, ?_, ?_⟩ <;>
  simp [partnerP2, partnerP1, partnerP0, k3n1_params, map_ofNat] <;> ring

theorem K3n2_partner : Statement_K3n2_partner := by
  refine ⟨?_, ?_, ?_⟩ <;>
  simp [partnerP2, partnerP1, partnerP0, k3n2_params, map_ofNat] <;> ring

theorem negative_control_D3_plus_1 : Statement_negative_control_D3_plus_1 := by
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

theorem negative_control_perturbed_Apery : Statement_negative_control_perturbed_Apery := by
  rintro ⟨P2, P1, P0, h3, h2, h1, h0⟩
  have e1 : P1 = -17 * X + X ^ 2 := by
    have : (3 : Polynomial ℚ) * P1 = 3 * (-17 * X + X ^ 2) := by
      rw [← h2]; simp [cooperC2, k3n2_params, map_ofNat]; ring
    exact mul_left_cancel₀ (by norm_num) this
  subst e1
  simp [cooperC1, thetaC, k3n2_params, map_ofNat] at h1
  have h4 : (4 : Polynomial ℚ) * P0 = -9 * X + X ^ 2 := by linear_combination -h1
  have hd := congrArg derivative h4
  simp [derivative_mul] at hd
  simp [cooperC0, thetaC, k3n2_params, map_ofNat] at h0
  have hX : (X : Polynomial ℚ) = 0 := by linear_combination (-2) * h0 - X * hd
  exact X_ne_zero hX

theorem banana_operator : Statement_banana_operator := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  simp [cooperC3, cooperC2, cooperC1, cooperC0, banana_params, map_ofNat] <;> ring

theorem banana_symSquare : Statement_banana_symSquare := by
  refine ⟨⟨partner_res3 _, partner_res2 _, partner_res1 _, partner_res0 _⟩, ?_, ?_, ?_⟩
  · simp [partnerP2, banana_params, map_ofNat]; norm_num
  · simp [partnerP1, banana_params, map_ofNat]
  · unfold partnerP0 banana_params
    simp only [Int.cast_ofNat, Int.cast_zero, add_zero]
    rw [show ((4 : ℚ) / 2) = 2 by norm_num, show ((64 : ℚ) / 4) = 16 by norm_num, map_ofNat C 2, map_ofNat C 16]

end K3Astro.Proofs

#print axioms K3Astro.Proofs.K3n1_symSquare
#print axioms K3Astro.Proofs.K3n2_symSquare
#print axioms K3Astro.Proofs.K3n1_operator
#print axioms K3Astro.Proofs.K3n2_operator
#print axioms K3Astro.Proofs.K3n1_partner
#print axioms K3Astro.Proofs.K3n2_partner
#print axioms K3Astro.Proofs.negative_control_D3_plus_1
#print axioms K3Astro.Proofs.negative_control_perturbed_Apery
#print axioms K3Astro.Proofs.banana_operator
#print axioms K3Astro.Proofs.banana_symSquare
