# Run 232 — Scope of Run 231 for existing tables

The conclusions here are conditional on the written analytic result in
[Run 231](run231.md); its Lean module verifies only the finite implication
stated there. They do not add a completed search or a new exclusion to the
existing tables.

| Existing question | Immediate consequence of Run 231 |
|---|---|
| [last17](sector618.md), the remaining rank-seven row | None: its least prime is 3, below the hypothesis P ≥ 10¹⁰. The row 3,5,17 with E=2 remains open, subject to the cited upstream reductions and verification limits. |
| Rank at most seven | None from the large-P theorem. In fact any abundant number of rank at most seven has P≤7: if P≥11 then its index is strictly less than (11/10)⁷<2. Thus this entire rank range lies outside Run 231's hypothesis. The rank-seven reduction and its dependencies remain as recorded in [rank7_audit.md](rank7_audit.md). |
| Bounded-P searches at P=3, 5, 7 or 11 | None of their numerical ranges is extended by Run 231. In particular the [small-excess searches](test214.md), [inverse searches](search226.md), and [rank-ten frontier](rank230.md) retain their stated bounds and unfinished branches. A fixed small P cannot be substituted for the least prime of a divisor of N unless that divisor actually has least prime at least 10¹⁰. |
| P≥10¹⁰, arbitrary rank, Q and exponents | Every weird N satisfies 0<E/N<exp(−P²/500000). For an abundant divisor M and r dividing N/M, r^(v_r(M)+1)>exp(P²/500000). This is a necessary condition, not an existence result or a finite enumeration. |
| P≥10¹⁰ and log Q≤P²/100000 | N is primitive, E<Q³, and the simultaneous floor equations of Run 231 hold at every prime power. The separate sharper E<Q^(4/5) result requires P≥exp(110) and Q≤exp(P), as in [threshold231.md](threshold231.md). |

The unrestricted relative bound applies to an abundant divisor V only
when V itself meets the least-prime threshold. It cannot be transferred
backwards to a small-P parent: in particular, an abundant divisor whose
smallest prime is large does not make the last17 row eligible. The
prime-power inequality for a nonprimitive candidate also must retain
v_r(M)+1; the fresh-prime special case alone does not cover repeated
primes.
