"""Generate explicit witnesses for the cutoff's least-prime-five, seven-prime root."""

from argparse import ArgumentParser
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from CertificateSearch import leaf_subset, prime

sys.path.insert(0, str(Path(__file__).resolve().parent / "literal"))
from CertificateSearchSparse import candidates


B = 10**21


def generate():
    stack = [(7, 6, ((5, 5, 6, True),))]
    total = 0
    rows = {}
    while stack:
        p, r, factors = stack.pop()
        total += 1
        n = prod(w for _, w, _, _ in factors)
        s = prod(g for _, _, g, _ in factors)
        tail = range(p, p + 2 * r, 2)
        if B <= n * prod(tail):
            continue
        num = prod(q if free else g for q, _, g, free in factors) * prod(tail)
        den = prod(q-1 if free else w for q, w, _, free in factors) * prod(q-1 for q in tail)
        if num <= 2 * den:
            continue
        if 2 * n <= s:
            if r == 0 and 2 * n < s and all(s // g * (g - w) < 2 * (n // q)
                                             for q, w, g, _ in factors):
                assert n < B
                coords = []
                for q, w, _, _ in factors:
                    e = 0
                    while w > 1:
                        w //= q
                        e += 1
                    coords.append((q, e))
                ds = min((witness for witness, reflected, i, h in candidates(coords)
                          if not reflected), key=len, default=None)
                if ds is None:
                    ds, _ = leaf_subset(factors, s - 2 * n)
                assert ds is not None
                assert len(ds) == len(set(ds)) and sum(ds) == s - 2 * n
                assert all(0 < d < n and n % d == 0 for d in ds)
                rows[n] = sorted(ds)
            continue
        open_rows = [(q * w, i) for i, (q, w, g, free) in enumerate(factors) if free]
        if open_rows and (r == 0 or min(open_rows)[0] < p):
            v, i = min(open_rows)
            q, w, g, _ = factors[i]
            stack.append((p, r, factors[:i] + ((q, w, g, False),) + factors[i + 1:]))
            stack.append((p, r, factors[:i] + ((q, v, g + v, True),) + factors[i + 1:]))
            continue
        assert r > 0
        stack.append((p + 2, r, factors))
        if prime(p):
            stack.append((p + 2, r - 1, factors + ((p, p, p + 1, True),)))
    assert (total, len(rows)) == (907, 177), (total, len(rows))
    return rows


def write(f, rows):
    print("import BoundedSearch\n\nnamespace OddWeirdSubproblems\n", file=f)
    print("set_option maxRecDepth 4096 in\nprivate def fangSevenWitness : Nat → List Nat", file=f)
    for n, witness in sorted(rows.items()):
        print(f"  | {n} => {witness}", file=f)
    print("  | _ => []", file=f)
    print("""
set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem fangFiveSevenRoot_closed :
    (⟨[⟨5, 1, false⟩], 7, 6⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply replayBelow_closes (witness := fangSevenWitness) (fuel := 150)
  · exact (show 1 < 7 by decide)
  · exact ⟨3, rfl⟩
  · decide +kernel

end OddWeirdSubproblems""", file=f)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    witnesses = generate()
    with args.output.open("w") as output:
        write(output, witnesses)
