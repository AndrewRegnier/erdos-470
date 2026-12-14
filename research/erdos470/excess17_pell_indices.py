"""Exclude small prime divisors of 2*v_3(x)+1 in the excess-17 Pell family."""
from math import gcd
from flint import fmpz


UNIT = (3, 2)
SEEDS = ((3, 1), (5, 3))
# For each prime length surviving the two Jacobi tests, one divisor of (3^l-1)/2.
WITNESSES = {
    5: 11, 17: 1871, 37: 13097927, 41: 83, 53: 107, 73: 11243,
    89: 179, 97: 76631, 101: 465092326319, 113: 227, 137: 217629707,
    149: 7451, 181: 90863, 193: 6563, 197: 741019334164502879,
    229: 32356561399076305309, 233: 27599172691870182517,
    241: 553788718707122198751861425724478919, 257: 120277, 277: 15801743,
    281: 422063, 293: 587, 313: 2370037, 337: 8089, 353: 4088777503007,
    373: 2985102182914331046162839597551944594782446234875693326246633144966957389,
    389: 51349, 401: 90932896832200086926891164728383761,
    409: 145724851390704755159, 421: 1206587, 433: 218233, 449: 14112071,
    457: 176540143789, 521: 394004822498482103, 569: 677111,
    577: 1758616206671, 593: 1187, 601: 6011,
    613: 12576766105087589971167382082500497897220922706754617137551337648697116651,
    617: 23447, 641: 24359,
    661: 13505277998351921336279894068206289829524307660610420169950488365274010879719287362708336006737159624171665013560405953364074451436173,
    673: 1826415879755569, 677: 995361959, 709: 354698521, 757: 2178647,
    761: 1523, 769: 18457, 773: 1016796969359, 809: 1619, 821: 21347,
    853: 2427418127385003389186852672165977574895685377791,
}


def multiply(x, y, modulus):
    a, b = x
    c, d = y
    return (a*c + 2*b*d) % modulus, (a*d + b*c) % modulus


def power(x, k, modulus):
    y = (1, 0)
    while k:
        if k & 1:
            y = multiply(y, x, modulus)
        x = multiply(x, x, modulus)
        k //= 2
    return y


def roots(a, q):
    if fmpz(a).jacobi(q) < 0:
        return set()
    z = int(fmpz(a % q).sqrtmod(q))
    assert z*z % q == a % q
    return {z, -z % q}


def three_indices(seed, h):
    """All indices modulo a period for which 3^h divides b."""
    period = 4
    modulus = 3
    assert power(UNIT, period, modulus) == (1, 0)
    indices = [k for k in range(period)
               if multiply(seed, power(UNIT, k, modulus), modulus)[1] == 0]
    for _ in range(1, h):
        modulus *= 3
        indices = [k+i*period for k in indices for i in range(3)
                   if multiply(seed, power(UNIT, k+i*period, modulus), modulus)[1] == 0]
        period *= 3
        assert power(UNIT, period, modulus) == (1, 0)
    return period, indices


def exclude(length, q):
    assert q > 7 and pow(3, length, 2*q) == 1
    if fmpz(-26).jacobi(q) == -1 or fmpz(-34).jacobi(q) == -1:
        return
    assert fmpz(q).is_prime()
    candidates = set()
    for z in roots(221, q):
        c = (1+z)*pow(6, -1, q) % q
        for b in roots((c*c-7)*pow(2, -1, q), q):
            candidates.add((c, b))
    if not candidates:
        return
    for seed in SEEDS:
        # If length divides 2*v_3(x)+1, then 3^((length-3)/2) divides b.
        h = min(2, (length-3)//2)
        period, indices = three_indices(seed, h)
        g = power(UNIT, period, q)
        bound = q-int(fmpz(2).jacobi(q))
        bound //= gcd(bound, period)
        for r in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
            while bound % r == 0 and power(g, bound//r, q) == (1, 0):
                bound //= r
        assert power(g, bound, q) == (1, 0)
        for k in indices:
            c0, b0 = multiply(seed, power(UNIT, k, q), q)
            invnorm = pow(7, -1, q)
            inverse = (c0*invnorm, -b0*invnorm)
            for point in candidates:
                assert power(multiply(point, inverse, q), bound, q) != (1, 0)


def check():
    bound = 853
    for length in range(3, bound+1, 2):
        if not fmpz(length).is_prime():
            continue
        s = (3**length-1)//2
        if fmpz(-26).jacobi(s) == -1 or fmpz(-34).jacobi(s) == -1:
            continue
        exclude(length, WITNESSES[length])
    least = 857
    assert fmpz(least).is_prime() and all(not fmpz(i).is_prime() for i in range(bound+1,least))
    h = (least-3)//2
    minima = [min(three_indices(seed, h)[1]) for seed in SEEDS]
    print('minimum possible prime length', least, 'required power of 3 in b', h)
    print('lower bounds for the two orbit indices', *minima)
    print('every index exceeds 10^', len(str(min(minima)))-1, sep='')


if __name__ == '__main__':
    check()
