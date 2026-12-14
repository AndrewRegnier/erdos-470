from math import isqrt

LIMIT = 56_000_000
SCALE = 10**26


def encl_log_unit_inverse(p):
    """Fixed-point bounds for -log(1 - 1/p)."""
    low = high = 0
    power = p
    k = 1
    while k * power <= SCALE:
        floor, rem = divmod(SCALE, k * power)
        low += floor
        high += floor + bool(rem)
        k += 1
        power *= p
    return low, high + 2


def sieve(bound):
    odd = bytearray(b"\x01") * (bound // 2 + 1)
    odd[0] = 0
    for p in range(3, isqrt(bound) + 1, 2):
        if odd[p // 2]:
            first = p * p // 2
            length = (len(odd) - 1 - first) // p + 1
            odd[first::p] = bytes(length)
    return odd


def main():
    log_two_low, log_two_high = encl_log_unit_inverse(2)
    print("log(2) bounds", log_two_low, log_two_high, flush=True)
    low = high = rank = 0
    first_primes = []
    previous = 0
    for i, flag in enumerate(sieve(LIMIT)):
        if not flag:
            continue
        p = 2 * i + 1
        if p > LIMIT:
            break
        group_size = p - 1
        odd_part = group_size // (group_size & -group_size)
        if pow(2, odd_part, p) != 1:
            continue
        rank += 1
        if len(first_primes) < 10:
            first_primes.append(p)
        lower, upper = encl_log_unit_inverse(p)
        low += lower
        high += upper
        if high >= log_two_low:
            print("prior", rank - 1, previous, low - lower, high - upper)
            print("current", rank, p, low, high)
            assert high - upper < log_two_low
            assert rank == 968858 and p == 55685687
            assert log_two_low-(high-upper) > (SCALE+99999998)//99999999
            assert high-log_two_low < SCALE//10**8
            assert low > log_two_high
            break
        previous = p
    else:
        raise RuntimeError("no certified crossing")
    print("first primes", first_primes)
    print("surplus enclosure", low - log_two_high, high - log_two_low)
    for exponent in (8, 9):
        lower, unused = encl_log_unit_inverse(7 ** (exponent + 1))
        # The loss at 7 is exact to the fixed-point enclosure. For p>=23,
        # bound every -log(1 - p^(-E-1)) by 2 p^(-E-1), and bound the sum
        # over all integers n>=23 by the integral from 22 to infinity.
        _, upper_7 = encl_log_unit_inverse(7 ** (exponent + 1))
        denominator = exponent * 22**exponent
        upper_loss = upper_7 + (2 * SCALE + denominator - 1) // denominator
        print("E", exponent, "loss enclosure", lower, upper_loss,
              "finite surplus enclosure", low - log_two_high - upper_loss,
              high - log_two_low - lower)
        assert (high - log_two_low - lower < 0) if exponent == 8 else (
            low - log_two_high - upper_loss > 0
        )




def verify_anchor():
    base = [7, 23, 31, 47, 71, 73, 79, 89]
    ds = [1]
    for p in base:
        ds += [p*d for d in ds]
    ds.sort()
    m = ds[-1]
    assert m >= 100_000_000 * 23**2
    assert all(y <= 2*x for x, y in zip(ds,ds[1:]) if 23 <= x < m//23)
    assert 23 in ds and m//23 in ds

    # Directly test odd order for d <= 1500, including composite d.
    # Powers of two modulo d form a cycle beginning at one.
    weights = []
    for d in range(1,1501,2):
        if d == 1:
            weights.append(1)
            continue
        u, k = 2 % d, 1
        while u != 1:
            u, k = 2*u % d, k+1
        if k % 2:
            weights.append(d)
    bits = 1
    for d in weights:
        bits |= bits << d
    total = sum(weights)
    c = 204
    assert ((bits >> c) & ((1 << (total-2*c+1))-1)) == (1 << (total-2*c+1))-1
    assert total-2*c+1 >= 3000
    holes = [e for e in range(1,c) if not (bits >> e & 1)]
    print('Anchor',m,'weights',len(weights),'small excesses',len(holes),holes)


if __name__ == "__main__":
    main()
    verify_anchor()
