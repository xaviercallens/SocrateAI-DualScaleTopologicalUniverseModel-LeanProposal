# k3_astro/ — K3 surfaces from black-hole scattering Feynman integrals (draft, December 2026)

New, self-contained sub-folder. It modifies no existing module, is not imported by any library target, and freezes nothing.
Full account, in French: [`docs/PIVOT_K3_ASTRO_2026-12.md`](../docs/PIVOT_K3_ASTRO_2026-12.md). Sources and verbatim extracts:
[`papers/foundations/k3_astro_pf_extracts.md`](../papers/foundations/k3_astro_pf_extracts.md).

| File | What |
|---|---|
| `check_k3_astro_symsquare.py` | exact SymPy: Almkvist–van Straten W, forced order-2 partner, comparison with the printed partners, template fit, Riemann schemes; positive and negative controls; exit 0 iff every expectation holds |
| `certificates/K3_ASTRO_SYMSQUARE.json` | its certificate (deterministic) |
| `check_k3_astro_integrality.py` | exact: integrality of the order-3 and partner series (PASS(N) or first non-integral index), Apéry/Domb identification against Gorodetsky p. 2, post-hoc rescaling block; certificate `certificates/K3_ASTRO_INTEGRALITY.json` |
| `check_k3_astro_cy3.py` | exact: the CY3 rows of Vanhove Table 2 (Hadamard claim, MUM, Riemann schemes vs KNSP (A1)/(A2), self-adjointness incl. the printed-c convention mismatch, integrality PASS(50)); certificate `certificates/K3_ASTRO_CY3.json`. Written by a sub-agent, re-run by the coordinator |
| `check_k3_astro_lattice.py` | runs K3-DarkMatter's U1 lattice pipeline (file unmodified; five disclosed runtime generalisations, each recorded in the certificate; s7/s10 controls still 14/20); banana COMPLETED (U ⊕ ⟨24⟩, the index-4 orbit sublattice of Duhr's H ⊕ ⟨12⟩ — see the two scripts below), Apéry stops (non-rational Frobenius monodromy), K3 no. 1 not treated; certificate `certificates/K3_ASTRO_LATTICE.json`, recurrences `data/k3_astro_recurrences.json` |
| `check_k3_astro_orbit_lattice_model.py` | exact model: orbit lattice of the cusp vector in U ⊕ ⟨2n⟩ under every group between Γ₀(n) and Γ₀(n)⁺ (n = 6, 7, 10); Γ₀(6)+3 gives index 4, form 2·(U ⊕ ⟨24⟩); certificate `K3_ASTRO_ORBIT_LATTICE_MODEL.json` |
| `check_k3_astro_banana_link.py` | exact link: the computed banana monodromy is conjugate (explicit matrix) to Γ₀(6)+3 acting on U ⊕ ⟨12⟩ (words for a generating set); so the operator-side U ⊕ ⟨24⟩ agrees with Duhr's U ⊕ ⟨12⟩; certificate `K3_ASTRO_BANANA_LINK.json` |
| `K3AstroValidated.lean` | the three statements the owner validated on 2026-12-09 (2′, 2″, N1), with proofs; axioms: propext, Classical.choice, Quot.sound |
| `BANANA_LATTICE_AUDIT.md` | piste A verdict (exact): orbit lattice of index 4 in T = U ⊕ ⟨12⟩, form 2·(U ⊕ ⟨24⟩), group Γ₀(6)+3 = BKV's Γ₁(6)⁺³, Γ₀(6)⁺ excluded; two independent paths; section "Ce que ce module ne prouve pas" |
| `independent/banana_second_path.sage` | second path: certified ball transition matrices (ore_algebra) of the ORDER-3 operator; certificate `K3_ASTRO_BANANA_SECOND_PATH.json` |
| `check_k3_astro_banana_audit.py` | ties both paths to the model: conjugation, group words, index and content at both MUM points; certificate `K3_ASTRO_BANANA_AUDIT.json` |
| `gen_proposed_banana_lattice.py`, `PROPOSED_BANANA_LATTICE.lean` | piste B: 6 Lean proposals (`def … : Prop`, NOT validated) generated from the certificates — monodromy relations, invariant form, splitting U ⊕ ⟨24⟩, intertwining, index 4, negative control |
| `gen_banana_lattice_lean.py`, `PROPOSED_STATEMENTS_ROUND3.lean` | generator and its output: 7 integer-matrix proposals (`def … : Prop`, NOT validated) for the banana sublattice of index 4; `--check` verifies the file is up to date |
| `PROPOSED_STATEMENTS.lean` | DRAFT statements as `def … : Prop` — no theorem, no `sorry`, no `axiom`; for human validation |

Run: `python3 k3_astro/check_k3_astro_symsquare.py` (needs sympy) and `lake env lean k3_astro/PROPOSED_STATEMENTS.lean`.

## Ce que ce module ne prouve pas

- Nothing about physics: no amplitude, no gravitational-wave observable, no dark-matter link.
- No selection: W ≡ 0 holds on the whole Stream 1 template (E-004), so membership selects nothing.
- No Lean proof: the statements are drafts; nothing here is Tier A.
- No monodromy computation (the groups in the doc are quoted, Tier L).
- No lattice computation, no link to X₃/X₄, cooper_s7/s10 or c_10(d).
- No Kodaira reading of any exponent.
- Producer = verifier for every computation.

---
Generated-by: Claude Opus 5.5 | Verified-by: see the doc | Reviewed-by: T0 N
