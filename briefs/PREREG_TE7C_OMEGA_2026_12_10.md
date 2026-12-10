# Pré-enregistrement TE-7c — La constante Ω de la boîte cosmologique est-elle une période de K3 en un point CM ? (2026-12-10)

**Autorisation.** Le propriétaire a répondu « Va y » à la liste de décisions du 2026-12-10, qui comprenait : « Créer le tag de
pré-enregistrement pour lancer la recherche sur Ω ».

**Gel.** Ce fichier et le script `k3_astro/te7c/omega_k3_period.py` sont gelés par le tag annoté
`prereg/te7c-omega-2026-12-10`. Le mode `--run` du script refuse de tourner (code de sortie 2) si le tag n'existe pas ou si le
script diffère de sa copie au tag.

**Ce qui a tourné avant le tag.**
- Uniquement `--self-test`, sur des entrées sans rapport avec Ω : code de sortie 0, cinq contrôles de la machinerie.
- Le refus de `--run` sans tag : code de sortie 2.
- Rien n'a été calculé sur Ω, sur 1/9 ni sur 1/2304.

**Note parente.** `briefs/TE7_K3_BOITE_COSMOLOGIQUE_2026_12_10.md`, §2.3, sur `main` depuis `55da8d3`.

## Données d'entrée (L)

Tout vient d'arXiv:2610.38725 (McCune, Schwartz), source TeX en cache.

- **Valeur imprimée.** `appB_box.tex:232` : Ω = 21.4444295139357745195031667653426556, soit 36 chiffres significatifs, dont le
  dernier en 10⁻³⁴.
- **Formule de réduction.** Éq. `eq:Omegahyp` : Ω = (2π³/√3) [₂F₁(1/8, 3/8; 1; 1/9)]² − 4π S₀(1/4, 1/16).
- **Série double.** Éq. `eq:Sseries` :
  S_j(a, b) = Σ_{m,n≥0} (1)_{m+2n} (j+1)_{m+n} (2j+1)_m (½)_n / ([(j+3/2)_{m+n}]² (1)_n) · aᵐ bⁿ / (m! n!).

## Hypothèses et tests

### E1 — Contrôle positif : recalcul de Ω

On recalcule Ω à 340 chiffres de travail par la formule ci-dessus.
- **Réussi** si |Ω_calculé − Ω_imprimé| < 5·10⁻³⁵, la moitié de la dernière unité imprimée.
- **Sinon arrêt.** Les tests suivants ne tournent pas, et l'échec peut venir de ma transcription de la formule.

### E2 — Identité attendue : le premier terme est une période de la famille quartique miroir

**Hypothèse.** [₂F₁(1/8, 3/8; 1; 1/9)]² = Π₀(1/2304), où Π₀(x) = Σ (4n)!/(n!)⁴ xⁿ.

Π₀ est la période holomorphe en x = 0 de l'opérateur θ³ − 4x(4θ+1)(4θ+2)(4θ+3). C'est la cible `quartic_mirror` de la boîte à
outils (certificat `K3_ASTRO_QUARTIC_MONODROMY.json`, opérateur de Klemm–Lerche–Mayr, hep-th/9506112).

**Ce qui est attendu, déclaré d'avance (règle R4).** L'identité est attendue d'après deux résultats classiques, qui ne sont pas
épinglés ici :
- la formule de Clausen ₂F₁(a, b; a+b+½; z)² = ₃F₂(2a, 2b, a+b; 2a+2b, a+b+½; z), avec a = 1/8 et b = 3/8 ;
- l'égalité ₃F₂(¼, ½, ¾; 1, 1; 256x) = Π₀(x).

**Ce n'est pas une découverte**, et elle **ne dit rien sur la famille de 𝓛₅** : la famille quartique a un réseau transcendant de
rang 3, 𝓛₅ en a un de rang 5.

**Verdicts.**
- « identifié » si l'écart est inférieur à 10⁻³⁰⁰ ;
- « non identifié » sinon.

**Contrôle négatif.** À x = 1/2305, l'écart doit dépasser 10⁻¹⁰.

### E3 — Le point x = 1/2304 est-il un point CM de la famille quartique ?

**Construction.**
- Paire de Frobenius en x = 0 :
  - Π₀ = Σ cₙ xⁿ ;
  - Π₁ = Π₀ log x + Σ cₙ · 4(H_{4n} − H_n) xⁿ, avec cₙ = (4n)!/(n!)⁴.
- Pour 0 < x < 1/256, τ = Π₁ / (2πi Π₀) = i·s, avec s > 0.
- Le groupe de monodromie est Γ0(2)+ (certifié par la boîte à outils). Un point de l'axe imaginaire est CM si et seulement si
  s² ∈ ℚ. Ce critère tient même si la variable modulaire diffère de τ par un facteur rationnel ou par √2.

**Test.** PSLQ sur [1, s²] :
- 150 chiffres pour trouver une relation ;
- coefficients bornés par H = 10⁶ ;
- une relation trouvée doit tenir à 300 chiffres, soit une marge d'au moins 150 chiffres.

**Verdicts.**
- « identifié : s² = p/q » ;
- « non identifié » ;
- **jamais « réfuté »**.

**Contrôles.**
- **Négatifs.** Les arguments x = 1/2000 et x = 1/3000 sont choisis d'avance comme non spéciaux. Résultat attendu : « non
  identifié ». Une relation trouvée à ces points serait rapportée telle quelle, comme anomalie ou comme trouvaille.
- **Interne, de chemin de code.** On fixe s₀² = 2, on résout s(x₀) = s₀, puis on refait le test. Il doit rendre 2. Ce
  **n'est pas** un point CM établi par une source.
- **Positif indépendant : aucun.** Ni le certificat quartique ni une source épinglée ne donnent un point CM de cette famille.
  **Le test CM est donc sans contrôle positif indépendant, et un verdict « non identifié » pèse peu.**

## Écarts par rapport à TE-7 §2.3, déclarés avant le tag

1. **Le test CM principal change.** §2.3 esquissait une recherche PSLQ de log ₂F₁ contre log π, log 2, log 3 et des log Γ(k/N).
   Elle est remplacée par le test de rationalité de s² sur le rapport des périodes. Raison : une valeur CM porte en général un
   préfacteur algébrique, que la base logarithmique ne capte pas. Le test sur le rapport des périodes n'en dépend pas.
2. **E2 est ajouté** (réécriture du premier terme comme période d'une famille connue), avec un résultat attendu et déclaré comme
   tel.
3. **H-Ω2 n'est pas lancée** : S₀ comme période de 𝓛₅ ne fait pas partie de ce pré-enregistrement.

## Lecture des résultats, fixée d'avance

**Si E1 réussit, E2 est « identifié » et E3 est « identifié : s² = p/q » :**
- (N) Le premier terme de Ω est (2π³/√3) fois la période holomorphe de la famille quartique miroir en un point CM.
- (C) Une forme close en valeurs de Γ (Chowla–Selberg) devient alors plausible. Elle serait à établir séparément.
- Rien de cela ne concerne le second terme, 4π S₀.

**Si E3 est « non identifié » :** aucune conclusion, faute de contrôle positif indépendant.

**Statut des résultats.**
- Toute identification est de tier **N** : une identification numérique avec sa marge de chiffres, pas une preuve.
- Producteur = vérificateur.
- Aucune affirmation ne change de tier.

## Amendement 1 (2026-12-10) — correction d'un blocage, à l'aveugle

**Ce qui s'est passé.** Le premier lancement, au tag `prereg/te7c-omega-2026-12-10` (commit `1cb88e8`), a atteint la limite de
temps de 3000 s (code de sortie 124). Il n'a rien écrit ni rien affiché : le script ne sortait ses résultats qu'à la fin. **Aucun
résultat sur la cible n'a été vu.**

**Cause.** Dans le contrôle interne aller-retour, `mp.findroot` utilisait le solveur par défaut (sécante) avec un seul point de
départ. Il place alors son second point en x₀ + 0.25 (source de mpmath, `calculus/optimization.py` : « x1 defaults to
x0 + 0.25 »). C'est hors du rayon 1/256 de la série Π₀, qui ne converge plus : la boucle ne se termine pas.

**Ce qui change**, uniquement dans le script :
- un garde-fou dans `quartic_frobenius`, qui refuse tout x hors de (0, 1/256) ;
- dans l'aller-retour, un solveur à encadrement (`anderson`) sur [1/20000, 1/5000], après une vérification explicite du
  changement de signe ;
- l'écriture du certificat après chaque étape, pour qu'un échec soit localisé et que les résultats déjà obtenus ne soient pas
  perdus ;
- deux contrôles de plus dans `--self-test`, sur des entrées sans rapport avec Ω : l'aller-retour à s₀² = 2, et le garde-fou à
  x = 1/200, qui doit lever une erreur ;
- `PREREG_TAG` pointe désormais vers le nouveau tag.

**Ce qui ne change pas :** les données d'entrée, les hypothèses E1 à E3, les seuils, les contrôles, les règles de verdict et la
lecture fixée d'avance.

**Seule inférence possible sur la cible.** L'endroit du blocage est déduit, pas observé. Si le blocage a bien eu lieu dans
l'aller-retour, le script avait dépassé la branche d'arrêt de E1, ce qui voudrait dire que le contrôle positif n'a pas échoué.
On ne peut rien en déduire sur E2 ni sur E3.

**Gel.** L'amendement est gelé par le tag annoté `prereg/te7c-omega-2026-12-10-amend1`. Le tag d'origine est conservé tel quel.

**Avant ce tag**, `--self-test` sort à 0 avec ses sept contrôles, et `--run` refuse avec le code de sortie 2.

## Ce que ce module ne prouve pas

- Rien sur la famille de 𝓛₅, sur le K3 de la boîte, sur la matière noire, ni sur X₃ ou X₄.
- Une relation PSLQ n'est pas une preuve.
- La formule de Clausen et l'identité ₃F₂ = Π₀ sont attendues, et non épinglées ; E2 les vérifie seulement numériquement en un
  point.

Generated-by: Claude Sonnet 5.5 (2026-12-10) | Verified-by: --self-test (code de sortie 0) avant le tag | Reviewed-by: T0 N
