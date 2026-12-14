# Modulo 35 restrictions in the five-center fringe

Suppose the five near primes in the [five-tail fringe reduction](five_fringe_choices.md) lie at distinct offsets from \(x=e-m\) in \(\{-14,-2,2,4,8,20\}\), where \(e\) is the actual excess of the completed number \(n\) and \(105\mid m\). Each near prime is fresh, so it is coprime to 35. Exactly eight classes of \(x\) modulo 35 allow five offsets. In each class exactly one offset is unavailable. [Exact checker](five_center_residues.py)

Let \(\ell\) be 5 or 7 and take a near prime \(p=x+c\) at exponent \(a\). If \(p\equiv-1\pmod\ell\) and \(a\) is odd, then the terms of \(\sigma(p^a)\) cancel in pairs modulo \(\ell\). Hence \(\ell\mid\sigma(n)\). Since \(\ell\mid m\mid n\), this implies \(\ell\mid e\) and \(\ell\mid x\). Whenever \(p\equiv-1\pmod\ell\) but \(\ell\nmid x\), the exponent of \(p\) is therefore even.

| \(x\bmod35\) | Omitted offset | Offsets forced to have even exponents |
| ---: | ---: | --- |
| 4 | −14 | 2, 20 |
| 11 | 4 | −2, 2, 8 |
| 14 | −14 | 20 |
| 15 | 20 | −2 |
| 18 | 2 | −14 |
| 25 | 20 | 2 |
| 31 | 4 | −2, 8 |
| 33 | 2 | −14, 8 |

Each of the eight classes forces at least one even exponent, so the sum of the five near exponents is at least six. The table describes the consequences of this particular test. Across the eight classes, it forces parity at five of the six offsets, with 4 the only offset never forced even.
