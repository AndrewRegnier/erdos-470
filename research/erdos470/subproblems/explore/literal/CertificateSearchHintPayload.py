"""Pack sparse witnesses and exceptional sweep data in checker traversal order."""

import argparse
import base64
import bz2
import json
import zlib
from collections import Counter
from bisect import bisect_right
from math import prod
from pathlib import Path

from CertificateSearchBlock import coordinates, factors, n_s, rootdir, unpack, varint
from CertificateSearchSparseSweep import greedy, proper_divisors
from CertificateSearchSparseStats import divisor_data
from ChooseLift import central_growth, choose_lift, choose_point_lift
from ChoosePalette import prune_tree


def read_tree(path):
    tree = {}
    for row in path.read_text().splitlines():
        key, *children = row.split("|")
        tree[key] = tuple(filter(None, children))
    return tree


def checker_order(key, children):
    """WideReplay proves skip before take and fixes an exponent before raising it."""
    if len(children) != 2:
        return children
    _, remaining, slots = unpack(key)
    _, left_remaining, left_slots = unpack(children[0])
    if remaining != left_remaining:
        return tuple(reversed(children))
    for current, child in zip(slots, left_slots):
        if current != child:
            return children if child[2] else tuple(reversed(children))
    return children


def partition(tree, root, quota):
    """Finish children first and cut the largest residual subtree when necessary."""
    blocks = []

    def visit(key):
        count = 1
        cuts = []
        for child in checker_order(key, tree[key]):
            child_count, child_cuts = visit(child)
            cuts.append((child_count, child, child_cuts))
            count += child_count
        while count > quota:
            largest = max(cuts)
            cuts.remove(largest)
            child_count, child, child_cuts = largest
            blocks.append((child, child_cuts))
            count -= child_count
        frontier = {cut for _, _, child_cuts in cuts for cut in child_cuts}
        frontier.update(child for child in tree[key] if all(child != k for _, k, _ in cuts))
        return count, frontier

    _, root_cuts = visit(root)
    blocks.append((root, root_cuts))
    return blocks


def walk(tree, key, cuts, depth=1):
    if key in cuts:
        return
    yield key, depth
    for child in checker_order(key, tree[key]):
        yield from walk(tree, child, cuts, depth + 1)


def rank_gaps(out, values, slots):
    ranks = sorted(coordinates(values, slots))
    varint(out, len(ranks))
    for rank, previous in zip(ranks, [-1] + ranks):
        varint(out, rank - previous)


def encode_sweep(out, key, actions, stats, lift=False, central_hint_floor=None):
    """Seed, deletion bound and interval endpoint derive from the minimum coordinates."""
    first, _, slots = unpack(key)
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
    varint(out, len(actions))
    for kind, *payload in actions:
        if kind == "c":
            out.append(0)
            end, = payload
            varint(out, end - first)
            first = end
        elif kind == "p":
            out.append(1)
            witness, = payload
            rank_gaps(out, witness, slots + ((first, 1, 0),))
            first += 1
        else:
            assert kind == "i"
            end, (seed, growth, a, b, h, shift) = payload
            choices = (0, 1, *(p for p, _, _ in slots))
            selector = 2 * choices.index(h) + (shift != 0)
            assert shift in (0, n)
            assert end == min(top, (s - shift - a) // (d + h) + 1)
            code = choose_lift(slots, first, end, h, shift) if lift else None
            if code is not None:
                i, a = divmod(code, 8)
                base = ((slots[i][0], a, False),) + slots[:i] + slots[i + 1:]
                guided = central_hint_floor is not None and prod(e + 1 for _, e, _ in base) >= central_hint_floor
                out.append((64 if guided else 32) + selector)
                varint(out, code)
                varint(out, end - first)
                if guided:
                    growth = central_growth(tuple((p, e) for p, e, _ in base))
                    rank_gaps(out, growth, base)
                    stats["guided sweep intervals"] += 1
                first = end
                stats["lifted intervals"] += 1
                continue
            target = s - shift - (d + h) * first
            explicit = greedy(proper_divisors(f), a, b, max(seed), target) is False
            out.append(2 + 2 * selector + explicit)
            if explicit:
                rank_gaps(out, growth, slots)
            stats["interval exceptions" if explicit else "greedy intervals"] += 1
            first = end
    assert first >= top


def encode_pivot_point(key, i, h, j, encoded):
    """Carry only the exponent coordinates other than the largest capped slot."""
    _, _, slots = unpack(key)
    f = factors(slots)
    n, s = n_s(f)
    q = f[i][0]
    cofactor = f[:i] + f[i + 1:]
    cofactor_slots = slots[:i] + slots[i + 1:]
    assert cofactor_slots
    pivot = max(range(len(cofactor_slots)), key=lambda k: cofactor_slots[k][1])
    p, e, _ = cofactor_slots[pivot]
    base_slots = cofactor_slots[:pivot] + cofactor_slots[pivot + 1:]
    ds, seed, bits, _ = divisor_data(cofactor)
    target = s - 2 * n - h * q
    cap = ds[-1]
    ranks = []
    for _ in range(64):
        if target <= seed and (bits >> target) & 1:
            break
        bound = min(cap, target)
        x = bisect_right(ds, bound)
        assert x and ds[x - 1] > seed
        d = ds[x - 1]
        part = d
        k = 0
        while part % p == 0:
            part //= p
            k += 1
        assert k <= e and p**k * part <= bound
        assert k == e or bound < p**(k+1) * part
        ranks.append(coordinates([part], base_slots)[0])
        cap = d - 1
        target -= d
    else:
        raise ValueError(f"Failed to reconstruct witness for {key}")
    assert target <= seed and (bits >> target) & 1
    encoded.append(8 * i + j)
    encoded.append(len(ranks))
    for rank in ranks:
        varint(encoded, rank)


def write_block_payload(points, sweeps, tree, blocks, output, pivot_points,
                        lift_sweeps=False, guide_large_points=None, lift_points=False,
                        palette_hints=None, central_hint_floor=None):
    point_stream = bytearray()
    sweep_stream = bytearray()
    block_index = []
    unified = bytearray()
    unified_index = []
    stats = Counter()
    for root, cuts in blocks:
        p_start = len(point_stream)
        s_start = len(sweep_stream)
        u_start = len(unified)
        depth = 1
        nodes = 0
        for key, at in walk(tree, root, cuts):
            depth = max(depth, at + (1 if any(c in cuts for c in tree[key]) else 0))
            nodes += 1
            if palette_hints is not None:
                hint = palette_hints.get(key)
                if hint is None:
                    varint(unified, 0)
                else:
                    gap, lift, base = hint
                    assert 0 < gap < 1024
                    guided = central_hint_floor is not None and prod(
                        e + 1 for _, e in base) >= central_hint_floor
                    varint(unified, gap + (2048 if lift is not None else 0) + (1024 if guided else 0))
                    if lift is not None:
                        varint(unified, lift)
                        stats["lifted palette closures"] += 1
                    if guided:
                        growth = central_growth(base)
                        rank_gaps(unified, growth, tuple((p, e, False) for p, e in base))
                        stats["guided palette closures"] += 1
                    stats["palette closures"] += 1
                    continue
            if key in points:
                i, h, q = points[key]
                assert 0 <= i < 5 and 0 <= q < 6
                start = len(point_stream)
                lift_code = choose_point_lift(unpack(key)[2], i, q) if lift_points else None
                if lift_code is not None:
                    tag, code = lift_code
                    point_stream.append(128 + tag)
                    varint(point_stream, code)
                    stats["lifted points"] += 1
                elif pivot_points:
                    encode_pivot_point(key, i, h, q, point_stream)
                elif guide_large_points is not None and prod(
                        exponent + 1 for slot, (_, exponent, _) in enumerate(unpack(key)[2])
                        if slot != i) >= guide_large_points:
                    encode_pivot_point(key, i, h, q, point_stream)
                    point_stream[start] += 64
                    stats["guided points"] += 1
                else:
                    point_stream.append(8 * i + q)
                unified.extend(point_stream[start:])
                stats["points"] += 1
            elif key in sweeps:
                start = len(sweep_stream)
                encode_sweep(sweep_stream, key, sweeps[key], stats, lift_sweeps, central_hint_floor)
                unified.extend(sweep_stream[start:])
                stats["sweeps"] += 1
        block_index.append((root, sorted(cuts), depth, p_start, s_start, nodes))
        unified_index.append((root, sorted(cuts), depth, u_start, len(unified) - u_start, nodes))
        stats["boxes"] += nodes

    output.with_suffix(".bin").write_bytes(unified)
    output.with_suffix(".merged.blocks.json").write_text(
        json.dumps(unified_index, separators=(",", ":")) + "\n"
    )
    output.with_suffix(".points").write_bytes(point_stream)
    output.with_suffix(".sweeps").write_bytes(sweep_stream)
    output.with_suffix(".blocks.json").write_text(
        json.dumps(block_index, separators=(",", ":")) + "\n"
    )
    for label, stream in (("points", point_stream), ("sweeps", sweep_stream),
                          ("combined", point_stream + sweep_stream), ("merged", unified)):
        deflated = zlib.compress(stream, 9)
        bzip = bz2.compress(stream)
        text = base64.b85encode(deflated)
        output.with_suffix(f".{label}.zlib").write_bytes(deflated)
        print(label, f"raw={len(stream)} deflate={len(deflated)} "
                     f"bzip2={len(bzip)} base85deflate={len(text)}")
    print(f"Blocks={len(blocks)}, raw index={output.with_suffix('.blocks.json').stat().st_size} "
          f"bytes, max depth={max(row[2] for row in block_index)}, {dict(stats)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="CertificateSearchBlock.py JSONL")
    parser.add_argument("hints", type=Path, help="CertificateSearchSparseStats.py selected hint JSONL")
    parser.add_argument("--output", type=Path, default=Path("/tmp/CertificateSearchHintPayload"))
    parser.add_argument("--tree", type=Path, default=rootdir / "nine-five.tree")
    parser.add_argument("--root", default="5;4;3,2,0")
    parser.add_argument("--quota", type=int, default=800)
    point_mode = parser.add_mutually_exclusive_group()
    point_mode.add_argument("--pivot-points", action="store_true",
                            help="Encode selected divisor coordinates with one exponent omitted")
    point_mode.add_argument("--guide-large-points", type=int,
                            help="Add rank hints for cofactors with at least this many divisors")
    parser.add_argument("--lift-sweeps", action="store_true",
                        help="Use a smaller prime exponent to certify a central interval")
    parser.add_argument("--lift-points", action="store_true",
                        help="Certify the point using a lifted central interval in a cofactor")
    parser.add_argument("--palette", action="store_true",
                        help="Close whole subtrees using checked central coverage budgets")
    parser.add_argument("--palette-lifts", action="store_true",
                        help="Check palette certificates at smaller exponents")
    parser.add_argument("--central-hint-floor", type=int,
                        help="Emit explicit growth above this divisor count")
    args = parser.parse_args()
    tree = read_tree(args.tree)
    palette_hints = None
    if args.palette or args.palette_lifts:
        tree, palette_hints = prune_tree(tree, args.root, args.palette_lifts)
    points = {}
    sweeps = {}
    with args.hints.open() as f:
        for row in f:
            key, direct, _ = json.loads(row)
            assert direct is not None, key
            _, _, i, h, q, reflected, _ = direct
            assert reflected == 0
            points[key] = (i, h, q)
    with args.data.open() as f:
        for row in f:
            key, _, actions = json.loads(row)
            if actions:
                sweeps[key] = actions
    blocks = partition(tree, args.root, args.quota)
    write_block_payload(points, sweeps, tree, blocks, args.output, args.pivot_points,
                        args.lift_sweeps, args.guide_large_points, args.lift_points,
                        palette_hints, args.central_hint_floor)


if __name__ == "__main__":
    main()
