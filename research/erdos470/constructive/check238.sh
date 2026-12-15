#!/bin/bash
# Run in constructive with MATHLIB_ROOT pointing to the unpacked 0df444a36 cache.
set -euo pipefail
export LEAN_NUM_THREADS=1
export PATH="$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin:$PATH"
: "${MATHLIB_ROOT:?set MATHLIB_ROOT}"
if [[ ${RUN238_REUSE:-0} == 1 ]]; then
  dir="$MATHLIB_ROOT/run235"
  mkdir -p "$dir"
else
  dir=$(mktemp -d)
  trap 'rm -rf "$dir"' EXIT
fi
sources=(../DivisorIntervals.lean Internal.lean Multi.lean Repair207.lean Propagate208.lean Power209.lean Floor209.lean Bridge209.lean Merge210.lean Assembly210.lean Sparse210.lean Boundary210.lean Sides210.lean Equal210.lean Delete210.lean Reciprocal211.lean Harmonic211.lean Weighted211.lean Fringe211.lean Pairs212.lean Exchange213.lean Master213.lean Rigid213.lean Target214.lean Primitive215.lean Last215.lean One216.lean Central216.lean Residue217.lean Pocket218.lean Cluster219.lean Weighted220.lean Full221.lean Norm222.lean Cyclo223.lean Cancel224.lean Block225.lean Sieve226.lean Dyadic227.lean Pair228.lean Window229.lean End230.lean Prime231.lean Cut232.lean Unique233.lean Chain234.lean Last235.lean Persist236.lean Route237.lean Pool238.lean)
cp "${sources[@]}" axioms216.py "$dir/"
cd "$dir"
lake --version
sources=("${sources[@]##*/}")
python3 axioms216.py generate "${sources[@]}" > Audit216.lean
mkdir -p .lake/build/lib/lean
for root in "$MATHLIB_ROOT" "$MATHLIB_ROOT"/.lake/packages/*; do
  for item in "$root"/.lake/build/lib/lean/*; do
    if [[ -e "$item" ]]; then ln -sf "$item" .lake/build/lib/lean/; fi
  done
done
{
  echo 'name = "audit216"'
  echo 'defaultTargets = ["Milestone"]'
  echo 'moreLeanArgs = ["-j1"]'
  echo '[[lean_lib]]'
  echo 'name = "Milestone"'
  printf 'roots = ['
  for f in "${sources[@]}"; do printf '"%s",' "${f%.lean}"; done
  echo '"Audit216"]' 
} >lakefile.toml
for f in "${sources[@]}"; do
  name="${f%.lean}"
  echo "Checking $name"
  nice -n 20 lake --no-cache --no-ansi --wfail build "+$name"
  test -s ".lake/build/lib/lean/$name.olean"
done
echo "Checking combined imports and public statements"
nice -n 20 lake --no-cache --no-ansi --wfail build | tee result.log
grep '^info: Audit216.lean:' result.log | nice -n 20 python3 axioms216.py check "${sources[@]}"
echo "SUCCESS ${#sources[@]} modules"
