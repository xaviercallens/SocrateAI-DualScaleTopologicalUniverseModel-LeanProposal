#!/usr/bin/env python3
"""
check_k3_astro_lattice.py — K3-Astro: the monodromy-invariant lattice of the three K3-Astro families, computed
(not quoted) with the K3-DarkMatter U1 pipeline, run UNMODIFIED.

HOW
  * `checkers/check_U1_lattice.py` of SocrateAI-Scientific-Agora-K3-DarkMatter (path given by --k3-repo,
    default ~/K3-DarkMatter-wt-s10-k3; its sha256 is recorded) is imported as a module. Nothing in it is edited.
    At run time only four of its module attributes are replaced:
      REFS      -> k3_astro/data/k3_astro_recurrences.json, written by this script from template parameters;
      FAMILIES  -> the two Stream 1 controls plus the three K3-Astro families;
      build_loops -> a disclosed replacement that detours through the upper half-plane only when another
                   singular point lies on the real segment to a positive locus (needed for the banana, whose loci
                   1/16 and 1/4 are both positive); inactive for s7 and s10, which is checked;
      cross_check_lean_provenance -> the original for cooper_s7/s10, a no-op for the new families
                   (that cross-check compares with a Lean table that only has s7 and s10; for the new families the
                   recurrences are instead checked here against the template operator, see below).
  * Recurrences are DERIVED from the template parameters (a, b, c, d) of check_k3_astro_symsquare.py:
      bulk     P2(k) = (k+2)^3, P1(k) = -(2k+3)(a(k+1)^2 + a(k+1) + b), P0(k) = (k+1)(c(k+1)^2 + d);
      partner  C(k) = (k+1)^2, A(k) = 2a k^2 + a k + b/2, B(k) = -(c(k-1)^2 + c(k-1) + (c+d)/4)
    (the Cooper recurrence and PartnerIntegrality.lean `partnerPair`, shifted to the refs conventions).
    CONTROL ON THE CONVERTER: for s7 and s10 the derived coefficients must equal the pinned refs entries exactly.
  * The refs format needs integer recurrence coefficients, so z is rescaled by mu where b/2 or (c+d)/4 is not an
    integer: (a,b,c,d) -> (mu a, mu b, mu^2 c, mu^2 d). A rescaling of z does not change the monodromy
    representation, hence not the invariant lattice; the rescaled parameters are recorded.
  * The pipeline (its own docstring is authoritative): exact q-series stage, numerical continuation of L2 with
    rational recognition then exact verification, exact lattice stage (orbit lattice of the cusp vector,
    primitive even Gram, det, discriminant form, derived 2n, explicit U-splitting when it exists).

TIER. The lattice computed is the joint monodromy-invariant lattice of the family. Its identification with the
transcendental lattice T of the K3 is the same Tier B framework step as in K3-DarkMatter (Dolgachev 1996 sec. 7,
Doran 1998 Thm 5.13): it is NOT re-proved here. Stage 2 is numerical recognition followed by exact checks; it is
not the certified (Arb) monodromy of K3-DarkMatter's CERTIFIED_MONODROMY_* certificates. Producer = verifier.
Nothing about physics; these families are not candidates of the programme; no Kodaira reading.

COMPARISON (recorded, not reconciled): Duhr arXiv:2502.15325 eq. (5.7) prints T = H + <12> for the equal-mass
banana family. The banana row here is compared with that print; the identification of BKV's family with Duhr's
is itself Tier C (see papers/foundations/k3_astro_pf_extracts.md §3c).

Exit 0 iff the controls hold (converter reproduces refs; s7 and s10 reproduce their certified 2n) and each new
family either completes the pipeline or fails it loudly with the reason recorded. Writes
k3_astro/certificates/K3_ASTRO_LATTICE.json unless --no-write.

Generated-by: Claude Opus 5.5 | Verified-by: K3-DarkMatter U1 pipeline (unmodified) + controls here | Reviewed-by: T0 N
"""
import argparse
import hashlib
import importlib.util
import io
import json
import os
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Fr

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "data", "k3_astro_recurrences.json")
CERT = os.path.join(HERE, "certificates", "K3_ASTRO_LATTICE.json")
FAILS = []


def expect(cond, label):
    print(("ok    " if cond else "FAIL  ") + label)
    if not cond:
        FAILS.append(label)


k = sp.Symbol("k")


def asc(poly):
    p = sp.Poly(sp.expand(poly), k)
    cs = [p.coeff_monomial(k ** i) for i in range(p.degree() + 1)]
    out = []
    for c in cs:
        c = sp.Rational(c)
        if c.q != 1:
            return None
        out.append(int(c))
    return out


def recurrences(a, b, c, d):
    a, b, c, d = map(sp.Rational, (a, b, c, d))
    bulk = {"P2": asc((k + 2) ** 3), "P1": asc(-(2 * k + 3) * (a * (k + 1) ** 2 + a * (k + 1) + b)),
            "P0": asc((k + 1) * (c * (k + 1) ** 2 + d))}
    part = {"C": asc((k + 1) ** 2), "A": asc(2 * a * k ** 2 + a * k + b / 2),
            "B": asc(-(c * (k - 1) ** 2 + c * (k - 1) + (c + d) / 4))}
    return bulk, part


def first_terms(rec, n=10):
    P0, P1, P2 = rec["P0"], rec["P1"], rec["P2"]
    # u_0 = 1, u_1 = b from the bulk recurrence at k = -1: P1(-1) u_0 + P2(-1) u_1 = 0 (P0(-1) = 0)
    ev = lambda P, x: sum(Fr(cf) * Fr(x) ** i for i, cf in enumerate(P))
    u = [Fr(1), -ev(P1, -1) / ev(P2, -1)]
    for kk in range(n - 2):
        u.append((-ev(P0, kk) * u[kk] - ev(P1, kk) * u[kk + 1]) / ev(P2, kk))
    return u


def partner_terms(rec, n=10):
    """C(k) a(k+1) = A(k) a(k) + B(k) a(k-1), a(-1) = 0, a(0) = 1 (refs partner convention)."""
    ev = lambda P, x: sum(Fr(cf) * Fr(x) ** i for i, cf in enumerate(P))
    a = [Fr(1)]
    prev = Fr(0)
    for kk in range(n - 1):
        nxt = (ev(rec["A"], kk) * a[kk] + ev(rec["B"], kk) * prev) / ev(rec["C"], kk)
        prev = a[kk]
        a.append(nxt)
    return a


ROUTES = {}

FAMS = {
    # name: (template params, mu, source)
    "k3astro_no1_4PM": ((2, 1, 4, 0), 2, "KNSP (8) after y = z^(1/2) F, z = 2w; then w -> 2w'"),
    "k3astro_no2_apery": ((17, 5, 1, 0), 4, "Apéry, KNSP (14) / Vanhove (68); then z -> 4z'"),
    "k3astro_banana_domb": ((10, 4, 64, 0), 1, "BKV (2.2.2) after t = 1/z, y = z F"),
}


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k3-repo", default=os.path.expanduser("~/K3-DarkMatter-wt-s10-k3"))
    ap.add_argument("--no-write", action="store_true")
    ap.add_argument("--only", default=None, help="comma-separated subset of the new families (diagnostics)")
    args = ap.parse_args()
    u1_path = os.path.join(args.k3_repo, "checkers", "check_U1_lattice.py")
    refs_path = os.path.join(args.k3_repo, "refs", "recurrences_v1.json")
    pinned = json.load(open(refs_path))["sequences"]

    print("== converter control: template parameters -> refs recurrences")
    for name, prm in (("cooper_s7", (13, 4, -27, 3)), ("cooper_s10", (6, 2, -64, 4))):
        bulk, part = recurrences(*prm)
        expect(bulk == {kk: pinned[name]["recurrence_coefficients"][kk] for kk in ("P0", "P1", "P2")},
               f"{name}: derived bulk recurrence == pinned refs entry")
        expect(part == pinned[name + "_partner"]["recurrence_coefficients"],
               f"{name}: derived partner recurrence == pinned refs entry")
    expect([str(x) for x in partner_terms(recurrences(6, 2, -64, 4)[1], 8)] == pinned["cooper_s10_partner"]["initial_terms_rational"],
           "cooper_s10: partner terms from the derived recurrence == pinned initial_terms_rational")

    seqs = {}
    used = {}
    for name, (prm, mu, src) in FAMS.items():
        a, b, c, d = prm
        sc = (mu * a, mu * b, mu * mu * c, mu * mu * d)
        bulk, part = recurrences(*sc)
        expect(all(v is not None for v in list(bulk.values()) + list(part.values())),
               f"{name}: integer recurrences after z -> z/{mu} (params {sc})")
        u = first_terms(bulk)
        seqs[name] = {"type": "order-3", "status": "OK", "source": f"derived from template params {sc} ({src})",
                      "initial_terms": [int(x) if x.denominator == 1 else str(x) for x in u],
                      "recurrence_coefficients": bulk}
        pa = partner_terms(part)
        seqs[name + "_partner"] = {"type": "order-2", "status": "OK",
                                   "source": f"partner of {sc} (PartnerIntegrality.lean recurrence)",
                                   "initial_terms_rational": [str(x) for x in pa],
                                   "recurrence_coefficients": part}
        used[name] = {"template_params": list(prm), "mu": mu, "pipeline_params": list(sc), "source": src}
    for ctl in ("cooper_s7", "cooper_s10", "cooper_s7_partner", "cooper_s10_partner"):
        seqs[ctl] = pinned[ctl]
    os.makedirs(os.path.dirname(REC), exist_ok=True)
    with open(REC, "w") as fh:
        json.dump({"metadata": {"what": "recurrences for check_k3_astro_lattice.py; s7/s10 copied from "
                                        "K3-DarkMatter refs/recurrences_v1.json, the rest derived",
                                "k3_refs_sha256": sha256(refs_path)},
                   "sequences": seqs}, fh, indent=1, sort_keys=True)
        fh.write("\n")

    spec = importlib.util.spec_from_file_location("u1", u1_path)
    u1 = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(u1_path))
    spec.loader.exec_module(u1)
    from pathlib import Path
    u1.REFS = Path(REC)
    orig_xcheck = u1.cross_check_lean_provenance
    u1.FAMILIES = {"cooper_s7": {"bulk": "cooper_s7", "partner": "cooper_s7_partner", "hauptmodul_bfile": None},
                   "cooper_s10": {"bulk": "cooper_s10", "partner": "cooper_s10_partner", "hauptmodul_bfile": None}}
    for name in FAMS:
        u1.FAMILIES[name] = {"bulk": name, "partner": name + "_partner", "hauptmodul_bfile": None}
    u1.cross_check_lean_provenance = lambda fam, L3: orig_xcheck(fam, L3) if fam.startswith("cooper_") else None
    # DISCLOSED RUNTIME REPLACEMENT of u1.build_loops. The original approaches every positive locus along the
    # real axis, which passes THROUGH the other locus when both are positive (banana/Domb: 1/16 and 1/4). The
    # replacement takes the upper-half-plane route (the original's route for negative loci) exactly when another
    # singular point lies on the real segment between the base point and the locus; otherwise it keeps the
    # original route unchanged (recorded per locus and checked for s7 and s10).
    orig_loops = u1.build_loops
    mpm = u1.mp

    def build_loops_avoiding(loci, z0):
        loops = orig_loops(loci, z0)
        allpts = [mpm.mpf(0)] + [mpm.mpf(x.p) / mpm.mpf(x.q) for x in loci]
        for loc in loci:
            zc = mpm.mpf(loc.p) / mpm.mpf(loc.q)
            blocked = zc > 0 and any(z0 < s < zc for s in allpts)
            if blocked:
                others = [s for s in allpts if abs(s - zc) > mpm.mpf(10) ** -12]
                R = min(min(abs(zc - s) for s in others) / 2, abs(zc) / 2)
                h = mpm.mpc(0, R)
                loops[str(loc)] = ([z0, z0 + h, zc + h] + u1.circle(zc, R, mpm.pi / 2) + [zc + h, z0 + h, z0])
                ROUTES[str(loc)] = "upper half-plane (replacement)"
            else:
                ROUTES[str(loc)] = "original"
        return loops

    u1.build_loops = build_loops_avoiding
    import mpmath as mp
    mp.mp.dps = u1.DPS
    u1.stage0_framework()

    cert = {"certificate": "K3_ASTRO_LATTICE", "checker": "k3_astro/check_k3_astro_lattice.py",
            "pipeline": {"file": "K3-DarkMatter checkers/check_U1_lattice.py (unmodified)", "sha256": sha256(u1_path)},
            "tier": "joint monodromy-invariant lattice: computed; its identification with T: Tier B framework "
                    "(Dolgachev sec. 7, Doran Thm 5.13), not re-proved; stage 2 numerical recognition + exact checks; "
                    "producer = verifier",
            "families": used, "results": {}}
    todo = list(FAMS) if not args.only else [f for f in FAMS if f in args.only.split(",")]
    for name in ["cooper_s7", "cooper_s10"] + todo:
        print(f"== U1 pipeline: {name}")
        ROUTES.clear()
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                res = u1.run_family(name, verbose=True)
            st = res["stage3"]
            keep = {kk: st.get(kk) for kk in ("det", "derived_2n", "signature", "gram_primitive_even",
                                               "disc_group_elementary_divisors", "u_splitting",
                                               "proper_even_invariant_overlattices") if kk in st}
            keep["loci"] = res["loci"]
            cert["results"][name] = {"status": "COMPLETED", "stage3": json.loads(json.dumps(keep, default=str)),
                                     "loop_routes": dict(ROUTES)}
            print(f"      det = {st.get('det')}, derived 2n = {st.get('derived_2n')}, "
                  f"U-splitting: {'yes' if st.get('u_splitting') else 'no'}")
        except u1.ControlFailure as e:
            cert["results"][name] = {"status": "PIPELINE_REFUSED", "reason": str(e),
                                     "log_tail": buf.getvalue().splitlines()[-8:]}
            print(f"      pipeline refused (recorded): {e}")
        except Exception as e:  # recorded, not hidden
            cert["results"][name] = {"status": "PIPELINE_ERROR", "reason": f"{type(e).__name__}: {e}",
                                     "log_tail": buf.getvalue().splitlines()[-8:]}
            print(f"      pipeline error (recorded): {type(e).__name__}: {e}")

    r = cert["results"]
    expect(r["cooper_s7"].get("stage3", {}).get("derived_2n") == 14, "control: s7 reproduces 2n = 14 (C2_cooper_s7_v6)")
    expect(all(v == "original" for nm in ("cooper_s7", "cooper_s10") for v in r[nm].get("loop_routes", {"x": "?"}).values()),
           "control: s7 and s10 ran on the ORIGINAL loop routes (replacement inactive for them)")
    expect(r["cooper_s10"].get("stage3", {}).get("derived_2n") == 20, "control: s10 reproduces 2n = 20 (C2_cooper_s10_v5)")
    if r.get("k3astro_banana_domb", {}).get("status") == "COMPLETED":
        cert["comparison_duhr_5_7"] = {
            "duhr_prints": "T = H + <12> (eq. (5.7), printed p. 32)",
            "computed_2n": r["k3astro_banana_domb"]["stage3"].get("derived_2n"),
            "agree": r["k3astro_banana_domb"]["stage3"].get("derived_2n") == 12,
            "note": "recorded, not a gate; BKV family = Duhr's equal-mass family is a Tier C link"}
    cert["verdict"] = "CONTROLS_MET" if not FAILS else "FAILED: " + "; ".join(FAILS)
    print("verdict:", cert["verdict"])
    if not args.no_write:
        os.makedirs(os.path.dirname(CERT), exist_ok=True)
        with open(CERT, "w") as fh:
            json.dump(cert, fh, indent=2, sort_keys=True, ensure_ascii=False, default=str)
            fh.write("\n")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
