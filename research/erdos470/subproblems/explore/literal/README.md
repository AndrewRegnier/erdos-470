# Literal replay experiments

The generators take the wide search tree and its fallback witness table from the
local build cache. Override those paths with `--tree` and `--fallback`. The
generated Lean theorem validates every supplied witness and sweep interval via
`LiteralReplay.lean`. The script emits certificate data in temporary files and
writes the Lean source to standard output.

```sh
python3 research/erdos470/subproblems/explore/literal/CertificateSearchBlock.py \
  --prefix /tmp/CertificateSearchFull > /tmp/CertificateSearchFull.lean
~/.cache/lefttosolve470/subproblem-build/check-lean /tmp/CertificateSearchFull.lean
```

The generated theorem is `OddWeirdSubproblems.nineFiveRootClosed`. To reproduce
the 900-node benchmark, give `'269;2;3,9,1:5,5,1:17,3,0'` as the optional
positional box key. A key is `next;remaining;p,e,fixed:p,e,fixed:...`.
Use `--prefix` with a separate name to keep each run's tables.

The raw JSON Lines records contain a state key with either a divisor list for its
point or actions for its last-prime sweep. To measure alternative encodings and
the greedy witness or sweep hint success counts, give that JSON Lines path to
`CertificateSearchCompression.py`, `CertificateSearchSparseStats.py`, or
`CertificateSearchSparseSweep.py` in this directory. `CertificateSearchHint.py`
measures hints for the original witness algorithm. The sparse scripts leave
auxiliary data beside the input.

The growth generator chooses the largest as yet unused proper divisor with
`v ≤ high − low + 1` and stops at the required endpoint. Sorting the chosen
weights preserves the overlap inequalities, as commuting an inverted adjacent
pair can only make the larger weight easier to adjoin. At each point the
minimum candidate is taken across erased prime-power cofactors and optional
multiples of the erased prime. The sparse hint benchmark instead takes the
largest divisor at most the residual target and below the preceding choice, and
finishes from the small subset-sum bitset.

Generate the state-ordered sparse stream after running the literal block and
sparse point generators.

```sh
python3 research/erdos470/subproblems/explore/literal/CertificateSearchSparseStats.py   /tmp/CertificateSearchFull.jsonl
python3 research/erdos470/subproblems/explore/literal/CertificateSearchHintPayload.py   /tmp/CertificateSearchFull.jsonl /tmp/CertificateSearchFull.sparse-selected.jsonl
```

The merged index rows are `[root, cuts, fuel, offset, length, nodes]`.
The offsets refer to a single byte file and each block emits in the checker’s
depth-first order. Fixed exponents precede growing exponents and the skip-prime
branch precedes the include-prime branch. A point node consumes one byte
`8i+j` to identify the erased slot and the index of its shift from
`[0,1] ++ remainingPrimes`. A squarefree sweep node recomputes the first
deletion cutoff and consumes an unsigned base-128 action count. The sweep
payload uses these actions.

- Byte 0 followed by the positive count of composite or even integers.
- Byte 1 followed by a direct subset encoded as rank gaps.
- Byte `2 + 2*(2j+shift) + explicit` for a core interval. Here `j` selects
  its optional multiplier from `[0,1] ++ corePrimes`, `shift` selects
  whether to include the core number, and `explicit` signals a supplied
  suffix of growth weights. The suffix uses rank gaps when supplied.

A rank-gap list starts with its unsigned base-128 length. Ranks are the
mixed-radix encodings of the exponent vectors where the first prime has the
most significant digit. Each unsigned gap is measured from the preceding
rank, with initial rank −1. The checker restores numeric order after decoding
the divisors. The interval seed, seed endpoints, and the prime endpoint are
computed directly from the current minimum and selected interval parameters.

With `--pivot-points`, each point consumes the same erasure/shift byte and
one byte giving the number of large divisors to subtract. It then consumes
one base-128 rank for each large divisor, in descending divisor order.
The mixed-radix coordinates omit the pivot, which is the first cofactor
slot at the greatest allowed exponent. The rank gives a base divisor
`d` of the product of the other cofactor slots. At each step let `B`
be the minimum of the residual target and the descending cap. The full
weight is `d*p^min(e,log p (B/d))` for pivot prime `p` and exponent
bound `e`. Start with cap equal to the cofactor and target equal to
the excess minus the initial optional shift. Subtract the weight and
decrease the cap to one below the weight. The remaining target is
represented from the small seed bitset. The sweep encoding is unchanged.

## Measurements

The exact five-prime root has 175,198 states. The literal exporter generated
678 blocks at quota 800. The entire Lean source occupies 16,063,253 bytes
before any integration, and the mathematical JSON Lines payload occupies
12,439,691 bytes. A 91-state subroot checked with all literal data in 5.20
seconds wall time and 1.92 seconds user time. A 900-state subroot checked in
10.21 seconds wall time with a single block and 20.84 seconds with cuts.
Both checks report the standard axioms `propext`, `Classical.choice`, and
`Quot.sound`.

The sparse witness benchmark found a successful direct cofactor and shift for
all 21,798 point minima. The 131,404 large choices average 6.03 per point.
The original sparse growth rule recovered 12,548 of 13,715 intervals with
64 growth steps. The remaining growth lists use 58,685 divisors.

At quota 800 the one-byte point mode has 265 blocks, a maximum fuel of 201,
and a merged 123,612-byte payload. Its deflate size is 52,145 bytes. At
quota 1200 the pivot mode has 173 blocks, a maximum fuel of 210, and a
merged 282,239-byte payload. Its deflate size is 183,373 bytes. Uncompressed
Base85 gives an approximate size of 352,799 characters for the latter data
stream.

`CertificateSearchPayloadAudit.py` independently decodes the merged data,
reconstructs the subset witnesses, and checks every covered endpoint and
block length with Python integer arithmetic. Give it the output prefix
and source JSON Lines file and pass `--pivot-points` if that mode was used.

The sparse point benchmark also writes `.sparse-witnesses.jsonl` with the
reconstructed explicit divisor lists. Supply that file with
`--replacement-witnesses` to the literal exporter to avoid the large masks
used in its original fallback table. The 900-state sample dropped from 2,350
point divisors to 1,310.
