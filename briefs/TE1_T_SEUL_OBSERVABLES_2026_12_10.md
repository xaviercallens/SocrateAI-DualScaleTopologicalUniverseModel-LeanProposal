# TE-1 — Deux univers qui ne diffèrent que par T : quelle grandeur 4D les distingue ? (note de cadrage, 2026-12-10)

**Origine.** Le propriétaire a choisi « 1 puis 7 » le 2026-12-10, parmi les sept expériences de pensée proposées le même jour.
TE-7 est dans `briefs/TE7_K3_BOITE_COSMOLOGIQUE_2026_12_10.md`.

**Statut.** Note de cadrage. **Elle propose, elle ne tranche pas.**
- Aucun calcul n'a été lancé.
- Aucune valeur sur X₃ ou X₄ n'est présentée comme un résultat, conformément à la règle de `SELECTOR.md` §3 (le critère d'échec
  est fixé « before any computation that could inform it ») et à la règle cooper_s10 (aucune conclusion sur X₃/X₄).

**Destinataire.** Le critère d'échec encore `TBD-AT-FREEZE` de `SELECTOR.md` §3 (dépôt K3-DarkMatter). Cette note vit dans
DualScale et ne modifie pas `SELECTOR.md` : c'est à T0 de décider s'il l'y reporte.

**Légende.**
- **(K)** : prouvé par le noyau Lean.
- **(E)** : calcul exact hors Lean, avec certificat.
- **(L)** : littérature, avec emplacement épinglé ; les citations ont été vérifiées dans le texte source le 2026-12-10.
- **(C)** : conjecture ou lecture physique.
- **(Q)** : question ouverte.

---

## 0. La question

On prend deux compactifications identiques en tout point, sauf le réseau transcendant du K3 :
- X₃ : T = A₂ = [[2,1],[1,2]], D = −3 ;
- X₄ : T = ⟨2⟩⊕⟨2⟩ = [[2,0],[0,2]], D = −4.

(L) Ce sont les deux « most algebraic K3 surfaces » de Vinberg (Math. Ann. 265 (1983)). La source vérifiée est le papier qui
le cite, Shimada–Veniani, arXiv:1902.00229, §1 p. 1 et Table 3.1 p. 12. L'article de Vinberg lui-même n'a pas été ouvert.

**Quelle grandeur mesurable en 4D change entre les deux ?** Si aucune ne change dans aucun cadre explicite, le choix du K3 est
physiquement invisible. C'est la question qui peut faire tomber le volet physique du programme, d'où son rang.

## 1. Règles du jeu, fixées avant de regarder

Une grandeur candidate doit respecter cinq règles.

- **R1 — Cadre explicite.** Une compactification nommée (type de corde, dimension, supersymétrie), un repère de dualité nommé et
  une source épinglée.
- **R2 — Pas de circularité.** Ce n'est ni le sélecteur lui-même (|disc T|), ni une fonction monotone de celui-ci. C6 le dit
  déjà : l'accord entre le sélecteur attracteur et SEL-D est forcé, ce n'est pas une corroboration (`SELECTOR.md` §1).
- **R3 — Indépendance du repère.** Sinon, le repère est gelé avant le calcul. WP-KK7 a montré que la surface auto-duale dépend
  du repère : ⟨2⟩⊕⟨2⟩ dans le repère E8² contre ⟨4⟩⊕⟨4⟩ dans le repère orientifold (K3-DarkMatter,
  `briefs/WP_KK7_ORIENTIFOLD_FRAME_2026_11_29.md`).
- **R4 — Aveugle ou déclarée.** Si la valeur sur X₃ ou X₄ est déjà connue de l'auteur, la grandeur peut servir à mesurer la
  sensibilité (étape 1, §3), mais pas de critère aveugle (étape 2). Ce qui est déjà connu doit être déclaré.
- **R5 — Physique.** Un spectre, un groupe de jauge, un couplage ou une règle de sélection. Un invariant de réseau rebaptisé ne
  compte pas.

## 2. Un écart conceptuel à traiter d'abord

**L'attracteur fixe la géométrie à l'horizon d'un trou noir, pas celle du vide.**

(L) Chez Moore (arXiv:hep-th/9807087, §4.2 p. 30), les charges (p, q) d'un trou noir BPS de IIB sur K3×T² imposent
NS(S) = ⟨p,q⟩^⊥, de rang 20 : « (4.4a) implies that the K3 surface has NS(S) = ⟨p,q⟩^⊥ ⊂ H²(K3;Z). The lattice has rank
ρ(S) = 20 ». Si ⟨p,q⟩ est primitif, T = 2Q_{p,q} (Cor. 4.4.1, éq. (4.27), p. 34). Le cas non primitif est dit « more
complicated ».

Que ces valeurs de modules soient celles de l'**horizon**, et non celles de l'infini, est la lecture standard du mécanisme
attracteur. **Elle n'est pas épinglée dans cette note.**

Une phrase comme « l'univers compactifié sur X₃ » demande donc un **mécanisme de vide** qui place le vide au point attracteur. Le
pont naturel, à épingler précisément, est celui des vides de flux de M-théorie sur K3×K3 d'Aspinwall–Kallosh
(arXiv:hep-th/0506014). Le recensement KK1 l'utilise déjà. Son modèle de Kummer attractif est épinglé en §2.3, pp. 10–12, dans
`briefs/WP_KK2_KUMMER_PRODUCT_DECOMPOSITIONS_2026_11_29.md`. L'énoncé général « vide supersymétrique avec flux ⇒ K3 attractifs »
reste **à épingler**.

**Conséquence pour la suite.** Chaque candidat du §3 doit préciser si X est le K3 d'un horizon ou celui d'un vide.

## 3. Les candidats

| # | Cadre | Grandeur | R1 | R2 | R3 | R4 | R5 | Sources |
|---|---|---|---|---|---|---|---|---|
| a | Corde sur T², point de Narain sans lignes de Wilson dont le plan positif a pour réseau T (dictionnaire de WP-KK3 et WP-KK4) | groupe de jauge renforcé et masses des états chargés au point de Narain | oui, si le type de corde est fixé | oui : un système de racines n'est pas une fonction monotone de \|D\| | **à risque** : le repère doit être gelé (KK7) | **non aveugle** : les groupes aux points symétriques sont connus dans la littérature, et tr H est déjà certifié (§3.1) | oui | (L) Giveon–Porrati–Rabinovici, arXiv:hep-th/9401139, §2.4.2, éqs. (2.4.55) et (2.4.63)–(2.4.65), pp. 30–32 : groupes renforcés aux deux points symétriques de Γ^{2,2} |
| b | Trous noirs BPS N = 4, IIB sur K3×T² | entropie | oui | **non : exclu** | oui | — | oui | (L) Sen, arXiv:0708.1270, éq. (3.1.23) p. 39 : S_BH = π√(Q²P² − (Q·P)²) ; Moore, éqs. (3.4)–(3.5) p. 24 : D(γ) = −4 det Q_{p,q} = (p·q)² − p²q² |
| b′ | même cadre | nombres de micro-états aux plus petites charges | oui | **à discuter** : non monotone, mais fixé par les charges, donc par T lui-même | oui | connu en principe | oui | non épinglé |
| c | Symétries discrètes | groupe des isométries de Hodge de T | oui | oui | oui : T est intrinsèque | calculable exactement | **conditionnel** | Vinberg via Shimada–Veniani pour l'identité de X₃ et X₄ ; groupes d'automorphismes **non cités** |
| d | Hétérotique N = 2 sur K3×T², corrections de seuil à une boucle | Δ(T, U) aux modules du T² | oui | oui | **à risque** : quel T² ? | non aveugle si les points sont connus | oui | **partiellement vérifié** : Kaplunovsky–Louis, arXiv:hep-th/9502077, éq. (3.19) ; Harvey–Moore, arXiv:hep-th/9510182, App. A, éqs. (A.30)–(A.32). Normalisation incertaine (facteur 2). L'original DKL (Nucl. Phys. B355 (1991)) n'a pas été ouvert |
| e | Vides de flux de M-théorie sur K3×K3 | données de flux, tadpole, spectre résiduel des lignes où T₁ ou T₂ ∈ {A₂, ⟨2⟩²} | oui | oui | à préciser | **non aveugle** : le recensement KK1 contient déjà ces lignes | oui | (L) Aspinwall–Kallosh, arXiv:hep-th/0506014, éq. (2) : n_M2 + ½G² = 24 (épinglé dans WP-KK1) |

### 3.1 Commentaires par candidat

**(a) Spectre au point de Narain.**
- **Ce que dit la source (L).** GPR donnent les groupes renforcés aux points (τ, ρ) = (i, i) et (e^{iπ/3}, e^{iπ/3}) de Γ^{2,2}.
  - Leur convention (éq. (2.4.55)) : τ est la structure complexe (U) et ρ le module de Kähler (T).
  - Ces groupes sont des produits gauche × droite de corde fermée.
  - Pour l'hétérotique sans lignes de Wilson, arXiv:1805.11128, p. 13, donne des groupes à gauche seulement, sans valeurs de
    (T, U).
- **Ce qui reste à faire avant de relier ces deux points à T(X₃) et T(X₄).**
  - Vérifier que la convention (τ, ρ) de WP-KK3/KK4 est celle de GPR.
  - Fixer le type de corde et le repère.

  Cette note ne fait pas ce lien.
- **Valeurs déjà certifiées (E), déclarées au titre de R4.** WP-KK3 enregistre tr H = 4 pour (1,0,1) et tr H = 16/3 pour
  A₂ = (1,1,1). Les deux valeurs y sont posées côte à côte, sans comparaison, et je n'en fais pas non plus ici.
- **Conséquence.** tr H ne peut pas servir de critère aveugle. Son contenu physique, si l'on veut lui en donner un, est celui
  d'un résumé du spectre des états d'impulsion et d'enroulement, et ce spectre dépend du repère.

**(b) Entropie.** Avec T = 2Q_{p,q} (Moore), det T = p²q² − (p·q)² = −D. L'entropie S = π√(−D) est donc une fonction monotone de
|disc T|. C'est le sélecteur lui-même : **exclu par R2**.

**(b′) Nombres de micro-états.** Ce sont des entiers qui dépendent de (Q², P², Q·P), donc de T lui-même. Ils ne sont pas
monotones en |D|, mais ils restent attachés à un trou noir, pas à un vide (§2). Candidat faible, et non épinglé.

**(c) Symétries discrètes.**
- **Ce qui est calculable exactement (E).** Le groupe des isométries de Hodge de T.
- **Conditions pour qu'il devienne une symétrie 4D.**
  1. Il se relève en automorphismes de X, avec une action compatible sur NS (Torelli, Nikulin).
  2. Il préserve les données de Kähler et le champ B choisis.

  Aucune des deux n'est vérifiée ici, et l'ordre de ces groupes n'est pas écrit comme un résultat.
- **Intérêt de ce candidat.** Il est intrinsèque (R3), non circulaire (R2), et donnerait des règles de sélection (R5).

**(d) Corrections de seuil.**
- **Ce qui est vérifié (L, partiellement).** La structure −log(T₂U₂|η(T)η(U)|⁴) + constante est attestée dans les deux sources
  citées, avec une normalisation incertaine.
- **Question de cadre.** Il faut dire quel T² porte les modules, et comment il est relié au K3 attracteur. Moore écrit la variété
  attracteur comme S_{2Q} × E_τ (Cor. 4.4.1).

**(e) Vides de flux.** C'est le seul candidat qui parle d'un **vide** (§2). Les valeurs du recensement sont connues, donc non
aveugles.

## 4. Verdicts proposés pour l'étape 1 (sensibilité), à geler par T0

On gèle d'avance la liste des candidats retenus, chacun avec son cadre et son repère. Trois verdicts sont alors possibles :

- **« Visible ».** Au moins un candidat qui respecte R1, R2, R3 et R5, avec une source épinglée, prend des valeurs différentes
  sur X₃ et X₄ dans le même cadre et le même repère.
- **« Invisible ».** Chaque candidat retenu coïncide sur X₃ et X₄, ou tombe sous R2 (circularité), ou sous R3 (artefact de
  repère).
- **« Indécidable ».** Une source manque, ou le repère ne peut pas être fixé.

**Étape 2 (sélection).** Elle compare la valeur de X₃ à une cible venue de l'extérieur : des données, ou une condition de
cohérence. Elle reste **bloquée** (F5b : aucune observable exacte). Cette note ne la propose pas.

**Point signalé à T0, sans décision.** Un verdict « invisible » toucherait **tout** sélecteur de K3, y compris le repli de Fricke
de `SELECTOR.md` §3. Il ne devrait donc pas déclencher ce repli mécaniquement. Ce serait un constat au niveau du programme
(VISION §1.3), pas un échec du seul bras attracteur.

## 5. Suite proposée (rien n'est lancé)

1. **T0 choisit** les candidats à geler. Ma recommandation : (c) et (e), puis (a) une fois son repère gelé. (b) est exclu, (b′)
   et (d) sont faibles.
2. **Pour chaque candidat retenu**, préciser : cadre, repère, horizon ou vide, source épinglée, ce qui est déjà connu (R4).
3. **Geler sous un tag** créé par le propriétaire, puis seulement calculer. Les calculs sont tous exacts et petits :
   - isométries de Hodge, et conditions de relèvement d'après la littérature ;
   - systèmes de racines aux points de Narain du repère gelé ;
   - lecture des lignes concernées du recensement KK1.
4. **Épinglages manquants** : l'énoncé « horizon et non infini » du mécanisme attracteur ; l'énoncé général d'Aspinwall–Kallosh
   sur les K3 attractifs ; la normalisation de Δ dans DKL.

## Ce que ce module ne prouve pas

- **Il ne calcule rien** et ne compare aucune valeur entre X₃ et X₄. Les valeurs de tr H sont citées depuis les certificats de
  WP-KK3, côte à côte, sans comparaison.
- **Il ne dit pas que T est visible ni qu'il est invisible.** Il dit comment le décider.
- **Il n'attache aucune observable à X₃ ni à X₄.** Le point 4 du registre tient, F5b tient, et aucune affirmation ne change de
  tier.
- **Les citations (L) ont été vérifiées par un seul agent**, dans les textes sources servis le 2026-12-10. Trois points sont ses
  inférences, pas des citations :
  - le passage de l'aire à S = A/4 chez Moore ;
  - l'équivalence e^{iπ/3} ~ e^{2πi/3} chez GPR ;
  - la réduction de Harvey–Moore à la forme de DKL.
- **Il ne modifie pas `SELECTOR.md`.**

## Addendum 2026-12-10 — choix du propriétaire

À la liste de décisions du 2026-12-10, qui recommandait les candidats (c) et (e), le propriétaire a répondu « Va y ». Ces deux
candidats sont donc **retenus** pour l'étape 1 :
- **(c)** isométries de Hodge de T, avec les deux conditions de relèvement du §3.1 ;
- **(e)** vides de flux de M-théorie sur K3×K3.

**Rien n'a été calculé**, pour deux raisons :
- la règle cooper_s10 interdit toute conclusion sur X₃/X₄ ;
- le critère d'échec de `SELECTOR.md` §3 n'est ni rempli ni gelé.

**Étape suivante, qui demande une décision séparée.** Reporter ce choix dans `SELECTOR.md` §3 (par une PR sur K3-DarkMatter),
puis le faire geler sous tag par T0. Avant ce gel, il faut encore fixer, pour chaque candidat : le cadre, le repère, le statut
« horizon ou vide » et ce qui est déjà connu (R4).

## Correction datée 2026-12-10 (soir) — le critère de `SELECTOR.md` §3 est déjà écrit et gelé

**L'erreur.** Cette note, y compris son addendum, disait que le critère d'échec de `SELECTOR.md` §3 était « `TBD-AT-FREEZE` »,
puis « ni rempli ni gelé ». **C'est faux.** J'avais lu la version de `main` de K3-DarkMatter, qui n'est pas à jour.

**L'état réel.** Il se trouve sur la branche de la PR #107 de K3-DarkMatter (ouverte, non fusionnée), au commit `78e8c7e`.
- T0 a collé verbatim son « Critère d'échec pré-enregistré du sélecteur attracteur » le 2026-12-09.
- T0 l'a gelé le même jour sous le tag annoté `selector-freeze-2026-12-09`.

Le texte n'est donc pas modifié ici. Le choix du propriétaire, les candidats (c) et (e), se range ainsi dans le critère gelé :

- **(c), isométries de Hodge et automorphismes → Niveau 1 de T0, condition 1** (« séparation structurale » : groupe
  d'automorphismes, fibration, monodromie, arithmétique de T(X)).
  - Le texte gelé note qu'aucune propriété de ce niveau n'est calculée dans le protocole et qu'aucun checker n'existe ; le niveau
    se lit donc « inconclusive » tant qu'il n'y en a pas.
  - (c) est un candidat naturel pour ce checker. L'écrire et le lancer produirait un verdict sur X₃ contre X₄, ce qui demande un
    feu vert explicite du propriétaire. **Rien n'est lancé.**
- **(e), vides de flux sur K3×K3 → Niveau 2 de T0** (les quatre questions du journal v3 §4.3). C'est déclaré d'avance, en
  reprenant les notes de session du texte gelé : la quantité K3×K3 la plus proche déjà lue, l'algèbre de jauge des 7-branes,
  passe les questions 1 et 4 et échoue aux questions 2 et 3 (variation non triviale, juge externe). (e) devra passer les quatre
  questions pour compter.
- **Clause d'étanchéité du texte gelé.** Aucun résultat du volet `k3_astro/` ne peut valider ni sauver le sélecteur, en
  particulier ni TE-7 ni le résultat TE-7c sur Ω. Les candidats (c) et (e) reposent sur la littérature des cordes et des
  surfaces K3, pas sur `k3_astro/`.

Generated-by: Claude Sonnet 5.5 (2026-12-10), citations (L) vérifiées par un agent dans les sources | Verified-by: relecture des certificats et des emplacements cités | Reviewed-by: T0 N
