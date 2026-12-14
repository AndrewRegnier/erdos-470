#!/bin/zsh
set -eu
export PATH="$HOME/.elan/bin:$PATH"
project="$HOME/.cache/lefttosolve470/fc-subproblems"
mathlib="$HOME/.cache/lefttosolve470/mathlib4-0df444a360eaa60ab8c11dca51a86af692955474"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
cp ../DivisorIntervals.lean "$dir/"
export LEAN_PATH="$dir:$mathlib/.lake/build/lib/lean:$(cd "$project" && lake env printenv LEAN_PATH)"
leanbin="$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin/lean"
(cd "$dir" && "$leanbin" -o DivisorIntervals.olean DivisorIntervals.lean)
"$leanbin" -o "$dir/Internal.olean" Internal.lean
"$leanbin" Multi.lean
