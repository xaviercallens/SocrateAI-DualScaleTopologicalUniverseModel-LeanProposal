# Résultats TE-7c — Ω et la famille quartique miroir (2026-12-10)

**Pré-enregistrement.** `briefs/PREREG_TE7C_OMEGA_2026_12_10.md`, gelé en deux temps :
- tag `prereg/te7c-omega-2026-12-10`, commit `1cb88e8` ;
- tag `prereg/te7c-omega-2026-12-10-amend1`, commit `034347b`.

**Lancements.**
- Le premier, au tag d'origine, a atteint la limite de temps (code de sortie 124) sans rien produire. La cause et la correction
  sont décrites dans l'« Amendement 1 ». La correction a été faite à l'aveugle.
- Le second, au tag d'amendement, sort à 0, et tous les contrôles se sont comportés comme déclaré (`controls_ok: true`).

**Sortie.** `k3_astro/certificates/K3_ASTRO_TE7C_OMEGA.json`. Le certificat contient le commit et le blob du script au tag ;
`prereg_commit` vaut `034347b…`.

**Paramètres.** 340 chiffres de travail ; PSLQ à 150 chiffres ; confirmation à 300 chiffres ; hauteur maximale 10⁶.

| Test | Verdict | Mesure | Contrôles |
|---|---|---|---|
| **E1** : recalcul de Ω par `eq:Omegahyp` | **contrôle positif réussi** | \|Ω_calculé − Ω_imprimé\| = 2.7·10⁻³⁵ < 5·10⁻³⁵. Ω_calculé = 21.44442951393577451950316676534265557291535… | — |
| **E2** : [₂F₁(1/8, 3/8; 1; 1/9)]² = Π₀(1/2304) | **identifié** | écart 7.1·10⁻³³¹ | contrôle négatif x = 1/2305 : écart 5.0·10⁻⁶ (se comporte comme prévu) |
| **E3** : x = 1/2304 point CM de la famille quartique ? | **identifié : s² = 3/2** | s = 1.224744871391589049098642037352945695982973740328335… ; résidu \|3 − 2s²\| nul à la précision de confirmation (320 chiffres) | négatifs x = 1/2000 et x = 1/3000 : « non identifié » ; aller-retour interne s₀² = 2 : retrouvé |

## Lecture, telle que fixée d'avance

- **(N)** Le premier terme de Ω, (2π³/√3) [₂F₁(1/8, 3/8; 1; 1/9)]², vaut (2π³/√3) fois la période holomorphe de la famille
  quartique miroir de la boîte à outils, prise en x = 1/2304.
  - Ce point a pour paramètre τ = Π₁/(2πi Π₀) = i√(3/2). Il vérifie 2τ² + 3 = 0 : c'est un point CM.
  - Le discriminant attaché dépend de la normalisation du paramètre modulaire, qui n'est pas fixée ici. Avec τ tel quel, la forme
    2τ² + 3 a pour discriminant −24.
  - La monodromie de la famille est Γ0(2)+, certifiée par la boîte à outils.
- **(C)** Une forme close de ce premier terme en valeurs de Γ, de type Chowla–Selberg, devient plausible. Elle est à établir
  séparément ; elle n'a été ni tentée ni pré-enregistrée.
- **Le second terme, 4π S₀(1/4, 1/16), n'est pas touché** : H-Ω2 n'a pas été lancée.

## Ce que ce résultat ne dit pas

- **Ce n'est pas une preuve.** Ce sont des identifications numériques (tier N) avec leur marge de chiffres. L'identité de E2 est
  celle qu'annoncent la formule de Clausen et la réécriture ₃F₂ = Π₀, qui ne sont pas épinglées ; ce n'est pas une découverte.
- **Ce n'est pas le K3 de 𝓛₅.** La famille quartique a un réseau transcendant de rang 3 ; celui du K3 de la boîte (𝓛₅) est de
  rang 5. Rien ne relie ici Ω à 𝓛₅.
- **Le test CM n'a pas de contrôle positif indépendant** (aucun point CM de cette famille n'est établi par une source). Ici le
  verdict est positif, et il est confirmé sur une marge de 170 chiffres.
- **Le reste du programme n'est pas touché.** Rien sur la matière noire, X₃/X₄ ou le sélecteur, et aucun changement de tier.
  Producteur = vérificateur.

Generated-by: Claude Sonnet 5.5 (2026-12-10) | Verified-by: script gelé au tag `prereg/te7c-omega-2026-12-10-amend1`, code de sortie 0, contrôles conformes | Reviewed-by: T0 N
