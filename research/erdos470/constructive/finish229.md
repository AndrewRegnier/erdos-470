# Run 229 — Rank ten inside the 5005 branch

Assume N odd, ω(N)=10, least prime 5 and 2 ≤ σ(N)−2N < 5.
[Run 228](frontier228.md) forces the first four primes 5,7,11,13.
The following partial computation further restricts primes five through seven.
All powers are unrestricted.

**The fifth prime is 17 or 19.** Both passes together visited
42,675 penultimate supports and 25,331,691 complete boxes without
a hit. Rank ten remains open on 32 prefixes. The table lists the
intersection of the two logs’ deferred lines, with inclusive prime ranges.

| Fifth | Sixth | Seventh |
|---:|---:|---:|
| 17 | 19 | 23–73 |
| 17 | 23 | 29–53 |
| 17 | 29 | 31–43 |
| 17 | 31 | 37–41 |
| 19 | 23 | 29–43 |
| 19 | 29 | 31 |

## Method

The [driver](finish229.py) modifies [Run 227](replay227.md) at runtime.
It filters to third prime 11 and fourth prime 13, visits children in
reverse order through depth seven, and keeps the ascending saturation
stopping test. At depth nine, for each p already chosen, raise its minimum
exponent a while gcd(σ(p^a),K)>1 for the known radical K. Such powers
would force a prime ≥5 to divide the excess. This skips exactly a string
of impossible fixed children. Update N and S and re-sort the powers,
leaving the saturation bound unchanged. The final-prime inversion and
complete-support recursion are unchanged.

For a seven-prime prefix let a/b be Run 227's deficient index cap, t
the smallest available eighth prime and y=2b/(2b−a). When y<t,
saturating t still gives a deficient bound, limiting the remaining
prime search. The [first pass](finish229.log) handles y≤3t/4.
It visited 6,355 penultimate supports and 9,221,537 complete boxes
without a hit, deferring 46 prefixes. The [extra pass](finish229-extra.log)
takes 3t/4<y<t and also the triple 19,29,37. These are scheduling
choices only. Each deferred line reports the seven primes and floor(y).
A return immediately after a deferred line gives no exclusion for that
prefix. Counts are cumulative within each pass.

## Reproduction

From the constructive directory run serially with assertions enabled.

```sh
for pass in base extra; do
  { cat finish229.py; echo "scout('''"; cat replay227.py; echo "''')"; } |
    ssh drewdesktop wsl.exe -d Ubuntu -- nice -n 17 python3 - "$pass"
done
```

The CPU guard allows 62 seconds per pass (hard limit 64).
