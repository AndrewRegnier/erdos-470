"""Exact mod-35 restrictions on the five-center affine fringe."""
from math import gcd

OFFSETS = (-14, -2, 2, 4, 8, 20)
EXPECTED = {
    4: (-14, (2, 20)),
    11: (4, (-2, 2, 8)),
    14: (-14, (20,)),
    15: (20, (-2,)),
    18: (2, (-14,)),
    25: (20, (2,)),
    31: (4, (-2, 8)),
    33: (2, (-14, 8)),
}


def verify():
    rows = {}
    for center in range(35):
        offsets = [c for c in OFFSETS if gcd(center + c, 35) == 1]
        if len(offsets) < 5:
            continue
        assert len(offsets) == 5
        omitted, = set(OFFSETS) - set(offsets)
        forced_even = tuple(
            c for c in offsets
            if any(center % p and (center + c + 1) % p == 0 for p in (5, 7))
        )
        assert forced_even
        rows[center] = omitted, forced_even
    assert rows == EXPECTED
    assert {c for _, forced in rows.values() for c in forced} == set(OFFSETS) - {4}
    for center, (omitted, forced_even) in rows.items():
        print(f"x = {center:2} mod 35   omitted {omitted:3}   forced even {forced_even}")


if __name__ == "__main__":
    verify()
