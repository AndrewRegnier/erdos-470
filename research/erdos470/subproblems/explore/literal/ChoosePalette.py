"""Select central-cover branch closures in an existing certificate tree."""

from math import gcd, prod

from CertificateSearchBlock import unpack
from ChooseLift import candidate_lifts, central_seed, number_and_sigma


def gap_for_seed(p, r, slots, fs, modulus, seed):
    n, sigma = number_and_sigma(fs)
    if seed is None:
        return None
    low, bits = seed
    if low > n or 2 * low > sigma - n:
        return None
    if any(not (bits >> i) & 1 for i in range(modulus, low, modulus)):
        return None
    gap = 1
    previous = 0
    for i in range(1, low):
        if (bits >> i) & 1:
            gap = max(gap, i - previous)
            previous = i
    gap = max(gap, low - previous)
    if r:
        R = n * (p - 2 * r)
        Z = n * p
        K = (2 * low - 1) * p
        if 2 * r * gap * Z + modulus * K > modulus * R or Z + K > (p + 1) * R:
            return None
    for i, (q, e, fixed) in enumerate(slots):
        if fixed:
            continue
        _, cofactor_sigma = number_and_sigma(fs[:i] + fs[i + 1:])
        if not e or q * gap + 2 * low > cofactor_sigma + 1:
            return None
    return gap


def palette_hint(box, prefer_lift):
    p, r, slots = unpack(box)
    if len(slots) < 3 or (r and p <= 2 * r):
        return None
    fs = tuple((q, e) for q, e, _ in slots)
    n, sigma = number_and_sigma(fs)
    if sigma >= 2 * n:
        return None
    modulus = gcd(2 * n, prod((q**(e + 1) - 1) // (q - 1) for q, e, fixed in slots if fixed))
    if modulus < 2:
        return None
    direct = gap_for_seed(p, r, slots, fs, modulus, central_seed(fs))
    if direct is None:
        return None
    if prefer_lift:
        for _, _, i, a in candidate_lifts(fs):
            base = ((fs[i][0], a),) + fs[:i] + fs[i + 1:]
            gap = gap_for_seed(p, r, slots, fs, modulus, central_seed(base))
            if gap is not None:
                return gap, 8 * i + a, base
    return direct, None, fs


def prune_tree(tree, root, prefer_lift=False):
    remaining = {}
    hints = {}
    pending = [root]
    while pending:
        box = pending.pop()
        hint = palette_hint(box, prefer_lift)
        if hint is not None:
            hints[box] = hint
            remaining[box] = ()
        else:
            remaining[box] = tree[box]
            pending.extend(tree[box])
    return remaining, hints
