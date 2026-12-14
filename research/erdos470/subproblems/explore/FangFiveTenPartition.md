# Coprime-to-three support ten partition

The complete bounded trace `~/.cache/lefttosolve470/subproblem-build/Fang5Support10LargeProbe.jsonl` starts at `7;9;5,1,0` and contains 420,397 states, 101,665,713 JSONL bytes, and a maximum depth of 339. Its SHA-256 is `c0777360fe75ddb70e0699589d1bcb02effb0362913152e9724023c183298ab5`. A streaming scan matched each record against its parent's next listed child and ended with an empty stack. The estimates below come from Python arithmetic, trace bookkeeping, and the block encoder.

## Exact arithmetic split

Write the ten distinct prime factors in increasing order and put $B=10^{21}$. If each actual prime is at least its entry $f_i$ in a comparison row, the abundancy index is at most $\prod_i f_i/(f_i-1)$ for arbitrary positive exponents.

| Candidate family | Comparison row | Exact upper product |
| --- | --- | ---: |
| 5 absent | 7, 11, 13, 17, 19, 23, 29, 31, 37, 41 | $131710070791/71663616000<2$ |
| 5 present, 7 absent | 5, 11, 13, 17, 19, 23, 29, 31, 37, 41 | $131710070791/66886041600<2$ |
| 5 and 7 present, third prime at least 17 | 5, 7, 17, 19, 23, 29, 31, 37, 41, 43 | $435656388001/220723937280<2$ |

Each row consists of the smallest allowed distinct primes in order, with composites skipped. Thus the first two primes are 5 and 7 and the third is 11 or 13. The corresponding inputs to `close_of_ranked_upper` are the box `⟨[], 7, 10⟩` and the trace roots `9;9;5,1,0` and `15;8;5,1,0:7,1,0`. The latter two appear as exponent-cap leaves in the trace. [RankedTail.lean](../RankedTail.lean)

For third prime $t=11,13$, let $a=v_5(n)$ and $b=v_7(n)$. Multiplying $t$ by the seven smallest primes greater than $t$ gives $D_{11}=35336848261$ and $D_{13}=131710070791$. Every completion of that sector has $n\ge 5^a7^bD_t$. Since $n<B$, the last possible $a$ is 13 in the 11 sector and 12 in the 13 sector.

| Third prime | Upper bounds on $b$, indexed by $a=1,2,\ldots$ |
| --- | --- |
| 11 | 11, 10, 9, 9, 8, 7, 6, 5, 4, 4, 3, 2, 1 |
| 13 | 10, 10, 9, 8, 7, 6, 5, 5, 4, 3, 2, 1 |

In a deeper prefix, replace $D_t$ with the product of the other prefix powers at their minimum exponents and the ranked tail floors. A slot with prime $q$ can be fixed at its minimum exponent whenever $Aq\ge B$, where $A$ is the complete ranked minimum product. For an explicit exponent partition, use exact valuation children followed by the open remainder `e+1,0`. For an explicit prime partition, take a permitted odd prime or move the next lower bound to the next odd candidate. Each cutoff belongs to the continuation until a size or abundancy check closes it.

## Measured partition

Use a prefix split before fixing both $a$ and $b$. Early exponent-only splits can move the search order and leave large files. A row labelled `≥` is the continuation with all earlier choices in that column excluded. Counts are complete, disjoint subtrees of the original trace at the indicated boundary, with the split and composite-jump connector states counted separately.

| Prefix through third prime | Fourth prime | States |
| --- | --- | ---: |
| 5, 7, 11 | 13 | 365,452 |
| 5, 7, 11 | 17 | 48,299 |
| 5, 7, 11 | 19 | 709 |
| 5, 7, 11 | ≥23 | 1 |
| 5, 7, 13 | 17 | 5,880 |
| 5, 7, 13 | 19 | 42 |
| 5, 7, 13 | ≥23 | 1 |

The complete third-11 and third-13 sectors have 414,465 and 5,926 states. Inside `5,7,11,13`, split on fifth prime 17, 19, 23, or ≥29. Those subtrees have 275,676, 61,888, 25,248, and 2,635 states. In the 17 sector, split the sixth prime into 19, 23, or ≥29, with 122,608, 105,139, and 47,926 states.

At the following exact trace roots the next lower bound is 29 and every prefix exponent starts open at one. The trace splits $a=1$ from $a\ge2$ at each root. The counts cover both complete child subtrees.

| Ordered prime prefix | Remaining | $a=1$ | $a\ge 2$ |
| --- | ---: | ---: | ---: |
| 5, 7, 11, 13, 17, 19, 23 | 3 | 33,992 | 27,939 |
| 5, 7, 11, 13, 17, 19 | 4 | 22,421 | 38,250 |
| 5, 7, 11, 13, 17, 23 | 4 | 25,341 | 79,796 |
| 5, 7, 11, 13, 19, 23 | 4 | 6,351 | 30,546 |
| 5, 7, 11, 17, 19, 23 | 4 | 930 | 33,507 |
| 5, 7, 13, 17, 19, 23 | 4 | 41 | 4,701 |

Good first proof-file roots are `19;7;5,1,0:7,1,0:11,1,0` (711 states), `19;7;5,1,0:7,1,0:13,1,0` (44), and `29;4;5,1,1:7,1,0:11,1,0:17,1,0:19,1,0:23,1,0` (930). For the large descendants, keep the original certified parity and size-fix transitions. At a further manual valuation split, try `a = 2`, `a = 3`, `a ≥ 4` within the raised-five side, and `b = 1`, `b = 2`, `b ≥ 3` as needed. Rerooted searches need their own measurements. For example, pinning both valuations at one at the much earlier `5,7,11,13,17` prefix still has work left at 16,000 states.

## Replay file sizing

A reproducible file frontier descends through any subtree exceeding the file quota and cuts its first descendants at or below that quota. Retain the exact ancestor transitions as connector certificates with child `ClosedBelow` hypotheses. Pack small sibling cuts into one file when their combined work fits the same budget. The following counts precede that packing. They sum to the trace total when the connector states are included.

| State quota per cut | First subtrees at or below quota | Connector states | Max palette-prefix entries per subtree | Max parity-prefix entries per subtree | Max sweep actions per subtree |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1,000 | 1,107 | 1,845 | 31,473 | 19,147 | 249 |
| 1,800 | 614 | 1,015 | 44,674 | 22,062 | 370 |
| 2,500 | 430 | 716 | 50,512 | 34,745 | 584 |
| 4,000 | 260 | 429 | 74,663 | 50,647 | 855 |

To reproduce a cut, scan the JSONL in preorder, add each finished child's metrics to its parent, and retain a child as a cut when its subtree fits the quota and its parent's exceeds it. A cut is a contiguous run of its counted number of records starting at that key. Keep `box`, `afterFreeze`, `children`, and parity data intact. A parity advance or size freeze in the parent is part of the connector, and the child certificate applies only to the child box. The existing connector interface is `checkParityBoundedBlock_closes` with a `ClosedBelowCuts B cuts` premise. [FangParityCertificate.lean](../FangParityCertificate.lean)

The largest 1,800-quota subtree has 1,799 states at `61;3;5,2,0:7,2,0:11,1,0:13,2,1:17,1,0:23,1,0:31,1,0`. The guided/rank encoder with block quota 120 gives 17 blocks, a largest block of 117 states, 2,703 packed bytes, and 13,634 Lean source bytes before the prelude. The complete third-13 subtree gives 61 blocks, 10,120 packed bytes, and 45,350 source bytes before the prelude. The comparable H3 replay had 2,458 states and 21 blocks, with peak checkpoint RSS about 3.18 GiB. Its standalone run crossed the local 4.3 GiB stop early. This makes elaboration and memory, rather than compressed source length, the risk to measure before grouping more files. Start with 1,000 states per file and block quota 120, including the 1,799-state cut as a separate stress test. Treat 2,500 and 4,000 as sensitivity estimates until a standalone check measures headroom below 7 GB and 30 minutes.

Per-state work varies substantially. The largest whole divisor family has 19,200 entries at a size leaf. The largest selected prefix families have 1,296 divisor entries for a palette, 1,080 for parity, and 160 for a prefix sweep. The largest minimum witness has 326 weights and the largest sweep witness has 196. A single sweep spans 1,088,730 integers on $[193,1088923)$, encoded as two prefix intervals. The maximum sweep action count per state is eight. Track prefix entries, action counts and witness weights alongside states when combining smaller cuts. Scaling the 76 seconds of H3 checkpoint time by states gives about 3.6 hours of serial kernel work for the whole trace. That estimate excludes repeated setup and variation in per-state work.

## Terminal-rule probes

Run `GenerateFangThreeFourteen.py --prime 5 --support 10 --fast --parity --prefix-bulk --structure-only --initial-box "$box"` with and without `--last-prime`. For the capped rows add `--max-states 16000`. All times below are Python wall time.

| Initial box | Baseline | With `--last-prime` | Terminal closures | Time before / after |
| --- | ---: | ---: | ---: | ---: |
| `15;7;5,1,0:7,1,0:13,1,0` | 5,926 | 5,922 | 4 | 5.10 / 5.05 s |
| `19;5;5,1,1:7,1,1:11,1,0:13,1,0:17,1,0` | 16,000, 12 pending | 16,000, 14 pending | 125 | 9.40 / 9.47 s |
| `19;5;5,2,1:7,1,1:11,1,0:13,1,0:17,1,0` | 16,000, 15 pending | 16,000, 11 pending | 209 | 9.27 / 9.38 s |
| 1,799-state stress root above | 1,799 | 1,779 | 20 | 0.77 / 0.76 s |

Use `--parity --last-prime` in the block encoder for regenerated terminal-rule traces. The two complete probes save fewer than 1.2% of states. The capped probes show that the terminal rule can replace hundreds of sweeps but leave large frontiers, so retain the prefix and exponent partition either way. To encode an existing cut use `GenerateFangThreeFourteenBlocks.py CUT.jsonl OUT.lean --prime 5 --support 10 --initial-box "$box" --fast --parity --prefix-bulk --rank-witnesses --guided-witnesses --quota 120`.
