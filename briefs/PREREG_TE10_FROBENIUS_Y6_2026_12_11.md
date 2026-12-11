# Pré-enregistrement TE-10 — La trace de Frobenius sur T(Y₆), comptée sur la fibration elliptique, est-elle celle de f ? (2026-12-11)

**Autorisation.** Le 2026-12-11, à la question « Que fait-on ensuite ? » posée après TE-9, le propriétaire a choisi
« Pré-enregistrer L(T(Y₆),s) ». La description de l'option était : « tester par comptage de points que L(T(Y₆),s) = L(f,s), le
maillon que TE-9 n'a pas testé. Intérêt mathématique seulement, Q4 reste non. Je prépare le pré-enregistrement et je m'arrête
avant le tag. »

**Gel.** Ce fichier et le script `k3_astro/te10/frobenius_trace_y6.py` seront gelés par le tag annoté
`prereg/te10-frobenius-y6-2026-12-11`. Le mode `--run` refuse de tourner (code de sortie 2) si le tag manque ou si le script
diffère de sa copie au tag. À la date de ce fichier, **le tag n'est pas posé** et `--run` n'a jamais tourné.

**Hypothèse de la session : le dépôt.** Comme TE-9, ce module est dans `k3_astro/` (le pinceau d'Apéry–Fermi y est déjà la
« K3 n°2 »). Il est donc scellé vis-à-vis du sélecteur (dernière section).

## Ce que TE-10 teste, et ce que l'option disait

L'option parlait de L(T(Y₆), s) = L(f, s). Ce qui se teste par comptage de points est plus étroit : **la trace de Frobenius a_p
sur T(Y₆), pour chaque bon premier p, est-elle le coefficient a_p de f ?** Les facteurs d'Euler en 2 et en 3 ne sont pas testés.
1208.6240 les laisse sous un « (∗) » non précisé (p. 4). Même si l'égalité tient pour tous les premiers testés, L(T(Y₆), 3) et
L(f, 3) peuvent différer par ces deux facteurs. Un ensemble fini de premiers ne donne pas non plus un isomorphisme de
représentations galoisiennes : aucune affirmation de type Faltings–Serre n'est faite.

**Pourquoi la question reste ouverte.** 1208.6240 p. 10 compare la rangée « coef. of L_{Q(√−6)}(φ, s) » (qui est a_p(f), contrôle
S5) à la rangée du « newform of level 24 » de la table de Schütt, et conclut que les deux diffèrent par la torsion (−3/·). Aucune
source lue n'imprime la trace de Frobenius de T(Y₆) elle-même. Si elle était celle de la forme de Schütt, la formule de
1208.6240, théorème 3.1, avec L(T(Y₆), 3), ne tomberait pas sur L(f, 3), alors que TE-9 a confirmé numériquement le coefficient
(24√6/π³)·L(f, 3). TE-10 départage les deux lectures.

## Sources épinglées (couche texte des PDF arXiv, pages du PDF ; aucune image de page vérifiée)

| Source | Ce qui est épinglé | Où |
|---|---|---|
| 1208.6240 (`c38b4ee1a1256262`) | L(T(Y), s) = Π_p 1/Q_p(p^{−s}) avec Q_p de degré 2, P₂ = Q_p·R_p ; facteurs finis (∗) non précisés | pp. 3–4 |
| | éq. (2.5) : Y_k : s²(x+y)(x+z)(y+z) + (s²−ks+1)xyz = 0 | p. 4 |
| | surface de Beauville : fibres I₆ (u = ∞), I₃ (u = 0), I₂ (u = 1), I₁ (u = −8) | p. 5 |
| | k = 6 : \|det T(Y₆)\| = 24, rang 0 ; k = 3 : \|det T(Y₃)\| = 15, rang 1 | p. 6 |
| | les deux rangées de a_p pour p = 2…31 (niveau 24) et la table de niveau 15 | p. 10 |
| 1207.2815 (`540fb5f56defb6d2`) | f = ½ Σ (n²−6k²) q^{n²+6k²} − (2n²−3k²) q^{2n²+3k²} | p. 21 |
| 2112.09592 (`fc096c4eb5e78c51`) | T(Y₆) = [2 0 12], de rang 2 | p. 2 |

## Méthode

**Le modèle** (écrit de mémoire, validé par S1 et S2 ci-dessous). La forme normale de Tate à 6-torsion
y² + (1 − c)xy − (c² + c)y = x³ − (c² + c)x², de discriminant Δ = c⁶(c + 1)³(9c + 1), avec u = (c + 1)/c. Cette correspondance
est fixée par les fibres : I₆ en c = 0 (u = ∞), I₃ en c = −1 (u = 0), I₁ en c = −1/9 (u = −8), I₂ en c = ∞ (u = 1). On tire en
arrière par c = s²/(1 − ks). Avec t = 1 − ks, c₄′ = t⁴·c₄(c) et c₆′ = t⁶·c₆(c) sont des polynômes de degrés ≤ 8 et ≤ 12, et
Δ′ = s¹²(s² − ks + 1)³(9s² − ks + 1)(1 − ks)² a pour degré 22 : une fibre I₂ en s = ∞. Le modèle minimal est
y² = x³ − 27c₄′x − 54c₆′ : une K3.

**La formule de trace** (dérivée et écrite de mémoire ; validée par S3 contre une table imprimée). Pour une fibre F_s de la
résolution de Kodaira, #F_s(F_p) = p + 1 − a_s + p·f_s, où a_s = p + 1 − #(cubique de Weierstrass) (+1 déployée, −1 non
déployée, 0 additive) et f_s le nombre de composantes non neutres fixées par Frobenius. Cela suppose toutes les fibres
singulières multiplicatives, ce que S1 vérifie. Alors Tr(Frob | H²) = 2p − Σ_s a_s + p·Σ_s f_s. NS⊗Q est le réseau trivial
(rang 2 + Σ(m_ν − 1)) plus r classes, r = 20 − 2 − Σ(m_ν − 1), calculé exactement. D'où

  a_p(T) = − Σ_{s ∈ P¹(F_p)} a_s − p·(trace de Frobenius sur les r classes supplémentaires).

Pour k = 6, r = 0 et a_p(T) = − Σ_s a_s. Pour k = 3, r = 1 avec une section rationnelle (a_p(T) = − Σ a_s − p), ce que S3 vérifie
sur la table imprimée.

**Les premiers.** L'ensemble des mauvais premiers est calculé exactement, pas supposé : premiers qui divisent un discriminant,
un résultant de deux facteurs de Δ′, un coefficient dominant ou constant, ou un résultant avec c₄′, plus 2 et 3. Pour k = 6 il
vaut {2, 3} ; pour k = 3, {2, 3, 5} (c'est pourquoi le contrôle S3 commence à p = 7). **Le test porte sur les 76 premiers
5 ≤ p ≤ 397 hors {2, 3}.** La borne 397 vient de la série q de f, calculée jusqu'à n = 400.

**La forme f** : série thêta de S2 p. 21, en entiers exacts. Aucun flottant n'intervient : toutes les comparaisons sont des
égalités d'entiers.

## Hypothèses et verdicts (fixés d'avance)

- **HT1** : a_p(T(Y₆)) = a_p(f) pour les 76 premiers.
- **HT2** : a_p(T(Y₆)) = (−3/p)·a_p(f) pour les 76 premiers. C'est la rangée de Schütt de 1208.6240 p. 10.
- **Verdict de chacune** : « confirmé » si l'égalité tient pour **tous** les premiers testés ; « non confirmé » sinon, avec la liste
  des premiers en défaut. Jamais « réfuté » : un échec désignerait d'abord le modèle, la formule ou le rang, à rapporter tel quel.
- **Troisième issue, « ni l'une ni l'autre »** : si HT1 et HT2 échouent toutes deux, **seule** la liste suivante de caractères
  quadratiques peut être essayée, aucune autre : d ∈ {−1, 2, −2, 3, −3, 6, −6}, avec ε_p = a_p(T)/a_p(f) = (d/p) là où
  a_p(f) ≠ 0 et a_p(T) = 0 là où a_p(f) = 0. Le script calcule ce balayage dans tous les cas ; il n'est lu que si HT1 et HT2
  échouent.
- **Distinguabilité** (exacte, S6) : HT1 et HT2 diffèrent aux premiers où (−3/p) = −1 et a_p(f) ≠ 0 : 5, 11, 29, 53, 59, 83, …

**Contrôles d'exécution, enregistrés d'avance.** Si l'un échoue, **tous les verdicts sont nuls** :
- la borne de Weil \|a_p(T)\| ≤ 2p pour chaque p ;
- a_p(T) = 0 en tout premier inerte dans Q(√−6), c'est-à-dire (−6/p) = −1.

Les zéros CM sont le vrai contrôle du chemin r = 0, que le contrôle k = 3 ne peut pas exercer. **Lecture fixée d'avance** : un résidu
égal à ±p (et non à 0) aux premiers inertes désignerait le rang ou le terme de correction, pas f.

## Contrôles du `--self-test` (avant le tag ; aucun ne somme la trace pour k = 6, sur aucun premier)

- **S1, structure exacte, k = 3, 6, 7** : degrés de c₄′ et c₆′ ≤ 8 et ≤ 12 ; c₄′³ − c₆′² = 1728·Δ′ avec Δ′ de la forme ci-dessus,
  identité symbolique en k ; degré 22 ; toutes les fibres singulières multiplicatives (c₄′ ne s'y annule pas) ; rang exact
  r = 0 (k = 6) et r = 1 (k = 3), égaux aux valeurs imprimées p. 6. Pour k = 6 : fibres I₁₂ (s = 0), I₃ (×2, s² − 6s + 1), I₂ en
  s = 1/3, 1/6 et ∞, soit Σ(m − 1) = 18 et r = 0. Pour k = 3 : Σ(m − 1) = 17 et r = 1.
- **S2, le modèle est la jacobienne de la fibre cubique plane** : sur les fibres lisses de k = 7 et k = 3, aux premiers 11, 13, 17,
  le nombre de points de la cubique plane égale p + 1 − a_s du modèle de Weierstrass. 61 fibres comparées, 0 écart. k = 6 est
  exclu de ce contrôle.
- **S3, contrôle positif sur données imprimées** : pour k = 3 et p ∈ {7, 11, 13, 17, 19, 23, 29, 31}, − Σ_s a_s − p égale
  **exactement** le coefficient de la forme de niveau 15 imprimé p. 10, y compris là où il est non nul (17, 19, 23, 31). Les 8
  résidus sont 0.
- **S4, muté** : avec le signe du coefficient imprimé inversé, le contrôle S3 manque à chaque premier où il est non nul.
- **S5, la forme f** : multiplicative jusqu'à 400 ; a_p(f) = 0 aux premiers inertes dans Q(√−6) ; borne de Weil ; la rangée
  « coef. » imprimée p. 10 égale a_p(f) pour p = 2…31 ; la rangée de Schütt égale (−3/p)·a_p(f) pour p = 5…31.
- **S6, distinguabilité** : le plus petit premier où HT1 et HT2 diffèrent est 5.
- **S7, plan du vrai passage bien formé, sans calcul de trace** : k = 6, correction de rang 0, 76 premiers de 5 à 397, mauvais
  premiers {2, 3}.

**Honnêteté sur S3.** Le contrôle k = 3 a été calculé **avant** tout pré-enregistrement, dans un prototype hors dépôt, puis refait
par le script. Il sert de contrôle et n'est pas un résultat : il n'affirme rien sur Y₃.

## État avant le tag

**`--self-test`** (2026-12-11) : code de sortie 0, 17 contrôles sur 17 au vert, en 1 s. Journal : `k3_astro/te10/selftest.log`.

**`--dry-run`** (2026-12-11) : code de sortie 0. Le même code que `--run` a tourné sur k = 3 contre la table imprimée de niveau 15,
avec les étapes `controls`, `plan`, deux écritures périodiques (p = 13 et p = 23), `traces` et `final`. HT1 « confirmé » sur les
8 premiers, HT2 « non confirmé » (écarts en 17 et 23), contrôles d'exécution passés. Journal : `k3_astro/te10/dryrun.log`. La seule
différence avec `--run` est le plan (k, rang, premiers, référence) et la garde du tag ; le plan réel est vérifié par S7. Ni
branche inexercée ni ligne atteinte pour la première fois après le tag : l'intervalle d'écriture périodique est un paramètre du
plan, et le balayage des caractères est toujours calculé.

**Blindage.** Avant le tag, **aucune** trace de Frobenius n'a été calculée pour k = 6, sur aucun premier. Pour k = 6, seuls la
structure exacte de la fibration (S1) et le plan (S7) ont été calculés.

**Durée attendue de `--run`** : de l'ordre de quelques secondes. Mesure hors cible, k = 7 : 0,04 s pour p = 397, soit environ 1 s
pour les 76 premiers (O(p²) par premier, entiers), plus le `--self-test` (1 s) que `--run` refait.

## Ce que ce module ne prouve pas

- **Une concordance sur un ensemble fini de premiers n'est pas un isomorphisme de représentations galoisiennes.** Aucune
  affirmation de type Faltings–Serre. Tier N, producteur = vérificateur.
- **Les facteurs d'Euler en 2 et en 3 ne sont pas testés.** Même HT1 confirmée ne fait pas de L(T(Y₆), 3) l'égal de L(f, 3) : la
  chaîne de TE-9 a utilisé les facteurs de f lui-même en 2 et 3.
- **Le modèle de Kubert et la formule de trace sont écrits de mémoire.** Ils ne sont validés que par S2 (modèle contre cubique
  plane, k = 7 et k = 3) et S3 (k = 3 contre une table imprimée), plus, à l'exécution, les zéros CM et la borne de Weil. Un défaut
  qui épargnerait ces quatre contrôles passerait inaperçu.
- **Le rang** est calculé (r = 20 − 2 − Σ(m − 1)), en prenant ρ = 20 de 1208.6240 comme donné.
- **Rien sur Y₃**, dont le calcul est un contrôle.
- **La question 4 reste « non ».** Aucune source n'identifie une variable physique à une donnée de T(X). Ce résultat n'admet
  aucune couche T.
- **Cloison étanche** (SELECTOR.md §3 de K3-DarkMatter, gelé) : aucun résultat de ce module ne peut servir à valider ou sauver le
  sélecteur. T(Y₆) = [2 0 12] et Q(√−6) ne sont comparés à aucun candidat du registre ni à aucun point du repli.
- Rien sur la matière noire, ni sur X₃, X₄ ou les points de Fricke.

Generated-by: Claude Sonnet 5.5 (2026-12-11) | Verified-by: --self-test et --dry-run avant le tag | Reviewed-by: T0 N
