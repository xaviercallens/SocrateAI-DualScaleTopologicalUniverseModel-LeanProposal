# Résultats TE-10 — La trace de Frobenius sur T(Y₆), comptée sur la fibration elliptique, est celle de f (2026-12-11)

**Pré-enregistrement.** `briefs/PREREG_TE10_FROBENIUS_Y6_2026_12_11.md`, tag `prereg/te10-frobenius-y6-2026-12-11` sur le commit
`fe27b09`, posé le 2026-12-11 sur le oui explicite du propriétaire. La PR #40 a été fusionnée par squash (`f84b353`) **après** le
tag, sur le même oui. L'empreinte du script est la même au tag et sur main : `e2ec253ec13ebb9d0b60bcd6ada4792766a2c06a`.

**Déroulement, tel qu'il s'est passé.**
- Un job de la CI de #40 était tombé sur un HTTP 403 de `api.github.com`, à l'étape qui télécharge le vérificateur depuis
  LeanMaster, avant tout contrôle. Le run `push` du même commit avait réussi. Le job relancé est passé.
- Au moment de la fusion, le run déclenché par la **poussée du tag** sur le même commit était encore en cours. Il s'est terminé au
  vert, comme les deux autres runs de `fe27b09`. La fusion est donc intervenue avant la fin d'un contrôle, ce qui contredit la
  règle de ne fusionner que sur CI verte ; aucun contrôle n'a échoué.

**Lancement.** Un seul `--run`, au tag, sans amendement. Code de sortie **0**, `controls_ok: true`, `verdicts_void: false`, en 2 s.
Sortie : `k3_astro/certificates/K3_ASTRO_TE10_FROBENIUS_Y6.json`, qui contient le commit du tag et l'empreinte du script. Journal :
`k3_astro/te10/run1.log`. Les écritures incrémentales (`controls`, `plan`, sept points de reprise, `traces`, `final`) ont toutes eu
lieu ; la répétition à blanc d'avant le tag les avait exercées sur k = 3.

**Paramètres** (fixés d'avance) : k = 6, rang de Mordell–Weil r = 0 (calculé exactement), correction de rang nulle, mauvais premiers
{2, 3} (calculés par résultants), 76 premiers 5 ≤ p ≤ 397. Arithmétique en entiers, sans flottant.

## Verdicts

| Hypothèse | Résultat | Verdict |
|---|---|---|
| **HT1** : a_p(T(Y₆)) = a_p(f) | 76 premiers comparés, **0 écart** | **confirmé** |
| **HT2** : a_p(T(Y₆)) = (−3/p)·a_p(f), la rangée de Schütt | 20 écarts, les premiers en p = 5, 11, 29, 53, 59, 83, 101, 107 | non confirmé |

HT1 réussit : la troisième issue (« ni l'une ni l'autre ») ne se présente pas, et le balayage des caractères n'est pas lu. Le
caractère −6 y figure comme ajustement, mais c'est un artefact : a_p(f) s'annule aux premiers inertes dans Q(√−6), donc d = −6
coïncide avec le caractère trivial sur le support de f et redit HT1.

## Contrôles d'exécution, enregistrés d'avance

| Contrôle | Résultat |
|---|---|
| borne de Weil \|a_p(T)\| ≤ 2p, sur les 76 premiers | tenue |
| a_p(T) = 0 aux premiers inertes dans Q(√−6) | tenu aux **40** premiers inertes (aucun a_p non nul) |

Les 17 contrôles du `--self-test` (structure exacte, modèle contre cubique plane sur 61 fibres lisses, k = 3 contre la table imprimée
de niveau 15, forme f, plan réel) sont au vert dans le certificat, avec des valeurs identiques à celles de la séance d'avant le tag
(`k3_astro/te10/selftest.log`).

## Valeurs (extraites du certificat)

36 des 76 traces sont non nulles et 40 sont nulles (exactement les 40 premiers inertes). Les premières :

| p | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|
| a_p(T(Y₆)) = a_p(f) | 2 | −10 | −10 | 0 | 0 | 0 | 0 | 50 | 38 |

## Lecture, telle que fixée d'avance

Pour les 76 bons premiers entre 5 et 397, la trace de Frobenius sur la partie transcendante T(Y₆) de la K3, comptée sur sa
fibration elliptique, est **le coefficient de f lui-même, non celui de sa torsion par (−3/·)**. Ce que cela ajoute, au tier N :
- la rangée « newform of level 24 » de la table de Schütt (1208.6240 p. 10) ne sert qu'à comparer avec les tables : la forme qui
  porte la K3 est f, celle de la rangée « coef. of L_{Q(√−6)}(φ, s) » ;
- avec TE-9 (m(P₆) = (24√6/π³)·L(f, 3), confirmé à 80 chiffres), la formule de 1208.6240, théorème 3.1,
  m(P₆) = 2·\|det T(Y₆)\|^{3/2}/(4π³)·L(T(Y₆), 3) se lit alors avec L(T(Y₆), s) et L(f, s) de mêmes facteurs d'Euler aux 76 premiers
  testés. TE-9 et TE-10 vérifient ainsi numériquement les deux maillons de la chaîne que la lecture seule ne réglait pas
  (le troisième, L(f, 3) = L_{Q(√−6)}(φ, 3), se lit directement dans 1208.6240 p. 9 et 1207.2815 p. 21), chacun par une voie qui ne
  passe pas par les preuves de la littérature.

## Ce que ce module ne prouve pas

- **Un ensemble fini de premiers n'est pas un isomorphisme de représentations galoisiennes.** Aucune affirmation de type
  Faltings–Serre. Tier N, producteur = vérificateur.
- **Les facteurs d'Euler en 2 et en 3 ne sont pas testés.** 1208.6240 les laisse sous un « (∗) » non précisé. L(T(Y₆), 3) et L(f, 3)
  peuvent différer par eux, même si HT1 tient à tous les premiers testés.
- **Le modèle de Kubert et la formule de trace sont écrits de mémoire.** Ils sont validés par le contrôle modèle contre cubique plane,
  par le contrôle k = 3 contre une table imprimée, et à l'exécution par les zéros CM aux 40 premiers inertes et par la borne de Weil.
  Un défaut qui épargnerait ces contrôles passerait inaperçu.
- **Le rang** est calculé (r = 20 − 2 − Σ(m − 1) = 0), en prenant ρ = 20 de 1208.6240 comme donné.
- **Rien sur Y₃**, dont le calcul reste un contrôle.
- **La question 4 reste « non ».** Aucune source n'identifie une variable physique à une donnée de T(X). Ce résultat n'admet aucune
  couche T.
- **Cloison étanche** (SELECTOR.md §3 de K3-DarkMatter, gelé) : aucun résultat de ce module ne peut servir à valider ou sauver le
  sélecteur. T(Y₆) = [2 0 12] et Q(√−6) ne sont comparés à aucun candidat du registre ni à aucun point du repli.
- Rien sur la matière noire, ni sur X₃, X₄ ou les points de Fricke.

Generated-by: Claude Sonnet 5.5 (2026-12-11) | Verified-by: `--run` au tag (code 0), self-test et répétition à blanc d'avant le tag | Reviewed-by: T0 N
