#!/usr/bin/env bash
# The same checks the Lean CI runs (.github/workflows/ci.yml), from the Lake package folder:
#   lake exe cache get   precompiled Mathlib
#   lake build           builds CylicAmp (warnings are errors)
#   lake lint            Batteries' environment linters (lintDriver in lakefile.lean)
#   axiom-audit          kernel-level audit; the tool is cloned and built with this project's own toolchain, the way
#                        leanprover/lean-action does it (so `lake exe axiom-audit` is not available here: it is not a dependency)
set -euo pipefail
cd "$(dirname "$0")"
lake exe cache get
lake build
lake lint
AUDIT_DIR="${AXIOM_AUDIT_DIR:-.lake/axiom-audit-tool}"
if [ ! -d "$AUDIT_DIR" ]; then
  git clone --depth 1 https://github.com/leanprover-community/axiom-audit.git "$AUDIT_DIR"
fi
cp lean-toolchain "$AUDIT_DIR/lean-toolchain"
(cd "$AUDIT_DIR" && lake build axiom-audit)
lake env "$AUDIT_DIR/.lake/build/bin/axiom-audit" --root CylicAmp --allow propext,Classical.choice,Quot.sound
