# Run 217 — Source locations and clean-checkout readiness

All four support files are regular files in the research checkout at
`research/erdos470/constructive/`. Their resolved paths remain inside
that directory, none is a symlink and all match the hashes used in the
Run 216 build.

| File | Bytes | Imported directly by |
|---|---:|---|
| [Merge210.lean](Merge210.lean) | 3276 | [Assembly210](Assembly210.lean) |
| [Sides210.lean](Sides210.lean) | 5372 | [Delete210](Delete210.lean) |
| [Equal210.lean](Equal210.lean) | 5852 | [Delete210](Delete210.lean) |
| [Reciprocal211.lean](Reciprocal211.lean) | 2861 | [Harmonic211](Harmonic211.lean), [Weighted211](Weighted211.lean) |

**The local source set is complete. A clone of the inspected commit
is incomplete.** The [read-only check](sync217.py) compared the actual
28 module inputs and both build helpers with the tree at local HEAD
`61dead71b9367a7b4f9db0e0d0aa813fd5c6e76e` in the research repository.
Only [DivisorIntervals](../DivisorIntervals.lean), [Internal](Internal.lean)
and [Multi](Multi.lean) are present at that commit, byte-for-byte.
The [ledger](sync217.log) lists 25 absent Lean files, among them the
four above and both additions since the [Run 215 inventory](sync216.md).
The [driver](check216.sh) and [axiom checker](axioms216.py) are also
absent. The later Run 217 modules are outside this count.

## Reproduction

From the root of the research checkout, run

```sh
cd research/erdos470/constructive
python3 -B sync217.py
python3 -B sync217.py --require-head
```

The first command checks on-disk inputs, their local imports and hashes
from [run216.sha256](run216.sha256). The strict command additionally
requires all 30 actual build inputs to match HEAD. It exited 1 here
as expected. After a future source commit, include the verifier and
Run 216 manifest if this same check should be available in a clone.
The manifest also covers research artifacts outside the source build.
All 48 entries passed locally.

For the [recorded 28-module build](lean216.log) use a prepared Lean
4.33.1 Lake project and the prebuilt Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. The project must have
its dependency libraries in `.lake/packages/*/.lake/build/lib/lean`.
Set `LEAN_CACHE_PROJECT` and `LEAN_MATHLIB_CACHE` to the absolute project
and Mathlib roots, then run `zsh check216.sh` in this directory.
It creates a temporary flat package and points it at prebuilt external
dependencies. The project manifest in the local cache pins the revision
above. The recorded build passed with warnings as errors and checked
135 public declarations.

This inventory did not fetch, clone, stage, commit or push anything.
The repository lacks a root Lake package. A source sync alone would
still need the prepared dependencies or a separate bootstrap procedure.
A build on a clean machine without those caches remains untested.
