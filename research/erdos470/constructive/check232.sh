#!/bin/zsh
# Run from this directory in the pinned, prebuilt 4.33.1 cache environment.
set -eu
set -o pipefail
export LEAN_NUM_THREADS=1
export PATH="$HOME/.elan/bin:$PATH"
project="${LEAN_CACHE_PROJECT:-$HOME/.cache/lefttosolve470/fc-subproblems}"
mathlib="${LEAN_MATHLIB_CACHE:-$HOME/.cache/lefttosolve470/mathlib4-0df444a360eaa60ab8c11dca51a86af692955474}"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
sources=(../DivisorIntervals.lean Internal.lean Multi.lean Repair207.lean Propagate208.lean Power209.lean Floor209.lean Bridge209.lean Merge210.lean Assembly210.lean Sparse210.lean Boundary210.lean Sides210.lean Equal210.lean Delete210.lean Reciprocal211.lean Harmonic211.lean Weighted211.lean Fringe211.lean Pairs212.lean Exchange213.lean Master213.lean Rigid213.lean Target214.lean Primitive215.lean Last215.lean One216.lean Central216.lean Residue217.lean Pocket218.lean Cluster219.lean Weighted220.lean Full221.lean Norm222.lean Cyclo223.lean Cancel224.lean Block225.lean Sieve226.lean Dyadic227.lean Pair228.lean Window229.lean End230.lean Prime231.lean Cut232.lean)
cp "$sources[@]" axioms216.py "$dir/"
cp "$project/lean-toolchain" "$dir/"
export LEAN_PATH="$mathlib/.lake/build/lib/lean:$(cd "$project" && nice -n 20 lake env printenv LEAN_PATH)"
cd "$dir"
[[ "$(cat lean-toolchain)" == "leanprover/lean4:v4.33.1" ]]
nice -n 20 lake --version
nice -n 20 python3 axioms216.py generate "${sources[@]:t}" > Audit216.lean
# Lake creates a private LEAN_PATH. Expose prebuilt libraries in this temporary
# build directory without copying their gigabytes or rebuilding dependencies.
mkdir -p .lake/build/lib/lean
for lib in ${(s/:/)LEAN_PATH}; do
  case "$lib" in
    "$mathlib"/.lake/build/lib/lean|"$project"/.lake/packages/*/.lake/build/lib/lean)
      for artifact in "$lib"/*(N); do
        [[ -e ".lake/build/lib/lean/${artifact:t}" ]] || ln -s "$artifact" .lake/build/lib/lean/
      done ;;
  esac
done
{
  echo 'name = "audit216"'
  echo 'defaultTargets = ["Milestone"]'
  echo 'moreLeanArgs = ["-j1"]'
  echo '[[lean_lib]]'
  echo 'name = "Milestone"'
  printf 'roots = ['
  for f in "$sources[@]"; do printf '"%s",' "${f:t:r}"; done
  echo '"Audit216"]' 
} >lakefile.toml
for f in "$sources[@]"; do
  name="${f:t:r}"
  echo "Checking $name"
  nice -n 20 lake --no-cache --no-ansi --wfail build "+$name"
  test -s ".lake/build/lib/lean/$name.olean"
done
echo "Checking combined imports and public statements"
nice -n 20 lake --no-cache --no-ansi --wfail build | tee result.log
grep '^info: Audit216.lean:' result.log | nice -n 20 python3 axioms216.py check "${sources[@]:t}"
echo "SUCCESS ${#sources} modules"
