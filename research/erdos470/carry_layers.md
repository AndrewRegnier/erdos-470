# Exact subset sums under a fresh prime power

For \(m>0\), prime \(p\nmid m\), let \(A\) be the set of sums of subsets of **all** divisors of \(m\); let \(T\) use its **proper** divisors. The empty sum is allowed. Then \(mp^a\) is pseudoperfect exactly when a length-\(a\) path from zero reaches a carry \(c\) with \(m-c\in T\). A step from \(h\) to \(h'\) is legal if \(ph'-h\in A\). All these equivalences are kernel-checked. [PrimePowerCarry.lean](PrimePowerCarry.lean)

Each divisor of \(mp^a\) has a unique layer \(p^j\) and coefficient dividing \(m\). The full number may occur only in the highest layer; there the digit must come from \(T\). Divisibility by increasing powers of \(p\) carries the lower digit sum to the next layer. A path reaching \(c\) sums to \(cp^a\) in the lower layers. Adding a top digit \(m-c\) represents \(mp^a\). Disjointness at the layer boundaries ensures the constructed representation uses distinct divisors. [DivisorLayerDigits.lean](DivisorLayerDigits.lean) · [CarryLayers.lean](CarryLayers.lean)

If \(S=\sigma(m)\), all carries are at most \(\lfloor S/(p-1)\rfloor\). Zero can be prepended to any path; reachable sets only grow with depth. In the finite graph, each new reachable state first appears on a simple path. Thus pseudoperfectness stabilizes by exponent \(\lfloor S/(p-1)\rfloor\), at every coprime prime with no assumption on primitivity. The Python search uses the slightly sharper cap \(\lfloor(S-1)/(p-1)\rfloor\) since every **finite** lower digit sum divided by \(p^a\) is strictly below \(S/(p-1)\). The first abundant exponent is computed independently using \(e_{a+1}=pe_a+S\), where \(e_0=S-2m\). The two thresholds classify **all** exponents, including numbers inheriting a nondeficient proper divisor.

At \(m=14,p=5\) the first abundant exponent is 1 and the first pseudoperfect one is 2. This recovers weirdness of 70 and pseudoperfectness of 350 from the same graph. For the odd core \(m=325,p=3\) both thresholds are 5, so testing only two or three layers would miss the first representation. Testing actual divisor subsets on 2,413 prime powers agreed with the graph. [Exact checker](carry_layers.py)

~~~sh
python carry_layers.py 14 5 --cross-check
python carry_layers.py 325 3
python harness.py check pseudoperfectIffCarry
~~~

## A class for which all prime powers are safe

Suppose a deficient core \(m\) has \(g\mid m,\sigma(m)\), \(g>0\), and its proper divisors attain **every** multiple of \(g\) through their sum. Write \(M=m/g\), \(H=(\sigma(m)-m)/g\). For **any** fresh prime \(p\), every abundant \(mp^a\) is pseudoperfect. The proof does not assume a bound on the exponent or primitivity of the completed number.

In units of \(g\), the top layer supplies \([0,H]\). Lower layers can also use \(m\), giving \([0,H]\cup[M,M+H]\). If \(p\le H+1\), adding \([0,H]\) to \(p[0,T]\), for integer \(T\ge H\), gives the full integer interval \([0,H+pT]\). The translate by \(M\) joins it whenever \(M\le pH\). Induction therefore covers every multiple of \(g\) through the full proper-divisor sum after any positive exponent. This preservation statement also applies to deficient extensions satisfying the two inequalities.

For the application to an abundant extension put \(D=M-H>0\). The limiting index inequality gives \(pD<2M\). If \(D\ge2\) then \(p\le H+1\), and \((p-2)D<2H\) implies \(M\le pH\) for \(p\ge3\). For \(D=1\) the lower digit intervals join directly to give \([0,M+H]\), and \(p\le M+H+1\) suffices. The target \(mp^a\) is a multiple of \(g\) within the covered range. For the binary case, add the full divisor of the core in all lower layers and represent the remaining normalized target with the ordinary digits. The theorem, including this case, is [kernel-checked](ProperPowerCoverage.lean). This explains why a failure of a single direct representation is inconclusive; the full sequence of carries can close the family. [Previous exponent-one theorem](DivisorIntervals.lean)

An odd weird completion of a deficient coprime core by a single prime power therefore forces a missing proper-divisor sum among the multiples of **each** positive common divisor of the core and its full divisor sum. The criterion is strongest when their gcd is large. For coprime cores, 2 is generally a missing sum already, so this implication alone cannot settle excess two.
