# Draft note to D. Brammer, H. Frellesvig, R. Morales, M. Wilhelm (arXiv:2505.10274) — NOT SENT

**Subject:** Lean 4 check of the Picard–Fuchs operators of the two 5PM K3 sectors

Dear colleagues,

Your classification of the 5PM geometries (§3.2) identifies two K3 sectors through leading-singularity integrals, your eqs.
(3.15) and (3.26), and cites [77, 78, 82] and [81] for their third-order Picard–Fuchs operators. While building a
machine-checked companion, we did three things for these operators:

- **Located the printed operators.** The 4PM K3 operator is KNSP (2401.07899) eq. (8), also printed as Vanhove (2612.06116)
  eq. (54). We checked exactly that one is the pull-back of the other under z = x². The diagram-40 operator is the Apéry
  operator, KNSP eq. (14) = Vanhove eq. (68).
- **Placed both in one four-parameter family** (Gorodetsky's eq. (1.7)), whose members are all symmetric squares.
  - The diagram-40 operator is the classical Apéry member, (17, 5, 1, 0).
  - The 4PM operator is the degenerate member (2, 1, 4, 0), with c = a², after y = z^{1/2}·F and z = 2w.
- **Proved in Lean 4 (Mathlib)** that these members have exactly the printed θ-coefficients and the printed order-2
  partners. The proofs depend only on `propext`, `Classical.choice` and `Quot.sound`.

Details, the exact checks and the limits are in the attached note (ARTICLE_DRAFT). In particular, nothing in it goes beyond
the algebra of the operators.

Would a table mapping your topologies 4, 5, 6, 38, 39 and 40 to these explicit operators be useful to you? Do you know of
operators for these sectors that we should check besides those of KNSP and Vanhove?

With best regards,
[owner]
