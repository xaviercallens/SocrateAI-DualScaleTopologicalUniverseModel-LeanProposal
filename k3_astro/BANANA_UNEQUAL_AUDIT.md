# Cible n°3 de la revue : banane à masses inégales, réseaux transcendants (10 décembre 2026)

**Verdict exact, sur les matrices imprimées (entrées tier L, arithmétique entière, producteur = vérificateur).**

**Quatre masses différentes : T = H ⊕ H ⊕ A₂(−1).**
- Le texte de Duhr et al. (arXiv:2502.15325) le donne par un changement de base R₄ explicite, et le Gram obtenu est bien celui
  de H ⊕ H ⊕ A₂(−1).
- L'article indépendant arXiv:2507.23061 (P21) imprime une matrice d'intersection qui est exactement Σ₄(−1) : seule la convention
  de signe globale diffère.
- L'entrée **« H ⊕ H ⊕ A₂(−3) » de la Table 3** (conclusions.tex l. 49) **est incompatible** avec le Gram de l'article même :
  |det| 27 contre 3, et groupe de discriminant ℤ/3 ⊕ ℤ/9 contre ℤ/3. C'est une coquille dans la table, pas un désaccord de
  fond.

**Trois masses égales : T = H ⊕ H(3).** Le résultat est confirmé pour les deux articles. Pour le Σ₃₁ de arXiv:2502.15326, nous
donnons une isométrie explicite dans GL(4, ℤ), qui absorbe la différence de signe du bloc central signalée par leur note de bas
de page.

**Trois glissements mineurs relevés dans arXiv:2502.15325, sans effet sur les réseaux.**
- « det Σ = −3 » (bananas_2.tex l. 48) : le déterminant vaut **+3**, et la signature est bien (2, 4).
- « det R₂ₐ = 1 » (l. 79) : le déterminant vaut **−1**. R₂ₐ reste dans GL(4, ℤ), et le Gram imprimé est correct.
- La coquille A₂(−3) de la Table 3, décrite ci-dessus.

| Cas | Source | Contrôle | Résultat |
|---|---|---|---|
| 4 masses | P18 Σ₄ (bananas_2.tex l. 39–46) et R₄ (l. 139–158) | R₄ ∈ GL(6, ℤ), det 1 ; R₄ᵀΣ₄R₄ égal au Gram imprimé ; permutation vers H ⊕ H ⊕ A₂(−1) | oui |
| 4 masses | P18 Σ₄ | det = +3 ; signature (2, 4) ; Smith [1,1,1,1,1,3] | ℤ/3 |
| 4 masses | P21 (geometry.tex l. 83–93) | Σ_P21 = Dᵀ(−Σ₄)D, D = diag(1,1,1,1,1,−1) | même réseau, signe opposé |
| contrôle − | Table 3 : H ⊕ H ⊕ A₂(−3) | \|det\| 27, Smith ≠ celui de Σ₄ | non isométrique |
| contrôle − | R₄ avec un coefficient modifié | ne donne pas le Gram imprimé | échoue comme prévu |
| 3 masses égales | P18 Σ₂ₐ et R₂ₐ (l. 70–82) | R₂ₐᵀΣ₂ₐR₂ₐ = H ⊕ H(3) ; det R₂ₐ = −1 | oui |
| 3 masses égales | P19 Σ₃₁ (2502.15326 bananas.tex l. 67–72) | R₂ₐ·diag(1,1,−1,1) ∈ GL(4, ℤ) l'envoie sur H ⊕ H(3) ; det 9, Smith [1,1,3,3], signature (2, 2) | oui |

Script : `check_k3_astro_banana_unequal.py`, exit 0. Certificat : `certificates/K3_ASTRO_BANANA_UNEQUAL.json`, identique sur
deux exécutions. Les sources TeX sont lues dans le cache de la revue (hors dépôt) ; les numéros de ligne sont ceux des fichiers
arXiv source.

## Ce que ce module ne prouve pas

- **Que ces matrices soient les formes d'intersection des familles.** Nous vérifions l'arithmétique des matrices imprimées et
  leur cohérence mutuelle. La géométrie, c'est-à-dire les périodes, la base MUM et le cadre « réseau transcendant », est citée
  (tier L), et aucune monodromie n'est calculée ici : pour les masses inégales, aucun opérateur scalaire n'est imprimé (revue,
  Lairez–Vanhove), seulement des idéaux à plusieurs variables.
- **Qu'il n'y ait qu'une seule famille.** Pour la banane à masses égales, deux familles (intersection complète pondérée chez Duhr,
  hypersurface torique chez BKV/Verrill) partagent les mêmes périodes mais pas le même réseau imprimé (voir
  `BANANA_LATTICE_AUDIT.md`). Ici, nous ne comparons qu'au sein des articles de Duhr et coauteurs.
- **Aucun énoncé sur les formes modulaires** (hermitiennes, de Siegel, de Hilbert) associées à ces réseaux ; nous ne les
  vérifions pas.
- **Rien en Lean** pour l'instant ; des énoncés entiers sont proposables sur le modèle de `PROPOSED_BANANA_LATTICE.lean`.
- **Rien sur la physique**, et aucun lien avec le programme K3-DarkMatter.

---
Generated-by: Claude Opus 5.5 | Verified-by: `check_k3_astro_banana_unequal.py` (exit 0, deterministic) | Reviewed-by: T0 N
