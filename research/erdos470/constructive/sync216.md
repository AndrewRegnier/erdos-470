# Run 216 — Lean milestone readiness

**All 19 requested modules and their seven local dependencies passed an
isolated Lake build with warnings treated as errors.** The package used
Lean 4.33.1 and a prebuilt Mathlib cache pinned to
`0df444a360eaa60ab8c11dca51a86af692955474`. This checks the Lean sources
through Run 215. The analytic proofs, numerical searches and complete
Erdős problem remain outside the scope of this build.

## Source inventory

| Group | Modules | Result |
|---|---|---|
| Repair and propagation | Repair207, Propagate208, Power209 | Pass |
| Bridge and deletion | Bridge209, Floor209, Assembly210, Delete210, Sparse210, Boundary210 | Pass |
| Weighted and fringe estimates | Weighted211, Harmonic211, Fringe211 | Pass |
| Multi-pair and exchange | Pairs212, Master213, Exchange213, Rigid213 | Pass |
| Target and final prime | Target214, Primitive215, Last215 | Pass |
| Required local support | DivisorIntervals, Internal, Multi, Merge210, Sides210, Equal210, Reciprocal211 | Pass |

At inspection the research checkout pointed to
[AndrewRegnier/erdos-470](https://github.com/AndrewRegnier/erdos-470).
Local HEAD and the locally cached origin/main both named
`61dead71b9367a7b4f9db0e0d0aa813fd5c6e76e`. No fetch, staging,
commit or push was performed. The separate six-prime repository was
not changed.

Only [DivisorIntervals](../DivisorIntervals.lean), [Internal](Internal.lean)
and [Multi](Multi.lean) in this inventory were already tracked. A
future source sync needs **23 new Lean files**, including four support
files in addition to the 19 requested modules. [Merge210](Merge210.lean)
is required by Assembly210, [Sides210](Sides210.lean) and
[Equal210](Equal210.lean) by Delete210, and [Reciprocal211](Reciprocal211.lean)
by Harmonic211 and Weighted211. The [manifest](sync216.sha256) identifies
the precise sources and audit artifacts. Include the verification
driver, logs and cited documentation separately when publishing.

## Reproduction and scope

The research repository has no root Lake package. From this directory,
run `zsh sync216.sh` with the same dependency caches available. The
[driver](sync216.sh) copies all sources into a new temporary flat
package to preserve the existing unqualified imports. It links prebuilt
external library artifacts into that temporary package and rebuilds
each local module in dependency order with `lake --wfail build`.
Lean jobs use `-j1` and `LEAN_NUM_THREADS=1` at low scheduling priority.
It then builds a single joint importer with the whole package.

The cache locations can be supplied as `LEAN_CACHE_PROJECT` and
`LEAN_MATHLIB_CACHE`. The first is a prepared Lean 4.33.1 project
whose Lake environment locates Mathlib's compiled dependencies.
The second contains the compiled pinned Mathlib. A fresh-clone
dependency bootstrap and GitHub Actions were not tested.

The [joint audit](axioms216.py) generated a file importing all 26
modules at once and issuing `#print axioms` for all 127 public
top-level theorem and lemma declarations identified in these sources.
The [build log](sync216.log) contains all 127 responses. Each used a
subset of `propext`, `Classical.choice` and `Quot.sound`. The source
scan found no `sorry`, `admit`, `axiom`, `native_decide` or `unsafe`
tokens. This check does not inventory generated declarations or
private helpers separately.
