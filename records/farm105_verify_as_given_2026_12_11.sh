#!/usr/bin/env bash
set -uo pipefail
# Replacement audit derived from the FARM 105 acceptance checklist.
# Run from Mathlib, or pass its directory as the first argument.
base=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=${1:-$PWD}
out=$(mktemp -d "$base/evidence_XXXXXX")
src="$base/EGORIdentities.lean"
expected=5077ceb41f8b42b233248177c07675a7cde780d63050e155ef625080a7a32288
actual=$(sha256sum "$src" | cut -d ' ' -f1) || exit 2
printf 'expected=%s\nactual=%s\n' "$expected" "$actual" > "$out/source_digest.log"
if [[ "$actual" != "$expected" ]]; then
  echo 'VERIFICATION FAILED: source digest mismatch'; exit 2
fi
count() { grep -Ec -- "$1" "$src" || true; }
{
  printf 'theorems=%s\n' "$(count '^[[:space:]]*(theorem|lemma)[[:space:]]')"
  printf 'sorry_or_admit=%s\n' "$(count '\b(sorry|admit)\b')"
  printf 'axiom_declarations=%s\n' "$(count '^[[:space:]]*(axiom|axioms)[[:space:]]')"
  printf 'native_decide=%s\n' "$(count '\bnative_decide\b')"
  printf 'axiom_reports_requested=%s\n' "$(count '^[[:space:]]*#print axioms[[:space:]]')"
  grep -nE '^[[:space:]]*(theorem|lemma|#print axioms)[[:space:]]' "$src"
} > "$out/static_audit.log"
static=PASS
[[ $(count '^[[:space:]]*(theorem|lemma)[[:space:]]') = 9 && $(count '\b(sorry|admit)\b') = 0 && $(count '^[[:space:]]*(axiom|axioms)[[:space:]]') = 0 && $(count '\bnative_decide\b') = 0 && $(count '^[[:space:]]*#print axioms[[:space:]]') = 9 ]] || static=FAIL
cd -- "$repo" || exit 2
env_ok=1
run_env() {
  printf '$'; printf ' %q' "$@"; printf '\n'
  "$@"; rc=$?; printf 'exit_status=%s\n' "$rc"
  if (( rc != 0 )); then env_ok=0; fi
}
{
  printf 'working_directory=%s\n' "$PWD"
  run_env lean --version
  run_env lake --version
  run_env git rev-parse HEAD
  run_env git status --short
} > "$out/environment.log" 2>&1
lake env lean -DwarningAsError=true "$src" > "$out/EGORIdentities.verify.log" 2>&1
rc=$?
printf 'exit_status=%s\n' "$rc" > "$out/exit_status.txt"
post=$(sha256sum "$src" | cut -d ' ' -f1)
if [[ "$post" != "$expected" || "$static" != PASS ]]; then
  result='VERIFICATION FAILED: source integrity or static criteria'
elif (( rc == 127 )); then
  result='VERIFICATION PENDING: executable unavailable; kernel not reached'
elif (( rc != 0 )); then
  result='VERIFICATION FAILED: Lean command returned nonzero; inspect diagnostics'
elif (( env_ok == 0 )); then
  result='VERIFICATION PENDING: environment identification incomplete'
else
  result='VERIFICATION PENDING: successful Lean exit; inspect all nine axiom reports before acceptance'
fi
printf 'source_sha256=%s\nstatic=%s\nlean_exit_status=%s\n%s\n' "$post" "$static" "$rc" "$result" > "$out/status.txt"
(cd "$out" && sha256sum source_digest.log static_audit.log environment.log EGORIdentities.verify.log exit_status.txt status.txt > EVIDENCE_SHA256SUMS.txt && sha256sum -c EVIDENCE_SHA256SUMS.txt)
cat "$out/status.txt"
cat "$out/EGORIdentities.verify.log"
printf 'evidence_directory=%s\n' "$out"
if [[ "$static" != PASS || "$post" != "$expected" ]]; then exit 2; fi
if (( rc != 0 )); then exit "$rc"; fi
# A successful compiler run alone does not constitute final acceptance.
exit 3
