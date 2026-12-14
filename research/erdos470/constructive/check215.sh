#!/bin/zsh
set -eu
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS=1
project="$HOME/.cache/lefttosolve470/fc-subproblems"
mathlib="$HOME/.cache/lefttosolve470/mathlib4-0df444a360eaa60ab8c11dca51a86af692955474"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
export LEAN_PATH="$dir:$mathlib/.lake/build/lib/lean:$(cd "$project" && lake env printenv LEAN_PATH)"
leanbin="$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin/lean"
cp ../DivisorIntervals.lean Internal.lean Multi.lean Repair207.lean Propagate208.lean Power209.lean Floor209.lean Bridge209.lean Merge210.lean Assembly210.lean Sparse210.lean Boundary210.lean Sides210.lean Equal210.lean Delete210.lean Reciprocal211.lean Harmonic211.lean Weighted211.lean Fringe211.lean Pairs212.lean Exchange213.lean Master213.lean Rigid213.lean Target214.lean Primitive215.lean Last215.lean "$dir/"
cd "$dir"
for f in DivisorIntervals Internal Multi Repair207 Propagate208 Power209 Floor209 Bridge209 Merge210 Assembly210 Sparse210 Boundary210 Sides210 Equal210 Delete210 Reciprocal211 Harmonic211 Weighted211 Fringe211 Pairs212 Exchange213 Master213 Rigid213 Target214 Primitive215 Last215; do
  nice -n 20 "$leanbin" -j1 -o "$f.olean" "$f.lean"
done
