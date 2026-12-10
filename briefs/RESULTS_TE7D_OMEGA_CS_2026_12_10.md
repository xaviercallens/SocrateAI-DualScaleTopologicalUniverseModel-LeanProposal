# Résultats TE-7d — Forme close du premier terme de Ω en valeurs de Γ (2026-12-10)

**Pré-enregistrement.** `briefs/PREREG_TE7D_OMEGA_CS_2026_12_10.md`, gelé par le tag `prereg/te7d-omega-chowla-selberg-2026-12-10`
(commit `8be89bc`).

**Lancement.** Un seul lancement, au tag : code de sortie 0, `controls_ok: true`. La sortie est
`k3_astro/certificates/K3_ASTRO_TE7D_OMEGA_CS.json` ; elle contient le commit et le blob du script au tag.

**Paramètres.**
- 460 chiffres de travail ;
- `findpoly`, degré ≤ 8, coefficients ≤ 10⁸, à 150 chiffres ;
- confirmation à 400 chiffres ;
- 575 couples (d, m) écartés par la borne de Cauchy, 0 erreur PSLQ.

| | Verdict | Couples confirmés |
|---|---|---|
| Contrôle positif ₂F₁(½, ½; 1; ½) | conforme | d = −4 seulement : F²π³/Γ(¼)⁴ = 1/4 |
| Contrôle négatif ₂F₁(⅛, ⅜; 1; 1/10) | conforme | aucun |
| **Cible F = ₂F₁(⅛, ⅜; 1; 1/9)** | **identifié** | **d = −24 seulement** (h = 2, w = 2) : F⁴ π⁶ / [Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24)]² = 1/384. Le résidu est nul à la précision de confirmation |

Aucun autre discriminant de la liste n'a donné de relation confirmée, et aucune relation n'est restée non confirmée.

## Lecture, telle que fixée d'avance

**(N)** Comme F > 0, la relation identifiée donne
F² = Γ(1/24) Γ(5/24) Γ(7/24) Γ(11/24) / (8√6 π³).

Le premier terme de Ω (`eq:Omegahyp`) prend alors la forme close

**(2π³/√3) [₂F₁(⅛, ⅜; 1; 1/9)]² = Γ(1/24) Γ(5/24) Γ(7/24) Γ(11/24) / (12√2) ≈ 36.19407737059776919298855…**

Ce réarrangement algébrique a été vérifié numériquement à 120 chiffres, écart nul. Ce n'est pas un nouveau test.

Le discriminant −24 est celui que TE-7c laissait attendre, puisque τ = i√(3/2) vérifie 2τ² + 3 = 0. C'est cohérent avec une
valeur de type Chowla–Selberg au point CM, mais la forme exacte de ce théorème n'est pas citée ici.

## Ce que ce résultat ne dit pas

- **Ce n'est pas une preuve.** C'est une identification numérique (tier N) avec sa marge de chiffres. Une preuve passerait par le
  théorème de Chowla–Selberg (à épingler) ou par une évaluation explicite des périodes au point CM. Producteur = vérificateur.
- **Le second terme de Ω n'est pas touché.** Il s'agit de −4π S₀(¼, 1/16) : Ω n'a donc pas de forme close à ce stade.
- **Ce n'est pas le K3 de 𝓛₅.** Le résultat porte sur la famille quartique miroir, au sens de TE-7c.
- **Le reste du programme n'est pas touché.** Rien sur la matière noire, sur X₃/X₄ ou sur le sélecteur (clause d'étanchéité de
  `SELECTOR.md`), et aucun changement de tier.

Generated-by: Claude Sonnet 5.5 (2026-12-10) | Verified-by: script gelé au tag, code de sortie 0, contrôles conformes | Reviewed-by: T0 N
