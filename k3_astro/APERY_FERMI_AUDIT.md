# Cible n°2 de la revue — la famille d'Apéry (K3 n°2 du pivot) : monodromie et réseau (9 décembre 2026)

**Verdict exact.** La prédiction, fixée **avant** le calcul à partir de la revue de littérature, est **confirmée**.
- **Groupe.** Le groupe de monodromie de l'opérateur d'Apéry est Γ₀(6)+6.
- **Réseau.** Le réseau engendré par l'orbite du vecteur du cusp est **T = U ⊕ ⟨12⟩ tout entier** : indice 1, avec un découpage
  explicite.

Contrairement à la banane (groupe Γ₀(6)+3, indice 4 ou 16 selon la famille), le groupe est ici un groupe de Fricke. Le calcul
d'orbite redonne donc le réseau transcendant lui-même.

| | |
|---|---|
| Opérateur | θ³ − z(2θ+1)(17θ²+17θ+5) + z²(θ+1)³ : KNSP arXiv:2401.07899 éq. (14) = Vanhove arXiv:2612.06116 éq. (68) ; c'est l'opérateur de la K3 n°2, gelé dans `Statements.lean` |
| Prédiction (tier L, revue) | T = U ⊕ ⟨12⟩ (Peters 1986, Cor. 7.1.3 ; Peters–Stienstra, Cor. 1) ; groupe Γ₀(6)+6 (Chan–Verrill, p. 406) ; dans le modèle, Γ₀(6)+6 donne l'indice 1 |
| Monodromie | `independent/apery_monodromy.sage` : matrices de transition certifiées en boules (`ore_algebra`), point de base z = 1/100, base d'orbite ; rationnels reconnus dans leurs boules, rayon maximal 5,9·10⁻⁵¹ ; certificat `K3_ASTRO_APERY_MONODROMY.json`, identique sur deux exécutions |
| Contrôle négatif de la reconnaissance | 17θ² → 18θ² : la reconnaissance échoue sur 14 coefficients sur 27 |
| Liaison au modèle | `check_k3_astro_apery_lattice.py` (exact) : une matrice rationnelle explicite conjugue les trois générateurs à τ ↦ τ±1 et aux involutions de type W₆ e₁ = [[0,1],[−6,0]] et e₂ = [[−12,5],[−30,12]], sur U ⊕ ⟨12⟩ ; les six générateurs projectifs de Γ₀(6)+6 s'écrivent comme mots explicites ; certificat `K3_ASTRO_APERY_LATTICE.json`, identique sur deux exécutions |
| Contrôles négatifs du groupe | aucune conjugaison avec des involutions de type W₂ ni de type W₃ |
| Réseau | orbite du cusp = U ⊕ ⟨12⟩ tout entier (indice 1, contenu 1) ; découpage unimodulaire explicite, avec le vecteur du cusp Y² comme vecteur isotrope ; forme primitive de déterminant −12, groupe de discriminant ℤ/12 |

## Ce que ce module ne prouve pas

- **Que T = U ⊕ ⟨12⟩ soit le réseau transcendant de la famille.** C'est l'énoncé de Peters et de Peters–Stienstra (tier L). Nous
  montrons que la monodromie de l'opérateur, plongée dans le modèle des formes binaires, engendre exactement ce réseau. Le
  plongement géométrique dans H²(X, ℤ) est le cadre cité, non reprouvé.
- **Le lien avec la fonction de Green du réseau cubique simple, ou avec la diffusion Bhabha.** Ce sont des énoncés de la
  littérature, relevés par la revue (Peters–Stienstra pour le pinceau d'Apéry–Fermi et la densité d'états), et non calculés ici.
- **La comparaison avec Peters–Stienstra.** Ils écrivent une monodromie PΓ₁(6,2)* ≅ O¹(T) d'indice 16 dans O(T), mais la revue ne
  l'a lu que sur un OCR de mauvaise qualité. Je n'ai pas comparé ce groupe à Γ₀(6)+6 ; les conventions sont à vérifier.
- **Une monodromie prouvée symboliquement.** Les matrices sont reconnues comme rationnelles dans des boules certifiées ; c'est une
  étape de reconnaissance.
- **Rien en Lean pour l'instant.** Des énoncés entiers, sur le modèle de `PROPOSED_BANANA_LATTICE.lean`, sont à proposer.
- **Rien sur la physique** ; aucun lien avec le programme K3-DarkMatter.
- **Producteur = vérificateur**, et aucune relecture humaine.

---
Generated-by: Claude Opus 5.5 | Verified-by: `independent/apery_monodromy.sage` (exit 0), `check_k3_astro_apery_lattice.py`
(exit 0), both deterministic | Reviewed-by: T0 N
