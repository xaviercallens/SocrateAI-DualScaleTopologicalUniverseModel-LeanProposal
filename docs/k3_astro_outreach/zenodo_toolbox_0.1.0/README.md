# Zenodo deposit: k3-period-toolbox 0.1.0 — PUBLISHED 2026-12-10

- DOI **10.5281/zenodo.25065904** (record 25065904; concept DOI 10.5281/zenodo.25065903), https://zenodo.org/record/25065904.
- Deposited after the owner's second yes ("Fusionne oui zenodo", 2026-12-10). A Zenodo record cannot be deleted; a
  correction is a new version under the concept DOI.
- Content: one file, `k3-period-toolbox-0.1.0.zip` = `git archive --format=zip --prefix=k3-period-toolbox-0.1.0/` of
  commit `478507a62c779c0df0a4112667586727bbefa5b9` of https://github.com/xaviercallens/k3-period-toolbox
  (57 files, identical to the commit tree; SHA-256 `b31a0fd5…a2309a`, md5 `e89d0fa3…58662ab`). The zip is not
  committed here: it can be rebuilt from that commit with the command above.
- Route: the authenticated deposit API (`publish_toolbox_zenodo.py`: --draft, --inspect, --publish, --discard), not the
  GitHub integration, so no GitHub release or tag exists.
- Before the deposit the unpacked archive was tested without a Lean project (`codes.txt`: self-tests 0, leangen 3 =
  SKIP, cosmological-box spec 0, regression 0 with `ALL_EXPECTATIONS_MET`). `inspect.log` is the draft as Zenodo held it
  just before publishing (`INSPECT_OK`); `publish.log` is the publish response.

## What this deposit does not establish

- The tests were run by the author: producer = verifier, no external review.
- The toolbox outputs are computations and recognitions, not theorems about the geometry; it does not identify a
  transcendental lattice. The Lean scratch proofs were not run in this test and have no `#print axioms` audit.

Generated-by: Claude Sonnet 5.5 | Verified-by: --inspect (md5 equal) | Reviewed-by: T0 N
