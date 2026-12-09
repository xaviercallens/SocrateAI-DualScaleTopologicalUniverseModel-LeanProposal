# Pivot K3-Astro — décembre 2026 : surfaces K3 des intégrales de Feynman de la diffusion de trous noirs

**Statut : brouillon soumis au propriétaire.**
- Rien n'est gelé.
- Aucun module existant n'est modifié.
- Les énoncés Lean sont des propositions, sans preuve.

Chaque affirmation porte son tier :
- **L** : littérature épinglée, avec fichier et page ;
- **X** : tier X au sens de la directive. Le RAPPORT (§0) et le CLAUDE.md de ce dépôt réservent X au calcul flottant ; or ce
  calcul est exact (SymPy, rationnels, aucun flottant). Producteur = vérificateur ;
- **C** : raisonnement de l'agent.

Rien ici n'est de tier A.

**Pas de pré-enregistrement.** Le RAPPORT demande un tag git de pré-enregistrement avant toute expérience numérique. Ce calcul a
été exécuté sur l'instruction directe de la directive, sans tag : vous ne m'avez pas délégué de tag. Ce n'est pas une expérience au
sens d'un test d'hypothèse (aucun seuil, aucune issue attendue fixée d'avance hors contrôles), mais le point vous revient.

**Le socle n'est pas touché** : aucun fichier existant n'est modifié par ce module.
- **« Stream 1 v5 ».** C'est le dépôt Zenodo v5 du 8 octobre 2026 (10.5281/zenodo.23248582, `README.md` ligne 21,
  `.zenodo.json`).
- **Les fichiers du gabarit.** Ce sont `Agora/SymSquare.lean`, `Agora/Sequences/PartnerOperators.lean` et
  `Agora/Sequences/CooperRecurrences.lean`. Ils sont identiques entre le tag `v0.27-paper-addendum-2026-10-08` et `origin/main`
  `3cddac4` (`git diff` vide). Le gabarit utilisé ici est donc celui de la v5.
- **cooper_s7 et cooper_s10** sont présents dans ce dépôt.
- **c_10(d)** n'a pas été localisé dans ce dépôt par `git grep "c_10"`. Il est conservé au sens où rien n'y touche.

Fichiers du module :

| Fichier | Rôle |
|---|---|
| `papers/foundations/k3_astro_pf_extracts.md` | étape 1 : extraits, pages, empreintes sha256, licences |
| `k3_astro/check_k3_astro_symsquare.py` | étape 2 : vérificateur exact, avec contrôles positifs et négatifs |
| `k3_astro/certificates/K3_ASTRO_SYMSQUARE.json` | étape 2 : certificat écrit par le vérificateur |
| `k3_astro/PROPOSED_STATEMENTS.lean` | étape 3 : brouillon d'énoncés (`def … : Prop`), non gelé |
| `k3_astro/README.md` | pointeur et limites |

Commande de vérification : `python3 k3_astro/check_k3_astro_symsquare.py`. Elle sort en 0 si et seulement si tous les attendus
sont tenus ; `--no-write` n'écrit pas le certificat. Deux exécutions successives donnent un certificat identique octet pour octet
(vérifié par `cmp`).

## 1. Épinglage (tier L) : ce que les sources contiennent vraiment

La directive demandait les opérateurs d'ordre 3 de deux sources ; aucune ne les imprime.

**arXiv:2505.10274 (Brammer et al.), §3.2.1 p. 24 et §3.2.2 p. 28.**
- Ce qui y est imprimé : des intégrales de singularité dominante, éq. (3.15) et (3.26). Ce sont des racines carrées de
  polynômes de degré 6 en deux variables.
- Pour les opérateurs, l'article renvoie à ses références [77, 78, 82] et [81].
- La recherche de notation d'opérateur (θ, d/dx) dans tout le texte ne trouve qu'un système d'ordre 1, ∂ₓI = A I (p. 7).

**arXiv:2502.15325 (Duhr).**
- Ce qui y est imprimé : le réseau transcendant T = H ⊕ ⟨12⟩ du cas banane à trois boucles et masses égales (éq. (5.7)).
- Aucun opérateur n'y figure.

Les opérateurs sont donc pris dans deux sources supplémentaires, épinglées à côté des trois demandées :

| Opérateur | Source imprimée | Recoupement |
|---|---|---|
| K3 n°1 (4PM ; 5PM 1SF diagrammes 4, 5, 6 ; 2SF diagrammes 38, 39) | KNSP arXiv:2401.07899 éq. (8), p. 4 — la réf. [81] de Brammer | Vanhove arXiv:2612.06116 éq. (54), p. 34, en variable x |
| K3 n°2 (5PM 2SF, diagramme 40, parité paire) : l'opérateur d'Apéry | KNSP éq. (14), p. 5 | Vanhove éq. (68), p. 38 ; partenaire (69) |
| K3 de réseau U ⊕ ⟨12⟩ (banane à masses égales) | Bloch–Kerr–Vanhove arXiv:1406.2664 éq. (2.2.2), p. 9 — la réf. [39] de Duhr | aucune seconde source |

- **Transcription.** Les formules sont relevées sur des images de pages, pas sur la sortie de `pdftotext`, qui perd les
  exposants.
- **Correction des attributions.** Elle est écrite en tête du fichier d'extraits ; rien n'est remplacé en silence.
- **Références de revue.** Elles ne sont pas vérifiées : les pages arXiv de Brammer et de Duhr ne donnent pas la référence
  « JHEP 2025 ».
- **PDF dans le dépôt public.** Seuls les deux PDF sous licence CC BY y sont : Vanhove et KNSP.
- **Les trois autres PDF.** Brammer, Duhr et BKV sont diffusés par arXiv sous licence non exclusive. Ils sont gardés sur le
  disque de données (`/mnt/disks/disk-socrateai-local-1/k3_astro_sources_2026-12/`), avec leur empreinte. Décision du
  propriétaire, le 9 décembre 2026 : ne pas les verser.

## 2. Test de factorisation (tier X, exact)

Le critère d'Almkvist–van Straten (arXiv:2103.08651, pp. 4-5) est appliqué à chaque opérateur, sous forme unitaire
D³ + a₂D² + a₁D + a₀ :

  W = (1/3)a₂″ + (2/3)a₂a₂′ + (4/27)a₂³ + 2a₀ − (2/3)a₁a₂ − a₁′.

C'est la formule de `scripts/check_C3_symsquare.py`, qui n'est pas modifié.

Le partenaire L₂ = D² + pD + q est **forcé** : p = a₂/3, puis q = (a₁ − 2p² − p′)/4. La condition W ≡ 0 est exactement
l'équation restante a₀ = 4pq + 2q′. On a donc L₃ = P·Sym²(L₂), où P est le coefficient dominant de L₃.

### 2a. Résultats

Les valeurs du tableau sont lues dans `k3_astro/certificates/K3_ASTRO_SYMSQUARE.json`.

| Opérateur | W | L₂ forcé, comparé à l'imprimé | Instance du gabarit de Stream 1 (a, b, c, d) |
|---|---|---|---|
| K3 n°1, KNSP (8), variable z = x² | 0 | égal à l'opérateur de Legendre θ² − z(θ+½)² **seulement après la jauge y ↦ z^{1/4}·y** ; pas égal tel qu'imprimé | (2, 1, 4, 0), après la jauge y = z^{1/2}·F et z = 2w |
| K3 n°1, Vanhove (54), variable x | 0 | **égal** à Vanhove (55) | — (même opérateur : (54) est le tiré en arrière de KNSP (8) par z = x², avec y_KNSP = x·y₍₅₄₎) |
| K3 n°2, Apéry, KNSP (14) = Vanhove (68) | 0 | **égal** à Vanhove (69) | (17, 5, 1, 0), sans jauge ni changement de variable |
| K3 U ⊕ ⟨12⟩, BKV (2.2.2), variable t | 0 | rien à comparer : aucun L₂ imprimé en t | (10, 4, 64, 0), après t = 1/z et la jauge y = z·F |

Quatre recoupements de transcription :
- les deux écritures de la K3 n°1 sont cohérentes entre elles ;
- les deux écritures d'Apéry sont identiques ;
- les fonctions `partnerP2/P1/P0` de `PartnerOperators.lean`, évaluées en (17, 5, 1, 0), redonnent Vanhove (69) ;
- la formule de Sym² de la note b de Vanhove (p. 35) est celle de `symSquare` dans `Agora/SymSquare.lean`. Ce dernier point
  est un accord entre une source et notre codage (tier L), pas une preuve.

### 2b. Contrôles

| Contrôle | Attendu | Obtenu |
|---|---|---|
| Sym²(D²+1), Sym²(D²+D) (les tests de référence de `SymSquare.lean`) | D³+4D, D³+3D²+2D | identique |
| gabarit de Stream 1 avec (a, b, c, d) symboliques | W ≡ 0 (E-004) | W ≡ 0 |
| D³ + 1 | W ≠ 0 | W = 2 |
| Apéry + z·θ | W ≠ 0 | W ≠ 0 |
| banane avec t − 4 mal recopié en t − 5 | W ≠ 0, et pas une instance du gabarit | les deux |

Les deux derniers contrôles montrent qu'une erreur de recopie ou une perturbation est détectée.

### 2c. Singularités, comparées au gabarit de Stream 1

Les schémas de Riemann sont calculés exactement, dans la variable du gabarit. Les exposants sont **rapportés, pas lus** : ni ici
ni ailleurs on n'en tire de type de Kodaira (point 3 du registre de K3-DarkMatter).

| Opérateur | Points finis hors 0, exposants | Exposants en 0 | Exposants en ∞ |
|---|---|---|---|
| cooper_s7 (13, 4, −27, 3) | −1 et 1/27 : (0, ½, 1) | (0, 0, 0) | (1, 2/3, 4/3) |
| cooper_s10 (6, 2, −64, 4) | −1/4 et 1/16 : (0, ½, 1) | (0, 0, 0) | (1, 3/4, 5/4) |
| s18 (14, 6, 192, −12) | 1/12 et 1/16 : (0, ½, 1) | (0, 0, 0) | (1, 3/4, 5/4) |
| K3 n°2, Apéry (17, 5, 1, 0) | 17 ± 12√2 : (0, ½, 1) | (0, 0, 0) | (1, 1, 1) |
| banane (10, 4, 64, 0), en t | 4 et 16 : (0, ½, 1) | (0, 0, 0) | (1, 1, 1) |
| K3 n°1, KNSP (8), en z | 1 seul : (0, 0, 0) | (½, ½, ½) | (½, ½, ½) |
| K3 n°1, Vanhove (54), en x | −1 et 1 : (0, 0, 0) | (0, 0, 0) | (2, 2, 2) |

Ce que montre la comparaison (tier X pour les exposants, tier C pour la lecture structurelle) :
- **Même forme pour les trois opérateurs de Stream 1.** Deux points finis d'exposants (0, ½, 1), un point d'exposants égaux
  en 0, et des exposants distincts en ∞.
- **Apéry et la banane.** Même forme en 0 et aux points finis, mais exposants égaux (1, 1, 1) en ∞.
- **K3 n°1.** C'est le cas dégénéré du gabarit, c = a². Son coefficient en θ³ a une racine double, donc un seul point fini
  hors 0, et ses trois exposants sont égaux en chacun de ses trois points singuliers.

Le vérificateur calcule aussi c − a², qui vaut −¼ du discriminant du coefficient en θ³ (1 − 2az + cz²). Cette quantité dépend de
l'échelle de z : **ce n'est pas un discriminant de réseau**, et aucune lecture n'en est faite.

### 2d. Groupes de monodromie (tier L seulement ; non calculés, non réconciliés)

| Objet | Groupe cité | Source |
|---|---|---|
| partenaire de la K3 n°1 (pinceau de Legendre) | Γ₀(4) | KNSP p. 4 ; Vanhove, légende du tableau 2, p. 38 |
| partenaire de la K3 n°2 | aucun cité dans les sources épinglées | — |
| famille banane de BKV (H²_var) | Γ₁(6)⁺³ | BKV pp. 4 et 27 |
| familles de réseau T = U ⊕ ⟨2n⟩ (n = 6 pour U ⊕ ⟨12⟩) | contenu dans Γ₀(n)⁺, « not necessarily » égal | Duhr, p. imprimée 21 |
| cooper_s7, cooper_s10 (gabarit de Stream 1) | aucun groupe cité ici ; voir la note ci-dessous | registre K3-DarkMatter, point 3 ; TODO de K3-DarkMatter, enregistrement D3 du 2026-12-05 |

**Note sur la dernière ligne.** Le registre de K3-DarkMatter (point 3) ne nomme pas de groupe de monodromie. Il dit que les lieux
singuliers finis de cooper_s7 et de cooper_s10 « are order-2 elliptic points of the X₀(n)+ modular curve, not Kodaira
degenerations ». L'enregistrement D3 du 2026-12-05 précise : « The s10 curve is Γ₀(10)\*, the memo's "Γ₀(10)+" in Conway–Norton
notation. » Ce sont des énoncés sur une courbe modulaire, cités comme tels, et non des groupes de monodromie.

**Les exposants « + » ne se comparent pas tels qu'imprimés.** Chaque source a sa notation :
- chez Duhr (pp. 21-22), Γ₀(n)⁺ est engendré par Γ₀(n) et « the images of Atkin-Lehner involutions », au pluriel ;
- chez BKV, Γ₁(6)⁺³ ajoute la seule involution d'indice 3 ;
- dans le mémo, « Γ₀(10)+ » est, selon D3, Γ₀(10)\* en notation de Conway–Norton.

Rien de cela n'est réconcilié ici. Les groupes cités ne sont pas comparés entre eux : il faudrait les calculer, et ce n'est pas
fait. En particulier, BKV (Γ₁(6)⁺³) et Duhr (contenu dans Γ₀(6)⁺, sans garantie d'égalité) ne sont pas mis en regard.

## 3. Préparation Lean 4 (tier A visé, rien d'acquis)

`k3_astro/PROPOSED_STATEMENTS.lean` propose des énoncés pour validation humaine. Ce sont des `def … : Prop`, pas des théorèmes :
le fichier n'affirme rien et ne contient ni `sorry` ni `axiom`.

**Le théorème appliqué** est la forme θ de `PartnerOperators.lean` : `partner_res3`, `partner_res2`, `partner_res1` et
`partner_res0`, valables pour tout `CooperRecurrenceParams`. L'API en D de `SymSquare.lean` (`IsSymSquareOf`) ne convient pas :
elle exige des coefficients polynomiaux, or les formes unitaires des deux opérateurs ont des coefficients rationnels (le piège
E-006). Elle ne sert qu'au contrôle négatif N1.

| Énoncé proposé | Contenu | Lien à l'opérateur imprimé |
|---|---|---|
| `Statement_K3n1_symSquare` | les quatre identités θ pour (2, 1, 4, 0) | via la jauge z^{1/2} et z = 2w : **SymPy seulement** |
| `Statement_K3n1_operator`, `…_partner` | coefficients explicites de l'instance et de son partenaire, P₂ = (1 − 2w)² | idem |
| `Statement_K3n2_symSquare` | les quatre identités θ pour (17, 5, 1, 0) | direct |
| `Statement_K3n2_operator` | coefficients θ par θ = développement de KNSP (14) / Vanhove (68) | entièrement en Lean |
| `Statement_K3n2_partner` | partenaire = Vanhove (69), coefficient par coefficient | entièrement en Lean |
| `Statement_negative_control_D3_plus_1` (N1) | `¬ ∃ L2, IsSymSquareOf ⟨0,0,1⟩ L2` : D³ + 1, de W = 2, n'est le Sym² d'aucun opérateur unitaire | contrepartie exacte du contrôle W ≠ 0 |
| `Statement_negative_control_perturbed_Apery` (N2) | Apéry + z·θ n'a aucun partenaire satisfaisant les quatre identités θ | contrôle du codage θ ; plus faible que N1, c'est écrit dans sa docstring |

Deux définitions nouvelles sont proposées : `ThetaResiduals` et `ThetaSymSquareInstance`. Elles ne font que nommer la conjonction
déjà prouvée dans `PartnerOperators.lean` ; ce sont néanmoins de nouvelles définitions, soumises à validation au même titre que
les énoncés.

**Où iraient les énoncés validés.** Le RAPPORT (§0) et le CLAUDE.md de ce dépôt disent que les énoncés sont gelés dans
`Statements.lean`. **Ce fichier n'existe pas sur `origin/main`** (`git grep` ne le trouve que dans ces deux textes). L'emplacement
des énoncés validés est donc à décider par vous ; ce module ne crée pas `Statements.lean` de lui-même.

**Observation, pour votre décision.** Les énoncés 1 et 2 sont des instances de théorèmes génériques déjà prouvés. Une fois
validés, leur preuve devrait être l'instanciation `partner_res* k3n*_params`. Le résultat de la compilation et de cet essai de
preuve hors dépôt est consigné au §5.

## 4. Ce que ce module ne prouve pas

1. **Rien sur la physique.** Ni amplitude, ni observable d'onde gravitationnelle, ni lien avec la matière noire ou le programme
   K3-DarkMatter. Que ces K3 apparaissent dans des intégrales de Feynman relève de la littérature (tier L). Que leurs périodes
   survivent dans un observable n'est pas établi par les sources elles-mêmes : Vanhove, §8, p. 40, distingue explicitement
   « integral geometry » et « observable geometry ».
2. **Aucune sélection.** W ≡ 0 vaut identiquement sur tout le gabarit (E-004). Que les trois opérateurs en soient des instances
   ne distingue aucune surface. Ce n'est pas non plus un lien nouveau entre trous noirs et suites de Cooper : le gabarit est une
   famille à quatre paramètres d'opérateurs carrés symétriques, et l'opérateur d'Apéry y figure de façon classique.
3. **Aucune preuve Lean.** Les énoncés sont des brouillons, et rien n'est de tier A.
   - Même prouvés, les énoncés n°1 porteraient sur l'instance du gabarit. Le passage à l'opérateur imprimé (jauge, changement
     de variable) resterait vérifié par SymPy seulement.
   - Le critère W ≡ 0 sur les opérateurs imprimés n'est pas formalisé.
4. **Aucun groupe de monodromie n'est calculé.** Ceux du §2d sont cités, non comparés.
5. **Aucun lien avec X₃, X₄, cooper_s7, cooper_s10 ou c_10(d).** Aucun réseau n'est calculé pour les K3 n°1 et n°2. Le rang de
   Picard 19 est cité (tier L : KNSP p. 5, Vanhove p. 38, BKV p. 27). L'identification de la famille de BKV avec le cas à masses
   égales de Duhr repose sur la citation de Duhr (tier C) ; les variables n'ont pas été comparées.
6. **Aucune lecture de Kodaira**, pour aucun exposant, à aucun point.
7. **c − a² n'est pas un invariant de réseau.** Les valeurs du certificat ne se lisent pas comme des discriminants.
8. **Transcriptions.** Celles des K3 n°1 et n°2 sont recoupées par deux sources. Celle de la banane n'a qu'une source, et son
   contrôle par faute de frappe montre seulement qu'une erreur de ce type serait détectée.
9. **Producteur = vérificateur** pour tout le calcul. Un seul système (SymPy) ; aucune relecture tierce.
10. **Bibliographie.** Les références de revue (JHEP) ne sont pas vérifiées, et les trois PDF sous licence arXiv non exclusive ne sont pas versés ; voir §1.

## 5. Compilation du brouillon, et essai de preuve hors dépôt

**Compilation du brouillon.** Commande : `lake env lean -DmaxHeartbeats=1000000 k3_astro/PROPOSED_STATEMENTS.lean`, avec `.lake`
lié au cache du dépôt principal. Les trois fichiers importés sont identiques à `origin/main` (vérifié par `cmp`).
- `lean` sort en 0, sans aucun message.
- La porte G2 (`tools/sorry_grep.py` de LeanMaster, qui ignore commentaires et chaînes) sort en 0 sur `k3_astro/`.
- Sur une copie du dossier où j'ai ajouté un `sorry`, G2 sort en 1 : la porte sait passer au rouge.
- Le brouillon ne contient aucun théorème : l'audit des axiomes (G3) n'a donc rien à examiner et n'a pas été lancé.

**Essai de preuve, dans un fichier temporaire hors dépôt.** Il ne vaut pas preuve, et rien n'est versé : les énoncés ne sont pas
validés, et c'est vous qui les validez.
- Les six énoncés positifs se ferment :
  - `Statement_K3n1_symSquare` et `Statement_K3n2_symSquare` par `⟨partner_res3 _, partner_res2 _, partner_res1 _, partner_res0 _⟩` ;
  - les quatre énoncés de coefficients par `simp` puis `ring`.
- N1 (D³ + 1) se ferme à partir de la définition de `symSquare`.
- N2 (Apéry perturbé) se ferme au second essai : on dérive l'identité sur 4·P₀ et l'on obtient X = 0. Le premier essai avait
  échoué sur une manipulation de constantes `C`, sans rapport avec l'énoncé.
- Producteur = vérificateur ; aucune relecture tierce.

## 6. Suite (9 décembre 2026) : nouveauté, intégralité, et verdict sur le pivot

### 6a. Nouveauté : deux des trois instances sont classiques

Le tableau p. 2 de Gorodetsky (arXiv:2102.11839 v2, déjà épinglé : `refs/cooper_sequences.md`) liste les deux instances
suivantes :
- (10, 4, 64), sous le nom « (α) Domb numbers » ;
- (17, 5, 1), sous le nom « (γ) Apéry numbers ».

`k3_astro/check_k3_astro_integrality.py` vérifie terme à terme, jusqu'à N = 60, que la série d'ordre 3 de (10, 4, 64, 0) est
Σ C(n,k)² C(2k,k) C(2n−2k,n−k), et que celle de (17, 5, 1, 0) est Σ C(n,k)² C(n+k,k)². **Que la banane et l'opérateur d'Apéry
appartiennent au gabarit est donc connu**, et ce n'est pas un lien découvert ici. L'instance (2, 1, 4, 0) de la K3 n°1, où
c = a², ne figure pas dans ce tableau.

### 6b. Intégralité : une donnée qui varie d'une instance à l'autre (tier X, PASS(N) seulement)

La règle a été fixée avant le calcul : la variable est celle du gabarit, et le premier terme vaut 1. Aucun tag de pré-enregistrement
n'a été posé (voir l'en-tête).

| Instance | Série d'ordre 3 | Partenaire L₂ |
|---|---|---|
| s7 (contrôle) | PASS(60) | PASS(60) |
| s10, s18 (contrôles) | PASS(60) | non entier en n = 2 (concorde avec `s10_partner_two_not_integral` et `s18_partner_two_not_integral`) |
| K3 n°1 (2, 1, 4, 0), variable w | non entier en n = 2 | non entier en n = 1 |
| K3 n°2, Apéry (17, 5, 1, 0) | PASS(60) | non entier en n = 1 |
| banane, Domb (10, 4, 64, 0) | PASS(60) | PASS(60) |

**Après coup**, et seulement après avoir vu ces résultats, j'ai cherché la plus petite échelle μ qui rend la série entière
(μⁿ·coefficient, jusqu'à N = 60). Pour le partenaire :

| Instance | μ |
|---|---|
| s7 | 1 |
| s10 | 2 |
| s18 | 2 |
| Apéry | 4 |
| K3 n°1 | 8 |
| banane | 1 |

Pour la série d'ordre 3, μ vaut 1 partout, sauf pour la K3 n°1, où μ = 8.

Ces valeurs de s7, s10 et s18 **reproduisent** une note déjà présente : `K3_CRITERIA.md`, C3, règle AM-2 (D8′), qui donne la même
constante avec PASS(160). Cette constante y est « reported as an attribute, never used as a gate and never scored ». Elle ne
classe donc rien, ici non plus.

Un défaut mineur, antérieur à ce module, est signalé sans être corrigé : la docstring de `s18_P2` dans `PartnerOperators.lean`
(« s7 is the ONLY one … integral ») ne précise pas que l'énoncé vaut dans la normalisation de Cooper. La directive interdit de
modifier les modules existants ; la correction (une note de divulgation à sa place) vous revient.

### 6c. Verdict sur le pivot (tier C, avis de l'agent)

- **Ce qu'il a apporté de réel.**
  - Une correction de sources : deux des trois articles cités n'impriment pas les opérateurs demandés.
  - L'épinglage de cinq sources, avec des transcriptions recoupées.
  - La confirmation que trois géométries publiées en physique de la diffusion sont des instances du même gabarit d'opérateurs
    que nos candidats.
- **Ce qu'il ne pouvait pas apporter, par construction.**
  - Une sélection, puisque W ≡ 0 vaut partout.
  - Une nouveauté sur l'appartenance au gabarit : deux instances sur trois sont classiques.
  - De la physique.
- **Son coût.** De nouvelles décisions pour vous (énoncés, emplacement du gel, tier, pré-enregistrement), qui s'ajoutent au tag de
  `SELECTOR.md` et aux PR ouvertes. C'est votre temps, et non le calcul, qui limite aujourd'hui le programme.
- **Recommandation.**
  - Garder le pivot, étroit et subordonné au gel du sélecteur.
  - Ne le poursuivre que sur des quantités qui diffèrent d'une instance à l'autre et qui se calculent : réseau transcendant,
    intégralité comme simple attribut, monodromie calculée.
  - Ne jamais traiter ces K3 comme des candidats du programme.

## 7. Après vos réponses du 9 décembre : énoncés validés, lignes CY3, réseau transcendant

### 7a. Énoncés 2′, 2″ et N1 : validés par vous, prouvés

Vous avez validé ces trois énoncés seulement (« 2′, 2″ et N1 seulement »). Ils sont prouvés dans `k3_astro/K3AstroValidated.lean` :
`k3n2_operator`, `k3n2_partner` et `negative_control_D3_plus_1`. Chaque énoncé y est recopié à l'identique du brouillon, et
déplié pour que le type du théorème en montre le contenu.
- `lake env lean k3_astro/K3AstroValidated.lean` sort en 0, avec un seul avertissement de style (`<;>`).
- `#print axioms`, lancé sur une copie hors dépôt, donne pour chacun des trois théorèmes : `propext`, `Classical.choice`,
  `Quot.sound`.
- Producteur = vérificateur ; aucune relecture tierce.
- Le fichier n'est importé par aucune cible, et le lakefile n'est pas modifié. L'emplacement définitif des énoncés gelés reste
  à décider, puisque `Statements.lean` n'existe pas.
- Les cinq autres propositions restent des brouillons non validés dans `PROPOSED_STATEMENTS.lean`.

Ces théorèmes font entrer dans le noyau **la transcription** de Vanhove (68)/(69) = KNSP (14), et un contrôle négatif. Ils ne
sélectionnent rien, et ne disent rien de la physique.

### 7b. Lignes CY3 du tableau 2 de Vanhove (tier X, exact ; vérificateur écrit par un agent et relancé par moi)

`k3_astro/check_k3_astro_cy3.py` sort en 0 ; son certificat est `k3_astro/certificates/K3_ASTRO_CY3.json`, identique octet pour
octet sur deux exécutions.

Opérateurs :
- L1⁽⁴⁾ = θ⁴ − 2⁸z(θ + ½)⁴ : Vanhove (70) = KNSP (10) ;
- L2⁽⁴⁾ : Vanhove (72) = KNSP (17), avec le changement de variable (71).

Les deux sources ont été relevées sur images, chacune séparément ; elles concordent.

| Affirmation publiée | Résultat |
|---|---|
| L1⁽⁴⁾ est le produit de Hadamard de Legendre par lui-même (KNSP p. 5 ; Vanhove p. 38) | **vérifié**, PASS(50) : la série holomorphe est Σ C(2n,n)⁴ zⁿ, carré coefficient par coefficient de la série de Legendre en w = 2⁸z |
| point MUM en z = 0 | vérifié pour les deux opérateurs : exposants (0, 0, 0, 0) |
| symboles de Riemann (A1), (A2) de KNSP | **concordent** avec les schémas calculés : L1⁽⁴⁾ a {0, 1, 1, 2} en 1/256 et {½ ×4} en ∞ ; L2⁽⁴⁾ a {0, ½, 3/2, 2} en 1/1024 et {½ ×4} en ∞ |
| autoadjonction CY, éq. (6) de KNSP, avec la règle ∂c/c = 2a₃/(n+1) | vérifiée pour les deux opérateurs, avec c donné par la règle : c ∝ z³(1 − 2⁸z), et z³(1 − 2¹⁰z) |
| c(z) = 16/(z³(1 − 2⁸z)) **tel qu'imprimé** (KNSP p. 5) | **ne vérifie pas (6) telle qu'imprimée.** Il vérifie l'ordre inverse, c∘L* = L∘c ; c'est (à une constante près) l'inverse du c de la règle. Vérifié indépendamment par moi. L'exemple K3 de KNSP, (8) avec c = 4/(z(1 − z)²), suit le même schéma. **Lecture retenue : une différence de convention (c contre 1/c), pas une erreur sur l'opérateur.** |
| intégralité : période, q(z), z(q), nombres d'instantons n_d | PASS(50) pour les deux opérateurs. κ a été fixé **avant** le calcul des n_d : κ = 16 pour L1⁽⁴⁾ (lu au numérateur du c imprimé), κ = 4 pour L2⁽⁴⁾ (affirmation de KNSP). Premiers n_d : 512, 9728, … pour L1⁽⁴⁾ ; −640, −27680, … pour L2⁽⁴⁾. **Limite :** avec κ = 1, les n_d sont déjà entiers jusqu'à l'ordre 50, donc l'intégralité **ne teste pas** κ = 4 ni κ = 16 ; ces valeurs restent des données d'entrée. |
| χ = 80, γ = κ(6m − 5) pour L2⁽⁴⁾ | **non vérifiés** : il faudrait une continuation analytique jusqu'au point conifold, qui n'est pas faite |

Contrôles :
- 48 → 49 dans le facteur en z¹ de L2⁽⁴⁾ casse (6).
- 7 → 8 laisse (6) vraie, puisque les termes en θ⁰ s'annulent dans (6), mais rend les n_d non entiers dès d = 3.
- Le carré de Hadamard du pinceau (⅓, ⅔) ne redonne pas L1⁽⁴⁾, quelle que soit l'échelle.
- 2⁸ → 2⁷ casse l'identité de Hadamard et l'intégralité.

Hors directive K3 : c'est vous qui avez demandé ces lignes le 9 décembre. Rien sur la physique, et l'intégralité ne vaut
qu'à ordre fini.

### 7c. Réseau transcendant : **non obtenu** ; le pipeline U1 ne couvre pas ces familles

Vous avez demandé de calculer le réseau plutôt que de le citer. J'ai fait tourner sur les trois familles le pipeline U1 de
K3-DarkMatter (`checkers/check_U1_lattice.py`), celui qui a produit U ⊕ ⟨14⟩ pour cooper_s7 et U ⊕ ⟨20⟩ pour cooper_s10. Le pilote
est `k3_astro/check_k3_astro_lattice.py`, et le certificat `k3_astro/certificates/K3_ASTRO_LATTICE.json`.

**Mode opératoire.**
- Le fichier du pipeline n'est pas modifié ; son sha256 est consigné dans le certificat.
- Les récurrences des trois familles sont dérivées des paramètres du gabarit. Le convertisseur redonne exactement les entrées s7
  et s10 épinglées dans les refs de K3-DarkMatter.
- Sur les mêmes chemins qu'à l'origine, s7 redonne 2n = 14 et s10 redonne 2n = 20.

**Résultat : aucune des trois familles n'aboutit.** Le pipeline refuse chacune bruyamment, sur une hypothèse qu'il tient de s7 et
de s10.

| Famille | Arrêt | Hypothèse du pipeline mise en défaut |
|---|---|---|
| K3 n°1 (2, 1, 4, 0) | étape 2 : « expected 2 finite loci, got [1/4] » | deux points singuliers finis ; ici c = a², un seul point double |
| K3 n°2, Apéry (17, 5, 1, 0) | étape 2 : TypeError sur 17/4 − 3√2 | points singuliers rationnels ; ici ils sont irrationnels (17 ± 12√2 avant changement d'échelle) |
| banane, Domb (10, 4, 64, 0) | sur le chemin d'origine : pas de fin en 50 min ; avec la variante déclarée : étape 3, « infinity indicial equation not order 2 » | des chemins sur l'axe réel suffisants (faux ici : les deux points, 1/16 et 1/4, sont positifs), et un infini qui n'est pas un point MUM (faux ici : exposant double) |

**La variante de chemins.**
- Pour la banane, j'ai remplacé à l'exécution la fonction `build_loops`. La variante passe par le demi-plan supérieur lorsqu'un
  autre point singulier se trouve sur le segment réel.
- Elle n'est active que dans ce cas. Pour s7 et s10, les chemins d'origine sont conservés, et c'est vérifié.
- Avec elle, l'étape 2 aboutit sur la banane ; l'étape 3 refuse ensuite.
- Je ne suis pas allé plus loin : adapter l'étape 3 à un infini MUM, ou l'étape 2 à des points irrationnels ou à un point
  unique, reviendrait à réécrire la partie mathématique du pipeline.

**Conséquence.** La valeur H ⊕ ⟨12⟩ de Duhr pour la banane reste **citée (tier L), non recoupée**, et aucun réseau n'est calculé
pour les K3 n°1 et n°2.

Ce résultat est négatif, mais il nous apprend quelque chose : la chaîne de réseau du programme n'a été écrite et contrôlée que
pour la forme des singularités de s7 et s10.

## 8. Décisions du 9 décembre (second tour) et proposition de gel

**Vos décisions, textuellement.**
- « Ok on garde le pivot et la s10 en backup » : le pivot K3-Astro continue, et cooper_s10 est gardé en réserve.
- « Je valide les 8 énoncés et définitions nouvelles » : les huit énoncés, ainsi que `ThetaResiduals` et
  `ThetaSymSquareInstance`, sont validés.
- « Crée le statements.lean et propose les gels des énoncés » : fait ; voir ci-dessous.
- « Accepte tier X sans pré-enregistrement » : l'étiquette tier X vaut pour les calculs exacts de ce module, et l'absence de
  tag de pré-enregistrement est acceptée. Cela remplace les réserves des §0 et §6.
- « Prépare pour chaque travaux d'autres chercheurs notre contribution … et un article » : brouillons dans
  `docs/k3_astro_outreach/`, non envoyés.

**`Statements.lean` (racine du dépôt), créé.**
- Il contient les douze déclarations validées, recopiées à l'identique de `k3_astro/PROPOSED_STATEMENTS.lean` : deux définitions
  de vocabulaire, deux jeux de paramètres et huit énoncés. Seuls l'espace de noms et les docstrings changent.
- Aucun théorème, ni `sorry` ni `axiom`.
- Les preuves sont dans `k3_astro/K3AstroProofs.lean`. Chaque théorème y a pour type exactement un `Statement_*`, de sorte qu'on
  ne peut pas affaiblir un énoncé du côté des preuves.
- Construction : `k3_astro/build_k3_astro.sh`, sans modifier le lakefile. Elle sort en 0, et `#print axioms` donne, pour chacun
  des huit théorèmes : `propext`, `Classical.choice`, `Quot.sound`.
- `k3_astro/K3AstroValidated.lean` (2′, 2″, N1) est retiré : son contenu est intégré à `K3AstroProofs.lean`.

**Proposition de gel (votre acte ; je ne pose pas de tag).**
1. **Le verrou proposé.** C'est `k3_astro/STATEMENTS_LOCK_PROPOSED.json`, produit par l'outil `tools/statement_lock.py` de
   LeanMaster. Il porte sur les 12 déclarations, corps compris, commentaires exclus.
   - Le dépôt a déjà un `docs/statement_lock.json`, pour d'autres déclarations ; je ne l'ai pas modifié.
   - L'outil a été testé sur une copie : `--check` sort en 0 sur le fichier intact. Après un changement de `k3n2_params` en
     (17, 5, 2, 0), il signale `CHANGED` et sort en 1.
2. **Le tag.** Je propose un tag annoté `k3-astro-statements-freeze-2026-12-09`. Options :
   - **(a) Recommandée.** Fusionner la PR #15, puis poser le tag sur le commit de fusion dans `main`.
   - **(b)** Poser le tag sur la tête de la branche avant la fusion.
3. **Le contrôle permanent du verrou.** Options :
   - **(a) Recommandée.** Fusionner le verrou proposé dans `docs/statement_lock.json`, qui est le verrou du dépôt.
   - **(b)** Le garder séparé dans `k3_astro/`.

**La suite du pivot (round 2, non validé).** Deux énoncés sur la banane sont proposés à la fin de
`k3_astro/PROPOSED_STATEMENTS.lean` :
- 3′ : l'instance (10, 4, 64, 0), θ par θ ;
- 3″ : son carré symétrique, avec son partenaire explicite, à coefficients entiers.

Ils compilent, et un essai de preuve hors dépôt les ferme.

## 9. Troisième tour (9 décembre) : décisions et état avant fusion

**Vos réponses.**
- **PR #15.** « Fusionner maintenant ». Je fusionne après votre « oui » explicite pour cette fusion.
- **Gel.** « Sur main après fusion + verrou du dépôt ».
- **Énoncés 3′ et 3″.** Validés.
- **Chercheurs.** « Relire puis Vanhove d'abord ».

**Ce qui a été fait sur la branche.**
- **`Statements.lean`** compte maintenant 15 déclarations : 10 énoncés, 3 jeux de paramètres et 2 définitions. 3′ et 3″ y sont
  recopiés à l'identique du brouillon.
- **Preuves.** Les 10 énoncés sont prouvés dans `k3_astro/K3AstroProofs.lean`. `k3_astro/build_k3_astro.sh` sort en 0, et
  `#print axioms` donne `propext`, `Classical.choice` et `Quot.sound` pour chacun des 10 théorèmes.
- **Verrou.** Les 15 déclarations sont ajoutées à `docs/statement_lock.json`. Le diff ne contient que des ajouts (15 ajoutées,
  0 retirée, 0 modifiée), et `--check` sort en 0. Le verrou séparé `k3_astro/STATEMENTS_LOCK_PROPOSED.json` est retiré.

**Ce qui reste après la fusion.** Poser le tag annoté `k3-astro-statements-freeze-2026-12-09` sur le commit de fusion dans
`main`. C'est votre acte, ou le mien sur votre « oui » explicite.

## 10. Fusion, gel, vérification indépendante (9 décembre)

- **Fusion de la PR #15**, sur votre « oui » explicite et unique (« Oui : fusion + tag »).
  - Fusion en squash : commit `a12e877` sur `main`, après une CI verte sur la tête approuvée, `2432e8e`.
  - Les échecs `pull_request` précédents venaient d'un 403 de l'API GitHub dans l'étape « Fetch ». La vérification n'avait pas
    tourné ; la relance est passée.
- **Gel.** Le tag annoté `k3-astro-statements-freeze-2026-12-09` est posé sur `a12e877` et poussé. Les 15 déclarations de
  `Statements.lean` sont gelées, et verrouillées dans `docs/statement_lock.json`.
- **Erreur de ma part.** Le commit `2432e8e` contenait des versions intermédiaires de `k3_astro/independent/` : mon
  `git add -A k3_astro` les a prises pendant que l'agent de vérification travaillait encore. Elles sont donc dans `main`. Cette PR
  de suite les remplace par les versions finales, et retire le fichier généré `verify_k3_astro.sage.py`. Rien de ce qui est gelé
  n'est touché.
- **Vérification indépendante (second agent, second système, SageMath ; sans accès à nos vérificateurs).**
  - `sage verify_k3_astro.sage` sort en 0, et je l'ai relancé moi-même. Le JSON est identique d'une exécution à l'autre.
  - C0 à C7 sont confirmés, et les contrôles NC1 à NC5 réfutés comme prévu.
  - Ne sont pas revérifiés : les schémas de Riemann, χ et γ, et la couche Lean.
  - Ce n'est pas une relecture humaine externe.
- **Remarque de normalisation (de l'agent).** Le gabarit est fermé sous z ↦ λz, et (2, 1, 4, 0) correspond au choix z = 2w ; en
  z = w, on a (1, ½, 1, 0). Ce choix est figé dans `k3n1_params` : c'est un choix d'échelle, sans contenu propre.

## 11. Réseau transcendant, option 3(b) (9 décembre) : la banane aboutit, et ne redonne pas Duhr

> **Résolu au §12 (même jour).** U ⊕ ⟨24⟩ est un sous-réseau d'indice 4 du U ⊕ ⟨12⟩ de Duhr, ce que la « comparaison »
> ci-dessous envisageait comme simple possibilité. Le texte de ce §11 est laissé tel qu'il a été écrit.

Vous avez choisi l'option 3(b) : adapter maintenant le pipeline, en commençant par la banane. Le pilote
`k3_astro/check_k3_astro_lattice.py` exécute toujours le fichier U1 épinglé de K3-DarkMatter, non modifié (sha256 au certificat).
Il remplace à l'exécution cinq morceaux, chacun déclaré et consigné dans `k3_astro/certificates/K3_ASTRO_LATTICE.json` :

| Morceau | Changement | Pourquoi |
|---|---|---|
| `build_loops` | rejoint un point positif par le demi-plan supérieur si un autre point singulier est sur le segment réel | banane : 1/16 et 1/4 sont tous deux positifs |
| `stage3_lattice`, contrôle à l'infini seulement | si l'exposant à l'infini est double, exige un produit maximalement unipotent (au lieu d'ordre fini) | banane : l'infini est un point MUM |
| `stage2_monodromy`, `Continuator` | évaluation à 80 chiffres d'un point algébrique au lieu de p/q | Apéry : points en 17/4 ± 3√2 |
| `stage1_yukawa` | regroupe les points conjugués irrationnels (produit rationnel) et simplifie exactement le résidu | Apéry |

**Contrôle, fixé d'avance.**
- s7 redonne 2n = 14 et s10 redonne 2n = 20, avec les morceaux remplacés.
- Pour des points rationnels, les nouveaux chemins sont vérifiés identiques à ceux d'origine.

**Résultats (calculés).**
- **Banane : le calcul aboutit.**
  - Réseau d'orbite du vecteur du cusp, forme primitive paire : det = −24, 2n = 24, signature (2, 1).
  - Découpage explicite **U ⊕ ⟨24⟩**, par un changement de base entier de déterminant 1.
  - Un sur-réseau pair propre est invariant par la monodromie.
- **Apéry : l'étape 2 tourne mais s'arrête.** Les coefficients de monodromie dans la base de Frobenius en 0 ne sont pas
  reconnus comme rationnels. Par exemple 0.29208040832…, que `findpoly` ne reconnaît pas comme algébrique de degré au plus 4.
  Cette base n'est donc pas rationnelle pour cette famille, dans cette normalisation. Il faudrait la conjuguer par des constantes
  transcendantes ; ce n'est pas fait.
- **K3 n°1 : non traitée.** Elle n'a qu'un point singulier fini, de type MUM et non elliptique. Il faudrait généraliser aussi
  les tests d'involution des étapes 2 et 3.

**Comparaison avec Duhr (enregistrée, non tranchée).**
- Duhr imprime T = H ⊕ ⟨12⟩ (éq. (5.7)), et nous obtenons U ⊕ ⟨24⟩.
- Le rapport 24/12 = 2 n'est pas un carré : les deux formes ne sont donc pas reliées par un sur-réseau ou un sous-réseau à
  forme inchangée. L'unique sur-réseau pair invariant trouvé aurait pour déterminant 24/4 = 6.
- Elles sont en revanche compatibles si le réseau d'orbite est un sous-réseau **d'indice 4, à forme divisible par 2**, de
  H ⊕ ⟨12⟩. Par exemple U(2) ⊕ ⟨48⟩ ⊂ U ⊕ ⟨12⟩ se réduit, après division par 2, à U ⊕ ⟨24⟩. C'est une possibilité arithmétique,
  pas une démonstration (tier C).
- Deux raisons de ne pas lire 24 comme T :
  - l'identification « réseau d'orbite = T » vient, dans K3-DarkMatter, du cadre de Dolgachev pour des familles de monodromie
    Γ₀(n)⁺. BKV donnent Γ₁(6)⁺³ pour cette famille (p. 27, tier L) : ce cadre ne s'applique pas tel quel ;
  - le lien entre la famille de BKV et le cas à masses égales de Duhr reste de tier C.
- La question est posée à Duhr et à BKV dans les notes de `docs/k3_astro_outreach/`.

## 12. L'écart de la banane est résolu : 24 et 12 sont d'accord (9 décembre)

**Résultat.** Le « U ⊕ ⟨24⟩ » calculé à partir de l'opérateur et le « H ⊕ ⟨12⟩ » imprimé par Duhr ne se contredisent pas. Le
réseau transcendant reste celui de Duhr. Ce que notre pipeline calcule, c'est le réseau engendré par l'orbite du vecteur du cusp
sous le groupe de monodromie. Pour la banane, ce groupe est Γ₀(6)+3, d'indice 2 dans le groupe complet Γ₀(6)⁺. L'orbite
n'engendre alors qu'un **sous-réseau d'indice 4** de U ⊕ ⟨12⟩, dont la forme vaut **2·(U ⊕ ⟨24⟩)**.

**La chaîne, en trois maillons calculés.**

| Maillon | Ce qui est établi | Script et certificat |
|---|---|---|
| 1. Côté opérateur | Les trois générateurs de la monodromie Sym², reconnus puis vérifiés exactement : N₀ (tour de z = 0), N(1/16), N(1/4) | `check_k3_astro_lattice.py`, `K3_ASTRO_LATTICE.json` |
| 2. Liaison | Une matrice rationnelle explicite P conjugue ces trois générateurs à l'action de T (τ ↦ τ+1) et de deux involutions e₁, e₂ de type W₃ sur le modèle U ⊕ ⟨12⟩. Les six générateurs projectifs distincts de Γ₀(6)+3 s'écrivent comme mots explicites en T, e₁, e₂ : ⟨T, e₁, e₂⟩ = Γ₀(6)+3 | `check_k3_astro_banana_link.py`, `K3_ASTRO_BANANA_LINK.json` |
| 3. Modèle | Dans U ⊕ ⟨12⟩, l'orbite du vecteur du cusp sous Γ₀(6)+3 engendre le sous-réseau de base (2,0,1), (0,1,0), (0,0,2) : indice 4, forme 2·(U ⊕ ⟨24⟩) | `check_k3_astro_orbit_lattice_model.py`, `K3_ASTRO_ORBIT_LATTICE_MODEL.json` |

Les trois scripts sortent en 0, avec des certificats identiques d'une exécution à l'autre pour les maillons 2 et 3. Le maillon 2
ne contient aucun calcul numérique : c'est de l'algèbre linéaire rationnelle exacte sur les générateurs du maillon 1.

**Détails du maillon 2.**
- e₁ = [[−3, −2], [6, 3]] et e₂ = [[−3, −1], [12, 3]], trouvés par recherche, non saisis.
- L'espace des matrices P est de dimension 1.
- Les involutions calculées sont des réflexions (déterminant −1) : elles diffèrent de l'action de e₁, e₂ par le signe central −1,
  lu sur les déterminants. Ce signe ne change aucun réseau.
- Contrôles négatifs : aucune conjugaison n'existe avec des involutions de type W₂, ni après modification d'un coefficient de
  N(1/4).

**Ce que le maillon 2 confirme au passage.** Le groupe de monodromie calculé est conjugué à Γ₀(6)+3. C'est ce qu'affirment
Bloch–Kerr–Vanhove (Γ₁(6)⁺³, pp. 4 et 27) ; ce point passe donc de « cité » à « recalculé ».

**Le tableau complet du modèle (maillon 3).** Il donne le réseau d'orbite du vecteur du cusp pour chaque groupe situé entre Γ₀(n)
et Γ₀(n)⁺ :

| Groupe | Indice dans U ⊕ ⟨2n⟩ | Contenu de la forme | Forme primitive |
|---|---|---|---|
| Γ₀(6) | 12 | 6 | U ⊕ ⟨8⟩ |
| Γ₀(6)+2 | 3 | 3 | U ⊕ ⟨4⟩ |
| **Γ₀(6)+3 (banane)** | **4** | **2** | **U ⊕ ⟨24⟩** |
| Γ₀(6)+6 | 1 | 1 | U ⊕ ⟨12⟩ |
| Γ₀(6)⁺ (complet) | 1 | 1 | U ⊕ ⟨12⟩ |
| Γ₀(7) | 7 | 7 | U ⊕ ⟨2⟩ |
| Γ₀(7)+7 (cooper_s7) | 1 | 1 | U ⊕ ⟨14⟩ |
| Γ₀(10) | 20 | 10 | U ⊕ ⟨8⟩ |
| Γ₀(10)+2 | 5 | 5 | U ⊕ ⟨4⟩ |
| Γ₀(10)+5 | 4 | 2 | U ⊕ ⟨40⟩ |
| Γ₀(10)+10 | 1 | 1 | U ⊕ ⟨20⟩ |
| Γ₀(10)⁺ (complet, cooper_s10) | 1 | 1 | U ⊕ ⟨20⟩ |

**Deux conséquences.**
1. **Le « 2n dérivé » du pipeline n'est pas un invariant du réseau transcendant.** Il dépend du groupe de monodromie. La règle
   « réseau d'orbite = T » n'est valable ici que pour le groupe complet ou pour le sous-groupe de Fricke (+n).
2. **Rien à retirer pour cooper_s7 ni cooper_s10.** Leurs groupes sont Γ₀(7)⁺ et le groupe complet Γ₀(10)⁺, selon le registre de
   K3-DarkMatter (point 3, et enregistrement D3). Le modèle redonne U ⊕ ⟨14⟩ et U ⊕ ⟨20⟩ avec indice 1, comme le pipeline.
   Il reste que le pipeline U1 **ne vérifie pas** lui-même quel est le groupe : c'est une hypothèse implicite, à consigner côté
   K3-DarkMatter. Cette note vous revient ; je ne modifie pas son CLAUDE.md.

**Ce qui n'est pas établi.**
- **Que T = U ⊕ ⟨12⟩ :** c'est l'énoncé de Duhr (tier L). Nous montrons la compatibilité, et que la monodromie est Γ₀(6)+3.
- **Le maillon 1 repose sur une reconnaissance numérique à 60 chiffres**, suivie de vérifications exactes. Ce n'est pas une
  monodromie certifiée par arithmétique de boules.
- **Producteur = vérificateur.** Une vérification indépendante, sans accès à nos scripts, est en cours.

### 12 bis. Énoncés Lean proposés pour la partie entière (tour 3, non validés)

`k3_astro/PROPOSED_STATEMENTS_ROUND3.lean` est **généré** par `k3_astro/gen_banana_lattice_lean.py` à partir des certificats :
aucune matrice n'y est saisie à la main, et chaque identité est vérifiée en arithmétique exacte avant l'écriture. Le fichier
contient sept propositions `def … : Prop`, sur des matrices entières 3×3 :

| Énoncé | Contenu |
|---|---|
| R3-1 | T, e₁ et e₂ sont des isométries de U ⊕ ⟨12⟩ |
| R3-2 | e₁ et e₂ agissent comme des involutions |
| R3-3 | le sous-réseau Λ, de base (2,0,1), (0,1,0), (0,0,2), est stable par les trois générateurs |
| R3-4 | Λ est d'indice 4 |
| R3-5 | la forme restreinte à Λ est le double d'une forme `gramL` |
| R3-6 | `gramL` est U ⊕ ⟨24⟩, par un changement de base unimodulaire explicite |
| R3-N | contrôle négatif : Λ n'est **pas** stable par W₂ |

- **Compilation.** `lake env lean` sort en 0, sans message ; G2 sort en 0.
- **Essai de preuve hors dépôt.** Les sept énoncés se ferment : `decide` pour les identités matricielles, `simp` pour les
  déterminants, `omega` pour le contrôle négatif. Rien n'est versé comme preuve avant votre validation.
- **Ce que ces énoncés ne contiennent pas**, et qui reste en Python : que ces matrices sont la monodromie de l'opérateur, qu'elles
  engendrent Γ₀(6)+3, et que l'orbite engendre exactement Λ. Lean n'énonce ici que la stabilité, l'indice et la forme.

## 13. Pistes A et B du mémo (9 décembre, après la fusion de la PR #17)

- **Piste A.** Le verdict est dans `k3_astro/BANANA_LATTICE_AUDIT.md`.
  - Un second chemin indépendant (opérateur d'ordre 3, boules certifiées) confirme U ⊕ ⟨24⟩.
  - Les deux chemins donnent le même sous-réseau d'indice 4 de T, de forme 2·(U ⊕ ⟨24⟩), aux deux points MUM.
  - Le groupe calculé est Γ₀(6)+3, c'est-à-dire Γ₁(6)⁺³ de BKV ; Γ₀(6)⁺ est exclu.
- **Piste B.** `k3_astro/PROPOSED_BANANA_LATTICE.lean` contient six propositions, générées à partir des certificats et non
  validées.
  - `lake env lean` sort en 0.
  - Un essai de preuve hors dépôt les ferme toutes, avec les trois axiomes standards seulement.
  - `Statements.lean` n'est pas touché.
- **Hors périmètre.** Pistes C (Apéry) et D (Calabi–Yau en boules Arb) : non touchées.

---
Generated-by: Claude Opus 5.5 | Verified-by: `k3_astro/check_k3_astro_symsquare.py` (exact, controls) ; `lake env lean` (typage
du brouillon) | Reviewed-by: T0 N
