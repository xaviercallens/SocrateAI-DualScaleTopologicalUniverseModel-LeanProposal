# Pré-enregistrement TE-9 — La constante des arbres couvrants du réseau cubique simple comme valeur L d'une K3, vérifiée depuis son intégrale de définition (2026-12-11)

**Autorisation.** Le 2026-12-11, à la question « Couche T : cinq parties lues (45 identifiants arXiv + 1 livre), aucun candidat
trouvé, et la question 4 n'a jamais été satisfaite. Que fait-on ensuite ? », le propriétaire a choisi « Pré-enregistrer la
chaîne ». La description de l'option était : « Vérifier numériquement L(f,3) = L_{Q(√−6)}(φ,3) sous un tag de pré-enregistrement
que vous créez. Intérêt mathématique seulement : Q4 resterait non. »

**Hypothèse de la session : le dépôt.** La chaîne vient de la partie 5 de la prospection de la couche T (K3-DarkMatter,
`briefs/STREAM2_LAYER_T_V1_SCOUTING_2026_12_10.md`, PR #117 fusionnée). Elle porte sur le pinceau d'Apéry–Fermi, qui est déjà la
« K3 n°2 » de `k3_astro/` (`k3_astro/APERY_FERMI_AUDIT.md`) ; tous les tags `prereg/…` existants sont dans ce dépôt. La session a
donc placé TE-9 ici, dans `k3_astro/`. Conséquence : TE-9 est un résultat du volet `k3_astro/`, soumis à la cloison étanche de
SELECTOR.md §3 (voir la dernière section).

**Gel.** Ce fichier et le script `k3_astro/te9/spanning_tree_chain.py` seront gelés par le tag annoté
`prereg/te9-spanning-tree-chain-2026-12-11`. Le mode `--run` refuse de tourner (code de sortie 2) si le tag manque ou si le
script diffère de sa copie au tag. À la date de ce fichier, le tag n'est pas posé et `--run` n'a jamais tourné.

## Ce qui a changé depuis la question posée au propriétaire

L'option visait l'égalité L(f, 3) = L_{Q(√−6)}(φ, 3). En relisant les sources pour écrire ce protocole, la session a trouvé que
cette égalité est **imprimée, terme à terme** :
- S3 p. 9 imprime m(P₆) = (24√6/π³)·½ Σ′_{m,k} [(m² − 6k²)/(m² + 6k²)³ + (3k² − 2m²)/(3k² + 2m²)³], puis l'identifie à
  (24√6/π³)·L_{Q(√−6)}(φ, 3) ;
- S2 p. 21 imprime f = ½ Σ_{n,k} (n² − 6k²) q^{n²+6k²} − (2n² − 3k²) q^{2n²+3k²}.

La série de Dirichlet de f en s = 3 est exactement la somme de S3 p. 9, à un regroupement près des termes. Ce regroupement est
permis parce que la somme converge absolument : |numérateur|/dénominateur³ décroît comme r⁻⁴ en dimension 2. C'est une lecture,
pas un calcul. TE-9 ne teste donc pas ce maillon numériquement. Il teste le maillon suivant, celui qui reste ouvert : la
constante des arbres couvrants, calculée depuis **sa définition intégrale**, est-elle égale à (24√6/π³)·L(f, 3), avec L(f, 3)
calculée depuis **la série q de f** ?

## Sources épinglées (couche texte des PDF arXiv, pages du PDF ; aucune image de page vérifiée)

| Source | Ce qui est épinglé | Où |
|---|---|---|
| S2 : Guttmann–Rogers, arXiv:1207.2815 (sha256 du PDF, préfixe `540fb5f56defb6d2`) | définition λ_L = log q + (2π)^{−d} ∫ log(1 − Λ(k)) dk, q = 2d, Λ = (1/d) Σ cos kᵢ | p. 2–3 |
| | éq. (1) : λ_sq = 4G/π (G : constante de Catalan) | p. 3 |
| | éq. (49) : λ_sc = 1.673389302970196732283… | p. 20 |
| | λ_sc = (24√6/π³)·L(f, 3), qui repose sur la réf. [34], « M Rogers (2012), In progress » | p. 20, p. 28 |
| | f en série q, et en quotient η (quatre termes) | p. 21 |
| | λ_bcc = (64/π³)·L(η(4τ)⁶, 3) (la forme h ci-dessous) | p. 15 |
| S3 : Bertin–Feaver–Fuselier–Lalín–Manes, arXiv:1208.6240 (`c38b4ee1a1256262`) | **Théorème 3.1** : m(P₆) = (24√24/(2π³))·L(g₂₄, 3) = 2·\|det T(Y₆)\|^{3/2}/(4π³)·L(T(Y₆), 3) | p. 5 |
| | \|det T(Y₆)\| = 24 | p. 6 |
| | la somme de réseau citée plus haut, et (24√6/π³)·L_{Q(√−6)}(φ, 3) | p. 9 |
| S5 : Bertin, arXiv:math/0501153 (`7ff2d645e4336c72`) | **Théorème 4.1** : m(P₆) = (24√6/π³)·L_{Q(√−6)}(φ, 3), φ(P) = −2 si P = (2, √−6) | p. 11 |
| S6 : Bertin–Lecacheux, arXiv:2112.09592 (`fc096c4eb5e78c51`) | T(Y₆) = [2 0 12] | p. 2 |
| S9 : Guttmann, arXiv:1004.1435 (`64563939c4b47f4a`) | P(0; 1)_sc = (2π)^{−3} ∫ dk/(1 − Λ_sc) = (√3 − 1)/(32π³)·[Γ(1/24)Γ(11/24)]², la forme de Borwein–Zucker | p. 4 |

P_k = x + 1/x + y + 1/y + z + 1/z − k. La numérotation S2, S3, S6, S9 est celle de la partie 5 de la prospection.

**Écart relevé, non résolu.** S9 p. 4 imprime aussi la forme de Glasser–Zucker. Telle que le texte extrait la donne,
√6/(96π³)·[Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24)]², elle ne concorde pas avec la quadrature (rapport ≈ 0,00488 à 15 chiffres). La variante
√6/(32π³)·Γ(1/24)Γ(5/24)Γ(7/24)Γ(11/24), sans carré, concorde. C'est une lecture de l'extraction ; l'image de la page n'a pas été
vérifiée. Le contrôle C3 utilise la forme de Borwein–Zucker, qui concorde.

## Hypothèses (tier L chez S3 et S5, prouvées là ; formule de S2 p. 20 annoncée sur une référence « In progress » ; testées ici numériquement, tier N)

- **H1** : m(P₆) = (24√6/π³)·L(f, 3), avec m(P₆) depuis l'intégrale de définition et L(f, 3) depuis la série q de f (S2 p. 21).
- **H0** : m(P₆) concorde avec la décimale imprimée par S2, 1.673389302970196732283, tronquée ou arrondie au dernier chiffre
  imprimé.

**Lien de définition (lecture, pas un test).** Avec q = 6 et Λ = ⅓ Σ cos kᵢ, la définition de S2 donne
λ_sc = (2π)^{−3} ∫ log(6 − 2Σ cos kᵢ) dk = m(6 − S) = m(P₆), puisque m(−P) = m(P) et que 6 − 2Σ cos kᵢ ≥ 0 sur le tore.

**Coefficient en T(X) (arithmétique exacte, contrôle C9).** 2·24^{3/2}/(4π³) = 24√6/π³, avec \|det T(Y₆)\| = 24 (S3 p. 6) et
det [2 0 12] = 24 (S6 p. 2). Si H1 est confirmée, la forme de S3 avec \|det T(Y₆)\| en découle **à la condition** que
L(T(Y₆), s) = L(f, s). Cette condition est l'affirmation de S3, par la forme g₂₄ et un tordu de la table de Schütt. **TE-9 ne la
teste pas.**

## Méthode

**m(P_k), k ≥ 6, depuis la définition.** La formule de Jensen dans la troisième variable donne
m(P_k) = π^{−2} ∫∫_{[0,π]²} arccosh(k/2 − cos a − cos b) da db. Pour éviter les pertes par annulation au coin a = b = 0 (k = 6),
on écrit arccosh(1 + u) = log1p(u + √(u(u + 2))), avec u = (k/2 − 3) + 2 sin²(a/2) + 2 sin²(b/2). Cette étape est classique et
écrite de mémoire ; elle est validée par les contrôles C1 et C6.

**Quadrature.** `mpmath.quad` (tanh-sinh), imbriquée :
- l'intégrale intérieure en b est découpée géométriquement à l'échelle a : points 0, a, r·a, r²·a, …, π ;
- l'intégrale extérieure en a est découpée en des points fixes.
- Deux schémas :
  - A : r = 4, points extérieurs 0, π/8, π/2, π ;
  - B : r = 3, points extérieurs 0, π/16, π/4, 3π/4, π.
- Borne d'erreur d'un schéma : erreur estimée de l'extérieure + π × la plus grande erreur estimée des intérieures, divisée par π².
- m(P₆) n'est « précise » que si les deux bornes d'erreur et l'écart relatif entre les deux schémas sont tous < 10⁻⁶⁰.

**L(F, 3) par la série lissée de l'équation fonctionnelle**, comme TE-8, mais en s = 3, où le terme dual est Γ(0, x).
- Λ(s) = (√N/(2π))^s Γ(s) L(F, s) = Σ_n a_n [G_s(n, A) + ε·G_{3−s}(n, 1/A)], avec G_s(n, A) = (√N/(2πn))^s Γ(s, 2πnA/√N).
- Les a_n de f viennent de la série thêta de S2 p. 21, en entiers exacts, jusqu'à n = 400. Le quotient η de S2 p. 21 sert de
  contrôle (C7).
- N = 24 pour f, N = 16 pour h = η(4τ)⁶.
- **ε est fixé sans regarder la cible** : c'est le signe pour lequel Λ(3) ne dépend pas de A (A = 1 contre A = 5/4, écart
  < 10⁻⁶⁰). L'autre signe doit s'en écarter de plus de 10⁻³.
- L(F, 3) = Λ(3)·(2π/√N)³/Γ(3).

**Précision de travail : 80 chiffres.**

## Critères et verdicts (fixés d'avance)

- **H1 « confirmé »** : résidu relatif < 10⁻⁴⁰, m(P₆) étant « précise » et ε fixé pour f.
- **H1 « non confirmé »** : résidu relatif ≥ 10⁻⁴⁰. Le résidu est rapporté. Ce verdict ne vaut que dans cette fenêtre (80
  chiffres, méthodes ci-dessus).
- **« non évaluable (précision) »** : m(P₆) n'a pas passé la barre de 10⁻⁶⁰, ou ε n'a pas pu être fixé.
- **H0** : « concorde avec la décimale imprimée » si m(P₆) ∈ [D − ½·10⁻²¹, D + 10⁻²¹[, D étant la décimale de S2 (troncature ou
  arrondi). Sinon « ne concorde pas ».
- **Jamais « réfuté ».** H1 est un théorème publié (S3, théorème 3.1, et S5, théorème 4.1). Un « non confirmé » désignerait
  d'abord une erreur du protocole (normalisation, lecture de f, niveau), à rapporter telle quelle.
- **Contrôle muté de cible** (après le tag, enregistré ici) : H1 avec h = η(4τ)⁶ (N = 16) à la place de f doit manquer de plus
  de 10⁻³ en relatif. Sinon, tous les verdicts sont nuls.

## Contrôles du `--self-test` (avant le tag ; aucun ne calcule m(P₆), aucun n'affiche L(f, 3) ni ne le compare à quoi que ce soit)

- **C1, positif, étape de Jensen** : λ_sq = π^{−1} ∫₀^π arccosh(2 − cos a) da = 4G/π (S2, éq. (1)), à < 10⁻⁶⁰.
- **C2, positif, coin à singularité logarithmique** : λ_sq par la quadrature imbriquée de
  π^{−2} ∫∫ log(4 sin²(a/2) + 4 sin²(b/2)) = 4G/π, schémas A et B, à < 10⁻⁶⁰.
- **C3, positif, coin à singularité en 1/r** : intégrale de Watson P(0; 1)_sc = 3π^{−2} ∫∫ da db/√(u(u + 2)) (u au coin k = 6) par
  la même quadrature imbriquée, égale à la forme de Borwein–Zucker (S9 p. 4) à < 10⁻⁶⁰, schémas A et B. Même point singulier que
  m(P₆), sans rien de la chaîne.
- **C4, muté** : la forme de Borwein–Zucker avec √3 + 1 au lieu de √3 − 1 doit manquer de plus de 10⁻³.
- **C5, exact** : la formule c₂ₗ = C(2l, l)·Σ_j C(l, j)² C(2j, j) (écrite de mémoire) égale le terme constant de S^{2l}, obtenu par
  développement direct du polynôme de Laurent, pour l ≤ 6.
- **C6, machinerie 3D hors cible** : m(P₈) par la quadrature imbriquée (deux schémas) égale m(P₈) par la série
  log 8 − Σ_l c₂ₗ/(2l·8^{2l}) (convergence géométrique), à < 10⁻⁶⁰. k = 8 ne figure pas dans les listes de valeurs singulières de
  S3 (p. 5) et S6 (p. 2). On ne prétend pas que Y₈ n'est pas singulière.
- **C7, exact** :
  - la série thêta de f égale le quotient η de S2 p. 21 jusqu'à n = 400 ;
  - a_{mn} = a_m·a_n pour m, n premiers entre eux, mn ≤ 400, pour f et pour h.
- **C8, machinerie L** : pour f en N = 24 et pour h en N = 16, exactement un signe ε donne un Λ(3) indépendant de A. Seul
  l'accord est rapporté.
- **C9, exact** : det [2 0 12] = 24 = \|det T(Y₆)\| de S3, et 2·24^{3/2}/4 = 24√6 (comparé au carré, en rationnels).
- **C10, négatif** : PSLQ sur [m(P₈), (√6/π³)·L(f, 3), log 2, log 3], coefficients ≤ 10⁶, tolérance 10⁻⁶⁰, ne doit trouver aucune
  relation. S'il en trouve une, c'est une anomalie, et les verdicts sont nuls.

**Répétition à blanc (`--dry-run`, avant le tag).** Elle exécute le chemin complet de `--run`, écriture incrémentale du
certificat comprise, avec k = 8 et h à la place de f, sans exiger le tag. Elle ne fait intervenir L(f, 3) que dans C10. Sa seule
fonction est de montrer qu'aucune ligne de `--run` n'est atteinte pour la première fois après le tag : c'est la leçon du premier
passage de TE-8 (code de sortie 3). Ses verdicts sont sans objet.

## État avant le tag

**`--self-test`** (2026-12-11) : code de sortie 0, 15 contrôles sur 15 au vert, en 23 min 33 s à 80 chiffres. Journal :
`k3_astro/te9/selftest.log`. Valeurs relevées :
- C1 : λ_sq à 4G/π, écart nul à 80 chiffres, borne d'erreur 3,2·10⁻⁹³.
- C2 : λ_sq par la quadrature imbriquée, écart nul pour A et B, bornes 8,7·10⁻⁸⁶.
- C3 : Watson contre la forme de Borwein–Zucker, écart 2,8·10⁻⁸¹ pour A et B, bornes 6,3·10⁻⁸⁹ (A) et 2,0·10⁻⁸³ (B) ; les deux
  schémas s'accordent à 80 chiffres.
- C4 : la forme mutée (√3 + 1) manque de 0,73.
- C5 : c₂ₗ égale le terme constant développé directement, l ≤ 6.
- C6 : m(P₈), quadrature contre série (312 termes), écart 6,2·10⁻⁸¹ ; bornes 7,5·10⁻⁸⁹ et 5,0·10⁻⁸⁴.
- C7 : thêta = quotient η jusqu'à n = 400 ; f et h multiplicatives.
- C8 : ε = +1 pour f (N = 24), écart en A 2,5·10⁻⁸¹, contre 0,18 pour ε = −1 ; ε = +1 pour h (N = 16), écart nul, contre 0,34.
- C9 : det = 24 des deux côtés ; 2·24^{3/2}/4 = 24√6.
- C10 : PSLQ ne trouve aucune relation.

**Un défaut trouvé avant le tag par un contrôle.** Dans un prototype hors dépôt, la boucle sur y de la série thêta s'arrêtait à
√(n/6), alors que la seconde forme 2x² + 3y² demande √(n/3) : les coefficients a_n pour n ≥ 300 étaient faux. Le test de
multiplicativité l'a détecté (23 couples en échec). Les poids de ces coefficients sont de l'ordre de 10⁻¹⁶⁷, donc le test sur ε
n'en était pas affecté ; la borne est corrigée dans le script, et C7 la garde.

**`--dry-run`** (2026-12-11) : code de sortie 0, en 31 min 19 s. Le chemin complet de `--run` a tourné avec k = 8 et h : les
contrôles, m(P₈), les valeurs L, les hypothèses, le contrôle muté, et les quatre écritures du certificat (`controls`, `m_P8`,
`L_values`, `final`). Journal : `k3_astro/te9/dryrun.log`. Ses verdicts (H1 « non confirmé », H0 « ne concorde pas ») sont sans
objet : ils comparent m(P₈) à une valeur L de h. Seule compte l'absence d'erreur. La seule différence avec `--run` est la garde du
tag, qui est sautée.

**Chronométrage.** Le `--run` refait les contrôles (≈ 23 min) puis m(P₆) par deux schémas (≈ 8 min) : une demi-heure environ.

**Blindage.** Avant le tag, ni m(P₆) ni L(f, 3) n'ont été imprimés ni comparés à quoi que ce soit. L(f, 3) n'a servi qu'à fixer ε
(C8) et dans la liste de PSLQ de C10, dont la sortie est « aucune relation ».

## Ce que ce module ne prouve pas

- Une concordance numérique (tier N) n'est pas une preuve, et producteur = vérificateur. H1 est prouvée par S3 et S5 (tier L) ;
  TE-9 en est une vérification indépendante depuis l'intégrale de définition, rien de plus.
- **L(T(Y₆), s) = L(f, s) n'est pas testé**, ni la forme g₂₄ de S3. Le coefficient en \|det T(Y₆)\| n'est vérifié qu'en
  arithmétique exacte.
- **La question 4 reste « non ».** Même confirmée, la chaîne relie un observable défini (la constante des arbres couvrants,
  « tree entropy ») à une période et à une valeur L d'une K3 dont T est imprimé. Mais aucune source n'identifie une variable
  physique à une donnée de T(X). La couche T n'est pas admise.
- Aucune lecture physique au-delà de la définition combinatoire de λ_sc (S2 p. 2). Rien sur une mesure.
- **Cloison étanche** (SELECTOR.md §3 de K3-DarkMatter, gelé) : aucun résultat de ce module ne peut servir à valider ou sauver le
  sélecteur. T(Y₆) = [2 0 12] et le corps Q(√−6) **ne sont comparés à aucun candidat du registre ni à aucun point du repli**.
- Rien sur la matière noire, ni sur X₃, X₄ ou les points de Fricke.

Generated-by: Claude Sonnet 5.5 (2026-12-11) | Verified-by: --self-test et --dry-run avant le tag | Reviewed-by: T0 N
