"""Check seven-prime sectors by exact exponent boxes and two-prime completions."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from anchors import verify_increments
from six_distinct import stats, tree
from seven_tail_gaps import scan

THREE = (3, 4, 3, True)
SECTORS = {
    "5": (7, 5, (THREE, (5, 6, 5, True))),
    "7": (11, 5, (THREE, (7, 8, 7, True))),
    "11": (13, 5, (THREE, (11, 12, 11, True))),
    "13": (13, 6, (THREE,)),
    "315": (11, 4, ((3, 13, 9, False), (5, 6, 5, False), (7, 8, 7, False))),
    "1155": (13, 3, ((3, 4, 3, False), (5, 6, 5, False), (7, 8, 7, False), (11, 12, 11, False))),
}
ANCHORS = {"315", "1155"}


def source_digests():
    directory = Path(__file__).resolve().parent
    names = ("seven_distinct", "six_distinct", "anchors", "seven_without_three",
             "two_prime_primitive", "two_prime_powers", "omega_eight", "seven_tail_gaps")
    return {name: sha256((directory / (name + ".py")).read_bytes()).hexdigest() for name in names}


def read_checkpoint(path, metadata):
    data = json.loads(path.read_text())
    previous_sources = dict(metadata["sources"])
    previous_sources["two_prime_primitive"] = "0df2636c5f10350f72d13a346056540b06535ed95c20a835415b4a2e4ce579e5"
    previous_sources["seven_distinct"] = "49f0d5a69b8d3f55bffeb336d93bc9b3cf57d939572f5b3ba78cf2aac41e4b70"
    initial_gap_version = dict(metadata, sources=previous_sources.copy())
    previous_sources.pop("seven_tail_gaps")
    previous_sources["seven_distinct"] = "cf81191f0126484aced6b173788fbe566f61fcaf90e9f6f4d56c75bfe11191dd"
    previous = dict(metadata, sources=previous_sources)
    # Both versions store identical boxes. Completed old boxes already have
    # independent primitive-completion certificates.
    if data["metadata"] not in (metadata, previous, initial_gap_version):
        raise ValueError("Checkpoint source files or sector differ from this run.")
    pending = [(p, r, tuple(tuple(factor) for factor in factors))
               for p, r, factors in data["pending"]]
    stats.update(data["stats"])
    return pending


def write_checkpoint(path, metadata, pending):
    data = {"metadata": metadata, "pending": pending, "stats": dict(stats)}
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as output:
        temporary = Path(output.name)
        try:
            json.dump(data, output, separators=(",", ":"))
            output.flush()
            os.fsync(output.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def positive_int(argument):
    value = int(argument)
    if value <= 0:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sector", choices=SECTORS)
    parser.add_argument("--checkpoint", type=Path, help="save and resume the DFS stack at this path")
    parser.add_argument("--checkpoint-every", type=positive_int, default=100000)
    parser.add_argument("--max-nodes", type=positive_int, help="pause after this many nodes in this run")
    args = parser.parse_args()
    if args.max_nodes is not None and args.checkpoint is None:
        parser.error("--max-nodes requires --checkpoint")

    anchor = args.sector in ANCHORS
    if anchor:
        verify_increments()
    stats.clear()
    pending = None
    if args.checkpoint:
        metadata = {"sector": args.sector, "sources": source_digests()}
        if args.checkpoint.exists():
            pending = read_checkpoint(args.checkpoint, metadata)

    def progress(stack):
        if args.checkpoint:
            write_checkpoint(args.checkpoint, metadata, stack)
        print("progress", args.sector, dict(stats), "pending", len(stack), flush=True)

    pending = tree(
        *SECTORS[args.sector], pending=pending, checkpoint=progress,
        checkpoint_every=args.checkpoint_every, max_nodes=args.max_nodes,
        two_prime_scan=scan, skip_anchors=not anchor, all_parity_moduli=True,
    )
    if args.checkpoint:
        write_checkpoint(args.checkpoint, metadata, pending)
    print("paused" if pending else "complete", args.sector, dict(stats), flush=True)


if __name__ == "__main__":
    main()
