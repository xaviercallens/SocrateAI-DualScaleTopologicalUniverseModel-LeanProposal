# Objectif : boîte à outils cosmologie K3 (lancé le 10 décembre 2026)

Demande du propriétaire, 10 décembre 2026 : « crée workflow et loop et goal en autonomie pour faire la boîte à outil
cosmologie ».

## But

Une boîte à outils **réutilisable** (`k3_astro/toolbox/`) qui prend un opérateur de Picard–Fuchs imprimé, en particulier un
opérateur de corrélateur cosmologique, et produit, de façon déterministe et avec contrôles négatifs :

1. **Opérateur.** Saisie exacte de l'opérateur (coefficients polynomiaux, source épinglée par fichier et ligne), schéma de
   Riemann, relation de Fuchs, solutions en série et intégralité (`PASS(N)`), relation quadratique et rang du carré symétrique,
   descente par z ↦ zᵏ.
2. **Monodromie certifiée.** Lacets construits automatiquement autour de chaque singularité, matrices de transition en boules
   (`ore_algebra`), base d'orbite, reconnaissance rationnelle à l'intérieur des boules, forme invariante.
3. **Réseau.** Réseau d'orbite, Smith et genre, isométrie explicite vers une forme normale, sur-réseaux pairs invariants. Pour le
   rang 3, conjugaison au modèle Γ₀(N)+e, avec les mots des générateurs.
4. **Lean.** Générateur d'énoncés entiers sur le modèle PA, PQ (`def … : Prop`), avec preuves brouillon par `decide` et contrôle
   négatif.
5. **Rapport.** Un squelette d'audit en français, avec la section « Ce que ce module ne prouve pas ».

## Jalons

| Jalon | Contenu | Critère de réussite |
|---|---|---|
| J1 | API et modules de la boîte à outils | chaque module a un auto-test et un contrôle négatif qui échoue comme prévu |
| J2 | Régression | sur les cinq opérateurs déjà traités (banane, Apéry, quartique, ₃F₂(½,½,½), boîte cosmologique), la boîte à outils retrouve les invariants des certificats existants : groupe, indice, déterminant, Smith, genre |
| J3 | Littérature cosmologique | sources épinglées (fichier et ligne) d'autres opérateurs K3 ou CY issus de corrélateurs cosmologiques, et toute source qui imprime T pour la boîte de McCune–Schwartz |
| J4 | Application | chaque nouvel opérateur de J3 passe par la boîte à outils, avec une PR par cible, étiquetée exploratoire (tier X) sauf prédiction pré-enregistrée |

## Critères d'arrêt de la boucle

- J1 et J2 verts, et J3 et J4 épuisés : il n'y a plus d'opérateur épinglé à traiter, ou la liste restante est documentée.
- Ou un blocage qui demande une décision du propriétaire : on arrête alors avec `needs input`.
- Dans tous les cas, au plus 8 itérations de boucle sans nouvelle instruction du propriétaire.

## Règles, inchangées

- **Aucune fusion, aucun tag, aucun envoi** sans oui explicite du propriétaire, PR par PR. L'autonomie couvre le travail sur des
  branches et l'ouverture de PR.
- **Tiers.** A n'est accordé que pour du Lean prouvé. Les résultats de la boîte à outils sont X ou des reconnaissances ; les
  réseaux T cités restent L.
- **Rien sur la physique** des corrélateurs, et aucun lien avec le programme K3-DarkMatter.
- **Nombres.** Aucun nombre de mémoire : toute entrée est épinglée dans une source ouverte.
- **Lean.** `Statements.lean` n'est pas modifié sans validation.
- **Git.** Jamais `git add -A`.
- **Discipline.** Producteur = vérificateur, à déclarer comme tel. Chaque nombre cité dans un rapport vient d'un certificat.

---
Generated-by: Claude Opus 5.5 | Verified-by: — | Reviewed-by: T0 N (demande du propriétaire, 2026-12-10)
