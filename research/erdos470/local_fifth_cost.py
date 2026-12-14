"""Replay the common-repunit exclusion for at most twenty local odd factors."""

from mixed_repunit_wheel import survives as mixed_survives
from power_cost_pairs import odd_exponent_bounds, saturated_pairs, saturation_limits
from repunit_pair_wheel import survives


INITIAL_PERIODS = (360, 1800, 12600, 27720, 65520, 646, 1012)
EXTRA_PERIODS = (
    58, 62, 82, 102, 106, 136, 148, 158, 172, 178,
    190, 222, 228, 282, 310, 372, 430, 708, 726,
)


def verify():
    slots = 20
    pairs = saturated_pairs(slots)
    assert saturation_limits(slots) == (87, 2123)
    assert odd_exponent_bounds(pairs) == (1050, 8065)
    assert len(pairs) == 445

    counts = []
    for period in INITIAL_PERIODS + EXTRA_PERIODS:
        pairs = [(p, r) for p, r in pairs if survives(p, r, period)]
        counts.append(len(pairs))
        print(period, len(pairs), flush=True)
    assert counts[:len(INITIAL_PERIODS)] == [171, 96, 88, 72, 59, 53, 42]
    assert not pairs, pairs


def verify_fifth_cost():
    cases = [(p, r, i, j) for p, r in saturated_pairs(5) for i, j in ((1, 5), (5, 1))]
    counts = []
    for period in (360, 1800, 2520, 12600, 27720, 65520):
        cases = [case for case in cases if mixed_survives(*case, period)]
        counts.append(len(cases))
    assert counts == [94, 32, 28, 28, 21, 19]
    assert all((p, i, j) == (5, 1, 5) and r % 5 == 1 for p, r, i, j in cases)
    print(f"Mixed fifth-cost cases left to Bennett's theorem: {len(cases)}")


if __name__ == "__main__":
    verify()
    verify_fifth_cost()
