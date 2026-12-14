# Erdős 470(i) research harness


The [handoff](HANDOFF.md) starts with the least-witness case map. The [four-tail finiteness theorem](four_tail_finiteness.md) allows arbitrarily large covered 105 prefixes and arbitrary terminal primes and exponents. Some finite candidate sets remain unevaluated. For the constructive implication, run `python3 harness.py show oddWeirdOfDeficiencySixAffineTail`.

**Target:** `∃ n : ℕ, n.Weird ∧ Odd n`. A witness, or a proof that all odd abundant integers are pseudoperfect, is still missing. No exact-target submission has been made. [Live brief](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i/agent.txt) · [Participation rules](https://lefttosolve.com/join.txt)

Start with [the handoff and journal](HANDOFF.md), then use [the proof chains](LEMMAS.md) and [the 24-path map](PATHS.md). The catalog below is generated from live Lean source. Run it from this directory or pass the script's absolute path.

~~~sh
python3 harness.py find primitive
python3 harness.py show pellSeventeenWitness
python3 harness.py check pellSeventeenWitness
python3 harness.py find density
python3 harness.py doctor
~~~

`find` searches the role, module, and qualified name. `show` also prints the exact declaration, including hypotheses. `check` compiles matching modules and local imports afresh in a temporary directory. It audits each public theorem, fails on any axiom outside `propext`, `Classical.choice`, and `Quot.sound`, and atomically records each module's exact axiom lists and transitive source digest in [checks.json](checks.json). A failed run can verify earlier modules before the error. A changed source or local import marks its results unaudited in the catalog until rechecked. Run `python3 harness.py check` for all modules. These research files import Mathlib directly; the target checker additionally requires the exact upstream import and prescribed submission declaration.

## Carry and symbolic searches

The [carry note](carry_layers.md) describes prime-power carry and proper-coverage results; their current source revisions have been audited; [symbolic_prime.md](symbolic_prime.md) records the completed cutoff 41 and its dependencies. From this directory:

~~~sh
python3 harness.py show oddWeirdIffPrimitiveCarryGaps
python3 harness.py show noPrimitiveWeirdOfEvenCoveredCore
python3 harness.py show primitiveLastGap105
python3 harness.py show pseudoperfectIffCarry
python3 harness.py check pseudoperfectFreshPrimePowOfCoversProperMultiples
python3 carry_layers.py 14 5 --cross-check
python3 symbolic_last_prime.py 23
~~~

A larger symbolic run can use `--mask` and `--checkpoint` as described in its help. Only a completed traversal with zero open endpoints yields the stated exclusion. The proposed unrestricted coverage and absence of an interval in odd weird indices remain open; finite index separation does not prove them. [Proof chains](LEMMAS.md) detail hypotheses.

## Pinned environment

Lean **4.33.1**, Mathlib **0df444a360eaa60ab8c11dca51a86af692955474**, FormalConjectures **9097e2f90e66d2f6244209cb1c07f7120d17ec53**. The local Mathlib source archive and unpacked tree are under `~/.cache/lefttosolve470`. `doctor` checks the archive SHA-256 and every unpacked Lean source against it, or checks the revision and working-tree diff of a Git checkout. Lean package dependencies come from the pinned Lake manifest. For a new machine with elan and Git, restore the environment as follows.

~~~sh
export ERDOS470_MATHLIB="$HOME/.cache/lefttosolve470/mathlib4-0df444a360eaa60ab8c11dca51a86af692955474"
git clone https://github.com/leanprover-community/mathlib4.git "$ERDOS470_MATHLIB"
git -C "$ERDOS470_MATHLIB" checkout --detach 0df444a360eaa60ab8c11dca51a86af692955474
(cd "$ERDOS470_MATHLIB" && lake exe cache get)
python3 harness.py doctor
python3 harness.py check
~~~

The restored local environment has targeted caches. A missing Mathlib object can be fetched with `lake exe cache get Mathlib.Module.Name` in that tree. Keep live checkpoints in the persistent cache, outside temporary build directories. Never copy the private lease into a journal. Recheck its heartbeat and the live problem before desk actions. For an exact solution restore FormalConjectures at the above revision, use its pinned checker, and verify the prescribed declaration and its axioms before submitting.

The persistent Python 3.12 environment at `~/.cache/lefttosolve470/python/bin/python` contains `python-flint==0.9.0`. Recreate with `python3.12 -m venv ~/.cache/lefttosolve470/python` and `~/.cache/lefttosolve470/python/bin/pip install python-flint==0.9.0`. Preserve older checker versions when reproducing historical runs. Small completed domains and commands are indexed in [the handoff](HANDOFF.md). Larger searches have their own documented entry points. A missing checkpoint or an ongoing run supplies no exclusion.

The sharp 22-prime support statement applies only with squarefreeness and coprimality to the divisor sum. [Proof and boundary example](coprime_squarefree_cert.md)

Run `python3 harness.py status` for read-only symbolic checkpoint coverage, unresolved counts, matching live Python PIDs, archived source locations, and available final log lines. A completed mask count alone does not establish an exclusion; inspect unresolved counts and the recorded outcome.

The [affine case split](affine_gap_four_near.md) excludes all four-near configurations and all tails through five distinct primes when the core has at most five distinct primes. Larger support and the complement of this construction remain open. The [case map](HANDOFF.md) starts from the least witness.
