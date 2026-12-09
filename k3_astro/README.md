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
| `check_k3_astro_lattice.py` | runs K3-DarkMatter's U1 lattice pipeline (file unmodified; five disclosed runtime generalisations, each recorded in the certificate; s7/s10 controls still 14/20); banana COMPLETED (U ⊕ ⟨24⟩, not Duhr's H ⊕ ⟨12⟩, recorded), Apéry stops (non-rational Frobenius monodromy), K3 no. 1 not treated; certificate `certificates/K3_ASTRO_LATTICE.json`, recurrences `data/k3_astro_recurrences.json` |
| `K3AstroValidated.lean` | the three statements the owner validated on 2026-12-09 (2′, 2″, N1), with proofs; axioms: propext, Classical.choice, Quot.sound |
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
