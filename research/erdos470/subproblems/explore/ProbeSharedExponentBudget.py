"""Measure bounded exponent enumeration on complete Fang search traces."""

from argparse import ArgumentParser
from collections import Counter
from contextlib import nullcontext
from math import prod
from pathlib import Path
import json

from GenerateFangThreeFourteen import (
    BOUND, cap_is_deficient, exponent_cap_slot, joint_exponent_certificate,
    number_and_sigma, ranked_floor,
)


def shared_budget_work(slots, room, limit):
    """Return the number of visits for a successful check within the limit."""
    work = 0

    def closes(assigned, pending, budget):
        nonlocal work
        work += 1
        if work > limit:
            return False
        capped = tuple(exponent_cap_slot(slot, budget) for slot in pending)
        if cap_is_deficient(assigned + capped):
            return True
        if not pending:
            return False
        prime, minimum, _ = pending[0]
        return all(closes(assigned + ((prime, exponent),), pending[1:],
                          budget // prime ** (exponent - minimum))
                   for exponent in range(minimum, capped[0][1] + 1))

    return work if closes((), slots, room) else None


def ceil_positive_root(room, degree):
    lo, hi = 0, 1 << ((room.bit_length() + degree - 1) // degree)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** degree >= room:
            hi = mid
        else:
            lo = mid
    return hi


def old_decrement_tail_mean(slots, remaining):
    if not remaining:
        return None
    ordinary = tuple((p, e) for p, e, _ in slots)
    m, sigma = number_and_sigma(ordinary)
    z = ceil_positive_root((BOUND - 1) // m, remaining)
    scale = z ** remaining
    gain = (z + 1) ** remaining
    if 2 * m * scale > sigma * gain:
        return None
    for i, (p, e) in enumerate(ordinary):
        _, sigma_decrement = number_and_sigma(ordinary[:i] + ((p, e - 1),) + ordinary[i + 1:])
        if 2 * (m // p) * scale <= sigma_decrement * gain:
            return i, z
    return None


def scan(trace, limit, check_two_tail, target=None, use_tail_mean=False,
         check_three_tail=None, three_tail_limit=0):
    counts = Counter()
    pending = []
    with trace.open() as source:
        for line in source:
            event = json.loads(line)
            box = event["box"]
            if not counts["original"]:
                pending.append((box, False))
            if not pending:
                raise ValueError(f"Unexpected row after the root closed: {box}")
            expected, removed = pending.pop()
            if box != expected:
                raise ValueError(f"Expected {expected}, saw {box}")
            counts["original"] += 1
            children = event["children"]
            terminal = None
            if removed:
                counts["removed"] += 1
            elif children:
                cutoff, remaining, encoded = event.get("afterFreeze", box).split(";")
                cutoff, remaining = int(cutoff), int(remaining)
                slots = tuple(tuple(map(int, slot.split(","))) for slot in encoded.split(":"))
                floor = ranked_floor(cutoff, remaining)
                size = prod(p ** e for p, e, _ in slots) * prod(floor)
                band = check_two_tail(cutoff, slots, 2000, False) if remaining == 2 and check_two_tail else None
                if band:
                    counts["two tail"] += 1
                    terminal = {"kind": "two tail", "twoTail": band[2]}
                elif joint := joint_exponent_certificate(slots, floor, size):
                    counts["joint"] += 1
                    terminal = {"kind": "joint exponent cap", "jointExponentCap": joint}
                else:
                    full = slots + tuple((p, 1, False) for p in floor)
                    work = shared_budget_work(full, (BOUND - 1) // size, limit)
                    if work is not None:
                        counts["shared"] += 1
                        counts["shared work"] += work
                        counts["max shared work"] = max(counts["max shared work"], work)
                        terminal = {"kind": "shared exponent budget"}
                    elif use_tail_mean and (mean := old_decrement_tail_mean(slots, remaining)):
                        counts["tail mean"] += 1
                        terminal = {"kind": "old decrement tail mean", "tailMean": mean}
                    elif remaining == 3 and check_three_tail:
                        grouped = check_three_tail(cutoff, slots, 2000, three_tail_limit)
                        if grouped is not None:
                            work, hints = grouped
                            counts["three tail"] += 1
                            counts["three tail remainder work"] += work["remainder tests"]
                            terminal = {"kind": "three tail", "threeTail": hints}
            if target is not None and not removed:
                if terminal:
                    event = dict(event, **terminal, children=[])
                print(json.dumps(event, separators=(",", ":")), file=target)
            removed = removed or terminal is not None
            pending.extend((child, removed) for child in reversed(children))
    if pending or not counts:
        raise ValueError("The input is not a complete trace")
    counts["remaining"] = counts["original"] - counts["removed"]
    return dict(counts)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--limit", type=int, default=256)
    parser.add_argument("--two-tail", action="store_true")
    parser.add_argument("--output-trace", type=Path)
    parser.add_argument("--tail-mean", action="store_true", help="measure the old-prime deletion bound")
    parser.add_argument("--three-tail-limit", type=int, default=0)
    args = parser.parse_args()
    if args.two_tail or args.three_tail_limit:
        from probe_two_prime_bands import closure
    else:
        closure = None
    if args.three_tail_limit:
        from probe_three_prime_heads import group
    else:
        group = None
    with (args.output_trace.open("w") if args.output_trace else nullcontext()) as target:
        print(scan(args.trace, args.limit, closure, target, args.tail_mean,
                   group, args.three_tail_limit))
