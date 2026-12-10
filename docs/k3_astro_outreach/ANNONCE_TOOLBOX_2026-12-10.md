# Draft public announcement: K3 period toolbox — NOT POSTED

To be posted by the owner, after the dedicated repository exists and the cold-start test has passed. There are two
lengths: a short post (social or mailing list) and a paragraph for a mailing list or forum.

## Short (≤ 500 characters)

> Open-source toolbox for K3 periods in Feynman integrals and cosmological correlators. Give it a Picard–Fuchs operator:
> it returns the Riemann scheme, certified monodromy (ball arithmetic, exact recognition), the orbit lattice, its genus,
> the invariant overlattices, and optional Lean 4 statements. Worked example: the order-5 operator of the one-loop
> cosmological box (arXiv:2610.38725). MIT. https://github.com/xaviercallens/k3-period-toolbox — DOI 10.5281/zenodo.25065904

## Paragraph

> We release an MIT-licensed toolbox for the K3 surfaces that appear in Feynman integrals and, more recently, in
> cosmological correlators. The input is a Picard–Fuchs operator written in a small spec file. The toolbox checks
> the operator against its source, computes the Riemann scheme and the integrality of the series, and computes the monodromy
> with certified ball arithmetic (ore_algebra). Each monodromy entry is recognised as an exact rational strictly inside
> its ball. From there it builds the orbit lattice of the point of maximal unipotent monodromy, its genus and its
> monodromy-invariant even overlattices, and it can emit Lean 4 statements for the integer arithmetic. Before release it
> reproduces, with no mismatch, our earlier certificates for the equal-mass banana, the Apéry–Fermi family, the quartic
> mirror, ₃F₂(½,½,½), and the order-5 operator 𝓛₅ of the one-loop cosmological box of McCune and Schwartz. For 𝓛₅, no
> source prints the transcendental lattice; the toolbox narrows it to five candidates under two stated assumptions, and does
> not identify it. Limits are listed in the README under "What this toolbox does not prove". Operators from your own work
> are welcome: https://github.com/xaviercallens/k3-period-toolbox (archived version 0.1.0: https://doi.org/10.5281/zenodo.25065904).

## Checklist before posting

- [x] The dedicated repository exists (https://github.com/xaviercallens/k3-period-toolbox, created 2026-12-10), and a
      fresh clone passes every self-test and the regression (exit 0; leangen 3 = SKIP without a Lean project).
- [x] The repository URL is filled in here and in the three notes.
- [ ] The McCune–Schwartz note has been sent before the post, or the owner has decided against sending it, so that they
      do not first learn of the analysis of their operator from a public post.
- [x] Zenodo published 2026-12-10 after the owner's second yes: DOI 10.5281/zenodo.25065904 (record 25065904, concept
      10.5281/zenodo.25065903), archive of commit 478507a of the dedicated repository. The DOI is now in both versions above.

Generated-by: Claude Opus 5.5 | Reviewed-by: T0 N
