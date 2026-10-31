# Stream 1 — Theory: Lean 4 Formalization

**Dual-Scale Topological Universe Model: Arithmetic & Formal Verification**

This is **Stream 1** of the Dual-Scale Topological Universe Model project. Its role is to **machine-certify the mathematical claims** (Tier A) and formalize the conjectures (Tier B) in Lean 4.

**See [VISION.md](VISION.md) for the full project scope, roadmap, and epistemic framework.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22853238.svg)](https://doi.org/10.5281/zenodo.22853238)

**Paper:** *A kernel-checked symmetric-square structure theorem for Cooper's sporadic Apéry-like
operators, and the monodromy lattice of the s₇ family* — **48 pp.**

📄 **[Download the PDF](https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal/releases/latest/download/dual-scale-stream1-paper.pdf)**
(attached to every release from `v0.13` onward), or build it from the full LaTeX sources in
[`paper/`](paper/) with `pdflatex main.tex` — **not** `lualatex`/`xelatex`, whose font stack is
broken in this environment.

- **Cite this DOI** — [10.5281/zenodo.22853238](https://doi.org/10.5281/zenodo.22853238) — it is the
  *concept* DOI and always resolves to the latest archived version.
- Current version **v5**: [10.5281/zenodo.23248582](https://doi.org/10.5281/zenodo.23248582), deposited 2026-10-08
  on T0's instruction from release `v0.27-paper-addendum-2026-10-08` (49 pp.). The v4 text is unchanged, plus a dated
  addendum §12 on companion results. The Lean development is identical to v4. Release gates were re-run by Stream 2
  (`briefs/STREAM2_REVERIFICATION_2026_10_08.md`), and the K3_CRITERIA mirror was re-pinned. File MD5s were checked
  against the local bundle after publication.
- Previous version **v4**: [10.5281/zenodo.23030319](https://doi.org/10.5281/zenodo.23030319),
  deposited 2026-09-29 from release `v0.26-textbook-and-paper-v4` (47 pp.; results-only revision
  with the rank-jump classes of §8.10 and their independent verification).
- **Companion textbook**, a separate Zenodo record: *K3 Surfaces from the Lattice Up — a textbook
  with a verified core*, edition 0.1, [10.5281/zenodo.23030322](https://doi.org/10.5281/zenodo.23030322)
  (concept DOI 10.5281/zenodo.23030321), sources in [`book/`](book/), 36 pp., CC-BY-4.0.
- Previous version **v3**: [10.5281/zenodo.22875834](https://doi.org/10.5281/zenodo.22875834),
  deposited 2026-09-21 from release
  [`v0.14-paper-published`](https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal/releases/tag/v0.14-paper-published).
  It carries the 48 pp. PDF, the complete LaTeX sources, and a tarball of the Lean 4 development.
  New since v2: the rank-22 embedding assembly, `sym2_is_substitution`, the Gorodetsky (1.7)
  encoding check, the quarantine of the legacy physics modules, and §9.7 of the manuscript.
- v2 was [10.5281/zenodo.22864700](https://doi.org/10.5281/zenodo.22864700) (release
  `v0.10-two-lattices`) and v1 was [10.5281/zenodo.22853239](https://doi.org/10.5281/zenodo.22853239)
  (release `v0.8`); both are superseded, both remain citable, neither is withdrawn.

---

## What This Repository Does

- **Formalizes Cooper sequences** as holonomic Picard-Fuchs ODEs.
- **Proves arithmetic properties**: order-3 operator = symmetric square of order-2, congruence relations, integrality of mirror maps.
- **Bridges to K3 geometry** via clearly-marked axiomatized conjectures, so proof obligations are machine-readable.
- **Targets Mathlib contribution**: full algebraic-geometric machinery (K3 surfaces, Kodaira classification) is a 12–24 month horizon.

This repository is **not** responsible for:
- Ranking K3 candidates (→ Stream 2, `SocrateAI-Scientific-Agora-K3-DarkMatter`)
- Testing predictions against data (→ Stream 3, `SocrateAI-Scientific-Agora-Home`)

---

## Results at a glance

Everything in this table is kernel-checked with Lean's three standard axioms only
(`propext`, `Classical.choice`, `Quot.sound`) — no `sorry`, no `native_decide`, no literature\naxiom. Names are Lean declarations; grep for them.

| Result | Lean name | File |
|---|---|---|
| `L₃ = P₂·Sym²(L₂)` — four coefficient identities, uniform in `(a,b,c,d)` | `partner_res0..3`, `partner_magic` | `Sequences/PartnerOperators.lean` |
| Almkvist–van Straten criterion `W ≡ 0`, identically on the template | `P_cleared_eq_zero` | `Swampland/SymSquareC3b.lean` |
| **Sequence-level Sym²**: partner = formal √ of the bulk series, whole template | `partner_eq_sqrt` | `Sequences/SqrtBridgeGeneric.lean` |
| — instances s₇ and s₁₀; s₁₀'s partner dyadic (was PASS(59)) | `partner_eq_sqrt_s10`, `s10_partner_dyadic` | `"` |
| **`4 ∣ s₇(n)`** for `n ≥ 1`, termwise and elementary | `four_dvd_s7` | `Sequences/S7Mod4.lean` |
| — hence s₇ partner integral **with no literature axiom** | `s7_partner_integral_axiom_free` | `"` |
| s₁₀, s₁₈ partners **not** integral (single witnesses) | `s10_partner_not_integral` | `Sequences/PartnerIntegrality.lean` |
| **Rank-jump classes in `U⊕⟨2N⟩`**: `(e−f)² = −2`, exact complement `≅ ⟨2⟩⊕⟨2N⟩` (index 2); at `N=7` the second class `(2,−4,1)` splits `U⊕⟨14⟩ ≅ ⟨−2⟩⊕[[2,1],[1,4]]` (index 1) — lattice half of Stream 2's ρ = 20 rows | `rootEF_perp_iff`, `TN_splits_at_rootEF`, `root7_perp_iff`, `T7_splits_at_root7` | `Geometry/MnLattice.lean` §3b |
| **The AM-8-selected rows** (T0 2026-09-28, per-family minimal \|disc T\|): s₇ class `(14,−14,−5)`, norm −42, exact complement `≅ A₂`, index 3; s₁₀ (ADVISORY, DRAFT lattice) class `(10,−10,−3)`, norm −20, complement `≅ ⟨2⟩⊕⟨2⟩`, index 2. Lattice half only: no selection, no ranking, no physics stated. **Re-verified by Stream 2** (their own gate run in the branch worktree at `2f665dd`, file sha256 `b4d0adcb…`, plus a recomputation from the certificate rows) and recorded with two independent sources per row (§3c here, LeanMaster `RankJump.lean`) in `CM_POINTS_RHO20_LATTICE_TIER.json`, K3-DarkMatter main `d3a2a01`, sha256 `882a866c…` | `root7Inf_perp_iff`, `T7_splits_at_root7Inf`, `root10Inf_perp_iff`, `T10_splits_at_root10Inf` | `Geometry/MnLattice.lean` §3c |
| `Γ₀(N)⁺ ⊂ O(U⊕⟨2N⟩)` by explicit integer 3×3 ρ; ρ is a homomorphism | `rho_isometry`, `rho_mul` | `Geometry/ModularAction.lean` |
| — automorphy `(Ncτ+d)²` as a **polynomial identity**, no hypotheses | `rho_mulVec_period` | `"` |
| — ρ is the symmetric square, and lands in `SO(2,1)` | `rho_trace`, `rho_det` | `"` |
| Gauss form: `sym2(M)ᵀG₀sym2(M) = (det M)²G₀`; `sym2` is **contravariant** | `sym2_isometry_general`, `sym2_contravariant` | `Geometry/SymSquareForms.lean` |
| The discriminant lattice and `U⊕⟨2N⟩` are **not isometric** | `no_isometry_G0N_TN` | `"` |
| Signature of `U⊕⟨2N⟩` is `(2,1)`, by explicit diagonalization | `TN_diagonalises` | `Geometry/MnLattice.lean` |
| Both singular points `{−1, 1/27}` are walls of `(−2)`-roots | `s7_P2_discriminant`, `W7conj_eq_neg_reflection` | `Geometry/SelfDual.lean`, `ModularAction.lean` |
| Embedding witness `B`, `C`, orthogonality, index 14 (**not** primitivity — see below) | `B_pullback`, `B_orthogonal_C` | `Geometry/Embedding.lean` |
| `ρ_AL` on the discriminant group `ℤ/2N`: multiplier `m = 2Nad − 1`, so `2N ∣ m+1` (Fricke coset only) | `rhoAL_w_image`, `rhoAL_disc_multiplier_congr` | `Geometry/ModularAction.lean` |
| A Möbius fixed point satisfies an integer quadratic; the three s₇ stabilizers, orders 2, 2, 3 | `fixed_point_integer_quadratic`, `s7_stab_c_cube` | `"` |
| **Occurrence criterion, arithmetic half:** `D − m² = 4N·x′y′` exactly — **no primitivity needed** | `occurrence_identity`, `occurrence_congruence` | `Geometry/Occurrence.lean` |
| **Lagrange identity on `U⊕⟨2N⟩`:** `−det Gram(u₁,u₂) = p₃² + 4N·p₁p₂`, `p = u₁×u₂` — no hypotheses | `binary_disc_identity` | `"` |
| — so `D` is a binary-sublattice discriminant **iff** `D ≡ □ mod 4N`, with an explicit witness for the converse | `disc_occurs_iff`, `disc_realised` | `"` |
| — determinant formula `d²·det(v^⊥) = −2N·v²` for **every** `v`, with `v^⊥` constructed as a saturated lattice | `complement_general` | `"` |
| — Cramer in dim 3: a **primitive cross product forces a ℤ-basis** of the orthogonal lattice | `saturated_of_primitive_cross`, `every_vector_is_cross` | `"` |
| — the Gram determinant does not depend on the basis | `gram_det_basis_independent` | `"` |
| — and with `d = gcd(gcd(y,x), 2Nz)` **computed**, so the caller supplies nothing | `complement_of_vector` | `"` |
| **2-adic bound:** `2ⁿ·b(n+1) ∈ ℤ` for the formal √ of **any** integer series with `s(1)` even | `sqrtSeq_two_adic` | `Sequences/SqrtTwoAdic.lean` |
| — hence the s₁₀ partner is integral in the coordinate `2z`, for every `n` (was PASS(160)) | `s10_partner_two_adic` | `"` |
| **Atkin–Lehner for every Hall divisor `Q`** (`N = Q·M`): `ρ_Qᵀ T_N ρ_Q = (Qad−Mbc)²T_N`, no hypotheses | `rhoQ_isometry_general` | `Geometry/AtkinLehner.lean` |
| — multiplier rule as exact identities: `m+1 = 2Q·ad`, `m−1 = 2M·bc`, `m²−1 = 4N·abcd` | `multiplier_congruences` | `"` |
| — at `N = 10` the four multipliers `{1,9,11,19}` are **exactly** `O(q_A)` | `s10_orthogonal_group` | `"` |
| — `(14,−14,5)^⊥ ≅ A₂` in `U⊕⟨14⟩`, **constructed**: basis, Gram, saturation | `s7_complement_is_A2` | `"` |
| — `A₂` does not embed in `U⊕⟨20⟩` in any way — **unconditional** | `no_det_three_in_T10` | `"` |
| Orthogonal-join of two embeddings, **generic** (any ring, any index types) | `join_pullback` | `Geometry/EmbeddingAssembly.lean` |
| — hence `prop:g0complement` over the whole rank-22 `Λ = U³ ⊕ E₈(−1)²` | `assembly` | `"` |
| — discriminant of the pullback is `−14²`, matching `\|disc T₇\| = 14` | `assembly_det` | `"` |

---

## What you may cite, and what you may not

This project's credibility rests on the distinction. Tiers are defined in [VISION.md](VISION.md) §2.

**You may state as fact (Tier A).** Everything in the table above. These are theorems about
sequences, polynomials, rational maps and integer matrices.

**You must hedge (Tier B).** That `U⊕⟨14⟩` *is* the transcendental lattice of the s₇ K3 family,
and ρ = 19 / T = 3 for `cooper_s7`. These rest on Stream 2's monodromy computation, not on the
kernel. **Updated 2026-09-27:** the lattice authority is now `C2_cooper_s7_v6.json` (LIVE, T0
D10′, 2026-09-27; values identical to v5, which stays valid), whose stage-2 monodromy matrices are
*certified* by `CERTIFIED_MONODROMY_L2_cooper_s7.json` (Arb ball arithmetic with majorant tail
bounds, exact stage 3 reproducing the certificate), and the ρ = 20 rank-jump rows are
`CM_POINTS_RHO20.json` — all in K3-DarkMatter `data/certificates/`, hashes in
`briefs/STREAM1_TO_STREAM2_K3_DIRECTIONS_RECEIPT_2026_09_27.md`. Certified arithmetic does **not**
close the item: the step "monodromy-invariant lattice = transcendental lattice `T`" is the
framework identification of Dolgachev 1996 §7 / **Doran 1998 Thm 5.13** (Tier L, read and
hash-pinned in `docs/literature/MANIFEST.md`), and the CM-point `z`-values are numeric recognition.
**Still Tier B, not "closed".** The *lattice* half of the rank-jump rows — `v² = −2`, the exact
complement `v^⊥`, its Gram matrix, the index — is kernel-checked here (`MnLattice.lean` §3b), and
**independently re-verified by Stream 2** on 2026-09-27 (their own run of the five gates on this
branch at `fd76a49`, file sha256 `95c023ef…`, exit codes recorded inside their attestation
`refs/lean_attestations_rankjump_2026_09_27.json`, sha256 `168eee63…`), which lifts the *lattice*
half of the two s₇ rows to Tier A in their overlay certificate
`data/certificates/CM_POINTS_RHO20_LATTICE_TIER.json` (K3-DarkMatter main `58fc57a`, sha256
`dbee348e…`). The producer = verifier caveat on §3b is discharged by that run. ⚠️ The attestation
is pinned to the commit and the file bytes: **merge this branch with `--no-ff`, never rebase or
squash it**, or the citation goes stale and Stream 2 must re-hash.

**Exact computation, not kernel-checked (E).** That the Hauptmodul `h = (η(7τ)/η(τ))⁴` with
`z = h/(1+13h+49h²)` parametrizes the s₇ family — verified as an exact `q`-series identity to
`O(q⁴⁰)`, with a negative control, by `scripts/check_selfdual_points_s7.py`.

**Blocked, program-wide (Tier C).** No exact physical observable exists anywhere in this program
(F5b). The Sym² relation supplies **no physical coupling** (VISION §1.3). In particular the
coincidence that one integer matrix is both the Fricke involution and the Narain T-duality
generator is a fact about a lattice isometry and **not** a physical identification. Stream 3
independently found that T-duality is homologically invisible, which is consistent.

**Retracted — never cite.** ρ = 4 / T = 18; any Kodaira reading of the L₂/L₃ exponents; and
everything in the two correction notices below.

---

## Verify it yourself

Do not trust the numbers in this file; regenerate them.

```bash
lake exe cache get
bash scripts/release_gates.sh      # ← the checklist. Reads exit codes correctly.
```

It runs the audit tools' self-tests first, then the build, the `sorry` check, the axiom audit and
the statement lock — each **unpiped**, because a pipe hands you the filter's exit code and not the
tool's (`lake build NoSuchTarget | grep "Build completed"` exits **0** while lake exits 1).

Three things about these gates, each mutation-verified and recorded in [`LL.md`](LL.md) §3:

- ⚠️ **A `sorry` does NOT fail the build.** Appending one gives exit 0 and only
  `warning: declaration uses` + backtick + `sorry` — and note the *backticks*, so a
  straight-quote grep finds nothing. The real `sorry` gate is the axiom audit, via `sorryAx`.
- ⚠️ **`axiom_audit.py` exits 1 permanently here.** It fails on any registered axiom and the
  steady state is **3** — the two disclosed axioms of [`AXIOMS.md`](AXIOMS.md), neither
  load-bearing. Compare the count against 3, never against 0, and read *which* theorems fail.
- ⚠️ **There is no CI** (CLAUDE.md rule 3). This script, run by a human, is the gate.

```bash
# the individual tools, if you want them separately
python3 scripts/export_open_goals.py                   # all five goals report closed
python3 scripts/check_selfdual_points_s7.py            # PASS(40) + negative control
python3 scripts/name_vs_statement.py --self-test       # must pass before the tool is believed
LM=~/SocrateAI-Scientific-Agora-LeanMaster
LEAN_PROJECT_ROOT=$PWD python3 $LM/tools/axiom_audit.py Agora
LEAN_PROJECT_ROOT=$PWD python3 $LM/tools/statement_lock.py --check $(find Agora OpenGoals Tests -name '*.lean')
```

⚠️ **A vacuous theorem would pass every one of those gates.** It compiles, evades the `sorry`
grep, reports the three standard axioms and locks cleanly. This repository has shipped vacuous
theorems twice (E-002/E-005, and the two relabelled `⚠️ VACUOUS` below). Only reading the
*statement* catches it. Where a statement could be satisfied trivially, this repo now carries an
explicit non-vacuity control — e.g. `sqrtSeq_even_needs_hypothesis`, `rho_not_isometry_of_det_two`,
`B_six_not_T7`, `sym2_not_covariant`, `TN_diagonalises_sign`, `dyadic_baseline_control`.

---

## Verified status

Last checked 2026-09-29 at the pin above. **Re-run the commands rather than trusting these numbers.**

| Check | Result |
|---|---|
| `bash scripts/release_gates.sh` | **all gates OK** (it reads exit codes correctly; a green run is not a clean bill). New gate 0 (2026-09-27): `K3_CRITERIA.md` mirror pin, self-tested and checked against K3-DarkMatter `origin/main` |
| `lake build Agora OpenGoals Tests` | 3730 jobs, **0 errors** (linter warnings only) |
| Axiom audit of `Agora` | **421 theorems audited.** 418 depend only on `propext`, `Classical.choice`, `Quot.sound`. ⚠️ Exits **1** permanently — see below |
| — the other 3 | depend on the two *registered, disclosed* axioms below; no `sorryAx`, no `Lean.ofReduceBool` |
| `sorry` | **ZERO.** The last one closed 2026-09-20 (see below) |
| Statement lock | OK — 555 declarations in 40 files; mutation-verified to fire |
| `scripts/export_open_goals.py` | all **5** registered goals report `closed` |

## 🎯 The last `sorry` is closed (2026-09-20)

`open_goal_partner_eq_sqrt_s7` — that the recurrence-defined order-2 partner of Cooper's s₇ **is**
the formal square root of the s₇ series, at every index — is **proved unconditionally**
(`Agora/Sequences/SqrtBridge.lean`). This is the bridge that carries the kernel-proved
*operator-level* theorem `L₃ = P₂·Sym²(L₂)` down to the level of **sequences**. Axioms: Lean's
three only; it does *not* use `obrien2016_theorem6_2`.

**The `blocked-on-mathlib` ruling on it was wrong.** That ruling cited the absence of a
`PowerSeries` square root and of a holonomic API. Both absences are real; neither mattered — the
proof uses only API that was present at the *previous* pin too. The four recorded failed strategies
were never refuted, they were routed around: a convolution sum can be symmetrized in its two
indices (`Finset.sum_range_reflect`), after which the solution-level Sym² transport is a single
`linear_combination`. This is the **second** time a `blocked-on-mathlib` label on this file proved
wrong. The label describes a proof route, not a goal.

New consequence: `partner_s7_dyadic` — the s₇ partner lies in ℤ[1/2] for every `n`, upgrading a
PASS(59) observation to a theorem and excluding every odd prime. ⚠️ Dyadic is **not** integral:
this reduces `open_goal_partner_integral_s7` to a purely 2-adic statement, and does **not**
discharge `obrien2016_theorem6_2`.

**Same day, three follow-ons (all kernel-proved, standard axioms only):**
- **The bridge holds for the whole Cooper template** (`SqrtBridgeGeneric.partner_eq_sqrt`): for
  every `(a,b,c,d)` and every integer sequence with the Cooper recurrence, partner = formal √.
  New instance: **s₁₀**, whose partner is now *proved* dyadic at every index (was PASS(59)).
  No s₁₈ instance is stated — the repo has no closed form for s₁₈ to instantiate at.
- **s₇ integrality is reduced to one congruence** (`SqrtIntegrality`): if `4 ∣ s₇(n)` for all
  `n ≥ 1` then the s₇ partner is integral *without* `obrien2016_theorem6_2`. The congruence was
  **PASS(200)**, kernel-checked PASS(6), and not proved — so the axiom still stood at the time of
  writing. ⭐ **SUPERSEDED the same day, 2026-09-20:** the congruence is now proved
  (`S7Mod4.four_dvd_s7`), which is exactly what "would leave the development with no literature
  axiom" anticipated. See [§⭐ No literature axiom is load-bearing](#-no-literature-axiom-is-load-bearing-2026-09-20).
- **`U ⊕ ⟨2N⟩` on LeanMaster's lattice API** (`Agora/Geometry/MnLattice.lean`): the glue
  `e ± Nf ⊂ U` of index `2N` (the paper's embedding witness at `N = 7`), and the swap `e ↔ f`
  acting on the period as the Fricke involution `τ ↦ −1/(Nτ)`. The same matrix is LeanMaster's
  Narain form, on which the swap is T-duality — **a fact about a lattice isometry, not a physical
  identification** (VISION §1.3). Whether `U ⊕ ⟨14⟩` *is* the s₇ transcendental lattice stays Tier B.

- **The self-dual locus** (`Agora/Geometry/SelfDual.lean`, evaluation of the "walk toward the
  self-dual point"): the swap is the Weyl reflection in the (−2)-root `e − f` (LeanMaster's
  `reflection`), its wall is exactly `Nτ² = −1`, and — the central result — the finite singular
  points `{−1, 1/27}` of the s₇ operators are the images of the Fricke fixed points `h = ±1/7`
  under `z(h) = h/(1+13h+49h²)`, with `s7_P2(z(h))·(1+13h+49h²)² = (1−49h²)²`. Kernel-proved for
  the rational map; that `z(h)` parametrizes the s₇ family is PASS(40) exact + literature, not
  kernel-proved. **The foundation behind it** (`Agora/Geometry/ModularAction.lean`): an explicit
  integer 3×3 representation ρ realizing Γ₀(N) *and* the Atkin–Lehner elements inside
  `O(U ⊕ ⟨2N⟩)`, multiplicative, acting on the period with the weight-2 automorphy factor
  `(Ncτ+d)²` — as a polynomial identity needing no determinant hypothesis. Both singular points
  `{−1, 1/27}` are walls of (−2)-roots. The modular group **is** the lattice's isometry group.
  No physics is claimed. Record and verdicts (in French):
  [`briefs/THOUGHT_EXPERIMENTS_SELF_DUAL_2026_09_20.md`](briefs/THOUGHT_EXPERIMENTS_SELF_DUAL_2026_09_20.md).

- **The embedding witness is now kernel-checked** (`Agora/Geometry/Embedding.lean`): explicit
  integer matrices `B = (e₁, f₁, e₃+7f₃)` and `C = (e₂, f₂, e₃−7f₃)` with `BᵀU³B = U⊕⟨14⟩`,
  `CᵀU³C = U⊕⟨−14⟩`, `BᵀU³C = 0`, index 14. Six dimensions suffice because `E₈(−1)²` is
  unimodular and splits off. This upgrades the paper's embedding *witness* from (E) to (K); that
  the *monodromy* lattice is `U⊕⟨14⟩` still depends on the numerical claim and stays Tier B.
  ⚠️ **Corrected 2026-09-21 — this bullet and the table row above said "the primitive
  embedding".** Primitivity is *not* kernel-checked. What is checked is the witness, the two
  pullbacks, orthogonality, and the numerical coincidence `index = |disc T₇| = 14`; the step from
  that coincidence to "both sublattices are primitive and each is the other's complement" is the
  standard **Nikulin-style criterion, which is literature and is formalized nowhere in this
  repository**. The same qualification applies to `prop:embedding` in the paper, and is stated
  there alongside `prop:assembly`.
  **The rank-22 assembly is now kernel-checked too** (`Agora/Geometry/EmbeddingAssembly.lean`):
  the generic orthogonal-join lemma `join_pullback` and its instantiation `assembly` over
  `Λ = U³ ⊕ E₈(−1)²`, with `assembly_det` giving `−196 = −14²`. Note `assembly` is a statement
  about the *pullback* of `Λ` along `Φ` — it is not a rank or injectivity claim about `Φ`.

- **Two rank-3 lattices, not one** (`Agora/Geometry/SymSquareForms.lean`). The symmetric square
  `sym2` acts on the *discriminant* lattice of Γ₀(N)-forms (`b² − 4Nac`, Gram determinant `−4N²`);
  ρ acts on the *transcendental* lattice `U ⊕ ⟨2N⟩` (Gram determinant `−2N`). Both have signature
  (2,1) and both carry Γ₀(N)⁺ actions, but they are **not isometric** — an isometry preserves the
  Gram determinant, and `−4N² = −2N` only at `N = 0` or `N = ½` (`no_isometry_G0N_TN`). Conflating
  them under one name is a real error; this was caught in cross-session review with the LeanMaster
  repository. Neither repository's Lean files asserted the conflation — a directive did.
  Also proved here: `sym2(M)ᵀG₀sym2(M) = (det M)²G₀` with **no** `det = 1` hypothesis,
  `det sym2 = (det M)³`, `tr sym2 = (tr M)² − det M`, and `sym2` is **contravariant**
  (`sym2(MM') = sym2(M')sym2(M)`, with a negative control showing the order matters).
- **The signature (2,1) of `U ⊕ ⟨2N⟩` is now Tier A**, not asserted: the integer basis change
  `P = (e+f, w, e−f)` gives `PᵀT_N P = diag(2, 2N, −2)` (`TN_diagonalises`, with a sign control).
  Supplied by the LeanMaster session and re-verified here; it retires a caveat this repo had
  inherited.

Directions and the (Tier C, conjecture-marked, not in the paper) K3 × T² question:
[`briefs/RESEARCH_DIRECTIONS_2026_09_20.md`](briefs/RESEARCH_DIRECTIONS_2026_09_20.md).

Full account of the closure, including the verification chain and its negative control:
**[`briefs/BRIDGE_GOAL_CLOSED_2026_09_20.md`](briefs/BRIDGE_GOAL_CLOSED_2026_09_20.md)**.

<sub>All figures in the table are from the run recorded in the most recent commit; earlier revisions of
this README carried counts from earlier commits. Counts have moved 3155 → 3724 jobs and 165 → 297
audited theorems over the changes on
2026-09-20 (the LeanMaster dependency, then this closure). No existing statement changed at any
point and no new axiom dependency entered.</sub>

## ⭐ No literature axiom is load-bearing (2026-09-20)

`4 ∣ s₇(n)` for every `n ≥ 1` is now **proved** (`Agora/Sequences/S7Mod4.lean`,
`four_dvd_s7`), by an elementary termwise argument. Feeding it into the repo's existing
reduction gives `s7_partner_integral_axiom_free` — the *same* conclusion as the old
`s7_partner_integral`, but with axioms `propext`, `Classical.choice`, `Quot.sound` only.
The contrast, from one `#print axioms` run:

```
'Partner.s7_partner_integral'           → [..., Agora.Axioms.obrien2016_theorem6_2]
'S7Mod4.s7_partner_integral_axiom_free' → [propext, Classical.choice, Quot.sound]
```

**The mechanism.** Divisibility is termwise. For a summand `C(n,k)²·C(n+k,k)·C(2k,n)`: if
`C(n,k)` is even, `4` divides its square; if `C(n,k)` is odd, two instances of
`Nat.choose_mul` expose the central binomial `C(2k,k)` — even for `k ≥ 1` — inside *each*
of the other two factors. Equivalently the summand is `C(n+k,2k)·C(k,n−k)·C(2k,k)²`, where
`4 ∣ C(2k,k)²` is visible by inspection.

**What it is not.** Not a new theorem: `4 ∣ s₇(n)` follows from the classical modular
identity. It is an elementary, self-contained, machine-checked proof needing no modular
input. The modulus is sharp (`8 ∤ s₇(1) = 4`) and the criterion discriminates
(`4 ∤ s₁₀(1)`). The citation axiom is **retained, not deleted** — `S7Mod4` transitively
imports `PartnerIntegrality`, so the legacy theorem cannot be rewired without a cycle, and
keeping both lets the derivations be compared.

**Why it had looked hard.** Three recorded failures all attacked a *recurrence*: mod 4 on
the order-3 recurrence (the `(n+1)³` leading coefficient is even for odd `n`), mod 2 on the
partner recurrence (controls odd indices only), and deduction from integrality (circular).
The closing argument touches no recurrence at all. The obstruction was the representation,
not the depth — the third time in this repo that a "blocked" goal fell to a change of
representation rather than new machinery.

The two axioms, both registered in [`AXIOMS.md`](AXIOMS.md):

- **`obrien2016_theorem6_2`** — a literature citation (O'Brien 2016, MSc thesis, Massey University,
  Thm 6.2 p.47). ⭐ **SUPERSEDED 2026-09-20**, see above: retained and still used by the legacy
  `s7_partner_integral`, but no longer necessary for any result. Cite
  `S7Mod4.s7_partner_integral_axiom_free` instead.
- **`pipeline_upper_bound`** — flagged **DISCLOSED-VACUOUS**: vacuously true, encodes no pipeline
  data, **not** discharged. The two theorems reaching it carry no content from it; do not cite it
  as evidence.

`native_decide` is confined to `Tests/` (four golden numeric tests, each tagged `TRUST:
native_decide`). Results proved that way are kernel-checked *modulo compiler trust*, not plain
Tier A. Nothing in `Agora/` or `OpenGoals/` uses it.

---

## Key Documents

📕 **[`LL.md`](LL.md) — lessons learnt.** Read before quoting any gate, number or verification
claim from this repository. It records, with the mutation tests that establish them: a `sorry`
does **not** fail the build; `axiom_audit.py` exits 1 permanently here and is not a pass/fail
signal; a pipe hands you the filter's exit code, not the tool's; and the defect class where a
theorem is true, compiles, passes every gate, and proves **less than its name says**.

1. **[VISION.md](VISION.md)** — The master vision document. Read this first.
2. **[K3_CRITERIA.md](K3_CRITERIA.md)** — **MIRROR, not an authority** (T0 D8′/AM-5, 2026-09-21): the
   canonical file lives in K3-DarkMatter; this copy is byte-identical and hash-pinned in
   [`K3_CRITERIA.mirror.json`](K3_CRITERIA.mirror.json), checked fail-closed by
   `checkers/check_k3_criteria_mirror.py` (gate 0 of `release_gates.sh`). Re-pinned 2026-09-28
   after **AM-8** (sha256 `7af500a7…`; T0 adopted the C6 selector "minimal |disc T| within each
   register family": cooper_s7 → T = A₂, cooper_s10 (ADVISORY) → ⟨2⟩⊕⟨2⟩; no cross-family ranking,
   no s10 promotion, no physical reading — the previous pin `f26f8b46…` of 2026-09-27 fired PIN
   STALE as designed). Do not edit it here. Its §1 register is frozen; its thresholds are **not**
   (SKELETON, §7 open). The pre-canonical seed is quarantined at
   `docs/archive/K3_CRITERIA_SEED_6c09d2d_2026_07_20.md`.
3. **[PREDICTION.md](PREDICTION.md)** — Draft falsifiable predictions. Stream 3 tests these against data.
4. **[PHASE_8_FTHEORY_PROPOSAL.md](docs/PHASE_8_FTHEORY_PROPOSAL.md)** — Previous F-theory proposal (for context).
5. **[E1_PROPOSAL.md](docs/E1_PROPOSAL.md)** — Proposal for **per-prime identity** and **`p ≡ 2 mod 3` theorem** (see [PR #3](https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal/pull/3)).
6. **[SYM2_ACROSS_DOMAINS.md](docs/SYM2_ACROSS_DOMAINS.md)** — Review of **Sym² structure** across operator, geometry, and physics domains (see [PR #2](https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal/pull/2)).

---

## Repository Structure

```
.
├── Agora/                  # The mathematics. No `sorry` anywhere.
│   ├── Axioms/             # The ONLY place an `axiom` may be declared (see AXIOMS.md)
│   ├── Sequences/          # Cooper sequences, recurrences, θ-form operators, Sym² partners
│   ├── Geometry/           # Lattices, modular action, the rank-22 embedding assembly
│   ├── Swampland/          # The Almkvist–van Straten Sym² criterion (`P_cleared_eq_zero`)
│   ├── Unverified/         # ⚠️ QUARANTINE — compiles, but NOT a physics result. See below.
│   └── ML/                 # Python/notebook experiments (not Lean)
├── OpenGoals/              # The ONLY place a `sorry` may appear; each is a named goal
├── Tests/                  # Golden numeric tests (these use `native_decide`)
├── briefs/                 # Session briefs, escalations, cross-stream memos
├── paper/                  # LaTeX manuscript
├── docs/                   # Documentation, references, statement_lock.json
├── data/                   # Test data and sequence values
├── external/               # Vendored third-party repos (reference only — not build deps)
└── scripts/                # Automation (export_open_goals.py, checkers, verification)
```

The `Agora/` – `Agora/Axioms/` – `Agora/Unverified/` – `OpenGoals/` split is the epistemic
contract: the mathematics, the declared assumptions, the material that is **not evidence**, and
the admitted gaps each have exactly one place to live.

### ⚠️ `Agora/Unverified/` — the quarantine (2026-09-21)

A systematic name-vs-statement audit found nine defects of one class: *a theorem that is true,
compiles, and passes every gate while proving **less than its name says***. **Every one of them
landed in five legacy physics modules. Not one landed in the arithmetic and lattice core**, which
held up under direct attack. Those five now live in `Agora/Unverified/`, retained with history —
nothing was deleted.

What is in there: `dual_scale_components_conjunction` (renamed from
`dual_scale_universe_model_consistent`), two of whose three conjuncts are `∃ v : ℝ, v > 0.45`
(witness `1`) and "a product of positive reals is positive"; the M87* chameleon numerics; and an
F-theory "physical dictionary" whose Kodaira-to-gauge-algebra reading is the category error
retracted as E-008/E-009. **Nothing in the core imports any of it** — the separation is enforced
by an absence of edges, not by convention. It still compiles: the claim is *"this is not
evidence"*, never *"this does not compile"*.

Tier C is blocked program-wide (F5b), so these cannot be repaired into results — which is why
they are quarantined rather than rebuilt. See [`LL.md`](LL.md) and `briefs/ESCALATIONS.md` E-013.

---

## Building & Testing

```bash
git clone https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal.git
cd SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal

# Fetch the prebuilt Mathlib oleans for the pinned commit (minutes instead of hours).
lake exe cache get

# Build. Name the targets explicitly — the package declares no default target,
# so a bare `lake build` reports "Nothing to build" and exits 0.
lake build Agora OpenGoals Tests
```

---

## Toolchain (pinned)

| | Value |
|---|---|
| Lean | `leanprover/lean4:v4.34.0-rc2` |
| Mathlib | tag `v4.34.0-rc2` = commit `85e3a25e006c35636f0e53b0e9296caca2685bc0` |
| LeanMaster | tag `v3.33.0` = commit `61fc58d599182185613e1460861e48d6c7dd39a7` |

Migrated from Lean `v4.32.0` / Mathlib `3dffaf2f…` on **2026-09-20** (T0 decision). The pin matches
`SocrateAI-Scientific-Agora-LeanMaster` deliberately, so the two projects share one Mathlib olean
cache — that cache is toolchain-exact, and a mismatch costs a from-source Mathlib rebuild.
The pin is frozen again: changing it needs a new dated T0 decision (`CLAUDE.md` rule 1).

The migration required **no change to any Lean source file**; all 314 declaration signatures are
byte-identical across the two versions. Details, and a reusable migration playbook, in
**[`briefs/MEMO_LEAN_4_34_MIGRATION_2026_09_20.md`](briefs/MEMO_LEAN_4_34_MIGRATION_2026_09_20.md)**.

**[LeanMaster](https://github.com/xaviercallens/SocrateAI-Scientific-Agora-LeanMaster) is a build
dependency** as of 2026-09-20, pinned to release tag `v3.33.0` — required *from git by tag, never
by local path*, so this build never depends on a sibling checkout's uncommitted state. It requires
the same Mathlib tag, so the two dependency graphs unify (`mathlib` appears once in
`lake-manifest.json`). `Agora/Bridge/LeanMasterK3.lean` exercises the dependency and is imported
from `Agora.lean`, so `lake build Agora` genuinely compiles against LeanMaster rather than merely
declaring it.

⚠️ That module **establishes no new mathematics**, and says so in its header. LeanMaster's K3
facts (`k3_b2_is_22`, `k3_lattice_rank_valid`, `k3_signature_is_minus_16`) are `rfl` over
hand-written encodings of literature values (BHPV2004, GH1978) — kernel-checked *bookkeeping with
a citable source*, not a derivation of K3 topology. In particular LeanMaster's generic Hodge
signature split (b₂⁺, b₂⁻) = (3, 19) is **not** evidence for this project's ρ = 19 / T = 3 for
`cooper_s7`, which remains **Tier B** on Stream 2's derivation. The numerals coincide because
22 − 19 = 3; that is arithmetic, exactly as the paper already states at `prop:g0complement`.

## Verified status

Last checked 2026-09-21 at the pin above. **Re-run the commands rather than trusting these numbers.**

| Check | Result |
|---|---|
| `bash scripts/release_gates.sh` | **all gates OK** (it reads exit codes correctly; a green run is not a clean bill) |
| `lake build Agora OpenGoals Tests` | 3730 jobs, **0 errors** (linter warnings only) |
| Axiom audit of `Agora` | **378 theorems audited.** 375 depend only on `propext`, `Classical.choice`, `Quot.sound`. ⚠️ Exits **1** permanently — see below |
| — the other 3 | depend on the two *registered, disclosed* axioms below; no `sorryAx`, no `Lean.ofReduceBool` |
| `sorry` | **ZERO.** The last one closed 2026-09-20 (see below) |
| Statement lock | OK — 555 declarations in 40 files; mutation-verified to fire |
| `scripts/export_open_goals.py` | all **5** registered goals report `closed` |

## 🎯 The last `sorry` is closed (2026-09-20)

`open_goal_partner_eq_sqrt_s7` — that the recurrence-defined order-2 partner of Cooper's s₇ **is**
the formal square root of the s₇ series, at every index — is **proved unconditionally**
(`Agora/Sequences/SqrtBridge.lean`). This is the bridge that carries the kernel-proved
*operator-level* theorem `L₃ = P₂·Sym²(L₂)` down to the level of **sequences**. Axioms: Lean's
three only; it does *not* use `obrien2016_theorem6_2`.

**The `blocked-on-mathlib` ruling on it was wrong.** That ruling cited the absence of a
`PowerSeries` square root and of a holonomic API. Both absences are real; neither mattered — the
proof uses only API that was present at the *previous* pin too. The four recorded failed strategies
were never refuted, they were routed around: a convolution sum can be symmetrized in its two
indices (`Finset.sum_range_reflect`), after which the solution-level Sym² transport is a single
`linear_combination`. This is the **second** time a `blocked-on-mathlib` label on this file proved
wrong. The label describes a proof route, not a goal.

New consequence: `partner_s7_dyadic` — the s₇ partner lies in ℤ[1/2] for every `n`, upgrading a
PASS(59) observation to a theorem and excluding every odd prime. ⚠️ Dyadic is **not** integral:
this reduces `open_goal_partner_integral_s7` to a purely 2-adic statement, and does **not**
discharge `obrien2016_theorem6_2`.

**Same day, three follow-ons (all kernel-proved, standard axioms only):**
- **The bridge holds for the whole Cooper template** (`SqrtBridgeGeneric.partner_eq_sqrt`): for
  every `(a,b,c,d)` and every integer sequence with the Cooper recurrence, partner = formal √.
  New instance: **s₁₀**, whose partner is now *proved* dyadic at every index (was PASS(59)).
  No s₁₈ instance is stated — the repo has no closed form for s₁₈ to instantiate at.
- **s₇ integrality is reduced to one congruence** (`SqrtIntegrality`): if `4 ∣ s₇(n)` for all
  `n ≥ 1` then the s₇ partner is integral *without* `obrien2016_theorem6_2`. The congruence was
  **PASS(200)**, kernel-checked PASS(6), and not proved — so the axiom still stood at the time of
  writing. ⭐ **SUPERSEDED the same day, 2026-09-20:** the congruence is now proved
  (`S7Mod4.four_dvd_s7`), which is exactly what "would leave the development with no literature
  axiom" anticipated. See [§⭐](#-no-literature-axiom-is-load-bearing-2026-09-20).
- **`U ⊕ ⟨2N⟩` on LeanMaster's lattice API** (`Agora/Geometry/MnLattice.lean`): the glue
  `e ± Nf ⊂ U` of index `2N` (the paper's embedding witness at `N = 7`), and the swap `e ↔ f`
  acting on the period as the Fricke involution `τ ↦ −1/(Nτ)`. The same matrix is LeanMaster's
  Narain form, on which the swap is T-duality — **a fact about a lattice isometry, not a physical
  identification** (VISION §1.3). Whether `U ⊕ ⟨14⟩` *is* the s₇ transcendental lattice stays Tier B.

- **The self-dual locus** (`Agora/Geometry/SelfDual.lean`, evaluation of the "walk toward the
  self-dual point"): the swap is the Weyl reflection in the (−2)-root `e − f` (LeanMaster's
  `reflection`), its wall is exactly `Nτ² = −1`, and — the central result — the finite singular
  points `{−1, 1/27}` of the s₇ operators are the images of the Fricke fixed points `h = ±1/7`
  under `z(h) = h/(1+13h+49h²)`, with `s7_P2(z(h))·(1+13h+49h²)² = (1−49h²)²`. Kernel-proved for
  the rational map; that `z(h)` parametrizes the s₇ family is PASS(40) exact + literature, not
  kernel-proved. **The foundation behind it** (`Agora/Geometry/ModularAction.lean`): an explicit
  integer 3×3 representation ρ realizing Γ₀(N) *and* the Atkin–Lehner elements inside
  `O(U ⊕ ⟨2N⟩)`, multiplicative, acting on the period with the weight-2 automorphy factor
  `(Ncτ+d)²` — as a polynomial identity needing no determinant hypothesis. Both singular points
  `{−1, 1/27}` are walls of (−2)-roots. The modular group **is** the lattice's isometry group.
  No physics is claimed. Record and verdicts (in French):
  [`briefs/THOUGHT_EXPERIMENTS_SELF_DUAL_2026_09_20.md`](briefs/THOUGHT_EXPERIMENTS_SELF_DUAL_2026_09_20.md).

- **The embedding witness is now kernel-checked** (`Agora/Geometry/Embedding.lean`): explicit
  integer matrices `B = (e₁, f₁, e₃+7f₃)` and `C = (e₂, f₂, e₃−7f₃)` with `BᵀU³B = U⊕⟨14⟩`,
  `CᵀU³C = U⊕⟨−14⟩`, `BᵀU³C = 0`, index 14. Six dimensions suffice because `E₈(−1)²` is
  unimodular and splits off. This upgrades the paper's embedding *witness* from (E) to (K); that
  the *monodromy* lattice is `U⊕⟨14⟩` still depends on the numerical claim and stays Tier B.
  ⚠️ **Corrected 2026-09-21 — this bullet and the table row above said "the primitive
  embedding".** Primitivity is *not* kernel-checked. What is checked is the witness, the two
  pullbacks, orthogonality, and the numerical coincidence `index = |disc T₇| = 14`; the step from
  that coincidence to "both sublattices are primitive and each is the other's complement" is the
  standard **Nikulin-style criterion, which is literature and is formalized nowhere in this
  repository**. The same qualification applies to `prop:embedding` in the paper, and is stated
  there alongside `prop:assembly`.
  **The rank-22 assembly is now kernel-checked too** (`Agora/Geometry/EmbeddingAssembly.lean`):
  the generic orthogonal-join lemma `join_pullback` and its instantiation `assembly` over
  `Λ = U³ ⊕ E₈(−1)²`, with `assembly_det` giving `−196 = −14²`. Note `assembly` is a statement
  about the *pullback* of `Λ` along `Φ` — it is not a rank or injectivity claim about `Φ`.

- **Two rank-3 lattices, not one** (`Agora/Geometry/SymSquareForms.lean`). The symmetric square
  `sym2` acts on the *discriminant* lattice of Γ₀(N)-forms (`b² − 4Nac`, Gram determinant `−4N²`);
  ρ acts on the *transcendental* lattice `U ⊕ ⟨2N⟩` (Gram determinant `−2N`). Both have signature
  (2,1) and both carry Γ₀(N)⁺ actions, but they are **not isometric** — an isometry preserves the
  Gram determinant, and `−4N² = −2N` only at `N = 0` or `N = ½` (`no_isometry_G0N_TN`). Conflating
  them under one name is a real error; this was caught in cross-session review with the LeanMaster
  repository. Neither repository's Lean files asserted the conflation — a directive did.
  Also proved here: `sym2(M)ᵀG₀sym2(M) = (det M)²G₀` with **no** `det = 1` hypothesis,
  `det sym2 = (det M)³`, `tr sym2 = (tr M)² − det M`, and `sym2` is **contravariant**
  (`sym2(MM') = sym2(M')sym2(M)`, with a negative control showing the order matters).
- **The signature (2,1) of `U ⊕ ⟨2N⟩` is now Tier A**, not asserted: the integer basis change
  `P = (e+f, w, e−f)` gives `PᵀT_N P = diag(2, 2N, −2)` (`TN_diagonalises`, with a sign control).
  Supplied by the LeanMaster session and re-verified here; it retires a caveat this repo had
  inherited.

Directions and the (Tier C, conjecture-marked, not in the paper) K3 × T² question:
[`briefs/RESEARCH_DIRECTIONS_2026_09_20.md`](briefs/RESEARCH_DIRECTIONS_2026_09_20.md).

Full account of the closure, including the verification chain and its negative control:
**[`briefs/BRIDGE_GOAL_CLOSED_2026_09_20.md`](briefs/BRIDGE_GOAL_CLOSED_2026_09_20.md)**.

<sub>All figures in the table are from the run recorded in the most recent commit; earlier revisions of
this README carried counts from earlier commits. Counts have moved 3155 → 3724 jobs and 165 → 297
audited theorems over the changes on
2026-09-20 (the LeanMaster dependency, then this closure). No existing statement changed at any
point and no new axiom dependency entered.</sub>

## ⭐ No literature axiom is load-bearing (2026-09-20)

`4 ∣ s₇(n)` for every `n ≥ 1` is now **proved** (`Agora/Sequences/S7Mod4.lean`,
`four_dvd_s7`), by an elementary termwise argument. Feeding it into the repo's existing
reduction gives `s7_partner_integral_axiom_free` — the *same* conclusion as the old
`s7_partner_integral`, but with axioms `propext`, `Classical.choice`, `Quot.sound` only.
The contrast, from one `#print axioms` run:

```
'Partner.s7_partner_integral'           → [..., Agora.Axioms.obrien2016_theorem6_2]
'S7Mod4.s7_partner_integral_axiom_free' → [propext, Classical.choice, Quot.sound]
```

**The mechanism.** Divisibility is termwise. For a summand `C(n,k)²·C(n+k,k)·C(2k,n)`: if
`C(n,k)` is even, `4` divides its square; if `C(n,k)` is odd, two instances of
`Nat.choose_mul` expose the central binomial `C(2k,k)` — even for `k ≥ 1` — inside *each*
of the other two factors. Equivalently the summand is `C(n+k,2k)·C(k,n−k)·C(2k,k)²`, where
`4 ∣ C(2k,k)²` is visible by inspection.

**What it is not.** Not a new theorem: `4 ∣ s₇(n)` follows from the classical modular
identity. It is an elementary, self-contained, machine-checked proof needing no modular
input. The modulus is sharp (`8 ∤ s₇(1) = 4`) and the criterion discriminates
(`4 ∤ s₁₀(1)`). The citation axiom is **retained, not deleted** — `S7Mod4` transitively
imports `PartnerIntegrality`, so the legacy theorem cannot be rewired without a cycle, and
keeping both lets the derivations be compared.

**Why it had looked hard.** Three recorded failures all attacked a *recurrence*: mod 4 on
the order-3 recurrence (the `(n+1)³` leading coefficient is even for odd `n`), mod 2 on the
partner recurrence (controls odd indices only), and deduction from integrality (circular).
The closing argument touches no recurrence at all. The obstruction was the representation,
not the depth — the third time in this repo that a "blocked" goal fell to a change of
representation rather than new machinery.

The two axioms, both registered in [`AXIOMS.md`](AXIOMS.md):

- **`obrien2016_theorem6_2`** — a literature citation (O'Brien 2016, MSc thesis, Massey University,
  Thm 6.2 p.47). ⭐ **SUPERSEDED 2026-09-20**, see above: retained and still used by the legacy
  `s7_partner_integral`, but no longer necessary for any result. Cite
  `S7Mod4.s7_partner_integral_axiom_free` instead.
- **`pipeline_upper_bound`** — flagged **DISCLOSED-VACUOUS**: vacuously true, encodes no pipeline
  data, **not** discharged. The two theorems reaching it carry no content from it; do not cite it
  as evidence.

`native_decide` is confined to `Tests/` (four golden numeric tests, each tagged `TRUST:
native_decide`). Results proved that way are kernel-checked *modulo compiler trust*, not plain
Tier A. Nothing in `Agora/` or `OpenGoals/` uses it.

---

## Key Documents

📕 **[`LL.md`](LL.md) — lessons learnt.** Read before quoting any gate, number or verification
claim from this repository. It records, with the mutation tests that establish them: a `sorry`
does **not** fail the build; `axiom_audit.py` exits 1 permanently here and is not a pass/fail
signal; a pipe hands you the filter's exit code, not the tool's; and the defect class where a
theorem is true, compiles, passes every gate, and proves **less than its name says**.

1. **[VISION.md](VISION.md)** — The master vision document. Read this first.
2. **[K3_CRITERIA.md](K3_CRITERIA.md)** — Frozen criteria for ranking K3 candidates (Tier A/B properties). Stream 2 uses this.
3. **[PREDICTION.md](PREDICTION.md)** — Draft falsifiable predictions. Stream 3 tests these against data.
4. **[PHASE_8_FTHEORY_PROPOSAL.md](docs/PHASE_8_FTHEORY_PROPOSAL.md)** — Previous F-theory proposal (for context).
5. **[E1_PROPOSAL.md](docs/E1_PROPOSAL.md)** — Proposal for **per-prime identity** and **`p ≡ 2 mod 3` theorem** (see [PR #3](https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal/pull/3)).
6. **[SYM2_ACROSS_DOMAINS.md](docs/SYM2_ACROSS_DOMAINS.md)** — Review of **Sym² structure** across operator, geometry, and physics domains (see [PR #2](https://github.com/xaviercallens/SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal/pull/2)).

---

## Repository Structure

```
.
├── Agora/                  # The mathematics. No `sorry` anywhere.
│   ├── Axioms/             # The ONLY place an `axiom` may be declared (see AXIOMS.md)
│   ├── Sequences/          # Cooper sequences, recurrences, θ-form operators, Sym² partners
│   ├── Geometry/           # Lattices, modular action, the rank-22 embedding assembly
│   ├── Swampland/          # The Almkvist–van Straten Sym² criterion (`P_cleared_eq_zero`)
│   ├── Unverified/         # ⚠️ QUARANTINE — compiles, but NOT a physics result. See below.
│   └── ML/                 # Python/notebook experiments (not Lean)
├── OpenGoals/              # The ONLY place a `sorry` may appear; each is a named goal
├── Tests/                  # Golden numeric tests (these use `native_decide`)
├── briefs/                 # Session briefs, escalations, cross-stream memos
├── paper/                  # LaTeX manuscript
├── docs/                   # Documentation, references, statement_lock.json
├── data/                   # Test data and sequence values
├── external/               # Vendored third-party repos (reference only — not build deps)
└── scripts/                # Automation (export_open_goals.py, checkers, verification)
```

The `Agora/` – `Agora/Axioms/` – `Agora/Unverified/` – `OpenGoals/` split is the epistemic
contract: the mathematics, the declared assumptions, the material that is **not evidence**, and
the admitted gaps each have exactly one place to live.

### ⚠️ `Agora/Unverified/` — the quarantine (2026-09-21)

A systematic name-vs-statement audit found nine defects of one class: *a theorem that is true,
compiles, and passes every gate while proving **less than its name says***. **Every one of them
landed in five legacy physics modules. Not one landed in the arithmetic and lattice core**, which
held up under direct attack. Those five now live in `Agora/Unverified/`, retained with history —
nothing was deleted.

What is in there: `dual_scale_components_conjunction` (renamed from
`dual_scale_universe_model_consistent`), two of whose three conjuncts are `∃ v : ℝ, v > 0.45`
(witness `1`) and "a product of positive reals is positive"; the M87* chameleon numerics; and an
F-theory "physical dictionary" whose Kodaira-to-gauge-algebra reading is the category error
retracted as E-008/E-009. **Nothing in the core imports any of it** — the separation is enforced
by an absence of edges, not by convention. It still compiles: the claim is *"this is not
evidence"*, never *"this does not compile"*.

Tier C is blocked program-wide (F5b), so these cannot be repaired into results — which is why
they are quarantined rather than rebuilt. See [`LL.md`](LL.md) and `briefs/ESCALATIONS.md` E-013.
