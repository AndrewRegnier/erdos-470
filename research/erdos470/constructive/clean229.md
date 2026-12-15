# Run 229 — Source audit of the 40-module Run 228 check

The working tree contains the complete local input set. A checkout of
HEAD alone would miss the driver `check228.sh` and eleven Lean files.
At audit time Git tracked 29 Lean sources and `axioms216.py`, all
unchanged. The untracked modules were `Pocket218`, `Cluster219`,
`Weighted220`, `Full221`, `Norm222`, `Cyclo223`, `Cancel224`,
`Block225`, `Sieve226`, `Dyadic227` and `Pair228`. Preserve these
files and the driver alongside the tracked inputs for replay.

I copied the listed sources, checker and driver into an empty directory,
flattening `../DivisorIntervals.lean` as the driver does. The 40 basenames
are distinct. All 44 local import occurrences resolve to earlier entries.
The only other direct imports are the following Mathlib modules.

- `Mathlib.Combinatorics.Additive.CauchyDavenport`
- `Mathlib.Combinatorics.Pigeonhole`
- `Mathlib.NumberTheory.ArithmeticFunction.Misc`
- `Mathlib.NumberTheory.FactorisationProperties`
- `Mathlib.Tactic.FieldSimp`
- `Mathlib.Tactic.Linarith`

None of the 42 inputs references `/tmp`. The driver uses a fresh
`mktemp -d` directory and removes it on exit. SHA-256 of the
concatenated file bytes in driver source order followed by
`axioms216.py` and `check228.sh` was
`aae2c7bd88b6f1a30c9e4950b8805368c477ac132f6e720b02695a1bb11960ae`.

Shell syntax passed. In the fresh directory the Python generator emitted
165 axiom queries. The checker accepted the corresponding messages from
the existing [Run 228 log](lean228.log) for all 165 declarations.
This checks name coverage and allowed axioms against recorded output.
It does not establish that the log came from these exact source bytes.

For a full rebuild run `zsh check228.sh` from the original constructive
directory with Python 3, elan, Lean 4.33.1 and the prebuilt project and
Mathlib caches specified in the driver. The script checks the toolchain
string but relies on the supplied cache contents. The log is unnecessary
for a rebuild. This source audit did not invoke Lean.
