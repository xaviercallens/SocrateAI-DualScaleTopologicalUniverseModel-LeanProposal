# Draft note to A. Klemm, C. Nega, B. Sauer, J. Plefka (arXiv:2401.07899) — NOT SENT

**Subject:** Exact and Lean 4 checks of the K3 and CY operators of "Calabi-Yau periods for black hole scattering"

Dear colleagues,

We checked the operators of your paper in exact arithmetic, and the K3 ones also in Lean 4.

**What agrees.**
- **Eq. (14).** The Apéry operator agrees term by term with Vanhove's eq. (68). In Lean 4 we proved that it is the member
  (17, 5, 1, 0) of Gorodetsky's family, with order-2 partner Vanhove (69).
- **Eq. (8).** It is a symmetric square. The forced order-2 partner equals your 𝓛₁⁽²⁾ = θ² − z(θ+½)² after the gauge
  y ↦ z^{1/4}·y, so the equality 𝓛⁽³⁾ = Sym²(𝓛⁽²⁾) on p. 4 holds up to that factor.
- **Eq. (10).** The holomorphic period is Σ C(2n,n)⁴ zⁿ, confirming the Hadamard-square statement (to order 50).
- **(A1), (A2).** They agree with our exactly computed Riemann schemes for (10) and (17).
- **Integrality.** Mirror map and genus-0 instanton numbers are integral to order 50 for (10) and (17); for (17) we used
  your κ = 4.

**A question on eq. (6).**
- With L* = Σ(−∂)ⁱaᵢ, the c(z) printed for (10), 16/(z³(1 − 2⁸z)), satisfies c∘L* = L∘c rather than L*∘c = c∘L.
- Up to a constant it is the reciprocal of the c defined by ∂c/c = 2aₙ/(n+1). The K3 example, (8) with c = 4/(z(1 − z)²),
  behaves the same way.
- We assume this is a convention for c (perhaps the Yukawa normalisation) and not an error. Could you confirm which reading
  you intend?

**Not checked:** χ = 80 and γ for (17), which require continuation to the conifold point.

The note, scripts and Lean files are attached (ARTICLE_DRAFT).

With best regards,
[owner]
