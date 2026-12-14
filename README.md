<img src="assets/icon.svg" width="64" height="64" alt="">

# Erdős Problem 470(i) — Odd Weird Numbers Research Repository

Open research workspace for **Erdős Problem 470(i)** (*do there exist any odd weird numbers?*), published openly so anyone interested can inspect, reproduce, or build toward a full resolution.

> **Status summary:** Erdős 470(i) remains **open** in full generality. This repository contains Lean 4 formalized theorems, dual-replayed computational exclusions for **$\omega(n) \le 7$** (25 of 26 cases closed + 351/351 upstream equations verified; final row `last17` paused mid-run), and reviewed theoretical barrier & structural theorems for unrestricted $\omega(n)$.

---

## Start Here

- **Master verified results ledger:** [`research/erdos470/constructive/RESULTS.md`](research/erdos470/constructive/RESULTS.md)
- **Verification & Lean status audit:** [`research/erdos470/constructive/lean-status.md`](research/erdos470/constructive/lean-status.md)
- **Research harness overview:** [`research/erdos470/README.md`](research/erdos470/README.md)

### Companion Public Repositories & Formalization Queues
- **Six-prime publication ($\omega(n) \le 6$):** [AndrewRegnier/erdos-470-six-primes](https://github.com/AndrewRegnier/erdos-470-six-primes)
- **Bounded $10^{21}$ Lean 4 formalization (`odd_weird_10_pow_21`):** Currently being verified and merged into [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`8,573` staged Lean files across Ranks 7–12).

---

## Key Results by Verification Tier

### 1. Lean 4.33.1 Kernel-Verified Theorems (Zero `sorry`, Standard Axioms Only)
- [`research/erdos470/constructive/Multi.lean`](research/erdos470/constructive/Multi.lean) — Unconditional tail-exclusion theorem (`Internal470.notWeirdMulti`, `pairPowers`, `notWeirdHalf`): excludes arbitrary odd tails up to $\lfloor h/2 \rfloor - 1$ distinct primes (arbitrary exponents) for any common divisor $h \ge 6$ of $2m$ and $\sigma(m)$.
- [`research/erdos470/constructive/Rank7.lean`](research/erdos470/constructive/Rank7.lean) — Formalized Rank-7 gap, power, and fringe lemmas (`pairedGap`, `pairedPower`, `pairedFringe`).
- Additional Lean 4 modules in [`research/erdos470/`](research/erdos470/) and [`research/erdos470/subproblems/`](research/erdos470/subproblems/).

### 2. Rank-7 Exclusion ($\omega(n) \le 7$, Arbitrary Size & Exponents) — 25 / 26 Cases Closed
- **Upstream audit:** All **351 / 351** upstream reduction equations independently verified ([`rank7_audit.md`](research/erdos470/constructive/rank7_audit.md), [`upstream7/README.md`](research/erdos470/constructive/upstream7/README.md)).
- **Closed & dual-replayed with SHA-256 manifests:**
  - All 7-prime odd weird squares ([`squareclosure.md`](research/erdos470/constructive/squareclosure.md))
  - All `E = 22` and 8 of 9 `(3, 5, ...)` nonsquare rows ([`nonsquare.md`](research/erdos470/constructive/nonsquare.md), [`fourrows.md`](research/erdos470/constructive/fourrows.md))
  - Entire `(3, 7, ...)` sector (`E = 2, 6, 18`) via sublinear continued-fraction / Euclidean chord-lattice solver ([`threecases.md`](research/erdos470/constructive/threecases.md), [`sector618.md`](research/erdos470/constructive/sector618.md))
- **Remaining case (`last17`):** `(3, 5, 17; E = 2)` — source solvers (`meshP17.cpp`, `meshA17.cpp`, `finalP17.cpp`, `finalA17.cpp`, `full17.py`, `pool17.py`, `validate17.py`) are included in [`research/erdos470/constructive/`](research/erdos470/constructive/).

### 3. Unrestricted Erdős 470(i) — Barrier & Structural Theorems (Reviewed Written Proofs + Exact Controls)
- **Dead-end barriers rigorously proved:**
  - *Congruence / smooth-modulus / 2-adic barrier:* [`moving470.md`](research/erdos470/constructive/moving470.md)
  - *Univariate Schinzel-H polynomial template barrier:* [`schinzel194.md`](research/erdos470/constructive/schinzel194.md)
  - *Outside-mass-only packing barrier at exponent $13/8$:* [`packing205.md`](research/erdos470/constructive/packing205.md) (explicit infinite odd deficient family satisfying all relaxed outside-mass inequalities at $13/8$ while failing the actual crossing).
- **First reciprocal cutoff & Cramér reduction:**
  - First weak cutoff bound tightened to **$R \le k^{5/3 + o(1)}$** ([`packing205.md`](research/erdos470/constructive/packing205.md), building on [`cutoff199.md`](research/erdos470/constructive/cutoff199.md), [`packing200.md`](research/erdos470/constructive/packing200.md), [`barrier202.md`](research/erdos470/constructive/barrier202.md), [`rigidity203.md`](research/erdos470/constructive/rigidity203.md)).
  - Under Cramér's conjecture, *any* unbounded sequence of odd deficient first strict cutoffs yields **infinitely many primitive odd weird numbers** ([`packing200.md`](research/erdos470/constructive/packing200.md)).
  - Unconditional exclusion of 2-prime ties and squarefree 3-prime ties; any first 3-prime tie requires square cutoff and $X > 10^{84}$ ([`rank200.md`](research/erdos470/constructive/rank200.md), [`three203.md`](research/erdos470/constructive/three203.md)).
- **Parity-sensitive actual-excess coverage:**
  - [`linear205.md`](research/erdos470/constructive/linear205.md) proves every fresh linear abundant completion $AX$ at a deficiency-3 three-prime tie is pseudoperfect (under stated spacing/window hypotheses) via a mod-8 odd-square obstruction that fails on even weird numbers (`70`, `6,071,999,710`).

---

## High-Leverage Open Entry Points for Contributors

1. **Generalize parity-sensitive actual-excess coverage ([`linear205.md`](research/erdos470/constructive/linear205.md)):** Does *any* odd deficient gap-free base $C$ ($H_C(k) \le 2$ for all $k \mid C$) admit a fresh linear prime $A$ making $AC$ weird? (Fails for even $C = 10 \implies 70$.)
2. **Inner-gap obstruction ([`packing205.md`](research/erdos470/constructive/packing205.md)):** Can any odd deficient gap-free core $V$ achieve a proper gap $\ge (3/4 - o(1)) D(V)$? Ruling this out breaks past the $13/8$ outside-mass barrier.
3. **First strict cutoff existence:** Does there exist *any* odd deficient $m$ with a divisor $k > 1$ such that $\sum_{d \mid m,\, d \le k} 1/d + 1/k > 2$? (Exhaustively checked through $k \le 8{,}000$, and minimal rank $\le 7$ bases through $k \le 100{,}000$.)
4. **Close the final Rank-7 row (`last17`):** Finish `(3, 5, 17; E = 2)` using `full17.py` / `pool17.py` / `validate17.py` to complete the unconditional $\omega(n) \le 7$ theorem.

---

## Repository Layout

- `research/erdos470/constructive/` — Main reviewed research notes, Lean 4 proofs (`Multi.lean`, `Rank7.lean`), C++/Python solvers, and SHA-256 verification manifests.
- `research/erdos470/pilot/` — Earlier exploratory notes and scripts (unreviewed unless explicitly cited in `constructive/RESULTS.md`).
- `research/erdos470/subproblems/` — Bounded-variant Lean 4 certificates and search tools.
- `research/erdos470/*.lean`, `*.py`, `*.md` — Core Lean lemmas, scripts, and handoff notes.

*Note: Multi-GB raw computational shard/sieve directories (`last17/`, `sector/`, `finals/`, `lanes/`, `coverage.sqlite`) are excluded via `.gitignore` and are reproducible from the included source scripts.*
