"""Finite controls for simultaneous choices, independent of asymptotic estimates."""
from crossingcheck import divisors, pseudo, fmpz

def check(n):
    ds = divisors(n)[:-1]
    assert pseudo(n) and all(not pseudo(n//int(p)) for p,_ in fmpz(n).factor())
    # Every free sum must have a complementary sum on the other digits.
    bits = 1
    for k in range(len(ds), -1, -1):
        choices = 1
        for d in ds[:k]:
            choices |= choices << d
        if choices.bit_length() <= n+1:
            # By reflection, n - free_sum ranges over n-sum(free)+free_sum.
            if (bits >> (n-sum(ds[:k]))) & choices == choices:
                break
        assert k
        bits |= bits << ds[k-1]
    # Directly check all assignments, retaining repeated sums.
    sums = [0]
    for d in ds[:k]:
        sums += [x+d for x in sums]
    assert all(bits >> (n-x) & 1 for x in sums)
    assert k == {945:2,3465:8,15015:12,153153:21,9730:0,1574930:7}[n]
    print(n, 'excess', sum(ds)-n, 'proper', len(ds), 'free prefix', k, 'patterns', len(sums))

if __name__ == '__main__':
    assert __debug__ and not pseudo(70) and sum(divisors(70))==144
    for n in [945, 3465, 15015, 153153, 70*139, 70*149*151]:
        check(n)
