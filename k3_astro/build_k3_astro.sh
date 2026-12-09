#!/usr/bin/env bash
# Build the K3-Astro Lean layer without touching the lakefile:
#   1. Statements.lean -> .lake-k3astro/Statements.olean (gitignored by `.lake-*/`)
#   2. k3_astro/K3AstroProofs.lean against it (prints `#print axioms` for every theorem)
# Exit code: that of the first failing step. Run from the repository root.
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
OUT=.lake-k3astro
mkdir -p "$OUT"
lake env lean -DmaxHeartbeats=1000000 -o "$OUT/Statements.olean" -i "$OUT/Statements.ilean" Statements.lean
lake env bash -c "LEAN_PATH=\"\$LEAN_PATH:$PWD/$OUT\" lean -DmaxHeartbeats=1000000 k3_astro/K3AstroProofs.lean"
