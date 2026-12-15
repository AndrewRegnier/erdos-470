<img src="assets/icon.svg" width="64" height="64" alt="">

# Erdős Problem 470(i) — Odd Weird Numbers Research Repository

Open research workspace for **Erdős Problem 470(i)** (*do there exist any odd weird numbers?*), published openly so anyone interested can inspect, reproduce, or build toward a full resolution.

> **Status summary:** Erdős 470(i) remains **open** in full generality. This repository contains **complete computational closure of all 26 / 26 Rank-7 cases (`ω(n) <= 7`, arbitrary size and exponents)** (with 351/351 upstream equations independently audited), **59 Lean 4.33.1 kernel-verified modules (229 public declarations, zero `sorry`, standard axioms only)**, **audited & dual-replayed world-record abundancy bounds (`I(N) < 7.2` for all odd weird numbers; `I(N) < 8` for all weird numbers)**, audited divisibility theorems (**`3 | N`** for all `ω(N) <= 9`, **`3 | N` or `5 | N`** for all `ω(N) <= 15`), and reviewed unrestricted structural theorems for arbitrary `ω(n)`.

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

### 1. Lean 4.33.1 Kernel-Verified Theorems (59 Modules, 229 Public Declarations, Zero `sorry`, Standard Axioms Only)
- Full inventory and serial `--wfail` verification logs in [`research/erdos470/constructive/lean-status.md`](research/erdos470/constructive/lean-status.md).
- Highlights include:
  - [`Multi.lean`](research/erdos470/constructive/Multi.lean) & [`Rank7.lean`](research/erdos470/constructive/Rank7.lean) — Unconditional tail-exclusion and Rank-7 gap/power/fringe lemmas.
  - [`Full221.lean`](research/erdos470/constructive/Full221.lean) — Unconditional $2 \le h < P$ floor-prime deletion.
  - [`Window229.lean`](research/erdos470/constructive/Window229.lean) & [`End230.lean`](research/erdos470/constructive/End230.lean) — Self-contained progression-window coverage and end-to-end `¬N.Weird` exclusion without external Bringmann–Wellnitz dependencies.
  - [`Rigid213.lean`](research/erdos470/constructive/Rigid213.lean), [`Chain234.lean`](research/erdos470/constructive/Chain234.lean), [`Last235.lean`](research/erdos470/constructive/Last235.lean), [`Persist236.lean`](research/erdos470/constructive/Persist236.lean), [`Route237.lean`](research/erdos470/constructive/Route237.lean), [`Pool238.lean`](research/erdos470/constructive/Pool238.lean) — Simultaneous floor-prime rigidity, gap-chain propagation, repeated-power persistence, and scaled-digit pooling.

### 2. World-Record Abundancy Bounds & Unrestricted Structural Theorems (Audited)
- **Global abundancy bounds (audited + dual-replayed):** **`I(N) < 7.2`** for all odd weird numbers and **`I(N) < 8`** for all weird numbers, even and odd ([`eight234.md`](research/erdos470/constructive/eight234.md), [`replay235.py`](research/erdos470/constructive/replay235.py), [`eightaudit235.md`](research/erdos470/constructive/eightaudit235.md)).
- **Arbitrary-$Q$ terminal-prefix dichotomy (audited, zero cap on $Q$, rank, or exponents):** At $P \ge 440{,}000$, every weird $N$ has a covered prefix $w$ with window radius $B \le w^{0.002}$ where either $w = N$ and $E < B$, or the next prime $q > w/(2B)$ and $-B < D(w) < 60 w^{0.668}$ ([`run237.md`](research/erdos470/constructive/run237.md), [`audit238.md`](research/erdos470/constructive/audit238.md)).
- **Moderate-$Q$ primitivity & excess bounds (audited):** For $P \ge 440{,}000$ and $\log Q \le P^2 / 2000$, weird $N$ is primitive, satisfies simultaneous `Rigid213` floors at every prime, and has $E < q_0^3$ (and $E < \max(\exp(100 a \log a), q_0^{1-1/(2a)})$ for $\log q_0 \le P^2 / 100{,}000$; [`run236.md`](research/erdos470/constructive/run236.md), [`audit237.md`](research/erdos470/constructive/audit237.md)).
- **Unrestricted squarefree & cubefree rank lower bounds (audited):** Every odd squarefree weird $N$ satisfies **$\omega(N) \gg P^{161/80}$** with zero bounds on $E, Q$, rank, or size ([`audit221.md`](research/erdos470/constructive/audit221.md), [`audit223.md`](research/erdos470/constructive/audit223.md), [`elementary228.md`](research/erdos470/constructive/elementary228.md)); cubefree odd squares and cubefree $3 \mid E$ satisfy $\omega(N) \gg P^{2+c}$ ([`review222.md`](research/erdos470/constructive/review222.md), [`sieve227.md`](research/erdos470/constructive/sieve227.md), [`audit228.md`](research/erdos470/constructive/audit228.md)).

### 3. Rank-7 Exclusion ($\omega(n) \le 7$, Arbitrary Size & Exponents) — 26 / 26 Cases CLOSED (100% Complete)
- **Upstream audit:** All **351 / 351** upstream reduction equations independently verified ([`rank7_audit.md`](research/erdos470/constructive/rank7_audit.md), [`upstream7/README.md`](research/erdos470/constructive/upstream7/README.md)).
- **Closed & dual-replayed with SHA-256 manifests:**
  - All 7-prime odd weird squares ([`squareclosure.md`](research/erdos470/constructive/squareclosure.md))
  - All `E = 22` and 8 of 9 `(3, 5, ...)` nonsquare rows ([`nonsquare.md`](research/erdos470/constructive/nonsquare.md), [`fourrows.md`](research/erdos470/constructive/fourrows.md))
  - Entire `(3, 7, ...)` sector (`E = 2, 6, 18`) via sublinear continued-fraction / Euclidean chord-lattice solver ([`threecases.md`](research/erdos470/constructive/threecases.md), [`sector618.md`](research/erdos470/constructive/sector618.md))
- **Final 26th row (`last17`: `(3, 5, 17; E = 2)` — 100% COMPLETE & VERIFIED):** All `12,200` output units (`6+6` small, `5,792` `meshP`, `5,774` `meshA`, `311` `fullP`, `311` `fullA`; `689,765` CPU seconds across `3.402 × 10^{15}` total span, zero hits) completed and verified against `inputs.sha256` (Linux WSL binary hashes recorded in [`last17_wsl_bins.sha256`](research/erdos470/constructive/last17_wsl_bins.sha256)).
- **Higher-rank divisibility exclusions (audited, arbitrary size, exponents, and `E`):**
  - Every odd weird `N` with **`ω(N) <= 9`** is divisible by **`3`** ([`run260.md`](research/erdos470/constructive/run260.md), [`run261.md`](research/erdos470/constructive/run261.md), [`audit262.md`](research/erdos470/constructive/audit262.md)).
  - Every odd weird `N` with **`ω(N) <= 15`** is divisible by **`3` or `5`** ([`seven262.md`](research/erdos470/constructive/seven262.md), [`audit263.md`](research/erdos470/constructive/audit263.md)).

### 4. Earlier Barrier & Structural Theorems (Reviewed Written Proofs + Exact Controls)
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
