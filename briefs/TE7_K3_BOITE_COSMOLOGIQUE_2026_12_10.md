# TE-7 — Le K3 là où il est déjà physique : la boîte cosmologique à une boucle (note de cadrage, 2026-12-10)

**Origine.** Choix du propriétaire, « 1 puis 7 » (2026-12-10). Il a retenu les expériences de pensée 1 et 7 parmi les sept
proposées le même jour. TE-1 est dans `briefs/TE1_T_SEUL_OBSERVABLES_2026_12_10.md`.

**Statut.** Note de cadrage. **Aucun calcul nouveau n'a été lancé pour l'écrire.** Elle relit trois sources :
- les certificats existants de la boîte à outils (`k3_astro/certificates/K3_ASTRO_COSMO_BOX*.json`) ;
- le source TeX d'arXiv:2610.38725 (McCune, Schwartz), dans le cache local
  `/mnt/disks/disk-socrateai-local-1/k3_lit_cache_2026-12-09/k3grav/src/2610.38725/x/`, lu seulement avec grep et sed ;
- la liste des points singuliers publiée par les auteurs (`anc/box_line/singular_points.json`). Cette liste a été lue et
  comparée à nos points, sans rien recalculer.

Toute expérience numérique ci-dessous attend un **pré-enregistrement sous un tag git que crée le propriétaire**.

**Légende.**
- **(E)** : calcul exact, ou certifié par arithmétique de boules, hors Lean (boîte à outils). Producteur = vérificateur.
- **(L)** : littérature, avec la ligne épinglée.
- **(C)** : conjecture ou lecture physique.
- **(Q)** : question ouverte.

---

## 0. Pourquoi cette expérience

Dans le modèle « matière noire », le lien entre K3 et physique est bloqué (F5b ; VISION §1.3). Ici, le K3 n'est pas une
hypothèse. **(L)** Ses périodes entrent dans l'intégrande de boucle (`main.tex:19`). Au-dessus du seuil, la discontinuité du coefficient
de la fonction d'onde à une boucle V₄ devient une intégrale sur ce K3 (`sec6_box.tex:61–63`). Le champ est un scalaire couplé
conformément, dans un fond FRW (de Sitter compris, `sec2_setup.tex:22`). Les impulsions externes forment un tétraèdre
régulier.

La question devient donc : que disent la structure du K3 (monodromie, réseau) et ses points spéciaux sur cette observable ?
Ce n'est pas un modèle de matière noire, et rien ici ne porte sur X₃, X₄ ni sur le sélecteur.

## 1. Le dictionnaire : point singulier → cinématique → type de monodromie

**Variables (L).**
- Σ = y₄₁ + y₁₂ est la somme de deux énergies d'arêtes (`appB_box.tex:167`).
- Au pôle d'énergie partielle du site 1, le moment de boucle vit sur la sphéroïde y₄₁ + y₁₂ = −X₁ (`sec6_box.tex:21`).
- Sur la droite X_v = 1+t, ce pôle se trouve en Σ = −(1+t). L'opérateur est pair en Σ et s'identifie par Σ → 1+t
  (`appB_box.tex:167`).

**Seuil (L).** Le seuil est y₄₁ + y₁₂ = P₁ (P₁ = 1 pour le tétraèdre de côté unité). La sphéroïde y dégénère en segment
(`appB_box.tex:24`), et la coupure de V₄ part de X₁ = −P₁ (`sec6_box.tex:21`).

| Point (variable Σ) | s = Σ² | Exposants locaux **(E)** | Monodromie **(E)** | Sens cinématique **(L)** | Lecture **(C)** ou question **(Q)** |
|---|---|---|---|---|---|
| Σ = +1 | s = 1 | 0,0,0,1,2 | unipotente maximale : N² ≠ 0, N³ = 0 | le seuil Σ = P₁, où la sphéroïde devient le segment et où part la coupure en X₁ = −P₁ | (C) le K3 dégénère au maximum (type III) exactement là où la géométrie du moment de boucle s'effondre en segment |
| Σ = −1 | s = 1 | 0,0,0,1,2 | même type | t = 0 sur la droite X_v = 1+t ; aucune sphéroïde réelle (une somme de distances ne vaut pas −1) | les deux points ne se rejoignent que dans la variable s. (C) Toute phrase du type « la cinématique physique tombe sur la dégénérescence de type III » repose sur ce recollement et doit le dire |
| Σ = 0 | s = 0 | 0,1,2,4,6 en Σ ; 0,½,1,2,3 en s | triviale en Σ ; réflexion en s | t = −1 : énergies externes nulles | aucune singularité du K3. **L'exposant ½ en s vient du changement de variable s = Σ², pas de la physique** |
| 3Σ² + 1 = 0 (Σ = ±i/√3) | s = −1/3 | 0,1,2,3,½ | réflexion | point complexe ; présent dans les listes de points singuliers des deux systèmes des auteurs (C4, dimension 28, et ψ₄, dimension 34) | (Q) le texte n'y étudie pas de branchement de V₄ : voir §2.2 |
| Σ⁴ − 4Σ² + 12 = 0 | s = 2 ± 2√2 i | 0,1,2,3,½ | réflexion | (L) les solutions s'y comportent en (Σ−Σ_c)^{1/2} (`appB_box.tex:188`) | accord déjà constaté (§1.1) |
| 26Σ⁴ − 41Σ² + 47 = 0 | racines de 26s² − 41s + 47 | 0,1,2,3,5 | points apparents (pas de monodromie) | présents eux aussi dans les listes C4 et ψ₄ des auteurs | (Q) figurer dans ces listes ne prouve pas que V₄ branche ; voir §2.2 |
| ∞ | ∞ | 1,2,3,5,7 en Σ | voir §1.1 | (L) « The solutions have no logarithms at infinite Σ » (`appB_box.tex:167`) | accord déjà constaté |

**Sources (E) :**
- `K3_ASTRO_COSMO_BOX_RIEMANN.json` (`riemann_scheme`) et `K3_ASTRO_COSMO_BOX_S_MODEL.json` (`riemann_scheme_s`). Les deux ont
  le verdict `ALL_EXPECTATIONS_MET`.
- `K3_ASTRO_COSMO_BOX.json`, champs `unipotent_1_norms_N_N2_N3` et `unipotent_-1_norms_N_N2_N3`.
  - Les normes de N et de N² sont non nulles.
  - Celle de N³ vaut environ 10⁻⁵⁶ à 10⁻⁵⁸, c'est-à-dire zéro aux rayons de boule près. C'est une lecture numérique certifiée, pas
    une preuve symbolique.
- Les champs `reflection_points` et `apparent_points` du même certificat redonnent numériquement les racines listées.

**Ce qui a été lu, pas recalculé.** Pour chaque ligne du tableau, j'ai cherché le point correspondant en t = Σ − 1 dans
`anc/box_line/singular_points.json`, avec une tolérance de 10⁻¹². Tous y sont : ±1, 0, ±i/√3, les racines de Σ⁴−4Σ²+12 et
celles de 26Σ⁴−41Σ²+47. Cette liste est celle des systèmes complets, pas celle de V₄ : être sur la liste ne veut pas dire que V₄
y branche.

### 1.1 Accords déjà constatés (ce ne sont pas des résultats nouveaux)

- **Racines de Σ⁴ − 4Σ² + 12.**
  - Notre exposant local ½ (E) correspond au comportement (Σ−Σ_c)^{1/2} des solutions décrit par les auteurs.
  - Les auteurs ajoutent qu'un résidu nul à l'ordre 2 produit un terme (Σ−Σ_c)^{5/2}. Ils l'observent dans la discontinuité de V₄
    « with a numerical exponent of 2.507 and with the predicted coefficient » (L, `appB_box.tex:188`).
- **Infini.** Les auteurs affirment l'absence de logarithme (L). Nos exposants à l'infini sont des entiers distincts, ce qui est
  compatible. Cela ne prouve pas à soi seul l'absence de logarithme, et je ne l'affirme pas.

## 2. Expériences proposées (rien n'est lancé)

### 2.1 TE-7a — Audit du dictionnaire (lecture seule, pas de tag nécessaire)

Il s'agit de faire relire le tableau du §1 par un second lecteur. Points à confirmer :
- que le seuil Σ = +1 de la normalisation des auteurs (P₁ = 1) est bien notre point unipotent maximal ;
- que, dans chaque ligne, la famille de K3 est celle de 𝓛₅ et non un autre bloc des systèmes de rang 28 ou 34.

Livrable : le tableau contresigné. Coût : faible.

### 2.2 TE-7b — Où V₄ branche-t-il vraiment ? (numérique, à pré-enregistrer)

**Faits.**
- (E) La monodromie du K3 contient des réflexions en deux paires de points : les racines de Σ⁴ − 4Σ² + 12 et celles de
  3Σ² + 1.
- (L) Le texte ne vérifie un branchement de la discontinuité de V₄ qu'à la première paire (`appB_box.tex:188`).
- Les deux paires figurent dans les listes des auteurs, ainsi que les points apparents de 𝓛₅.

**Prédictions à geler avant tout calcul.**
- **P1.** En Σ = ±i/√3, deux issues sont possibles : la discontinuité de V₄ y branche avec un exposant dans ½ + ℤ, ou le
  coefficient de ce terme est nul. La réflexion du K3 ne tranche pas entre les deux.
  - Verdicts : « branchement observé (exposant e) », « pas de branchement (coefficient nul) », « indécidable à la précision
    fixée ».
- **P2.** Aux racines de 26Σ⁴ − 41Σ² + 47, qui sont des points apparents de 𝓛₅, la partie K3 de V₄ ne branche pas.
  - Si V₄ y branche quand même, le branchement vient d'un autre bloc du système de rang 34. Ce serait un énoncé sur la
    décomposition du système, pas sur le K3.

**Méthode (à fixer dans le pré-enregistrement).** Deux voies possibles, plus une sans calcul :
- Transport numérique avec le système exact publié (`anc/box_line/system_psi4_34.json`), puis lecture des exposants locaux de la
  ligne observable autour de chaque point. Exécuter l'évaluateur des auteurs revient à exécuter du code tiers : il faut le lire
  d'abord, puis le lancer dans un répertoire isolé.
- Réimplémentation indépendante avec `ore_algebra`.
- Voie sans calcul : poser la question aux auteurs. Elle peut être ajoutée, en option, à la note McCune–Schwartz, qui n'est pas
  envoyée.
- Contrôle croisé par les règles de coupure cosmologiques.
  - (L) Melville–Pajer, arXiv:2103.09832, résumé : « These rules fix the discontinuity of an n-loop diagram in terms of
    lower-loop diagrams and the discontinuity of tree-level diagrams in terms of tree-level diagrams with fewer external
    fields ».
  - Leur « Disc » ne prolonge analytiquement que les énergies externes. À une boucle, « the whole loop must be highlighted »
    (p. 21).
  - Le théorème optique cosmologique de Goodhew–Jazayeri–Pajer (arXiv:2009.02898, éq. (2.66)) est, sous forme explicite, un
    énoncé à l'arbre. Il ne s'applique donc pas directement ici.
  - (Q) La discontinuité prédite par ces règles est-elle compatible avec le saut de rang 1 que donnent nos réflexions ?
  - Ces citations ont été vérifiées le 2026-12-10, dans les textes sources, par un seul agent.

### 2.3 TE-7c — La constante Ω est-elle une période de K3 ? (numérique, à pré-enregistrer)

**(L)** Aux grandes énergies de site X, le terme dominant de la boîte (avec une patte par site) est Ω X⁻⁴, avec
Ω = 21.4444295139357745195031667653426556, 36 chiffres imprimés (`appB_box.tex:232`).

**(L)** Formule de réduction, éq. `eq:Omegahyp`, aux alentours de `appB_box.tex:296–300` :

> Ω = (2π³/√3) [₂F₁(1/8, 3/8; 1; 1/9)]² − 4π S₀(1/4, 1/16)

- S_j(a, b) est la série double de l'éq. `eq:Sseries`.
- Le même passage donne Ω̃ = ¾ Ω − 4E. La quantité E est définie dans l'article et n'est pas reprise ici.

**Hypothèses (C), à tester et non affirmées.**
- **H-Ω1.** Le premier terme est le carré d'une période hypergéométrique de poids 1. C'est donc peut-être une période d'un K3 de
  rang de Picard ≥ 19 au point 1/9. Si 1/9 est un point CM de la courbe modulaire correspondante, ce terme se réduit à des valeurs
  de Γ, de type Chowla–Selberg. La transformation utile (Clausen ou quadratique) est à vérifier sur une source épinglée avant
  d'être citée.
- **H-Ω2.** S₀(1/4, 1/16) est une période de la famille de 𝓛₅ en un Σ particulier.
- **Rien ici n'affirme que Ω appartient à la famille de 𝓛₅.**

**Protocole proposé (à geler avant de lancer).**
1. **Contrôle positif.** Recalculer Ω à au moins 200 chiffres à partir de la formule ci-dessus (mpmath). Il doit retrouver les 36
   chiffres imprimés, sinon on s'arrête.
2. **Test CM pour H-Ω1.**
   - Lancer PSLQ sur log ₂F₁(1/8, 3/8; 1; 1/9) contre une base déclarée d'avance : log π, log 2, log 3, et les log Γ(k/N) pour
     un N fixé à l'avance (par exemple 24).
   - Fixer une borne de hauteur H fixée à l'avance.
   - Contrôle négatif : la même recherche à un argument choisi d'avance comme non spécial doit ne rien trouver.
3. **Test pour H-Ω2.** Lancer PSLQ sur S₀(1/4, 1/16) contre des valeurs de périodes de 𝓛₅, calculées par la boîte à outils en
   des points Σ choisis d'avance.
4. **Verdicts.**
   - « Identifié » : une relation est trouvée, et elle tient sur au moins 100 chiffres de plus que ceux utilisés pour l'ajuster.
   - « Non identifié » : aucune relation sous la hauteur H.
   - **Jamais « réfuté ».**

**Enjeu (C).** Si H-Ω1 tient, le coefficient dominant à haute énergie d'un corrélateur cosmologique à une boucle aurait une
forme close par une période CM. Ce serait un énoncé arithmétique sur une observable cosmologique. Il ne dirait toujours rien sur
la matière noire.

### 2.4 TE-7d — Masse générique : la monodromie conforme comme squelette (spéculatif, (C), pas de protocole)

**(L)** Pour une masse générique, les lieux singuliers de l'intégrande sont les mêmes, mais l'intégrande n'est plus rationnel et
les méthodes ne s'appliquent pas directement (`sec7_discussion.tex:16`).

**(C)** Les exposants locaux deviendraient alors dépendants de la masse et la monodromie cesserait d'être entière. Le réseau du
K3 conforme serait la limite d'un système local tordu. Les oscillations de type « collisionneur cosmologique » correspondraient à
des exposants complexes.

Aucune source n'a été vérifiée pour ce paragraphe, et aucun calcul n'est proposé. Il est noté pour ne pas être perdu.

### 2.5 TE-7e — Points spéciaux de la cinématique (bloqué)

Si le réseau transcendant T du K3 était connu, on chercherait les points de la droite en Σ où le rang de Picard monte à 20. En ces
cinématiques spéciales, les périodes de la boîte se réduiraient à des valeurs CM.

T n'est pas connu. Il reste cinq candidats, sous les hypothèses H1/H2 (tier X, `k3_astro/toolbox/literature/T-for-box.md`). Les
auteurs annoncent « a fuller treatment » dans un article séparé (`sec6_box.tex:123`). Cette expérience est bloquée tant que T
n'est pas résolu.

## 3. Ordre proposé

1. **TE-7a** : aucun calcul ; seulement une relecture.
2. **TE-7c** : le calcul le plus simple, un verdict net, et nos outils suffisent. Il demande un tag de pré-enregistrement.
3. **TE-7b** : il faut le système des auteurs ou leur réponse. Il demande aussi un tag.
4. **TE-7d** et **TE-7e** : en attente.

## Ce que ce module ne prouve pas

- **Aucun calcul nouveau.** Les certificats lus ont été produits et vérifiés par le même auteur (producteur = vérificateur),
  sans relecture externe. Dans la boîte à outils, le caractère unipotent maximal en Σ = ±1 est une lecture numérique certifiée,
  pas une preuve symbolique.
- **Les lectures (C) ne sont pas des résultats.** Qu'il y ait dégénérescence maximale au seuil est un énoncé sur la famille de
  périodes. Sa conséquence physique (la structure logarithmique de la discontinuité de V₄) n'est pas vérifiée ici.
- **Les énoncés de l'article sont de tier L.** Ils sont lus dans le source TeX en cache et ne sont pas reproduits.
- **Le reste du programme n'est pas touché.** Rien ici ne porte sur la matière noire, sur X₃/X₄ ou sur le sélecteur. Aucune
  affirmation ne change de tier.

Generated-by: Claude Sonnet 5.5 (2026-12-10) | Verified-by: lecture des certificats et du source TeX épinglés, sans recalcul | Reviewed-by: T0 N
