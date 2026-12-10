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

## Ce que ce module ne prouve pas

- **Que ce réseau soit le réseau transcendant T.** C'est le réseau engendré par l'orbite d'un vecteur MUM sous la monodromie
  **de la droite** Σ (une famille à un paramètre). Son indice dans le vrai T n'est pas connu : la source ne donne que le rang. Dans
  les cibles 2 à 5, l'indice était déterminé par un T imprimé ; ici, il n'y a rien à quoi le comparer.
- **Une isométrie explicite.** Je montre une égalité de **genre**, pas d'isométrie explicite. Je ne revendique pas l'unicité dans
  le genre, que le critère de Nikulin permettrait peut-être d'établir ; elle n'est pas vérifiée ici.
- **Une identification du groupe de monodromie** (par exemple un groupe arithmétique orthogonal de rang 5). Ce n'est pas tenté.
- **Rien sur la physique de la fonction d'onde cosmologique**, ni sur le rôle de ces périodes dans le corrélateur. Nous ne
  vérifions que l'opérateur imprimé et sa monodromie ; le lien avec la boîte à une boucle est l'énoncé de McCune–Schwartz (tier L).
- **Pas de preuve que Sym²(𝓛₅) est d'ordre 14** : c'est un PASS(70) sur les séries, renforcé par l'invariance de Q sous la
  monodromie certifiée.
- **Rien en Lean**, et aucun lien avec le programme K3-DarkMatter.
- **Producteur = vérificateur.** Aucune relecture humaine.

## Questions ouvertes pour une suite

1. **L'indice du réseau d'orbite dans T.** Il faudrait soit l'orbite de **tous** les vecteurs (réflexions comprises), soit une
   source qui donne T. Par exemple : la famille à six modules de la section 6 de l'article, ou la courbe des tétraèdres à arêtes
   opposées égales (rang 6).
2. **Le tiré en arrière Σ ↦ Σ².** En s = Σ², l'opérateur a peut-être un modèle plus simple. Un point d'exposants {0, ½, 1, 2, 3} en
   s = 0 est à identifier.
3. **Une isométrie explicite** avec U ⊕ ⟨−4⟩² ⊕ ⟨8⟩, puis des énoncés Lean entiers, sur le modèle de PA/PQ, une fois l'indice
   compris.

---
Generated-by: Claude Opus 5.5 | Verified-by: `check_k3_astro_cosmo_box.py` (exit 0), `independent/cosmo_box_monodromy.sage`
(exit 0), both deterministic | Reviewed-by: T0 N
