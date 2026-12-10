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

## Énoncés Lean proposés (10 décembre 2026)

`gen_proposed_apery_lattice.py` écrit `PROPOSED_APERY_LATTICE.lean` à partir des deux certificats. Il vérifie chaque identité
en arithmétique exacte avant d'écrire, et `--check` contrôle que le fichier est à jour.

**Base entière.** Dans la base d'orbite, la monodromie a des dénominateurs (5, 2, 10). On la réécrit dans la ℤ-base HNF du
réseau d'orbite, où les trois générateurs sont entiers.

| Id | Énoncé |
|---|---|
| PA-1 | Am, Ap sont des involutions de déterminant −1 ; A0 et Ainf = Ap·Am·A0 sont maximalement unipotents |
| PA-2 | la forme primitive `formQ` (det −12) est invariante par les trois générateurs |
| PA-3 | l'entrelaceur `interP` conjugue A0 à τ ↦ τ+1, et Am, Ap à −W₆(e₁), −W₆(e₂), sur T = U ⊕ ⟨12⟩ |
| PA-4 | **indice 1** : det `interP` = 1 et `interPᵀ · gramT · interP = formQ`, c'est-à-dire une isométrie entière du réseau d'orbite sur T |
| PA-5 | découpage explicite de T en U ⊕ ⟨12⟩ |
| PA-N | contrôle négatif : Am avec un coefficient modifié ne préserve pas la forme |

**Vérifications faites (producteur = vérificateur).**
- Le fichier se type-vérifie : `lake env lean`, exit 0. Contrôle négatif : une erreur de type injectée donne exit 1.
- Dans un fichier brouillon non versé, les six énoncés se ferment par `decide`. Leurs axiomes sont uniquement propext,
  Classical.choice et Quot.sound. Contrôle négatif : la variante fausse `interP.det = 2` échoue.
- Validés le 10 décembre 2026 : ces preuves sont maintenant dans `K3AstroProofs.lean`.

**Comparaison avec la banane.** Pour la banane, l'image du réseau d'orbite est d'indice 4, avec une forme divisible par 2 (PB-5).
Pour Apéry, c'est une isométrie sur T : la différence entre les deux familles tient en un déterminant.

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
- **Gel non encore posé.** Les six énoncés PA ont été validés par le propriétaire le 10 décembre 2026. Ils sont versés dans
  `Statements.lean` (préfixe PA_), prouvés dans `K3AstroProofs.lean` par `decide`, et verrouillés dans
  `docs/statement_lock.json`. Le gel attend un tag annoté posé sur son oui. Ils certifient l'arithmétique des matrices, et non le
  fait qu'elles soient la monodromie de l'opérateur.
- **Rien sur la physique** ; aucun lien avec le programme K3-DarkMatter.
- **Producteur = vérificateur**, et aucune relecture humaine.

---
Generated-by: Claude Opus 5.5 | Verified-by: `independent/apery_monodromy.sage` (exit 0), `check_k3_astro_apery_lattice.py`
(exit 0), both deterministic; `gen_proposed_apery_lattice.py --check` (exit 0), `lake env lean` (typing) | Reviewed-by: T0 N
