# A fourth distinct prime above 17

Every odd weird number has at least four distinct prime divisors above 17, assuming the published small-number bounds and the exact searches indicated below. A least counterexample in this divisor-closed rank class has every proper divisor deficient. The [cutoff at 13](fourth_largest13.md) forces 17 into its support, and the third-prime and second-prime bounds give three ordered tail primes at least 23,47,53. The larger current third-prime bound would raise 23 to 29, but the searches used 23.

The [support enumeration](fourth_largest17.py) exhausts size at least four through 17, containing 17. It rejects a nondeficient squarefree small core or a support which cannot reach abundance even at saturated prime factors. Nine supports remain. All exponents are free from one, with the three new prime slots initially unfilled. The [one-prime variable digit rule](variable_digit_boxes.md) and [two-prime variant](variable_digit_pair.py) cover unknown large primes without fixing their exponents. For two primes starting at L and smooth saturated index U/V, the first is bounded by 4V/(2V-U) and the second by 2V(L-1)/(2V(L-1)-UL) when the denominators are positive. The digit-rectangle check uses the first upper bound to attach all first-prime layers, then its lower bound L to estimate the new width for the second. Its bound on the excess uses the two minimal prime factors, and treats an unverified small hole as an open box. The targeted continuation at (3,7,13,17) solves the outstanding low-excess equations explicitly. [Targeted proof, exact coverage and replay](fourth17_support4.md)

| Smooth support | Visited boxes | Individually certified large leaves |
|---|---:|---:|
| 3,5,7,17 | 297 | 0 |
| 3,5,11,17 | 45,767 | 940 |
| 3,5,13,17 | 54,249 | 2,607 |
| 3,7,11,17 | 534,391 | 20,508 |
| 3,7,13,17 | 6,612,662 | 68,443 |
| 3,11,13,17 | 80,624 | 6,939 |
| 3,5,11,13,17 | 559 | 0 |
| 3,7,11,13,17 | 1,804,274 | 84,676 |
| 5,7,11,13,17 | 1,145 | 122 |

All nine checkpoint stacks were inspected after completion and were empty. Run the driver with a fresh checkpoint directory in the cached python-flint environment; for the targeted support use the continuation instructions linked above. This result is a computational proof and depends on the underlying six-prime exclusion. Its fewer-than-six input has an independent replay in [up_to_five.py](up_to_five.py).
