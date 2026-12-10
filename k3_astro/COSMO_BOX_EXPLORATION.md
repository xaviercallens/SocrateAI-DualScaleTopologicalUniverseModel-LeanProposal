# Cible n°6 de la revue : la boîte cosmologique 𝓛₅ (McCune–Schwartz), exploration (10 décembre 2026)

> **EXPLORATOIRE (tier X).** Contrairement aux cibles 2 à 5, rien n'a été pré-enregistré, et la source n'imprime **aucun réseau** :
> elle donne seulement « rang 5 ». Le réseau obtenu ci-dessous est une **trouvaille à confirmer**, pas une confirmation.

**Source, épinglée.** McCune et Schwartz, arXiv:2610.38725, annexe B :
- l'opérateur 𝓛₅ = Σ qᵢ(Σ) dⁱ/dΣⁱ, éq. (eq:L5), `appB_box.tex` l. 172–183, en la variable Σ = y₄₁ + y₁₂, pour des impulsions en
  tétraèdre régulier ;
- la relation quadratique Π₁Π₂ + Π₃Π₄ + Π₅² = 0, éq. (eq:quadrel), l. 184–186.

Le texte est relu dans le cache de la revue (hors dépôt).

## Ce qui est vérifié exactement

Script : `check_k3_astro_cosmo_box.py`, SymPy et `Fraction`, exit 0. Certificat : `K3_ASTRO_COSMO_BOX_RIEMANN.json`, identique
sur deux exécutions.

| Contrôle | Résultat |
|---|---|
| Fuchsien partout (0, ±1, 10 racines simples, ∞) | oui |
| Parité | L(−Σ) = −L(Σ) : l'opérateur est un tiré en arrière par Σ ↦ Σ² |
| Exposants en 0 | {0, 1, 2, 4, 6}, point de ramification du tiré en arrière |
| Exposants en ±1 | {0, 0, 0, 1, 2} : MUM de type K3 |
| Exposants aux 6 racines de (3Σ²+1)(Σ⁴−4Σ²+12) | {0, 1, 2, 3, ½}, type réflexion ; cohérent avec le comportement (Σ−Σc)^{1/2} décrit par le texte, l. 188 |
| Exposants aux 4 racines de 26Σ⁴−41Σ²+47 | {0, 1, 2, 3, 5}, singularités apparentes |
| Exposants en ∞ (en 1/Σ) | {1, 2, 3, 5, 7} |
| Relation de Fuchs | somme des exposants = 120 = C(5,2)·(14 − 2) |
| Relation quadratique (eq:quadrel) | exactement **une** relation linéaire entre les 15 produits d'une base de solutions en Σ = ½, de rang 5 : **PASS(70)**. Sym²(𝓛₅) est donc bien d'ordre 14 jusqu'à cet ordre |
| Contrôle négatif q₀ → q₀ + Σ⁵ | mêmes exposants aux points de réflexion, mais **aucune** relation quadratique (ordre 40) |

## Exploration : monodromie certifiée et réseau candidat

Script : `independent/cosmo_box_monodromy.sage`, exit 0. Certificat : `K3_ASTRO_COSMO_BOX.json`, identique sur deux exécutions.

**Monodromie.** ore_algebra calcule une boucle par point singulier, depuis le point de base Σ = ½. Le rayon de boule maximal est
1,1·10⁻⁴³.
- **0 et points apparents.** Les boucles autour de Σ = 0 et des 4 points apparents sont l'identité.
- **±1.** Les boucles autour de ±1 vérifient (M−1)³ = 0 ≠ (M−1)².
- **Réflexions.** Les 6 autres boucles sont des réflexions : involutions de trace 3.

**Forme invariante, par une voie indépendante.** La forme exacte Q tirée de la relation quadratique sur les séries est invariante
par les 9 matrices certifiées (résidu relatif 2,3·10⁻⁵²). La relation (eq:quadrel) est donc retrouvée par deux voies : les séries
et la monodromie.

**Base d'orbite.** On part du vecteur f, qui engendre l'image de (M₁ − 1)² au point MUM Σ = 1, puis on prend ses images par les mots
−1, r0, r1, r2. Dans cette base :
- les 8 générateurs sont reconnus rationnels dans les boules, avec un dénominateur maximal de 2 ;
- les réflexions et la nilpotence sont exactes ;
- la forme est exacte et préservée.

**Réseau d'orbite du vecteur MUM (Z-clôture).**
- Rang 5, **pair**, signature (3, 2), soit (2, 3) au signe près.
- **det 128**, invariants de Smith [1, 1, 4, 4, 8], symbole 2-adique 1²:[4² 8¹]₁.
- **Il a le genre de U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩**, soit **U ⊕ ⟨−4⟩ ⊕ ⟨−4⟩ ⊕ ⟨8⟩** dans la convention K3 de signature (2, 3).

**Contrôles.**
- **Mauvaise première hypothèse, réfutée.** J'avais d'abord supposé U ⊕ U(4) ⊕ ⟨8⟩ : même déterminant, même signature, mêmes
  invariants de Smith, mais pas le même genre. Ce test reste dans le script comme contrôle négatif.
- **Second contrôle négatif.** U ⊕ U ⊕ ⟨128⟩ n'a pas le même genre.
- **Recoupement.** Le réseau d'orbite du second point MUM, Σ = −1, a le même genre.

## Suite (10 décembre 2026) : modèle en s = Σ², isométrie explicite, orbite complète

> Toujours **EXPLORATOIRE (tier X)**. Trois étapes, chacune avec contrôle négatif et certificat identique sur deux exécutions.

### (a) Le modèle en s = Σ²

Script : `check_k3_astro_cosmo_box_s_model.py`, SymPy exact, exit 0. Certificat : `K3_ASTRO_COSMO_BOX_S_MODEL.json`.

**Descente de l'opérateur.**
- On a Σ·𝓛₅ = 2s³·𝓛ₛ, où 𝓛ₛ = Σ Pⱼ(s) dʲ/dsʲ est à coefficients polynomiaux en s.
- **Vérification indépendante**, par une autre voie que la règle de chaîne : Σ·𝓛₅[Σ^{2k}] = 𝓛ₛ[s^k] en s = Σ², identiquement en
  Σ et en k symbolique.

**Schéma de Riemann de 𝓛ₛ** (8 points singuliers au lieu de 14) :

| Point | Exposants | Type |
|---|---|---|
| s = 0 | {0, ½, 1, 2, 3} | moitiés de {0,1,2,4,6} ; réflexion |
| s = 1 | {0, 0, 0, 1, 2} | MUM de type K3 ; Σ = ±1 s'y envoient tous deux |
| s = −1/3 et les 2 racines de s²−4s+12 | {0, 1, 2, 3, ½} | réflexion |
| 2 racines de 26s²−41s+47 | {0, 1, 2, 3, 5} | apparents |
| ∞ | {½, 1, 3/2, 5/2, 7/2} | — |

- **Relation de Fuchs :** la somme des exposants vaut 60 = C(5,2)·(8 − 2).
- **Relation quadratique :** elle survit à la descente : une seule relation, de rang 5, en s = ¼, PASS(60).
- **Contrôle négatif :** avec P₀ → P₀ + s⁴, il n'y a plus de relation quadratique (ordre 40).

**Monodromie certifiée.** Script : `independent/cosmo_box_s_monodromy.sage`, point de base s = ¼, exit 0. Certificat :
`K3_ASTRO_COSMO_BOX_S_MONODROMY.json`.
- Le rayon de boule maximal est 1,2·10⁻⁴².
- Les boucles autour des 2 points apparents sont l'identité.
- Les boucles autour de 0, −1/3 et des racines de s²−4s+12 sont des réflexions exactes, et la boucle autour de 1 est
  maximalement unipotente exacte.
- Dans la base d'orbite issue du vecteur MUM en s = 1, **tous les générateurs sont entiers** (dénominateur maximal 1).
- La forme invariante est unique à l'échelle près, calculée exactement comme solution commune de Aᵀ B A = B sur ℚ.
- **Contrôle négatif :** avec P₀ → P₀ + s⁴, la reconnaissance échoue sur 44 coefficients sur 125.

**Revêtement double : le groupe change, pas le réseau.**
- **Le groupe de Σ reconstruit en s.** G_Σ' est l'image des lacets d'enroulement pair autour de {0, ∞} (générateurs de
  Reidemeister–Schreier : les lacets autour de 1, −1/3 et des racines de s²−4s+12, et leurs conjugués par la réflexion R₀ en
  s = 0).
- **Même réseau dans les deux modèles.** Le réseau d'orbite du vecteur MUM sous G_Σ' a le genre du réseau d'orbite du modèle en Σ
  (det 128). Sous le groupe complet G_s, le réseau d'orbite est **le même** : indice 1.
- **[G_s : G_Σ'] = 2 exactement.** L'image de G_Σ' dans le groupe d'automorphismes du groupe discriminant A = L*/L (|A| = 128)
  est d'ordre 2, et l'image de R₀ n'y est pas. Donc R₀ ∉ G_Σ'. Une recherche de mots jusqu'à la longueur 5 (19 026 éléments) ne
  trouve pas non plus R₀.
- **Première tentative, consignée.** J'ai d'abord tenté un argument par la norme spinorielle. Il ne sépare pas R₀ de G_Σ', car
  θ(R₀) = θ(R₋₁/₃) = −1 et θ = −2 pour les deux autres réflexions. J'ai remplacé cet argument par le test sur A.

### (b) Isométrie explicite

Script : `independent/cosmo_box_lattice.sage`, exit 0. Certificat : `K3_ASTRO_COSMO_BOX_LATTICE.json`.

**Construction.** Elle part des données exactes de `K3_ASTRO_COSMO_BOX.json` :
1. un vecteur isotrope v avec v·L = ℤ ;
2. un partenaire isotrope w avec v·w = 1, ce qui détache U ;
3. dans le complément de rang 3 (det −128), une base de Gram diag(4, 4, −8), obtenue par recherche bornée.

**Résultat.** Une matrice M ∈ GL₅(ℤ), **de déterminant 1**, avec **Mᵀ G M = U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩ exactement**. Le réseau
d'orbite est donc **isométrique**, et pas seulement de même genre, à U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩, soit U ⊕ ⟨−4⟩² ⊕ ⟨8⟩ dans la convention
K3. La question de la classe dans le genre ne se pose plus pour ce réseau.

**Contrôles négatifs.**
- En modifiant un coefficient de M, l'identité est fausse.
- La même recherche ne trouve aucune base de Gram U ⊕ U(4) ⊕ ⟨8⟩, ce qui est attendu puisque le genre est différent.

### (c) Orbite complète, vecteurs naturels et sur-réseaux invariants

Script et certificat comme en (b). On travaille dans l'échelle où L est primitif, en convention (3, 2).

**Vecteurs naturels, représentants primitifs dans L.**

| Vecteur | Norme | Divisibilité |
|---|---|---|
| vecteur MUM en Σ = 1 | 0 | 1 |
| vecteur MUM en Σ = −1 | 0 | 1 |
| 2 vecteurs de réflexion aux racines de 3Σ²+1 | 4, soit −4 en convention K3 | 2 |
| 4 vecteurs de réflexion aux racines de Σ⁴−4Σ²+12 | 2, soit **−2** en convention K3 | 1 |

Les 6 réflexions sont entières sur L. Dans cette échelle, les réflexions du second type sont des réflexions en des racines −2,
comme des cycles évanescents de nœuds ; c'est une **lecture**, non démontrée.

**Z-clôtures des orbites, et leur indice dans L.**

| Vecteurs de départ | Indice dans L | det |
|---|---|---|
| f(Σ=1) | 1 | 128 |
| f(Σ=−1) | 1 | 128 |
| tous les δ | 4 | 2048, contenu 2 |
| δ de type 3Σ²+1 | 32 | — |
| δ de type Σ⁴−4Σ²+12 | 4 | — |
| **tous les vecteurs naturels ensemble** | **1** | **128** : **L est le plus grand réseau engendré par ces orbites** |

**Sur-réseaux pairs de L invariants par la monodromie.** Ils correspondent aux sous-groupes isotropes de A_L stables sous les 9
générateurs.
- Il y a 11 sous-groupes isotropes : 1, 3, 5 et 2 pour les ordres 1, 2, 4 et 8. Seuls **5** sont stables : 1, 3, 1 et 0 pour ces
  mêmes ordres. Six ne le sont pas, donc le filtre n'est pas vide.

| Indice sur L | det | Genre de |
|---|---|---|
| 1 (L lui-même) | 128 | U ⊕ ⟨4⟩ ⊕ ⟨4⟩ ⊕ ⟨−8⟩ |
| 2 | 32 | U ⊕ ⟨2⟩ ⊕ ⟨4⟩ ⊕ ⟨−4⟩ |
| 2 | 32 | U ⊕ ⟨2⟩ ⊕ ⟨2⟩ ⊕ ⟨−8⟩ |
| 2 | 32 | U ⊕ U(2) ⊕ ⟨8⟩ |
| 4 (le plus grand) | **8** | U ⊕ ⟨2⟩ ⊕ ⟨2⟩ ⊕ ⟨−2⟩, soit U ⊕ ⟨−2⟩² ⊕ ⟨2⟩ en convention K3 |

**Lecture conditionnelle (tier X).** On fait deux hypothèses :
- **H1** : le vecteur MUM, normalisé comme dans L, est une classe entière de T ;
- **H2** : la forme de T est celle de L à cette échelle, comme le suggèrent les racines −2.

Alors T est un sur-réseau pair invariant de L, donc **l'un de ces cinq réseaux**, de det 128, 32 ou 8. Sous H2 seule, on sait
seulement que T contient l'orbite des racines −2, d'indice 4 dans L. Aucune source ne donne T, donc **rien de ceci n'identifie T**.

## Ce que ce module ne prouve pas

- **Que ce réseau soit le réseau transcendant T.** C'est le réseau engendré par l'orbite d'un vecteur MUM sous la monodromie
  **de la droite** Σ (une famille à un paramètre). Son indice dans le vrai T n'est pas connu : la source ne donne que le rang. Dans
  les cibles 2 à 5, l'indice était déterminé par un T imprimé ; ici, il n'y a rien à quoi le comparer.
- **~~Une isométrie explicite.~~** *Mis à jour le 10 décembre 2026 :* l'isométrie explicite est maintenant donnée en (b). Elle
  porte sur le réseau d'orbite L, et non sur T.
- **Lequel des cinq sur-réseaux, s'il y en a un, est T.** La réduction à cinq candidats repose sur les hypothèses H1 et H2, qui ne
  sont pas démontrées. La recherche des sur-réseaux ne couvre que ceux de L, et non ceux du réseau des racines −2.
- **Que les vecteurs de norme −2 soient des cycles évanescents de nœuds**, et ceux de norme −4 et de divisibilité 2 d'une autre
  nature. Ce sont des normes calculées, non une géométrie.
- **Une identification du groupe de monodromie** (par exemple un groupe arithmétique orthogonal de rang 5). Ce n'est pas tenté.
  Seul l'indice relatif [G_s : G_Σ'] = 2 est établi, à partir des matrices reconnues.
- **Rien sur la physique de la fonction d'onde cosmologique**, ni sur le rôle de ces périodes dans le corrélateur. Nous ne
  vérifions que l'opérateur imprimé et sa monodromie ; le lien avec la boîte à une boucle est l'énoncé de McCune–Schwartz (tier L).
- **Pas de preuve que Sym²(𝓛₅) est d'ordre 14** : c'est un PASS(70) sur les séries, renforcé par l'invariance de Q sous la
  monodromie certifiée.
- **Rien en Lean**, et aucun lien avec le programme K3-DarkMatter.
- **Producteur = vérificateur.** Aucune relecture humaine.

## Questions ouvertes pour une suite

1. **Le second point de la question 1 initiale reste entier :** une source qui imprime T. Par exemple la famille à six modules de
   la section 6, ou la courbe des tétraèdres à arêtes opposées égales (rang 6). Elle trancherait entre les cinq candidats.
2. **Les sur-réseaux du réseau des racines −2** (indice 4 dans L, |A| = 2048). Ils sont utiles si H1 tombe et que seule H2 reste.
3. **La nature des réflexions de norme −4 et de divisibilité 2** (Σ racine de 3Σ²+1, s = −1/3), et de la réflexion R₀ en s = 0, qui
   vient du revêtement double et pas d'un nœud de la famille en Σ.
4. **Des énoncés Lean entiers, sur le modèle de PA et PQ.** On a maintenant des matrices de monodromie entières (modèle en s), la
   forme invariante, l'isométrie explicite de L et la liste des sur-réseaux. C'est possible, mais seulement pour l'arithmétique de
   L, et sans revendiquer T.

---
Generated-by: Claude Opus 5.5 | Verified-by: `check_k3_astro_cosmo_box.py`, `independent/cosmo_box_monodromy.sage`,
`check_k3_astro_cosmo_box_s_model.py`, `independent/cosmo_box_s_monodromy.sage`, `independent/cosmo_box_lattice.sage` (all exit 0,
all deterministic) | Reviewed-by: T0 N
