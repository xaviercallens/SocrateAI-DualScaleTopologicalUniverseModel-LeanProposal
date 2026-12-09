# Audit du réseau de la banane — U ⊕ ⟨24⟩ contre H ⊕ ⟨12⟩ (piste A, 9 décembre 2026)

**Verdict exact.** L'hypothèse est **confirmée** : le réseau engendré par l'orbite de monodromie est un sous-réseau **d'indice 4**
de T = U ⊕ ⟨12⟩, et la forme de T y est **divisible par 2** : elle vaut 2·(U ⊕ ⟨24⟩). Le « U ⊕ ⟨24⟩ » calculé à partir de
l'opérateur et le « H ⊕ ⟨12⟩ » imprimé par Duhr sont donc compatibles. Le groupe de monodromie calculé est Γ₀(6)+3 ; c'est,
projectivement, le Γ₁(6)⁺³ de BKV, et c'est un sous-groupe propre, d'indice 2, de Γ₀(6)⁺. Tout cela est obtenu par deux chemins
indépendants qui donnent le même sous-réseau, aux deux points MUM.

- **Opérateur** : Bloch–Kerr–Vanhove, arXiv:1406.2664, éq. (2.2.2), p. 9 (BKV).
- **Réseau T** : Duhr, arXiv:2502.15325, éq. (5.7), p. imprimée 32 (tier L).
- **Statut** : rien n'est gelé ; les énoncés Lean de la piste B sont des propositions.

## 1. Deux chemins indépendants vers la monodromie

| | Chemin 1 | Chemin 2 (second chemin, indépendant) |
|---|---|---|
| Opérateur continué | le partenaire d'ordre 2, L₂, puis Sym² | l'opérateur d'ordre 3 lui-même, sans factorisation |
| Continuation | pipeline U1 de K3-DarkMatter, fichier non modifié, cinq généralisations déclarées ; reconnaissance à partir de 60 chiffres | `ore_algebra`, matrices de transition **certifiées** en boules complexes (ε = 10⁻⁷⁰) |
| Point de base, chemins | ceux d'U1, en z = 1/t | t = 1, trois lacets dans le sens trigonométrique, listés dans le certificat |
| Base | coordonnées de drapeau d'U1 | base d'orbite (f, M₄f, M₁₆f), f fixé par le lacet autour de t = 0 |
| Reconnaissance des rationnels | tolérance d'U1, puis contrôles exacts | chaque rationnel doit être contenu dans sa boule ; rayon maximal 7,1·10⁻⁶⁰ ; dénominateurs ≤ 10⁸ |
| Script, certificat | `check_k3_astro_lattice.py`, `K3_ASTRO_LATTICE.json` | `independent/banana_second_path.sage`, `K3_ASTRO_BANANA_SECOND_PATH.json` |

**Chemin 2, en arithmétique exacte après reconnaissance.**
- R₄ et R₁₆ sont des réflexions (déterminant −1) et des involutions.
- R₀ est maximalement unipotent.
- Le produit des trois lacets (dans les ordres cycliques 0·4·16) est maximalement unipotent : l'infini est le second point MUM.
- La forme bilinéaire invariante est unique à un facteur près. Dans la base d'orbite, elle vaut [[0,1,4],[1,0,−3],[4,−3,0]] :
  déterminant −24, signature (2,1).
- Le réseau d'orbite est engendré par la base d'orbite. Un changement de base unimodulaire explicite le découpe en U ⊕ ⟨24⟩.
- **Contrôle négatif.** Si l'on remplace le terme constant t − 4 par t − 5, la reconnaissance échoue sur 10 coefficients sur 27.

## 2. Liaison exacte au modèle de T, et comparaison des groupes

Le script `check_k3_astro_banana_audit.py` (certificat `K3_ASTRO_BANANA_AUDIT.json`, identique d'une exécution à l'autre) ne fait
que de l'algèbre rationnelle exacte sur les générateurs reconnus. Pour **chacun** des deux chemins :
- **Conjugaison.** Une matrice rationnelle explicite P conjugue les trois générateurs à l'action, sur U ⊕ ⟨12⟩ (formes binaires,
  modèle de `check_k3_astro_orbit_lattice_model.py`), de τ ↦ τ+1 et de deux involutions de type W₃. Cette conjugaison vaut au
  signe central −1 près pour les réflexions.
- **Groupe.** Les six générateurs projectifs distincts de Γ₀(6)+3 (générateurs de Schreier de Γ₀(6) et un W₃) s'écrivent comme
  des mots explicites en ces trois éléments. Le groupe engendré **est** donc Γ₀(6)+3.

| Groupe | Relation au groupe calculé | Preuve |
|---|---|---|
| Γ₀(6)+3 = ⟨Γ₀(6), W₃⟩ | **égal** (projectivement), pour les deux chemins | conjugaison explicite, et mots explicites pour un système générateur |
| Γ₁(6)⁺³ (BKV, pp. 4 et 27) | **égal** dans PSL₂(ℝ) | (ℤ/6)ˣ = {±1} : Γ₁(6) et Γ₀(6) ont la même image projective. L'affirmation de BKV est recalculée |
| Γ₀(6)⁺ = ⟨Γ₀(6), W₂, W₃, W₆⟩ | le contient avec **indice 2** ; n'est **pas** le groupe de monodromie | W₂ ne préserve pas le réseau d'orbite, alors que la monodromie le préserve |

## 3. Indice exact dans T

L'image par P du réseau d'orbite est ramenée à l'échelle qui la rend primitive dans T. Le facteur d'échelle est fixé de façon
unique, car l'espace des matrices P est de dimension 1.

| Point MUM | Chemin 1 | Chemin 2 | Sous-réseau de T (coordonnées x, y, z ; norme 12z² − 2xy) | Indice | Contenu | Forme primitive |
|---|---|---|---|---|---|---|
| z = 0 (t = ∞) | ✓ | ✓ | Λ = ⟨(2,0,1), (0,1,0), (0,0,2)⟩ = l'orbite de Y² sous Γ₀(6)+3 dans le modèle | **4** | **2** | U ⊕ ⟨24⟩ |
| z = ∞ (t = 0) | ✓ | ✓ | Λ′ = ⟨(1,0,0), (0,2,1), (0,0,2)⟩ | **4** | **2** | U ⊕ ⟨24⟩ |

Les deux chemins donnent **le même** sous-réseau à chaque point.

**Le modèle donne la même règle pour tous les groupes intermédiaires** (`K3_ASTRO_ORBIT_LATTICE_MODEL.json`) :

| Groupe | Indice | Contenu | Forme primitive |
|---|---|---|---|
| Γ₀(6) | 12 | 6 | U ⊕ ⟨8⟩ |
| Γ₀(6)+2 | 3 | 3 | U ⊕ ⟨4⟩ |
| Γ₀(6)+3 | 4 | 2 | U ⊕ ⟨24⟩ |
| Γ₀(6)+6 et Γ₀(6)⁺ | 1 | 1 | U ⊕ ⟨12⟩ |

Les contrôles, avec le groupe complet, donnent l'indice 1 pour Γ₀(7)⁺ et pour Γ₀(10)⁺ : on y retrouve U ⊕ ⟨14⟩ et U ⊕ ⟨20⟩,
comme le pipeline pour cooper_s7 et cooper_s10.

**Indice : un troisième calcul, non retenu.** Un agent indépendant, interrompu par une limite de dépense avant d'avoir rendu son
rapport, a laissé un JSON non relu. Il y donne la même forme invariante, [[0,1,4],[1,0,−3],[4,−3,0]] de déterminant −24, et le
même groupe Γ₀(6)+3. Ce résultat n'est utilisé nulle part ; il est seulement signalé.

## 4. Conséquence pour la méthode

Le « 2n dérivé » d'un calcul de réseau d'orbite n'est pas un invariant du réseau transcendant. Il dépend du groupe de monodromie.
Il coïncide avec T seulement lorsque le groupe est Γ₀(n)⁺ ou son sous-groupe de Fricke ⟨Γ₀(n), W_n⟩. Pour cooper_s7 et cooper_s10,
ce sont les groupes de Fricke Γ₀(7)⁺ et Γ₀(10)⁺ : rien n'est à retirer. Mais le pipeline U1 ne vérifie pas lui-même cette
hypothèse.

## 4 bis. Note datée, 9 décembre 2026 (après la revue de littérature) : quel T ?

La revue de littérature (`research_notes/Surfaces K3 en physique revue/`) a trouvé une **seconde valeur imprimée** pour le
réseau de cette famille.
- **BKV eux-mêmes** (arXiv:1406.2664 v3) écrivent H²_var ≅ H ⊕ ⟨6⟩, avec une polarisation E₈(−1)² ⊕ H ⊕ ⟨−6⟩ et une monodromie
  Γ₁(6)⁺³.
- **Verrill (1996, Prop. 3, p. 431)**, d'après les notes de revue, donne aussi U ⊕ ⟨6⟩ pour la famille A₃ / Domb. Je ne l'ai pas
  relu moi-même.
- **Duhr** imprime H ⊕ ⟨12⟩ pour le cas banane à masses égales.

Ces deux valeurs ne concordent pas. Soit les familles diffèrent, soit l'une des deux est erronée ; cet audit ne le tranche pas.

**Calcul (même modèle, exact).** Dans l'espace des formes binaires :
- en tant qu'ensembles de formes, T₆ (forme disc/12, isométrique à U ⊕ ⟨12⟩) est contenu dans T₃ (forme disc/6, isométrique à
  U ⊕ ⟨6⟩) avec indice 4. Les deux formes quadratiques diffèrent d'un facteur 2 : ce ne sont donc pas des sous-réseaux
  isométriques l'un de l'autre (6/12 n'est pas un carré) ;
- les deux réseaux sont invariants par Γ₀(6)+3 ;
- le réseau d'orbite du vecteur du cusp est le même ensemble dans les deux. Il est d'indice **4** dans U ⊕ ⟨12⟩ (contenu 2), et
  d'indice **16** dans U ⊕ ⟨6⟩ (contenu 4). Sa forme primitive est U ⊕ ⟨24⟩ dans les deux cas.

**Conséquence.** Le verdict « indice 4, forme divisible par 2 » est exact **relativement au T de Duhr**. Relativement au T de BKV
et Verrill, le même sous-réseau est d'indice 16 et de forme divisible par 4. La monodromie ne choisit pas entre ces deux réseaux
invariants. Ce qui est établi sans ambiguïté :
- le groupe, Γ₀(6)+3 ;
- le sous-réseau d'orbite et sa forme primitive, U ⊕ ⟨24⟩.

### 4 ter. Résolution du conflit (lecture de Duhr §5.1 et calcul exact, 9 décembre 2026)

**Le conflit est levé : les deux réseaux portent sur deux familles différentes de K3, qui ont les mêmes périodes.**
- **Ce que dit Duhr (arXiv:2502.15325, §5.1, p. imprimée 31 ; tier L).** Les coupures maximales donnent « a family of
  hyperplane sections in a toric ambient space ». Il travaille pourtant avec « another family of K3 surfaces, realised as a
  complete intersection in weighted projective space, that has the same periods » (ses réf. [42, 114]). Son H ⊕ ⟨12⟩ est le
  réseau de **cette seconde famille**, restreinte aux masses égales.
- **La famille de BKV et Verrill** est l'hypersurface torique (1 + Σxᵢ)(1 + Σxᵢ⁻¹) = t. C'est elle qui porte H ⊕ ⟨6⟩.
- **Vérifié exactement.** La restriction de la forme Σ₄ de Duhr (éq. (5.5)) aux masses égales, c'est-à-dire l'orthogonal des
  nouvelles classes algébriques qui imposent Π₁₁ = Π₁₂ = Π₁₃ = Π₁₄, est le sous-réseau primitif de base (e₂, e₁₁+e₁₂+e₁₃+e₁₄, e₀).
  Sa forme est exactement [[0,0,1],[0,12,0],[1,0,0]], c'est-à-dire l'éq. (5.7) de Duhr.
- **Vérifié exactement.** Sur ℚ, U ⊕ ⟨12⟩ est isométrique à (U ⊕ ⟨6⟩)(2), puisque U(2) ≅_ℚ U. Les deux réseaux sont donc
  rationnellement liés par le facteur 2. C'est le profil attendu de deux familles de mêmes périodes reliées par une isogénie de
  degré 2 ; que ce soit bien une isogénie est une lecture (tier C), non démontrée ici.
- **Coquille relevée.** Le Σ₄ imprimé par Duhr a pour signature (2, 4) et pour déterminant **+3**, alors que son texte écrit
  « det Σ = −3 ».

**Conséquence pour cet audit.** La monodromie et le réseau d'orbite sont ceux de l'opérateur, donc communs aux deux familles :
groupe Γ₀(6)+3, sous-réseau d'orbite de forme primitive U ⊕ ⟨24⟩. L'indice relatif au réseau transcendant dépend de la famille :
**4** dans le H ⊕ ⟨12⟩ de la famille de Duhr, **16** dans le H ⊕ ⟨6⟩ de celle de BKV et Verrill (§4 bis). Ces deux indices
supposent que chaque réseau est plongé comme dans le modèle des formes binaires ; ce plongement n'est pas démontré.

## 5. Ce que ce module ne prouve pas

- **Quel est le réseau transcendant de la famille banane.** Duhr imprime U ⊕ ⟨12⟩, BKV et Verrill U ⊕ ⟨6⟩ (§4 bis). L'indice du
  réseau d'orbite vaut 4 dans le premier et 16 dans le second. C'est l'énoncé de Duhr qui sert de référence ici (tier L), et le lien entre la
  famille de BKV et le cas à masses égales de Duhr reste de tier C. Nous montrons la compatibilité, l'indice 4 et le groupe ; pas T
  lui-même.
- **Que l'action de la monodromie sur T soit celle du modèle.** L'indice 4 est calculé dans le modèle où Γ₀(6)⁺ agit sur
  U ⊕ ⟨12⟩ par les formes binaires (Duhr, éq. (4.20) ; Dolgachev §7). La conjugaison P est unique à un facteur près, mais
  l'identification de cette action avec l'action géométrique sur H²(X, ℤ) est le cadre cité, non reprouvé.
- **Une monodromie prouvée symboliquement.** Les matrices sont reconnues comme rationnelles à l'intérieur de boules certifiées
  (chemin 2) ou à 60 chiffres (chemin 1). Que ce soient exactement ces rationnels reste une étape de reconnaissance, même si elle
  est très contrainte : relations exactes, deux chemins concordants.
- **Rien n'est encore vérifié par le noyau Lean.** La partie entière est proposée dans `PROPOSED_BANANA_LATTICE.lean` (piste B),
  non validée.
- **Rien sur la physique.** Aucun observable, aucune intégrale de Feynman au-delà de son opérateur. Aucun lien avec le programme
  K3-DarkMatter ni avec ses candidats : la clause de cloison étanche de `SELECTOR.md` s'applique.
- **Rien sur Apéry ni sur la K3 n°1** : pistes C et autres, non traitées ici.
- **Producteur = vérificateur** pour les deux chemins, écrits par la même session, et aucune relecture humaine externe.

---
Generated-by: Claude Opus 5.5 | Verified-by: `independent/banana_second_path.sage` (exit 0), `check_k3_astro_banana_audit.py`
(exit 0, deterministic), `check_k3_astro_orbit_lattice_model.py` (exit 0) | Reviewed-by: T0 N
