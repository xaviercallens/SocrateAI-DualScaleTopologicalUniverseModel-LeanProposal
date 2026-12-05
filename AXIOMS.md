# AXIOMS — Inventory of Axiom Declarations

**Status:** Phase 0 Scaffold (v0.1)  
**Frozen at:** [G0 phase gate]  
**CI enforced:** Every new `axiom` declaration outside `Axioms/` is rejected.

---

## Purpose

This file maintains a complete, auditable inventory of all non-standard assumptions used in the formal Lean development. Every `axiom` declaration must:

1. Reside in the `Axioms/` subdirectory (enforced by hook).
2. Appear in this register with a justification.
3. Carry a `-- Source:` or `-- Justification:` docstring in the `.lean` file.

---

## Current Inventory

### Axioms — Total Count: **0** declared (since 2026-12-05)

> ### 2026-12-05 — BOTH AXIOMS RETIRED (owner's decision)
>
> On 2026-12-05 Xavier (T0) authorized the retirement of the two remaining
> axioms ("Oui, retirer les deux"), items **D-2** and **D-3** of the axiom
> inventory `docs/AXIOM_INVENTORY_2026-12-05.md` (LeanMaster repository, rows
> S1-01 and S1-02). No `axiom` is declared any more in `Agora/`, `OpenGoals/`
> or `Tests/`. The only `axiom` lines left in the repository are 8 in vendored
> third-party code under `external/zenodo_20290893/`, which is a separate Lake
> package that no target here imports. `Agora/Axioms/` no longer exists; the
> rule that any future `axiom` must live in an `Axioms/` directory and be
> registered here is unchanged.
>
> | Former axiom | Disposition |
> |---|---|
> | `obrien2016_theorem6_2` | **Retiré le 2026-12-05 sur décision de Xavier (D-3 de l'inventaire, option (a)).** `open_goal_partner_integral_s7` is now proved by `S7Mod4.s7_partner_integral_axiom_free`; its locked statement hash `4d25a70896b021d7` is unchanged. The legacy `Partner.s7_partner_integral` (locked hash `c5fa59921d70cc5c`, removed from `docs/statement_lock.json`) and `Agora/Axioms/OBrien2016.lean` were deleted. This revises the 2026-09-20 choice below to keep both derivations "so they can be compared". O'Brien (2016), Theorem 6.2, stays cited in prose at tier L; the former Lean transcription is at `git show d990fc4:Agora/Axioms/OBrien2016.lean`. `Discharges: obrien2016_theorem6_2`. |
> | `pipeline_upper_bound` | **Retiré le 2026-12-05 sur décision de Xavier (D-2 de l'inventaire)** — note datée : « retiré le 2026-12-05 sur décision de Xavier (D-2 de l'inventaire) ». This lifts the T0 quarantine decision D3 (2026-07-20, applied 2026-07-24). It is now a `theorem` with the identical statement and the identical name `Agora.Swampland.pipeline_upper_bound`, proved by `⟨1, by norm_num, by norm_num⟩`, in `Agora/Unverified/PipelineBound.lean` (moved out of `Agora/Axioms/`). **It is still DISCLOSED-VACUOUS.** That `S12_max = 1` proves it shows the statement carries no physical content; it was not strengthened, and E-005's discharge path (encoding certified pipeline data) is still open. `pipeline_ensures_perturbative` and `lvs_potential_positivity_and_placeholder` keep their statements and gain no content. `Discharges: pipeline_upper_bound`. |
>
> Everything below this box is the state before 2026-12-05, kept as history.

#### Historical state (2026-09-20 to 2026-12-04): **2** declared, **1 load-bearing** (in `Axioms/`)

> ### ⭐ `obrien2016_theorem6_2` IS SUPERSEDED (2026-09-20) — NO LONGER NECESSARY
>
> `Agora/Sequences/S7Mod4.lean` proves `4 ∣ s₇(n)` for every `n ≥ 1` by an
> elementary termwise argument (axioms: `propext`, `Classical.choice`,
> `Quot.sound` only), and hence
> `S7Mod4.s7_partner_integral_axiom_free : ∀ n, IsIntegral (partnerSeq s7_params n)`
> — the **same conclusion** as `Partner.s7_partner_integral`, with **no literature
> axiom**. Verified by the contrast:
> ```
> 'Partner.s7_partner_integral'          → [..., Agora.Axioms.obrien2016_theorem6_2]
> 'S7Mod4.s7_partner_integral_axiom_free' → [propext, Classical.choice, Quot.sound]
> ```
> **Cite `s7_partner_integral_axiom_free`.** The axiom and the legacy theorem are
> RETAINED, not deleted: `S7Mod4` imports (transitively) `PartnerIntegrality`, so
> the legacy theorem cannot be rewired without a cycle, and keeping both lets the
> two derivations be compared. The axiom is now used by exactly one theorem, which
> nothing else needs. **No literature axiom is load-bearing anywhere in the
> development.**

| Axiom | Location | Status |
|---|---|---|
| `pipeline_upper_bound` | `Agora/Axioms/PipelineBound.lean` | **DISCLOSED-VACUOUS** (E-005 / D3) — vacuously true (witness 1), encodes no pipeline data. Relocated here 2026-07-24 (Xavier T0) from `Agora/Swampland/DualScaleStability.lean`; statement verbatim. **NOT discharged.** Discharge path: Lean import of the certified Stream 2/3 artifact (`data/pipeline_artifact.json`, currently PLACEHOLDER-VACUOUS) + restate the bound about that data. See `briefs/ESCALATIONS.md` E-005. |
| `obrien2016_theorem6_2` | `Agora/Axioms/OBrien2016.lean` | **SUPERSEDED 2026-09-20 — see the note above; retained, no longer necessary.** Formerly: **LITERATURE CITATION** (WP S1-13, 2026-07-26) — L. O'Brien, MSc thesis, Massey University, 2016, Theorem 6.2, p.47 (fetched and hash-pinned by Stream 2, `refs/literature_provenance.txt`; full text read by Stream 1). NOT re-derived: the proof needs the q-expansions of two specific weight-1 level-7 modular objects, established via classical modular-forms machinery absent from the pinned Mathlib. Used once, to close `open_goal_partner_integral_s7` — `partnerSeq s7_params` was shown (mechanically, `partnerSeq_s7_recurrence`) to satisfy O'Brien's recurrence for his sequence `c₇` exactly. Corrects a citation error in Deep Think's 2026-07-26 literature audit, which named Theorem 6.1 (only proves the g.f. correspondence) and a generic "η-quotient corollary" mechanism that does not actually establish integrality (the object is a series *reversion*, which does not trivially preserve integrality) — the real proof is O'Brien's own explicit coefficient-matching induction, Theorem 6.2. See `briefs/DEEPTHINK_L2_PARTNERS_CORRECTION_2026_07_26.md`. |

### DISCHARGED — E-002 vacuous axioms (S1-07, 2026-07-18)

> **Discharged 2026-07-18 by WP S1-07.** The two vacuous axioms
> `empirical_S12_degree` / `empirical_s7_degree` formerly in
> `Agora/Geometry/FTheoryFibration.lean` have been **deleted**. Theorem 1
> (`dual_scale_classification`, `master_fibration_classification`,
> `Master.theorem1_holds`) is now stated about the **concrete θ-form
> Picard-Fuchs operators** of `Agora/Sequences/ThetaOperators.lean`
> (Cooper eq 1.7 / Zagier eq 1.6 templates, coefficients pinned per candidate
> from sourced parameters), and the order-2/order-3 facts are kernel-computed
> (`zagierThetaOperator_natDegree`, `cooperThetaOperator_natDegree` — proved
> for EVERY parameter choice; leading θ-coefficient has constant term 1).
>
> Honest boundary (unchanged): minimality of each operator for its sequence
> and the elliptic/K3 geometric identification remain Tier B (S1-05 bridge
> scope); Theorem 1 may now be cited as a non-vacuous statement **about the
> encoded operators**, nothing more.
>
> Also in S1-07: the unregistered `axiom exists_real_above_0_45 (renamed 2026-09-21 from `m87_alpha_eff_certificate`)`
> (`DualScaleMaster.lean`) was converted to a proved theorem with a vacuity
> disclosure in its docstring (statement `∃ v, v > 0.45` is content-free).

### DISCHARGED — ChameleonRescue numerical-certificate axioms (2026-07-18, T1)

> `Agora/Phenomenology/ChameleonRescue.lean`'s `m87_numerical_certificate`
> ((10⁶)^{1/4} > 2.905) and `density_threshold_certificate` (0.155·R^{1/4} > 0.42 for
> R ≥ 55) — flagged above as likely-provable follow-on — are now **proved theorems**,
> not axioms. Both reduce to a 4th-power numeric bound via `Real.rpow_lt_rpow` /
> `Real.rpow_le_rpow` + `pow_rpow_inv_natCast` (rewrite `x^(1/4)` as `x^((4:ℕ):ℝ)⁻¹`,
> compare 4th powers with `norm_num`, un-power). Contentful statements unchanged;
> no design decision involved (both are fixed-exponent rational rpow, not the
> irrational-exponent case the original docstring anticipated). Both proofs succeeded
> on first attempt, no grind loop needed. `lake build Agora` verified green.

### Known tracked gap — vacuous `pipeline_upper_bound` (E-005)

> **Note 2026-12-05.** `pipeline_upper_bound` is no longer an axiom: it is a
> theorem with the same statement, proved by the witness `1` (retiré le
> 2026-12-05 sur décision de Xavier, D-2 de l'inventaire; see the box at the
> top of this inventory). The gap described below is unchanged in substance —
> the statement still encodes no pipeline data — and E-005 stays open for
> that reason. The block below is the 2026-07-18 text.

> **Disclosed 2026-07-18 (T0, F6 discipline, found during S1-07).**
> `Agora/Swampland/DualScaleStability.lean` (pre-existing, on `main`) contains
>
> ```
> axiom pipeline_upper_bound : ∃ (S12_max : ℝ), S12_max ≤ 1.177 ∧ S12_max > 0
> ```
>
> which is **vacuously true** (witness `1`) — the same failure mode as E-002.
> Its docstring cites the GPU pipeline, but the statement encodes none of that
> data. NOTE: the docstring was *expanded* on 2026-07-18 (commit `9c4a6b4`)
> while the statement remained vacuous — the enhanced sourcing must not be
> read as added content. Not counted in the budget above (outside `Axioms/`,
> predates the hook). Discharge path: T0 design of a genuine pipeline-data
> encoding (proposed WP S1-09); see `briefs/ESCALATIONS.md` E-005. Until then,
> no prose may cite `pipeline_upper_bound` or its consumers as data-carrying.

---

## Axiom Budget Tracking

| Phase | Max allowed | Used | Remaining | Status |
|-------|-----------|------|-----------|--------|
| **Phase 0** (baseline) | — | 0 | — | Open |
| *Current (2026-12-05)* | — | **0** | — | both axioms retired, see above |
| **Phase 1** (geometry axiomatization, per S1-05) | TBD by T0 | — | — | Pending |
| **Phase 2** (K3 criteria verification) | TBD | — | — | Pending |

---

## Discharge Policy

Axioms are discharged (removed from this inventory) when:

1. A kernel-checked proof is provided, OR
2. The axiom is shown to be derivable from Mathlib / previously-registered axioms, OR
3. The assumption is reclassified as out-of-scope and the associated code is removed.

Every discharge is logged as a commit message with `Discharges: <axiom-name>`.

---

## Related Documents

- `Axioms/` — Directory containing all axiom declarations
- `OPEN_GOALS.md` — Proof goals blocked on missing Mathlib API (distinct from axioms)
- `EXECUTION_PLAN.md` §1.2 — Routing rules and axiom handling (T0-authorized)
