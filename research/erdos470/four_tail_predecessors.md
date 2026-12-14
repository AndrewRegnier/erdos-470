# Filling the interval after a failed width lift

Suppose a nonempty covered 105 prefix of size $m$ has failed its first width lift, and four fresh increasing prime powers with bases $P=p_1<p_2<p_3<Q=p_4$ produce an abundant integer $mk$. For $P\ge410000$ and $Q\le100P$, **every actual excess $e\ge R$ is represented**, where $R$ is the explicit radius below. This ordinary proof uses the full-core divisor $ms$ at selected earlier scales $s$. No primitivity is required. The numerical factor 100 may be replaced by a fixed constant if the lower threshold for $P$ is changed accordingly.

The [prefix and reciprocal bounds](close_four_tail.md) give $D=6$, $3P/4<m\le P+40$, and $3/m<\sum 1/p_i$. The proper digits of the core, of total weight $T=m-6$, contain $[18,T-18]$ and their successive gaps are at most two. Write $W=T-36$. Select a tail prime $L>P$ with $H=L-P\le W+1$. One can always take $L=p_2$: the reciprocal bound gives $p_2<3mP/(3P-m)<1.501P$. Define
\[
 J=\left\lceil\max(0,P-W-1)/H\right\rceil,\qquad R=18(1+P+L)+PJ.
\]
For either this choice or any $L\le1.501P$ satisfying the width bound, $H\ge2$, $J\le P/8+22<W$, $R\le P^2/8+70P$, and $2R<0.251P^2$. The checked [initial digit lemma](CloseDigitLayers.lean) on scales $1,P,L$ supplies a continuous interval of width $T(1+P+L)-2R$. It exceeds $200P$ and therefore attaches both remaining singleton proper-digit layers. In this proof width means last minus first. A layer at scale $s$ extends the right endpoint by $Ts$ whenever the present width is at least $2s$, because the proper digit gaps are at most two.

Process all composite divisor scales $t\mid k$ in increasing order. Before each such step, greedily attach any available and previously unused single divisor $ms$ for a processed $s<t$ whenever its weight is at most the current width plus one. It simply translates the continuous interval and extends its right endpoint by $ms$. These singleton weights are disjoint from the proper-core layers by unique factorization between core and tail. They are proper because $s<k$.

At each step $t\ge P^2$. The current width is at least $T\sum s-2R$ over any chosen distinct processed predecessors, plus the weight of any of their top divisors already attached.

* If an included prime $p$ has a smaller tail prime $r$ outside the support of $t$, the predecessor $s=tr/p$ divides $k$ and is at least $t/100$. Its proper layer alone gives width greater than $2t$ after subtracting $2R$.
* Otherwise the support is an initial segment. If it has length at least two, take $s=t/P$ and $s'=t/p_2$. Their sum is greater than $3t/(2m)$ since the first two reciprocals are at least half the full reciprocal sum. If its length is one, then $P^2\mid t$. Take $s=t/P$ and $s'=tp_2/P^2$. They are distinct predecessors with sum at least $2t/P>3t/(2m)$.
* In both initial-segment cases, $\min(s,s')\ge t/(1.501P)$ and $\max(s,s')\le1.501t/P$. Consequently $T\min(s,s')-2R>0.24t>6\max(s,s')$. The available proper width already exceeds $m\max(s,s')$, so the greedy step has attached both top divisors. The width is then at least $(2m-6)(s+s')-2R>2t$.

This attaches the layer at $t$ and proves the induction including $t=k$, using only proper core digits there. With $S=\sigma(k)$ the final interval reaches at least $TS-R$. Since $S/k\le(P/(P-1))^4<3/2$, we have $TS-e=m(2k-S)>mk/2>R$.

**Choice for the band $5P/4<Q\le3P/2$.** Take $L=Q$. Then $H>P/4$ and $J\le2$, so $R\le47P+18$. This puts every uncovered actual excess in the range of the [endpoint digit argument](far_low_digits.md). The small-core calculation for this band runs with `python3 close_four_small.py --wider`. The broader $Q\le100P$ bound on its own leaves all excesses below its stated radius open.
