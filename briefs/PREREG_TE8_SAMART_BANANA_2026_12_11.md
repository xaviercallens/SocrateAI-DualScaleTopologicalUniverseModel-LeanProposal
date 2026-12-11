# Pré-enregistrement TE-8 — Les identités de Samart pour la banane à trois boucles, vérifiées par le seul moment de Bessel (2026-12-11)

**Autorisation.** Le 2026-12-11, à la question « Outside the selector (k3_astro side of DualScale; sealed off by the clause):
what should the next period-toolbox target be? Any numerical run needs a pre-registration under a tag first », le propriétaire a
choisi « Samart banana K3 (Recommended) ».

**Gel.** Ce fichier et le script `k3_astro/te8/samart_banana.py` seront gelés par le tag annoté
`prereg/te8-samart-banana-2026-12-11`. Le mode `--run` refuse de tourner (code de sortie 2) si le tag manque ou si le script
diffère de sa copie au tag. À la date de ce fichier, le tag n'est pas posé et `--run` n'a jamais tourné.

## Sources épinglées (lues dans la couche texte des PDF arXiv, aucune image de page vérifiée)

| Source | Ce qui est épinglé | Où |
|---|---|---|
| Samart, « Feynman integrals and critical modular L-values », arXiv:1511.07947v2 (sha256 du PDF, préfixe `5f4fa8acf32b9bf0`) | la définition de I(t) ; I(0) = 7ζ(3) | p. 1 |
| | **Théorème 1**, éq. (1) : I(1) = (12π/√15)·L(f, 2), f = η³(3τ)η³(5τ) + η³(τ)η³(15τ), poids 3, niveau 15 | éq. (1) p. 1, énoncé p. 2 |
| | **Théorème 2**, éq. (2) : I(−32) + I(16) = (36π/√12)·L(g, 2), g = η³(2τ)η³(6τ), poids 3, niveau 12 | p. 2 |
| | **Théorème 2**, éq. (3) : I(16) = 2·I(4) = 8·(I(−2) − I(−32)) | p. 2 |
| | §6 : t = 64, 8, −8 donnent des K3 singulières, de discriminants D = −15, −8, −24, **non évaluées** ; « I(t) may not converge when t > 16 » | p. 14 |
| Bloch–Kerr–Vanhove, « A Feynman integral via higher normal functions », arXiv:1406.2664 (préfixe `f731f239365f71e7`) | **Théorème 2.1.1, éq. (2.1.3)** : I_Q(m_i; t) = 2³ ∫₀^∞ x I₀(√t x) ∏ K₀(m_i x) dx, pour t < (Σ m_i)² ; I₀ est défini par la série (2.1.5) | p. imprimée 7 |

**Même I(t), même signe.** Avec m_i = 1, l'intégrale (2.1.2) de BKV a le dénominateur (1 + Σx_i)(1 + Σx_i⁻¹) − t et la mesure
∏ dx_i/x_i : c'est l'intégrale de Samart, p. 1. Les deux sont positives pour t < 16 et donnent 7ζ(3) en t = 0 (contrôle positif
ci-dessous). Le signe « E₁ = −I » relevé dans la partie 2 du brief de prospection de K3-DarkMatter concerne 2510.12885, pas ces
deux sources.

**Correction en bande.** Le rapport du 2026-12-10 et la question posée au propriétaire disaient « CM points t = 64, 8, −8 (D = −15,
−8, −24) are printed ». C'est exact pour la **singularité** de X_t, mais Samart **n'évalue pas** I(t) en ces points (§6, p. 14). Les
identités prouvées portent sur t = 1, 4, 16, −2, −32 (théorèmes 1 et 2). TE-8 ne teste que ces dernières ; t = 64, 8, −8 sont hors
champ.

## Hypothèses (tier L chez Samart, prouvées là ; testées ici numériquement, tier N)

- **H1** (théorème 1) : I(1) = (12π/√15)·L(f, 2).
- **H2** (éq. (2)) : I(−32) + I(16) = (36π/√12)·L(g, 2).
- **H3a** (éq. (3)) : I(16) = 2·I(4).
- **H3b** (éq. (3)) : I(16) = 8·(I(−2) − I(−32)).
- **H3c** (conséquence de (3), sans I(16)) : 2·I(4) = 8·(I(−2) − I(−32)).

## Méthode

**I(t) par le seul moment de Bessel (2.1.3), m_i = 1.** La voie modulaire (éq. (28)–(29) de Samart, théorème 2.3.2 de BKV), qui sert
aux preuves, n'est pas utilisée : le test est donc indépendant de la démonstration.
- Pour t < 0, la série (2.1.5) donne I₀(√t x) = J₀(√|t| x).
- **t = 16 est au bord du domaine de (2.1.3).** On prend I(16) comme limite monotone quand t → 16⁻. Les intégrandes de (2.1.2) et de
  (2.1.3) sont positifs et croissants en t sur [0, 16) ; l'intégrale de Bessel en t = 16 est finie (décroissance en x^(−3/2)).
  C'est une étape de ce protocole, non imprimée dans les sources.
- **Partie principale** : `mpmath.quad` (tanh-sinh), sur [0, A] découpé aux points 0, 1/2, 1, 2, 4, …, 64, A, avec A = 100 pour
  t > 0. Pour t ≤ 0, on prend [0, 60] découpé en intervalles de longueur 1, à cause de l'oscillation de J₀.
- **Queue au-delà de A** (t > 0, √t = s rationnel). L'intégrande vaut asymptotiquement C·x^(−3/2)·e^(−(4−s)x)·Σ c_k x^(−k), avec
  C = √2·π^(3/2)/√s.
  - Les c_k sont des **rationnels exacts**, obtenus en multipliant les séries asymptotiques classiques de I₀ et de K₀, de
    coefficients ±((2k−1)!!)²/(k!·8^k) (tous positifs pour I₀, alternés pour K₀). Ces séries sont écrites de mémoire, sans source
    rouverte ici ; leur exactitude est contrôlée par le test de queue du `--self-test`.
  - On intègre terme à terme : Γ incomplète si s < 4 ; A^(−k−1/2)/(k+1/2) si s = 4.
  - On somme jusqu'au plus petit terme (troncature optimale), avec au plus 300 termes.
  - Pour s irrationnel ou t ≤ 0, la queue est bornée par 2π²·e^(−δA)/(δA), où δ = 4 − s (t > 0) ou δ = 4 (t ≤ 0). La borne
    découle de I₀(y) ≤ e^y, |J₀| ≤ 1 et K₀(x) ≤ √(π/(2x))·e^(−x). Ces inégalités classiques sont citées de mémoire ; la
    dernière est contrôlée numériquement dans le `--self-test`. La borne doit être sous la barre de précision ; pour t ≤ 0 et
    A = 60, elle vaut environ 10⁻¹⁰⁵, soit plus de 40 ordres sous la barre de 10⁻⁶⁰.
- **Précision de travail** : 80 chiffres. Un I(t) n'est « précis » que si l'erreur estimée de la quadrature et l'erreur de queue
  (plus petit terme, ou borne) sont toutes deux < 10⁻⁶⁰ en relatif.
- **Précision de I(16)** : on la mesure par deux coupures, A = 100 et A = 120 ; l'écart relatif doit être < 10⁻⁶⁰. La partie
  [100, 120] est intégrée par quadrature, puis on ajoute la queue depuis 120.

**L(F, 2) par la série lissée de l'équation fonctionnelle.** Soit Λ(s) = (√N/(2π))^s Γ(s) L(F, s), avec F = Σ a_n q^n.
- Les a_n viennent des produits η, développés exactement en entiers jusqu'à n = 400.
- Λ(s) = Σ_n a_n [G_s(n, A) + ε·G_{3−s}(n, 1/A)], avec G_s(n, A) = (√N/(2πn))^s Γ(s, 2πnA/√N).
- Cette formule suit de φ(1/y) = ε y³ φ(y), où φ(y) = F(iy/√N) (involution de Fricke). Pour des coefficients réels, ε = ±1.
- **On fixe ε sans regarder la cible** : c'est le signe pour lequel Λ(2) ne dépend pas du paramètre de coupure (A = 1 contre
  A = 5/4, écart < 10⁻⁶⁰). L'autre signe doit s'en écarter de plus de 10⁻³.
- L(F, 2) = Λ(2)·(2π/√N)², avec N = 15 pour f et N = 12 pour g.

## Critères et verdicts (fixés d'avance)

- **« confirmé »** : résidu relatif < 10⁻⁴⁰, toutes les valeurs en jeu étant « précises ».
- **« non confirmé »** : résidu relatif ≥ 10⁻⁴⁰. Le résidu est rapporté. Ce verdict ne vaut que dans cette fenêtre (80 chiffres,
  méthodes ci-dessus).
- **« non évaluable (précision) »** : une valeur en jeu n'a pas passé la barre 10⁻⁶⁰. Pour H2, H3a et H3b, cela inclut l'écart
  des deux coupures de I(16).
- **Jamais « réfuté ».** Les identités sont des théorèmes publiés : un « non confirmé » désignerait d'abord une erreur du protocole
  (normalisation, convention de I(t), développement q), à rapporter telle quelle.
- **Contrôles mutés de cible** (après le tag, enregistrés ici) : H1 avec g à la place de f, et H2 avec f à la place de g. Chacun
  doit manquer de plus de 10⁻³ en relatif ; sinon tous les verdicts sont nuls.

## Contrôles du `--self-test` (avant le tag ; aucun ne compare une valeur cible à quoi que ce soit)

- **Positif, normalisation et signe** : I(0) = 7ζ(3) (Samart p. 1), à < 10⁻⁴⁰. PSLQ sur [I(0), ζ(3)] doit retrouver (1, −7), au
  signe près.
- **Muté** : la normalisation 2² au lieu de 2³ doit manquer 7ζ(3) de plus de 10⁻³. Cela montre que le test de résidu peut
  échouer.
- **Machinerie, borne de K₀** : √(2x/π)·eˣ·K₀(x) < 1 aux points x = 1/10, 1, 10, 60.
- **Machinerie L** :
  - indépendance en A de Λ(2) pour exactement un signe, pour f et pour g. Seul l'accord est rapporté, jamais une valeur de L
    comparée à une cible ;
  - multiplicativité a_{mn} = a_m a_n (m, n premiers entre eux, mn ≤ 400) pour les deux produits η.
- **Queue** :
  - à t = (31/8)², point non cible, la série asymptotique depuis A = 100 doit égaler la quadrature directe de [100, ∞[ à < 10⁻⁶⁰
    près. À ce point, la queue pèse environ 10⁻⁷ du total : le test est effectif ;
  - à t = 16, seul l'écart relatif entre les deux coupures est rapporté, jamais la valeur de I(16).
- **Négatif** : t = 2, absent des listes de valeurs singulières de Samart (p. 1 et §6). On ne prétend pas que X₂ n'est pas
  singulière. PSLQ sur [I(2), π/√15·L(f, 2), π/√12·L(g, 2), ζ(3)], coefficients ≤ 10⁶, tolérance 10⁻⁶⁰, ne doit trouver aucune
  relation. S'il en trouve une, c'est une anomalie, et les verdicts sont nuls.
- **Écarté et dit.** Le contrôle « f ↔ g dans H1 » demandé au départ exigerait de calculer I(1) avant le tag. Il est déplacé dans
  `--run` (contrôles mutés de cible, ci-dessus) et ne tourne pas dans le `--self-test`.

## État du `--self-test` avant le tag (2026-12-11)

`python3 k3_astro/te8/samart_banana.py --self-test` a rendu le code de sortie 0, avec 11 contrôles sur 11 au vert, en environ
4 min 40 s. Valeurs relevées dans la sortie :
- I(0) contre 7ζ(3) : écart nul à 80 chiffres. PSLQ rend (1, −7).
- Normalisation mutée 2² : écart relatif 0,5.
- Signe de Λ(2), écart en A : 3,2·10⁻⁸¹ (f) et 1,2·10⁻⁸¹ (g) pour ε = +1, contre 1,25 et 1,41 pour ε = −1.
- Queue à t = 961/64 : série contre quadrature, 4,7·10⁻⁸¹ ; arrêt au terme k = 202.
- t = 16 : écart des deux coupures nul à 80 chiffres ; arrêts aux termes k = 202 et 242.
- t = 2 : PSLQ ne trouve aucune relation.
- Borne de K₀ : rapports 0,68, 0,91, 0,988 et 0,998, tous < 1.

## Ce que ce module ne prouve pas

- Une concordance numérique (tier N) n'est pas une preuve, et producteur = vérificateur. Les identités sont prouvées par Samart
  (tier L) ; TE-8 en est une vérification indépendante par une autre représentation de I(t), rien de plus.
- Rien sur t = 64, 8, −8 (non évalués par Samart), ni sur aucun autre t.
- Aucune lecture physique : I(t) est une intégrale de Feynman en deux dimensions d'espace-temps (BKV, §2.1). Rien ici ne relie
  ces valeurs à une mesure.
- **Cloison étanche** (SELECTOR.md §3 de K3-DarkMatter, gelé) : aucun résultat de ce module ne peut servir à valider ou sauver le
  sélecteur. En particulier, le √−3 qui apparaît dans le lemme 1, éq. (7)–(9), de Samart, et la forme g de niveau 12, n'ont
  **aucun lien établi avec X₃** (T = A₂, D = −3). Ils ne doivent pas être lus comme tel.
- Rien sur la matière noire, ni sur X₃ ou X₄.

Generated-by: Claude Sonnet 5.5 (2026-12-11) | Verified-by: --self-test avant le tag | Reviewed-by: T0 N

## Amendement 1 (2026-12-11, après le premier `--run`, en aveugle)

**Ce qui s'est passé.** Le premier `--run`, lancé au tag `prereg/te8-samart-banana-2026-12-11` (commit `4101530`), s'est arrêté
avec le code de sortie **3** (erreur interne) :

```
--- controls written
--- I(1) written
--- I(4) written
--- I(-2) written
--- I(-32) written
INTERNAL ERROR: TypeError("'mpf' object is not subscriptable")
```

Le journal complet est `k3_astro/te8/run1_exit3.log`. L'erreur est à la ligne qui assemble I(16) avec la seconde coupure :
- `tail_series` rend un triplet, déjà dépaqueté dans le `--self-test` (`ser2, ser2_err, k2 = …`) ;
- `--run` indexait ensuite cette valeur comme un triplet (`aux["tail_120"][0]`).

Aucune hypothèse n'a été évaluée, et aucune valeur de L n'a été écrite.

**Aveugle.** Le certificat partiel du premier passage contient I(1), I(4), I(−2) et I(−32). Il est conservé sans avoir été lu,
sous le nom `k3_astro/certificates/K3_ASTRO_TE8_SAMART_BANANA_RUN1_EXIT3.json`. La correction ne dépend d'aucune valeur
calculée.

**Correction, deux lignes du script, rien d'autre :**
1. `aux["tail_120"][0]` devient `aux["tail_120"]`. C'est la même expression que celle du `--self-test`, qui calcule l'écart des
   deux coupures.
2. `PREREG_TAG` pointe vers le nouveau tag `prereg/te8-samart-banana-2026-12-11-amend1`, sans quoi la garde refuserait le script
   corrigé. Le tag d'origine est conservé.

Hypothèses, méthodes, seuils, contrôles et verdicts sont inchangés.

**Contrôle de reproductibilité ajouté, sans effet sur les verdicts.** Après le second passage, les quatre valeurs I(1), I(4),
I(−2) et I(−32) des deux passages seront comparées à 60 chiffres. Le calcul est déterministe : un écart serait rapporté comme une
anomalie de l'implémentation.
