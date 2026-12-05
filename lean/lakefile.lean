import Lake
open Lake DSL

package «CylicAmp» where
  -- `lake lint` runs Batteries' environment linters (docBlame, unusedArguments, simpNF, ...) on the CylicAmp module.
  lintDriver := "batteries/runLinter"
  lintDriverArgs := #["CylicAmp"]

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.14.0"

@[default_target]
lean_lib «CylicAmp» where
  roots := #[`CylicAmp]
  -- A warning (a `sorry`, an unused variable) fails the build instead of passing quietly.
  leanOptions := #[⟨`warningAsError, true⟩]
