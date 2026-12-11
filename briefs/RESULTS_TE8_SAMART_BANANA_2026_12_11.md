# Résultats TE-8 — Les identités de Samart pour la banane à trois boucles, vérifiées par le seul moment de Bessel (2026-12-11)

**Pré-enregistrement.** `briefs/PREREG_TE8_SAMART_BANANA_2026_12_11.md`.
- Tag d'origine : `prereg/te8-samart-banana-2026-12-11` (commit `4101530`).
- Amendement 1 : tag `prereg/te8-samart-banana-2026-12-11-amend1` (commit `ade908e`).

**Lancements.**
1. **Premier `--run`, au tag d'origine.** Code de sortie **3**, erreur interne : une valeur déjà dépaquetée était indexée dans la
   ligne qui assemble I(16). L'erreur est survenue avant toute évaluation d'hypothèse. Journal : `k3_astro/te8/run1_exit3.log`. Le
   certificat partiel, non lu, est conservé : `K3_ASTRO_TE8_SAMART_BANANA_RUN1_EXIT3.json`.
2. **Amendement 1, en aveugle.** La correction porte sur deux lignes, plus le pointeur de tag. Le protocole est inchangé.
3. **Second `--run`, au tag de l'amendement.** Code de sortie **0**, `controls_ok: true`, `verdicts_void: false`. La sortie est
   `k3_astro/certificates/K3_ASTRO_TE8_SAMART_BANANA.json`. Elle contient le commit du tag et le blob du script.

**Paramètres** (fixés d'avance) :
- 80 chiffres de travail ;
- « confirmé » si le résidu relatif est < 10⁻⁴⁰ ;
- toute valeur en jeu doit avoir des erreurs de quadrature et de queue < 10⁻⁶⁰ en relatif.

## Verdicts

| Hypothèse (Samart, 1511.07947) | Résidu relatif | Verdict |
|---|---|---|
| **H1** (théorème 1) : I(1) = (12π/√15)·L(f, 2) | 5,9·10⁻⁸¹ | **confirmé** |
| **H2** (éq. (2)) : I(−32) + I(16) = (36π/√12)·L(g, 2) | 1,4·10⁻⁸¹ | **confirmé** |
| **H3a** (éq. (3)) : I(16) = 2·I(4) | 1,9·10⁻⁸¹ | **confirmé** |
| **H3b** (éq. (3)) : I(16) = 8·(I(−2) − I(−32)) | 5,6·10⁻⁸¹ | **confirmé** |
| **H3c** (conséquence de (3), sans I(16)) : 2·I(4) = 8·(I(−2) − I(−32)) | 3,7·10⁻⁸¹ | **confirmé** |

Les résidus sont au niveau de la précision de travail (80 chiffres) : l'accord est complet dans cette fenêtre.

## Contrôles

**Contrôles mutés de cible, enregistrés d'avance.** Chacun doit manquer de plus de 10⁻³ :
- H1 avec g à la place de f : écart relatif 0,194 ;
- H2 avec f à la place de g : écart relatif 0,163.

Les deux manquent nettement : le test de résidu distingue bien les deux formes.

**Contrôles du `--self-test`.** Tous les 11 sont au vert, dans le passage d'amendement comme dans les deux passages du self-test
d'avant le tag, celui de la bifurcation et celui de la session, aux valeurs identiques :
- I(0) = 7ζ(3), et PSLQ rend (1, −7) ;
- la normalisation mutée 2² manque de 0,5 ;
- ε = +1 pour f et pour g, l'autre signe s'écartant de plus de 1 ;
- la multiplicativité des coefficients ;
- la queue validée à t = 961/64 ;
- les deux coupures de t = 16 en accord ;
- au négatif, à t = 2, PSLQ ne trouve aucune relation.

**Reproductibilité** (ajoutée par l'amendement, sans effet sur les verdicts). Les quatre valeurs I(1), I(4), I(−2) et I(−32) du
premier passage, interrompu, et du second sont **identiques à 60 chiffres**. Cette comparaison n'a été faite qu'après le second
passage.

## Valeurs (extraites du certificat, 30 chiffres significatifs ; le certificat en donne 60)

| Quantité | Valeur | Mode de queue |
|---|---|---|
| I(1) | 8,57028044337446126814969582424… | série asymptotique |
| I(4) | 9,10918116586732895891315508535… | série asymptotique |
| I(16) | 18,2183623317346579178263101707… | série ; deux coupures (A = 100 et A = 120) en accord à 80 chiffres |
| I(−2) | 8,13036117897614353181610337321… | borne |
| I(−32) | 5,85306588750931129208781460187… | borne |
| L(f, 2), f de niveau 15 | 0,880459825358229810449689108941… | — |
| L(g, 2), g de niveau 12 | 0,737292996185596240176426197802… | — |

## Lecture, telle que fixée d'avance

Les cinq identités sont **confirmées** à 80 chiffres. I(t) y est calculé par le seul moment de Bessel de BKV (éq. (2.1.3)). Cette
voie est indépendante de la voie modulaire qui sert aux preuves de Samart. Les identités restent des théorèmes de Samart
(tier L). TE-8 en est une vérification numérique indépendante (tier N), rien de plus.

**Pour la boîte à outils.** Ce module fournit :
- I(t) à haute précision, par le moment de Bessel, pour t ≤ 16 ;
- L(F, 2) pour une forme η-produit de poids 3, avec le signe de l'équation fonctionnelle fixé sans cible.

Les points t = 64, 8, −8 de Samart (§6) restent hors champ : ils ne sont pas évalués dans la source.

## Ce que ce module ne prouve pas

- **Pas une preuve.** C'est une concordance numérique, tier N, et producteur = vérificateur pour le script. La session a seulement
  relu le protocole, refait le self-test et vérifié la garde. Les preuves sont celles de Samart (tier L).
- **Rien sur t = 64, 8, −8**, ni sur aucun autre t que ceux des théorèmes.
- **Aucune lecture physique.** I(t) est une intégrale de Feynman en deux dimensions d'espace-temps. Rien ici ne relie ces valeurs
  à une mesure.
- **Cloison étanche** (SELECTOR.md §3 de K3-DarkMatter, gelé) : aucun résultat de ce module ne peut servir à valider ou sauver le
  sélecteur. Le √−3 du lemme 1, éq. (7)–(9), de Samart, et la forme g de niveau 12, n'ont **aucun lien établi avec X₃**.
- **Rien sur la matière noire**, ni sur X₃, X₄ ou les points de Fricke.
- **Écrit de mémoire, puis contrôlé numériquement :**
  - les coefficients asymptotiques de I₀ et K₀, contrôlés par le test de queue ;
  - l'inégalité K₀(x) ≤ √(π/(2x))·e⁻ˣ, contrôlée par le rapport aux quatre points.
  Aucune source n'a été rouverte pour ces deux éléments.

Generated-by: Claude Sonnet 5.5 (2026-12-11) | Verified-by: `--run` au tag de l'amendement (code 0), self-test refait par la
session, comparaison des deux passages | Reviewed-by: T0 N
