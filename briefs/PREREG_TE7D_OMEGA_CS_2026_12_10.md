# Pré-enregistrement TE-7d — Le premier terme de Ω a-t-il une forme close en valeurs de Γ (type Chowla–Selberg) ? (2026-12-10)

**Autorisation.** Le 2026-12-10, le propriétaire a répondu « Do a and B and c » à une liste où l'option (b) était : « revenir à
la boîte de McCune–Schwartz : la forme close de Ω (Chowla–Selberg) ou l'endroit où V₄ branche réellement. Chacune demande un tag
de pré-enregistrement ».

**Gel.** Ce fichier et le script `k3_astro/te7d/omega_chowla_selberg.py` sont gelés par le tag annoté
`prereg/te7d-omega-chowla-selberg-2026-12-10`. Le mode `--run` refuse de tourner (code de sortie 2) si le tag manque ou si le
script diffère de sa copie au tag.

**Note parente.** TE-7c (`briefs/RESULTS_TE7C_OMEGA_2026_12_10.md`, tier N) :
- F = ₂F₁(1/8, 3/8; 1; 1/9) vérifie F² = Π₀(1/2304), la période de la famille quartique miroir.
- Le point x = 1/2304 est un point CM : τ = Π₁/(2πi Π₀) = i√(3/2), corps ℚ(√−6), discriminant −24.

## Hypothèse

**(C, à tester).** F est, au signe près, le produit :
- d'un nombre algébrique ;
- d'une puissance de π ;
- de valeurs de Γ en des rationnels de dénominateur |d|, pour un corps quadratique imaginaire de discriminant d.

Attendu d'avance, mais non épinglé : d = −24, à cause de τ. La forme exacte d'un tel énoncé (Chowla–Selberg) n'est pas citée
ici ; le test est une recherche numérique déclarée.

## Test

**Quantité testée.** Pour chaque discriminant fondamental d de la liste D_LIST = {−3, −4, −7, −8, −11, −15, −19, −20, −23, −24},
on pose :
- h = h(d), le nombre de formes réduites, calculé ;
- w, le nombre d'unités (6 pour −3, 4 pour −4, 2 sinon) ;
- χ_d, le symbole de Kronecker ;
- G_d = ∏_{1 ≤ a < |d|, χ_d(a) = +1} Γ(a/|d|).

On teste y(d, m) = F^{2h} · π^{m/2} / G_d^w, pour m entier de −20h à 20h.

**Critère.**
- `mpmath.findpoly` cherche un polynôme entier de degré ≤ 8, à coefficients ≤ 10⁸, à 150 chiffres.
- Une relation trouvée doit tenir à 400 chiffres : résidu relatif < 10⁻³⁵⁰.
- Précision de travail : 460 chiffres.
- **Valeurs écartées sans test.** Une racine non nulle d'un polynôme entier à coefficients ≤ 10⁸ vérifie
  1/(1+10⁸) ≤ |y| ≤ 1 + 10⁸ (borne de Cauchy). Les couples (d, m) qui sortent de cet intervalle sont donc écartés sans test.
  - Leur nombre est rapporté.
  - Une erreur `ValueError` de PSLQ est comptée et rapportée, jamais cachée.
  - Ce garde-fou a été ajouté avant le tag : le premier essai de `--self-test` s'était arrêté sur cette erreur (code de
    sortie 3).

**Verdicts.**
- « identifié » : au moins un couple (d, m) confirmé. Tous les couples confirmés sont rapportés.
- « non identifié » : aucun couple confirmé. Un tel verdict ne vaut que dans cette fenêtre (degré ≤ 8, hauteur ≤ 10⁸, liste de
  d, plage de m).
- **Jamais « réfuté ».**

**Lecture fixée d'avance.**
- Si d = −24 figure parmi les couples confirmés, la forme close de F (donc du premier terme de Ω) s'écrit avec les valeurs
  Γ(k/24) correspondantes.
- D'autres d peuvent aussi apparaître, car les formules de multiplication de Γ relient ces valeurs entre elles. Ils sont
  rapportés comme tels, sans interprétation.
- Si d = −24 n'apparaît pas mais qu'un autre d apparaît, c'est une anomalie, rapportée sans être expliquée.

## Contrôles (ils ne touchent pas la cible et peuvent tourner avant le tag)

- **Positif.** ₂F₁(1/2, 1/2; 1; 1/2) doit être identifié au moins en d = −4. C'est attendu de la théorie lemniscatique, non
  épinglé.
- **Négatif.** ₂F₁(1/8, 3/8; 1; 1/10), point choisi d'avance comme non spécial, ne doit être identifié nulle part. S'il l'est,
  les verdicts de la cible sont nuls.
- **Machinerie.** `findpoly` retrouve x⁴ − 10x² + 1 pour √2 + √3, et rien pour π. Chaque rangée de caractère χ_d se somme à 0
  (caractère impair).

## Ce que ce module ne prouve pas

- Une identification numérique (tier N) n'est pas une preuve. Producteur = vérificateur.
- Le second terme de Ω, 4π S₀(1/4, 1/16), n'est pas touché.
- Rien sur la famille de 𝓛₅, sur le K3 de la boîte, sur la matière noire, ni sur X₃ ou X₄.

Generated-by: Claude Sonnet 5.5 (2026-12-10) | Verified-by: --self-test avant le tag | Reviewed-by: T0 N
