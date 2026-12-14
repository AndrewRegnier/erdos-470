"""Replay the cutoff-23 smooth supports with two unrestricted primes above 43."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import prod
from pathlib import Path
from tempfile import NamedTemporaryFile

from six_distinct import next_prime, stats, tree

SMALLER_PRIMES = (3, 5, 7, 11, 13, 17, 19)
REQUIRED_PRIME = 23
FIRST_LARGE = 47
SECOND_LARGE = 53


def eligible_supports():
    counts = Counter()
    supports = []
    for size in range(4, len(SMALLER_PRIMES) + 1):
        for smaller in combinations(SMALLER_PRIMES, size):
            support = (*smaller, REQUIRED_PRIME)
            if prod(p + 1 for p in support) >= 2 * prod(support):
                counts["nondeficient minimum"] += 1
                continue
            saturated = (*support, FIRST_LARGE, SECOND_LARGE)
            if prod(saturated) <= 2 * prod(p - 1 for p in saturated):
                counts["deficient saturation"] += 1
                continue
            supports.append(support)
    assert counts == Counter({"nondeficient minimum": 21, "deficient saturation": 21})
    assert len(supports) == 22
    return supports


def checkpoint_metadata(support):
    directory = Path(__file__).resolve().parent
    return {
        "support": list(support),
        "sources": {
            name: sha256((directory / name).read_bytes()).hexdigest()
            for name in ("third_largest23.py", "six_distinct.py")
        },
    }


def write_checkpoint(path, metadata, pending):
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as output:
        tmp = Path(output.name)
        json.dump({"metadata": metadata, "pending": pending, "stats": dict(stats)}, output)
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def verify_support(index, support, checkpoint_dir, max_nodes):
    stats.clear()
    pending = None
    path = checkpoint_dir / f"third23-{index:02d}.json" if checkpoint_dir else None
    metadata = checkpoint_metadata(support) if path else None
    if path and path.exists():
        previous = json.loads(path.read_text())
        if previous["metadata"] != metadata:
            raise ValueError(f"Checkpoint metadata differs for {path}")
        stats.update(previous["stats"])
        pending = [
            (first, remaining, tuple(map(tuple, factors)))
            for first, remaining, factors in previous["pending"]
        ]

    def save(pending):
        write_checkpoint(path, metadata, pending)
        print(index, support, "progress", dict(stats), "pending", len(pending), flush=True)

    factors = tuple((p, p + 1, p, True) for p in support)
    pending = tree(
        FIRST_LARGE, 2, factors, pending=pending, skip_anchors=False,
        all_parity_moduli=True, max_nodes=max_nodes,
        checkpoint=save if path else None, checkpoint_every=25_000,
    )
    if path:
        write_checkpoint(path, metadata, pending)
    print(index, support, "paused" if pending else "complete", dict(stats),
          "pending", len(pending), flush=True)
    return not pending, stats.copy()


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--support", type=int, action="append", help="1-based support index")
    cli.add_argument("--checkpoint-dir", type=Path)
    cli.add_argument("--max-nodes", type=int, help="maximum new nodes per selected support")
    args = cli.parse_args()
    if args.max_nodes is not None and (args.max_nodes <= 0 or args.checkpoint_dir is None):
        cli.error("--max-nodes needs a positive limit and --checkpoint-dir")
    if args.checkpoint_dir:
        args.checkpoint_dir.mkdir(parents=True, exist_ok=True)
    assert next_prime(43) == FIRST_LARGE and next_prime(FIRST_LARGE) == SECOND_LARGE
    supports = eligible_supports()
    selected = set(args.support or range(1, len(supports) + 1))
    if not selected <= set(range(1, len(supports) + 1)):
        cli.error("support indices must be between 1 and 22")
    counts = Counter()
    completed = []
    for index, support in enumerate(supports, 1):
        if index in selected:
            done, totals = verify_support(index, support, args.checkpoint_dir, args.max_nodes)
            counts.update(totals)
            if done:
                completed.append(index)
    print("complete supports", completed, "of", sorted(selected), "totals", dict(counts), flush=True)


if __name__ == "__main__":
    main()
