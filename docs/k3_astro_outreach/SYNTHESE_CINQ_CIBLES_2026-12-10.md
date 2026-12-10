# Synthèse des cinq premières cibles K3-Astro (10 décembre 2026)

Brouillon pour l'article compagnon (`ARTICLE_DRAFT.md`). **Rien n'est envoyé ni publié.** Chaque chiffre vient d'un certificat
de `k3_astro/certificates/`, cité entre parenthèses ; aucun n'est tapé de mémoire.

## 1. Ce que nous avons fait

**Une seule méthode pour cinq familles de K3 de la littérature physique.** Ces familles servent dans les diagrammes de Feynman, la
densité d'états de réseaux, les miroirs des intersections complètes et la diffusion gravitationnelle. Pour chaque famille, la
méthode a quatre étapes :

1. **Prédiction posée d'abord.** Elle vient de la revue de littérature et est fixée avant tout calcul ; pour les cibles 4 et 5,
   elle est versée dans un commit séparé, antérieur au calcul.
2. **Monodromie certifiée.** On calcule la monodromie de l'opérateur de Picard–Fuchs imprimé, en arithmétique de boules (Sage,
   `ore_algebra`). Les coefficients sont reconnus comme rationnels **à l'intérieur** de boules de rayon ≤ 10⁻⁵⁰.
3. **Conjugaison exacte au modèle.** Une conjugaison rationnelle explicite envoie la monodromie vers un groupe d'Atkin–Lehner
   Γ₀(N)+e, qui agit sur le modèle en formes binaires T_N = U ⊕ ⟨2N⟩. On écrit des mots explicites pour tous les générateurs du
   groupe.
4. **Réseau d'orbite.** On calcule le réseau engendré par l'orbite du vecteur de cusp, son indice dans T_N et son découpage
   explicite.

**Contrôles négatifs.** Chaque étape en a un : un opérateur perturbé doit faire échouer la reconnaissance, et les involutions de
mauvais type ou de mauvais niveau ne doivent donner aucune conjugaison. Les certificats sont identiques octet pour octet d'une
exécution à l'autre.

## 2. Résultats

| Cible | Opérateur (source) | Groupe calculé | Réseau d'orbite dans T | T dans la littérature (tier L) | Prédiction |
|---|---|---|---|---|---|
| 1. Banane à masses égales | BKV (2.2.2), Domb | Γ₀(6)+3 (= Γ₁(6)⁺³ de BKV) | **indice 4**, forme 2·(U ⊕ ⟨24⟩) dans U ⊕ ⟨12⟩ ; indice 16 dans H ⊕ ⟨6⟩ (`BANANA_AUDIT`, `BANANA_SECOND_PATH`) | H ⊕ ⟨12⟩ (Duhr) ; H ⊕ ⟨6⟩ (BKV, Verrill) | écart tranché, voir §3 |
| 2. Apéry–Fermi | KNSP (14) = Vanhove (68) | Γ₀(6)+6 | **indice 1** : U ⊕ ⟨12⟩ entier, det −12 (`APERY_LATTICE`) | U ⊕ ⟨12⟩ (Peters ; Peters–Stienstra) | confirmée |
| 3. Banane à masses inégales | aucun opérateur scalaire imprimé | — | — (contrôle des Gram imprimés) | 4 masses : H ⊕ H ⊕ A₂(−1) ; 3 masses égales : H ⊕ H(3) (`BANANA_UNEQUAL`) | incohérence interne tranchée, voir §3 |
| 4. Miroir de la quartique | KLM, ligne K_A | Γ₀(2)+ | **indice 1** : U ⊕ ⟨4⟩ entier, det −4 (`QUARTIC_LATTICE`) | U ⊕ ⟨4⟩ (Smith, d'après Batyrev) | confirmée |
| 5. ₃F₂(½,½,½), X₂,₂,₂ | KLM, ligne K_C | Γ₀(4)+ | **indice 1** : U ⊕ ⟨8⟩ entier, det −8 (`F32_HALF_LATTICE`, PR #24) | H ⊕ ⟨8⟩ (DHNT) | confirmée |

**Qualité numérique.** Le plus grand rayon de boule vaut 7,1·10⁻⁶⁰ pour la banane, 5,9·10⁻⁵¹ pour Apéry, 3,8·10⁻⁶⁰ pour la
quartique et 4,6·10⁻⁶² pour ₃F₂(½,½,½). Avec l'opérateur perturbé, la reconnaissance échoue sur 14 coefficients sur 27 pour
Apéry, et sur 5 sur 18 pour la quartique comme pour ₃F₂(½,½,½).

## 3. Ce que cela apporte à la littérature

- **Banane : la question ouverte de départ est tranchée.** Le réseau calculé U ⊕ ⟨24⟩ ne contredit pas le H ⊕ ⟨12⟩ de Duhr. Le
  groupe de monodromie est Γ₀(6)+3 et non Γ₀(6)⁺ (W₂ ne préserve pas le réseau d'orbite), et l'orbite du cusp n'engendre qu'un
  sous-réseau d'indice 4. Les H ⊕ ⟨6⟩ (BKV, Verrill) et H ⊕ ⟨12⟩ (Duhr) décrivent deux familles distinctes aux mêmes périodes :
  l'hypersurface torique et l'intersection complète pondérée. On a U ⊕ ⟨12⟩ ≅ (U ⊕ ⟨6⟩)(2) sur ℚ.
- **Masses inégales : trois erreurs dans arXiv:2502.15325, sans effet sur le fond.**
  - **Table 3, quatre masses :** l'article imprime H ⊕ H ⊕ A₂(−3). Cela contredit son propre Gram : |det| 27 contre 3, et groupe
    de discriminant ℤ/3 ⊕ ℤ/9 contre ℤ/3. Le texte de l'article et arXiv:2507.23061 donnent H ⊕ H ⊕ A₂(−1).
  - **det Σ₄ :** le texte écrit −3, le déterminant vaut +3.
  - **det R₂ₐ :** le texte écrit 1, le déterminant vaut −1.
- **Apéry, quartique, ₃F₂ : confirmations indépendantes.** Les groupes et réseaux imprimés sont retrouvés par un chemin numérique
  certifié, indépendant des arguments géométriques des auteurs.

## 4. Une observation à confirmer (tier X, quatre cas)

Sur les quatre familles où nous avons calculé la monodromie :
- le réseau d'orbite est **T tout entier** quand le groupe contient l'involution de Fricke W_N (Apéry N = 6, quartique N = 2,
  ₃F₂ N = 4) ;
- il est **d'indice 4** dans le seul cas où le groupe ne la contient pas (banane, Γ₀(6)+3, sans W₆).

**Statut.** C'est une observation sur quatre exemples, et non un théorème. Une démonstration générale, ou un contre-exemple, est
une piste naturelle pour la suite.

**Ce que cela indique, sans le démontrer.** L'indice du réseau d'orbite semble refléter la présence de W_N dans le groupe ; c'est
ce que la banane permet de voir, et c'est la raison pour laquelle l'écart publié y apparaissait.

## 5. Ce qui est en Lean 4

| Lot | Contenu | Statut |
|---|---|---|
| Énoncés 1 à 10 (gel du 9 décembre) | les opérateurs K3 n°1, n°2 et banane comme carrés symétriques du gabarit de Cooper | prouvés ; tag `k3-astro-statements-freeze-2026-12-09` |
| PB (banane) et PA (Apéry), lot 4 | monodromie entière, forme invariante, conjugaison au modèle, indice 4 et indice 1 (isométrie de déterminant 1) | prouvés par `decide` ; tag `k3-astro-statements-round4-2026-12-10` |
| PQ (quartique) | mêmes types d'énoncés | proposés (PR #23), non validés |
| ₃F₂(½,½,½) | — | à proposer |

**Portée.** Toutes les preuves ne dépendent que des axiomes propext, Classical.choice et Quot.sound, sans `sorry`. Elles
certifient **l'arithmétique** des matrices. La reconnaissance des matrices comme monodromie de l'opérateur (Sage, boules
certifiées), la génération du groupe (mots explicites, Python) et l'identification de T comme réseau transcendant (littérature)
restent hors du noyau Lean.

## 6. Ce que cette synthèse ne prouve pas

- **Que les réseaux T soient les réseaux transcendants des familles.** Ce sont les énoncés des auteurs cités (tier L).
- **Une monodromie symbolique.** La reconnaissance se fait dans des boules certifiées : c'est une étape de reconnaissance, pas une
  preuve symbolique.
- **Que l'observation du §4 soit générale.**
- **Les liens avec les observables physiques** : diagrammes, fonctions de Green, diffusion Bhabha, réseau cubique centré et
  fishnet. Ils sont ceux de la littérature et ne sont pas recalculés. Rien sur le programme K3-DarkMatter.
- **Une vérification indépendante.** Le producteur et le vérificateur sont les mêmes, et aucune relecture humaine n'a eu lieu.

---
Generated-by: Claude Opus 5.5 | Verified-by: certificates of `k3_astro/certificates/` (each re-run, exit 0, deterministic) | Reviewed-by: T0 N
