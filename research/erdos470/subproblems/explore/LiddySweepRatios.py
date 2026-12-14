"""Pack ordered sweep weights using exact multiplicative ratios."""

import argparse
from collections import Counter
from functools import cache
import json
import lzma
from math import gcd, prod
from pathlib import Path
import sys
from time import monotonic
import zlib

sys.path.insert(0, str(Path(__file__).with_name("literal")))
from CertificateSearchBlock import factors, n_s, rootdir, unpack, varint
from CertificateSearchHintPayload import (
    encode_pivot_point,
    partition,
    rank_gaps,
    read_tree,
    walk,
)
from PackHintedBlocks import encode_lz


def ratios(values):
    """Inverse is v_next = (v_previous // denominator) * numerator."""
    previous = 1
    for value in values:
        common = gcd(previous, value)
        yield previous // common, value // common
        previous = value


def read_inputs(trace_path, hints_path):
    points = {}
    sweeps = {}
    with hints_path.open() as hints:
        for line in hints:
            key, direct, _ = json.loads(line)
            assert direct is not None, key
            _, _, i, h, q, reflected, _ = direct
            assert reflected == 0
            points[key] = i, h, q
    with trace_path.open() as trace:
        for line in trace:
            key, _, actions = json.loads(line)
            if actions:
                sweeps[key] = actions
    return points, sweeps


@cache
def covers_seed(seed, low, high):
    bits = 1
    for d in seed:
        bits |= bits << d
    mask = (1 << (high - low + 1)) - 1
    return bits >> low & mask == mask


def encode_sweep(out, key, actions, stats, seed_ids, ratio_ids, mode):
    """Keep the original actions and interval endpoints, with explicit seeds."""
    first, r, slots = unpack(key)
    assert r == 1
    f = factors(slots)
    n, s = n_s(f)
    d = 2 * n - s
    top = 2 * (((s // d) + 1) // 2) + 1
    bound = max(
        min(top, t // (2 * z - t) + 1) if t < 2 * z else top
        for p, w, g, _ in f
        for z, t in [(n // p, s // g * (g - w))]
    )
    if actions and actions[0][0] == "d":
        assert actions[0][2] == bound and first < bound
        first = bound
        actions = actions[1:]
    else:
        assert bound <= first
    before = len(out)
    varint(out, len(actions))
    stats["sweep headers"] += len(out) - before
    for kind, *payload in actions:
        before = len(out)
        if kind == "c":
            out.append(0)
            end, = payload
            assert first < end
            varint(out, end - first)
            first = end
            stats["composite bytes"] += len(out) - before
        elif kind == "p":
            out.append(1)
            witness, = payload
            rank_gaps(out, witness, slots + ((first, 1, 0),))
            first += 1
            stats["sweep point bytes"] += len(out) - before
        else:
            assert kind == "i"
            end, (seed, growth, a, b, h, shift) = payload
            choices = (0, 1, *(p for p, _, _ in slots))
            selector = 2 * choices.index(h) + (shift != 0)
            assert shift in (0, n)
            slope = d + h
            assert end == min(top, (s - shift - a) // slope + 1)
            assert first < end
            assert s <= b + sum(growth) + shift + slope * first
            assert a + shift + slope * (end - 1) <= s
            assert len(seed) > 0 and b == sum(seed) - a
            assert a <= b and covers_seed(tuple(seed), a, b)
            assert seed + growth == sorted(set(seed + growth))
            assert all(0 < divisor < n and n % divisor == 0 for divisor in seed + growth)
            hi = b
            for divisor in growth:
                assert a + divisor <= hi + 1
                hi += divisor
            out.append(2 + selector)
            if mode == "inline":
                varint(out, a)
                varint(out, len(seed))
                for divisor in seed:
                    varint(out, divisor)
            else:
                varint(out, seed_ids[(a, tuple(seed))])
            stats["interval tag and seed reference"] += len(out) - before
            before = len(out)
            varint(out, len(growth))
            if mode == "absolute":
                for divisor in growth:
                    varint(out, divisor)
            else:
                for pair in ratios(growth):
                    varint(out, ratio_ids[pair])
            stats["interval growth stream"] += len(out) - before
            stats["growth weights"] += len(growth)
            stats["seed weights"] += len(seed)
            stats["intervals"] += 1
            first = end
    assert first >= top


def dictionaries(nodes, sweeps, mode):
    seed_counts = Counter()
    ratio_counts = Counter()
    for key, _ in nodes:
        for kind, *payload in sweeps.get(key, ()):
            if kind == "i":
                _, (seed, growth, a, _, _, _) = payload
                if mode != "inline":
                    seed_counts[(a, tuple(seed))] += 1
                if mode not in ("absolute", "support"):
                    ratio_counts.update(ratios(growth))
    seeds = [x for x, _ in seed_counts.most_common()]
    pairs = [x for x, _ in ratio_counts.most_common()]
    return seeds, pairs


def support_key(key):
    return prod(p for p, _, _ in unpack(key)[2])


def support_dictionaries(sweeps):
    counts = {}
    for key, actions in sweeps.items():
        for kind, *payload in actions:
            if kind == "i":
                _, (_, growth, _, _, _, _) = payload
                counts.setdefault(support_key(key), Counter()).update(ratios(growth))
    tables = {key: [x for x, _ in freq.most_common()] for key, freq in counts.items()}
    encoded = bytearray()
    varint(encoded, len(tables))
    for key, pairs in sorted(tables.items()):
        varint(encoded, key)
        varint(encoded, len(pairs))
        for denominator, numerator in pairs:
            varint(encoded, denominator)
            varint(encoded, numerator)
    ids = {key: {pair: i for i, pair in enumerate(pairs)} for key, pairs in tables.items()}
    return tables, ids, bytes(encoded)


def read_nat(data, pos):
    result = 0
    shift = 0
    while data[pos] >= 128:
        result += (data[pos] & 127) << shift
        shift += 7
        pos += 1
    return result + (data[pos] << shift), pos + 1


def replay_sweep(data, start, stop, key, actions, seed_table, ratio_table, mode):
    """Check the byte layout and exact reconstruction independently of packing."""
    first, _, slots = unpack(key)
    n, s = n_s(factors(slots))
    d = 2 * n - s
    top = 2 * (((s // d) + 1) // 2) + 1
    size, pos = read_nat(data, start)
    if actions[0][0] == "d":
        first = actions[0][2]
        actions = actions[1:]
    assert size == len(actions)
    for kind, *args in actions:
        tag, pos = read_nat(data, pos)
        if kind == "c":
            assert tag == 0
            gap, pos = read_nat(data, pos)
            first += gap
            assert first == args[0]
            continue
        if kind == "p":
            assert tag == 1
            witness, = args
            count, pos = read_nat(data, pos)
            assert count == len(witness)
            for _ in range(count):
                _, pos = read_nat(data, pos)
            first += 1
            continue
        assert kind == "i" and tag >= 2
        end, (seed, growth, lo, hi, multiple, shift) = args
        selector = tag - 2
        assert (selector % 2) * n == shift
        choices = (0, 1, *(p for p, _, _ in slots))
        assert choices[selector // 2] == multiple
        if mode == "inline":
            low, pos = read_nat(data, pos)
            count, pos = read_nat(data, pos)
            seed_check = []
            for _ in range(count):
                value, pos = read_nat(data, pos)
                seed_check.append(value)
            assert list(seed) == seed_check and low == lo
        else:
            seed_id, pos = read_nat(data, pos)
            assert seed_table[seed_id] == (lo, tuple(seed))
        assert sum(seed) - lo == hi
        count, pos = read_nat(data, pos)
        assert count == len(growth)
        previous = 1
        for target in growth:
            value, pos = read_nat(data, pos)
            if mode == "absolute":
                actual = value
            else:
                den, num = ratio_table[value]
                assert previous % den == 0
                actual = previous // den * num
            assert actual == target
            previous = actual
        first = min(top, (s - shift - lo) // (d + multiple) + 1)
        assert first == end
    assert first >= top and pos == stop


def build(args):
    tree = read_tree(args.tree)
    points, sweeps = read_inputs(args.trace, args.hints)
    blocks = partition(tree, args.root, args.quota)
    global_pairs, global_ids, global_encoded = support_dictionaries(sweeps)
    for mode in args.mode:
        started = monotonic()
        stats = Counter()
        aggregate = bytearray()
        index = []
        raw_lens = []
        lz_lens = []
        deflate_lens = []
        lzma_lens = []
        compressed_dict = global_encoded if mode == "support" else b""
        for root, cuts in blocks:
            nodes = list(walk(tree, root, cuts))
            seeds, pairs = dictionaries(nodes, sweeps, mode)
            data = bytearray()
            varint(data, len(seeds))
            for lo, seed in seeds:
                varint(data, lo)
                varint(data, len(seed))
                for value in seed:
                    varint(data, value)
            stats["seed dictionary bytes"] += len(data)
            stats["seed dictionary items"] += len(seeds)
            before = len(data)
            varint(data, len(pairs))
            for den, num in pairs:
                varint(data, den)
                varint(data, num)
            stats["ratio dictionary bytes"] += len(data) - before
            stats["ratio dictionary items"] += len(pairs)
            stats["largest local ratio dictionary"] = max(
                stats["largest local ratio dictionary"], len(pairs)
            )
            seed_ids = {s: i for i, s in enumerate(seeds)}
            ratio_ids = {pair: i for i, pair in enumerate(pairs)}
            for key, _ in nodes:
                before = len(data)
                if key in points:
                    i, h, q = points[key]
                    if args.pivot_points:
                        encode_pivot_point(key, i, h, q, data)
                    elif not args.sweep_only:
                        assert 0 <= i < 5 and 0 <= q < 6
                        data.append(8 * i + q)
                    stats["point bytes"] += len(data) - before
                    stats["points"] += 1
                elif key in sweeps:
                    if mode == "support":
                        support = support_key(key)
                        rs = global_pairs.get(support, [])
                        rids = global_ids.get(support, {})
                    else:
                        rs, rids = pairs, ratio_ids
                    encode_sweep(data, key, sweeps[key], stats, seed_ids, rids, mode)
                    replay_sweep(data, before, len(data), key, sweeps[key], seeds, rs, mode)
                    stats["sweeps"] += 1
            depth = max(
                depth + int(any(child in cuts for child in tree[key]))
                for key, depth in nodes
            )
            raw = bytes(data)
            packed = encode_lz(raw)
            raw_lens.append(len(raw))
            lz_lens.append(len(packed))
            deflate_lens.append(len(zlib.compress(raw, 9)))
            if args.block_lzma:
                lzma_lens.append(len(lzma.compress(raw)))
            index.append([root, sorted(cuts), depth, len(aggregate), len(raw), len(nodes)])
            aggregate.extend(raw)
        print(
            mode,
            f"blocks={len(blocks)}, nodes={sum(row[-1] for row in index)}, "
            f"raw={sum(raw_lens)}, LZ={sum(lz_lens)}, max block raw/LZ={max(raw_lens)}/{max(lz_lens)}, "
            f"seconds={monotonic() - started:.2f}",
            flush=True,
        )
        print(dict(stats), flush=True)
        full = compressed_dict + aggregate
        print(
            f"Shared ratio dictionary={len(compressed_dict)} bytes; "
            f"one-file deflate/LZMA={len(zlib.compress(full, 9))}/{len(lzma.compress(full))}; "
            f"independent blocks deflate={sum(deflate_lens)}+{len(zlib.compress(compressed_dict, 9))}; "
            f"independent blocks LZMA={sum(lzma_lens)}+{len(lzma.compress(compressed_dict))}",
            flush=True,
        )
        if args.output is not None:
            Path(f"{args.output}.{mode}.bin").write_bytes(aggregate)
            if mode == "support":
                Path(f"{args.output}.{mode}.dict").write_bytes(compressed_dict)
            Path(f"{args.output}.{mode}.blocks.json").write_text(
                json.dumps(index, separators=(",", ":")) + "\n"
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trace", type=Path, default=Path("/tmp/CertificateSearchFull.jsonl"))
    p.add_argument(
        "--hints",
        type=Path,
        default=Path("/tmp/CertificateSearchFull.sparse-selected.jsonl"),
    )
    p.add_argument("--tree", type=Path, default=rootdir / "nine-five.tree")
    p.add_argument("--root", default="5;4;3,2,0")
    p.add_argument("--quota", type=int, default=1200)
    p.add_argument("--output", type=Path)
    points = p.add_mutually_exclusive_group()
    points.add_argument("--pivot-points", action="store_true")
    points.add_argument("--sweep-only", action="store_true")
    p.add_argument("--block-lzma", action="store_true")
    p.add_argument(
        "--mode", choices=("ratio", "inline", "absolute", "support"), nargs="+", default=("ratio",)
    )
    build(p.parse_args())
