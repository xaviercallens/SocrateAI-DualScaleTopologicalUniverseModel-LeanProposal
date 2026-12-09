---
title: "Mémo — Pivot K3-Astro : où en est-on, que vaut-il, jusqu'où aller ?"
date: "9 décembre 2026"
---

**Pour :** Xavier Callens (T0). **De :** l'agent coordinateur (Claude). **Statut :** document de travail, tier C pour les avis.
Chaque résultat chiffré renvoie à un certificat ou à une déclaration Lean.

# 1. En une phrase

Le pivot a produit une **base propre et vérifiée** :
- des sources épinglées et corrigées ;
- dix énoncés Lean gelés et prouvés ;
- les affirmations publiées sur les opérateurs, confirmées par deux systèmes indépendants ;
- un brouillon d'article et des notes aux auteurs.

Il a aussi produit **une vraie question ouverte** : le réseau calculé pour la banane, U ⊕ ⟨24⟩, n'est pas celui imprimé par Duhr,
H ⊕ ⟨12⟩.

Il n'a rien établi sur la physique, et il ne sélectionne rien pour le programme K3-DarkMatter.

# 2. Ce qui est acquis

| Résultat | Niveau | Où |
|---|---|---|
| Les opérateurs ne sont pas dans Brammer et al. ni dans Duhr ; ils sont dans Klemm–Nega–Sauer–Plefka, Vanhove et Bloch–Kerr–Vanhove (BKV) | tier L, pages et sha256 | `papers/foundations/k3_astro_pf_extracts.md` |
| Les trois opérateurs K3 sont des carrés symétriques et des membres d'une même famille à 4 paramètres : 4PM (2,1,4,0) ; Apéry (17,5,1,0) ; banane (10,4,64,0) | calcul exact, refait indépendamment en SageMath | certificats `K3_ASTRO_SYMSQUARE`, `INDEPENDENT_VERIFICATION` |
| Apéry et banane = nombres d'Apéry et de Domb : l'appartenance est **classique** | tier L (Gorodetsky p. 2) + vérifié jusqu'à l'ordre 60 | `K3_ASTRO_INTEGRALITY` |
| 10 énoncés sur les opérateurs, gelés et prouvés (axiomes : propext, Classical.choice, Quot.sound) | **tier A** pour les énoncés, non pour leur sens physique | `Statements.lean`, tag `k3-astro-statements-freeze-2026-12-09` |
| Lignes Calabi–Yau du tableau de Vanhove : produit de Hadamard, schémas de Riemann, intégralité à l'ordre 50 | calcul exact, refait indépendamment | `K3_ASTRO_CY3` |
| Le facteur c(z) imprimé par KNSP vérifie leur équation (6) seulement en ordre inversé : une convention, pas une erreur | calcul exact, confirmé deux fois | idem |

# 3. Ce qui n'est pas acquis

- **Le réseau transcendant.**
  - **Banane.** Le calcul donne U ⊕ ⟨24⟩, ce qui n'est **pas** H ⊕ ⟨12⟩. Les deux sont compatibles seulement si le réseau
    engendré par la monodromie est un sous-réseau d'indice 4 de T, à forme divisible par 2. Notre identification du réseau avec T
    s'appuie sur un cadre (Γ₀(n)⁺) qui ne s'applique pas tel quel au groupe cité par BKV, Γ₁(6)⁺³. **Question ouverte.**
  - **Apéry.** La monodromie est calculée, mais pas dans une base rationnelle : le réseau ne peut pas être lu.
  - **K3 n°1 (4PM).** Non traitée.
- **χ = 80 et γ** pour le Calabi–Yau : non vérifiés, car il faudrait une continuation analytique.
- **La physique.** Rien : ni observable, ni lien avec la matière noire. Vanhove lui-même distingue la géométrie d'une intégrale de
  ce qui survit dans un observable.
- **Relecture humaine externe.** Aucune pour l'instant.

# 4. Ce que vaut le pivot (avis)

**Pour :**

- **De la rigueur à un coût faible.** On a montré qu'on sait prendre une littérature active, la sourcer exactement, la vérifier
  dans deux systèmes et en geler l'algèbre en Lean.
- **Un premier lien concret** avec cinq groupes, avec une contribution réelle même si elle est modeste : l'algèbre certifiée, la
  remarque sur la convention de KNSP, la question du réseau de la banane.
- **Une vraie question mathématique**, celle de la banane, est apparue au passage.

**Contre :**

- **Peu de nouveauté.** Deux appartenances sur trois sont classiques, et le critère W ≡ 0 ne distingue rien.
- **Pas d'effet sur le programme principal.** Le gel de `SELECTOR.md` et neuf PR ouvertes attendent toujours.
- **Un risque de dispersion**, et un **risque de numérologie** dès qu'on parle de réseaux (24, 12, 14, 20…) : rien de tout cela
  n'est à comparer avec X₃/X₄.

# 5. Peut-on aller plus loin ? Oui, sur une question précise

| Piste | Ce que ça apporterait | Coût | Avis |
|---|---|---|---|
| **A. Trancher l'écart de la banane** : revérifier U ⊕ ⟨24⟩ indépendamment, comparer le groupe de monodromie calculé à Γ₁(6)⁺³ et à Γ₀(6)⁺, calculer l'indice du réseau d'orbite dans T | un résultat net, nouveau à notre connaissance, qui donne du fond à la note à Duhr et BKV | moyen | **Recommandé, en premier** |
| **B. Certifier en Lean la partie entière du calcul de réseau** : les matrices de monodromie reconnues, la forme invariante, le changement de base vers U ⊕ ⟨24⟩ | du tier A sur des identités entières ; peu coûteux | faible | Recommandé avec A |
| **C. Réseau d'Apéry** : trouver la base rationnelle, via la paramétrisation modulaire connue | complète le tableau | élevé, de niveau recherche | Après A |
| **D. Vérifier χ et γ des Calabi–Yau** par continuation numérique certifiée (boules Arb, comme les certificats de monodromie de K3-DarkMatter) | ferme le dernier point des lignes CY3 | moyen | Optionnel |
| **E. Contact** : relecture, puis Vanhove, puis les autres | premier lien humain | faible pour moi, du temps pour vous | Dès votre relecture |
| **F. S'arrêter là** | protège votre temps pour le sélecteur | nul | Raisonnable si A n'intéresse pas |

**Ma recommandation :** A, puis B, en deux à trois tours de travail, et contact avec Vanhove en parallèle dès votre relecture.
Pas de C ni de D avant que A soit tranché. Garder le sélecteur K3-DarkMatter (tag de `SELECTOR.md`) devant le pivot dans
l'ordre de vos décisions.

# 6. Ce qui vous revient

1. **Fusionner la PR #17** (réseau de la banane, CI verte).
2. **Choisir la suite** : A + B (recommandé), C, D ou F.
3. **Relire l'article** (`docs/k3_astro_outreach/article/k3_astro_companion.pdf`) **et la note à Vanhove**, puis compléter
   l'auteur. Aucun envoi sans votre « oui ».
4. **Côté K3-DarkMatter** :
   - le tag de `SELECTOR.md` ;
   - les notes datées D46′ ;
   - les fusions en attente.
