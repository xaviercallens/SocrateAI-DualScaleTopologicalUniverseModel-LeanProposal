# Résultats TE-9 — La constante des arbres couvrants du réseau cubique simple comme valeur L d'une K3, vérifiée depuis son intégrale de définition (2026-12-11)

**Pré-enregistrement.** `briefs/PREREG_TE9_SPANNING_TREE_CHAIN_2026_12_11.md`, tag `prereg/te9-spanning-tree-chain-2026-12-11`
sur le commit `f492c1d`, posé le 2026-12-11 sur le oui explicite du propriétaire. La PR #38 a été fusionnée par squash
(`eae772e`) **avant** que le tag ne soit posé, sur le même oui. Le tag pointe donc sur le commit de la branche, pas sur le commit
de fusion. L'empreinte du script est la même aux deux endroits : `8b39dadd043e9e67bf5f4e72a7ef458d810f9b3d`.

**Lancement.** Un seul `--run`, au tag, sans amendement. Code de sortie **0**, `controls_ok: true`, `verdicts_void: false`, en
31 min 42 s. Sortie : `k3_astro/certificates/K3_ASTRO_TE9_SPANNING_TREE_CHAIN.json`, qui contient le commit du tag et l'empreinte
du script. Journal : `k3_astro/te9/run1.log`. Les quatre écritures incrémentales du certificat (`controls`, `m_P6`, `L_values`,
`final`) ont eu lieu ; la répétition à blanc d'avant le tag les avait exercées avec k = 8.

**Paramètres** (fixés d'avance) :
- 80 chiffres de travail ;
- « confirmé » si le résidu relatif est < 10⁻⁴⁰ ;
- m(P₆) « précise » si les deux bornes d'erreur et l'écart entre les deux schémas sont < 10⁻⁶⁰.

## Verdicts

| Hypothèse | Résultat | Verdict |
|---|---|---|
| **H1** : m(P₆) = (24√6/π³)·L(f, 3), m(P₆) depuis l'intégrale de définition, L(f, 3) depuis la série q de f | résidu relatif 2,5·10⁻⁸¹ | **confirmé** |
| **H0** : m(P₆) concorde avec la décimale imprimée par Guttmann–Rogers (1207.2815 p. 20, éq. (49)), 1.673389302970196732283 | m(P₆) − D = +4,3·10⁻²² | **concorde avec la décimale imprimée** |

Le résidu de H1 est au niveau de la précision de travail : l'accord est complet dans cette fenêtre. Pour H0, la différence est
dans [0, 10⁻²¹[ : compatible avec une troncature de la décimale imprimée. Elle l'est aussi avec un arrondi, parce que les chiffres
suivants de m(P₆) sont 430….

## Précision de m(P₆)

| Quantité | Valeur |
|---|---|
| borne d'erreur, schéma A (relative) | 7,0·10⁻⁸⁸ |
| borne d'erreur, schéma B (relative) | 6,1·10⁻⁸⁶ |
| écart relatif entre les deux schémas | 0 à 80 chiffres |
| `precision_ok` | vrai (barre : 10⁻⁶⁰) |

## Contrôles

**Contrôle muté de cible, enregistré d'avance.** H1 avec h = η(4τ)⁶ (N = 16) à la place de f : écart relatif **0,0846**, au-dessus
du plancher de 10⁻³. Le test de résidu distingue bien les deux formes.

**Contrôles du `--self-test`.** Les 15 sont au vert dans le certificat du `--run`, aux valeurs de la séance d'avant le tag (voir
`k3_astro/te9/selftest.log`) : Watson à 2,8·10⁻⁸¹ de la forme de Borwein–Zucker, λ_sq = 4G/π, m(P₈) en quadrature contre série à
6,2·10⁻⁸¹, thêta = quotient η jusqu'à n = 400, multiplicativité de f et de h, ε = +1 pour f (N = 24) et pour h (N = 16), PSLQ
négatif à k = 8.

## Valeurs (extraites du certificat, 30 chiffres significatifs tronqués ; le certificat en donne 60)

| Quantité | Valeur |
|---|---|
| m(P₆) = λ_sc | 1,67338930297019673228343062165… |
| L(f, 3), f de niveau 24 | 0,882591498130990295139138822915… |
| L(h, 3), h = η(4τ)⁶ de niveau 16 | 0,964194152526532852945106582313… |

## Lecture, telle que fixée d'avance

H1 est **confirmée** à 80 chiffres, et H0 concorde. La constante des arbres couvrants du réseau cubique simple, calculée depuis
sa définition intégrale (Guttmann–Rogers, pp. 2–3), est égale à (24√6/π³)·L(f, 3), avec f la forme imprimée p. 21 de la même
source. Ce que cela ajoute, au tier N :
- la formule de Guttmann–Rogers p. 20, annoncée sur une référence « In progress », est en accord numérique avec la définition
  intégrale de la constante ;
- le théorème 3.1 de Bertin et al. (1208.6240) à k = 6 et le théorème 4.1 de Bertin (math/0501153) sont vérifiés numériquement
  par une voie qui ne passe ni par leurs preuves ni par la série de réseau de 1208.6240 p. 9.

Avec 2·24^{3/2}/(4π³) = 24√6/π³ (arithmétique exacte, contrôle C9) et |det T(Y₆)| = 24, la chaîne se lit alors :
constante des arbres couvrants = m(P₆) = 2·|det T(Y₆)|^{3/2}/(4π³)·L(f, 3). Le dernier facteur est L(f, 3), **pas**
L(T(Y₆), 3) : l'égalité des deux reste l'affirmation de Bertin et al., non testée ici.

**Pour la boîte à outils.** Ce module fournit :
- m(P_k) à haute précision pour k ≥ 6, par quadrature imbriquée avec découpage géométrique au coin singulier, validée sur Watson
  et sur λ_sq ;
- L(F, 3) pour une forme de poids 3 donnée par thêta ou par produit η, avec le signe de l'équation fonctionnelle fixé sans cible.

## Ce que ce module ne prouve pas

- **Pas une preuve.** C'est une concordance numérique, tier N, et producteur = vérificateur pour le script. H1 est prouvée par
  Bertin et al. et par Bertin (tier L). La session a seulement relu le protocole, refait le self-test et la répétition à blanc,
  et lancé le `--run` au tag.
- **L(T(Y₆), s) = L(f, s) n'est pas testé**, ni la forme g₂₄ de Bertin et al.
- **La question 4 reste « non ».** La chaîne relie un observable défini (la constante des arbres couvrants) à une valeur L d'une
  K3 dont T est imprimé. Aucune source n'identifie une variable physique à une donnée de T(X). La couche T n'est pas admise, et ce
  résultat n'y change rien.
- **Aucune lecture physique** au-delà de la définition combinatoire de λ_sc. Rien ne relie ces valeurs à une mesure.
- **Cloison étanche** (SELECTOR.md §3 de K3-DarkMatter, gelé) : ce module est un résultat du volet `k3_astro/`. Aucun résultat d'ici
  ne peut servir à valider ou sauver le sélecteur. T(Y₆) = [2 0 12] et le corps Q(√−6) **ne sont comparés à aucun candidat du
  registre ni à aucun point du repli**.
- **Rien sur la matière noire**, ni sur X₃, X₄ ou les points de Fricke.
- **Écrit de mémoire, puis contrôlé numériquement :** l'étape de Jensen (par C1, C2) et la formule de c₂ₗ (par C5). Aucune source
  n'a été rouverte pour ces deux éléments.
- **Non résolu.** La forme de Glasser–Zucker de l'intégrale de Watson, telle que 1004.1435 p. 4 la donne dans le texte extrait, ne
  concorde pas avec la quadrature. La page n'a pas été vérifiée en image. Le contrôle C3 n'en dépend pas.

Generated-by: Claude Sonnet 5.5 (2026-12-11) | Verified-by: `--run` au tag (code 0), self-test et répétition à blanc d'avant le tag | Reviewed-by: T0 N
