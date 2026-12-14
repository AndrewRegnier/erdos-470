# Constructing large integers with small normalized excess

Let \(m\) be a deficient odd integer, \(s=\sigma(m)\), and \(g_0=\gcd(m,s)\). Put \(M=m/g_0\) and \(S=s/g_0\). Choose a product \(P\) of distinct fresh odd primes and put \(B=2MP-S\sigma(P)>0\). If \(j>0\) and \(A\) satisfy \(AB=2(M-j)\) and \(p=AP-1\) is a fresh prime, then \(n=mPp\) has

\[
 \sigma(n)-2n
 =g_0P\bigl(A S\sigma(P)-2M(AP-1)\bigr)
 =2jg_0P.
\]

When \(\gcd(j,Mp)=1\), the common divisor of \(n\) and its excess is exactly \(g_0P\). The reduced denominator of the abundancy index is \(Mp\) and the normalized excess is \(2j\).

For one fresh prime \(P=q\), put \(D=2M-S\) and solve \(q=(S+B)/D\), with \(B\) a divisor of \(M-j\) so that \(A\) is even. For two fresh primes \(P=qr\), the equation becomes

\[
 (Dq-S)(Dr-S)=2MS+DB.
\]

Equivalently, choosing \(q\) fixes a short range of \(r\) for a given bound on \(B\). Then \(j\equiv M\pmod B\) determines the small normalized excess targets. This yields candidates directly and can produce large reduced denominators.

## A 67-digit squarefree example

Take \(m=127890471345=3\cdot5\cdot7\cdot13\cdot73\cdot769\cdot1669\). Then \(g_0=105\), \(M=1218004489\), and \(S=2436008960\). Choose

\[
 q=135333833,\quad r=9696306829857433,\quad
 j=23,\quad B=82,\quad A=29707426.
\]

The resulting prime \(p=Aqr-1=38983224248221844184168587596513\) gives

\[
\begin{aligned}
 n &= 6542273205388695017747027296109671423866841582915697377084989919665,\\
 \frac{n}{\gcd(n,\sigma(n))}&=47481742130027856484175882425342554746857,\\
 \sigma(n)-2n&=6338111323374549764410227870=4830qr.
\end{aligned}
\]

There is a four-term certificate entirely in one divisor layer:

\[
  4830qr=(1+35+949+3845)qr.
\]

Here \(35=5\cdot7\), \(949=13\cdot73\), and \(3845=5\cdot769\) all divide \(m\). This also illustrates a quick filter on the whole construction: whenever distinct divisors of \(m\) sum to \(2jg_0\), multiplying them by \(P\) certifies pseudoperfectness for every admissible closing prime.

The excess is a sum of ten distinct proper divisors of \(n\). Their coefficients in the following expression are divisors of \(m\).

\[
 qr(4745+73) + r(1405389795+166307505+50054979+2189343+58415+5383+511+65).
\]

The second parenthesis equals \(12q\), so this representation certifies pseudoperfectness. Python-FLINT 0.9.0 verified the primality of all ten factors, and exact integer arithmetic verified the divisor sum and representation. The one- and two-prime searches found 1,915 exact normalized-excess matches across 202,402 deficient prefixes. Every one of the 254 matches above \(10^{21}\) had a subset-sum certificate. The search sampled when a prime interval exceeded its configured scan budget.
