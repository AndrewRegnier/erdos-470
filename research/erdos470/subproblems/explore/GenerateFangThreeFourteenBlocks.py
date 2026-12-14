"""Emit small Lean blocks from an exact bounded Fang certificate trace."""

from argparse import ArgumentParser
from collections import Counter
import json
from math import prod
from pathlib import Path

from GenerateFangThreeFourteen import (
    divisor_list, is_prime, key, minimum_deletions, number_and_sigma, parse_initial_box,
    root_box, small_weights,
)
from PackHintedBlocks import encode_lz, put_nat
from PackLiddyHuffman import expand_lz, read_varint


def unpack(name):
    p, r, rows = name.split(";")
    return int(p), int(r), tuple(tuple(map(int, row.split(","))) for row in rows.split(":"))


def lean_box(name):
    p, r, rows = unpack(name)
    slots = ",".join(f"⟨{q},{e},{str(bool(fixed)).lower()}⟩" for q, e, fixed in rows)
    return p, f"(⟨[{slots}],{p},{r}⟩ : Box)"


def split_blocks(events, root, quota):
    blocks = []

    def visit(box):
        kept = []
        size = 1
        cuts = []
        for child in events[box]["children"]:
            count, lower_cuts = visit(child)
            size += count
            kept.append((count, child, lower_cuts))
        while size > quota:
            count, child, lower_cuts = max(kept)
            kept.remove((count, child, lower_cuts))
            size -= count
            blocks.append((child, lower_cuts))
            cuts.append(child)
        for _, _, lower_cuts in kept:
            cuts.extend(lower_cuts)
        return size, cuts

    _, cuts = visit(root)
    blocks.append((root, cuts))
    return blocks


def walk(events, box, cuts, depth=1):
    if box in cuts:
        yield box, depth, True
    else:
        yield box, depth, False
        for child in events[box]["children"]:
            yield from walk(events, child, cuts, depth + 1)


def put_list(values, data):
    put_nat(data, len(values))
    for n in values:
        put_nat(data, n)


def rank_gaps(values, coordinates):
    """Encode increasing mixed-radix ranks with an initial rank of minus one."""
    ranks = []
    for divisor in values:
        assert divisor > 0
        rank = 0
        for prime, cap in coordinates:
            exponent = 0
            while divisor % prime == 0:
                divisor //= prime
                exponent += 1
            assert exponent <= cap
            rank = rank * (cap + 1) + exponent
        assert divisor == 1
        ranks.append(rank)
    ordered = sorted(ranks)
    gaps = [rank - previous for rank, previous in zip(ordered, [-1] + ordered)]
    assert all(gap > 0 for gap in gaps)
    return gaps


def sweep_first(cutoff, stop, coordinates):
    n, sigma = number_and_sigma(coordinates)
    for smaller, divisor_sum in minimum_deletions(coordinates, n, sigma):
        if smaller < n:
            deficiency = 2 * smaller - divisor_sum
            jump = min(stop, divisor_sum // deficiency + 1) if deficiency > 0 else stop
            cutoff = max(cutoff, jump)
    return cutoff


def guided_point_ok(encoded, coordinates):
    """Mirror guidedBitPoint's reconstruction and exact subset-sum checks."""
    tag, offset = read_varint(encoded, 0)
    slot, shift_index = divmod(tag, 8)
    q, _ = coordinates[slot]
    cofactor = coordinates[:slot] + coordinates[slot + 1 :]
    shifts = (0, 1, *(p for p, _ in cofactor))
    shift = q * shifts[shift_index]
    pivot = max(range(len(cofactor)), key=lambda i: cofactor[i][1])
    p, max_exponent = cofactor[pivot]
    base_coordinates = cofactor[:pivot] + cofactor[pivot + 1 :]
    n, sigma = number_and_sigma(coordinates)
    target = sigma - 2 * n - shift
    cap = prod(prime**power for prime, power in cofactor)
    picks = []
    count, offset = read_varint(encoded, offset)
    for _ in range(count):
        rank, offset = read_varint(encoded, offset)
        base = 1
        for prime, power in reversed(base_coordinates):
            rank, digit = divmod(rank, power + 1)
            base *= prime**digit
        if rank:
            return False
        room = min(cap, target) // base
        divisor = base
        for _ in range(max_exponent):
            if room < p:
                break
            room //= p
            divisor *= p
        picks.append(divisor)
        cap = divisor - 1
        target -= divisor
    seed, seed_total, bits = small_weights(divisor_list(cofactor), 1024)
    weights = seed + list(reversed(picks))
    return (
        offset == len(encoded)
        and weights == sorted(set(weights))
        and all(0 < d < n and n % d == 0 for d in weights)
        and (shift == 0 or 0 < shift < n and n % shift == 0 and shift not in weights)
        and 0 <= target <= seed_total
        and bool(bits >> target & 1)
    )


def prefer_guided_point(box, coordinates, best):
    from CertificateSearchHintPayload import encode_pivot_point

    if len(coordinates) < 2:
        return best
    for i, (prime, _) in enumerate(coordinates[:16]):
        shifts = (0, 1, *(p for p, _ in coordinates if p != prime))
        for j, shift in enumerate(shifts[:8]):
            payload = bytearray()
            try:
                encode_pivot_point(box, i, shift, j, payload)
            except (AssertionError, ValueError):
                continue
            if len(payload) + 2 < len(best) and guided_point_ok(payload, coordinates):
                best = bytearray([0, 0]) + payload
    return best


def encode_event(event, data, fast, bulk=False, prefix_bulk=False, rank_witnesses=False,
                 guided_witnesses=False, parity=False, last_prime=False, joint_exponent=False):
    kind = event["kind"]
    if kind in ("size", "freeze", "saturation", "exponent cap"):
        return
    assert fast or "afterFreeze" not in event, "Generate the trace in step mode or pass --fast"
    if kind == "joint exponent cap":
        if not joint_exponent:
            raise ValueError("A shared exponent budget requires --joint-exponent")
        hint = event["jointExponentCap"]
        data.extend([129, 0])
        put_nat(data, hint["slot"])
        put_nat(data, hint["threshold"])
        return
    if kind == "last prime":
        if not last_prime:
            raise ValueError("A terminal box requires --last-prime")
        hint = event["lastPrime"]
        data.extend([128, 0])
        put_nat(data, hint["gap"])
        put_nat(data, hint["prefixSlots"])
        return
    if kind == "palette":
        hint = event["palette"]
        assert hint.get("firstLiftOnly", True), "Regenerate the trace with --first-only"
        put_nat(data, hint["gap"])
        put_nat(data, hint["prefixSlots"])
    else:
        put_nat(data, 0)
        if kind == "parity":
            if not parity:
                raise ValueError("A conditional parity split requires --parity")
            hint = event["parity"]
            for value in (hint["slot"] + 1, hint["gap"], hint["prefixSlots"]):
                put_nat(data, value)
        elif parity:
            put_nat(data, 0)
    if kind == "minimum" and "witness" in event:
        witness = event["witness"]
        if (rank_witnesses or guided_witnesses) and witness:
            _, _, slots = unpack(event["box"])
            coordinates = tuple((q, e) for q, e, _ in slots)
            best = bytearray()
            put_list(witness, best)
            if rank_witnesses:
                ranked = bytearray([0])
                put_list(rank_gaps(witness, coordinates), ranked)
                if len(ranked) < len(best):
                    best = ranked
            if guided_witnesses:
                best = prefer_guided_point(event["box"], coordinates, best)
            data.extend(best)
        else:
            put_list(witness, data)
    elif kind == "sweep":
        if rank_witnesses:
            cutoff, _, slots = unpack(event["box"])
            coordinates = tuple((q, e) for q, e, _ in slots)
            first = sweep_first(cutoff, event["stop"], coordinates)
        actions = event["actions"]
        put_nat(data, len(actions))
        for label, arg in actions:
            if label == "composite":
                data.append(2)
                put_nat(data, arg)
                if rank_witnesses:
                    first = arg
            elif label == "interval":
                if not (bulk or prefix_bulk):
                    raise ValueError("Literal intervals in the trace require --bulk")
                data.append(1)
                put_nat(data, arg["stop"])
                put_list(arg["seed"], data)
                put_list(arg["growth"], data)
                for field in ("low", "seedHigh", "multiple", "shift"):
                    put_nat(data, arg[field])
                if rank_witnesses:
                    first = arg["stop"]
            elif label == "prefix interval":
                if not prefix_bulk:
                    raise ValueError("Prefix intervals in the trace require --prefix-bulk")
                data.append(4)
                for field in ("stop", "gap", "prefixSlots", "multiple", "shiftFlag"):
                    put_nat(data, arg[field])
                if rank_witnesses:
                    first = arg["stop"]
            else:
                assert label == "point"
                if rank_witnesses:
                    data.append(5)
                    put_list(rank_gaps(arg, coordinates + ((first, 1),)), data)
                    first += 1
                else:
                    data.append(3)
                    put_list(arg, data)
        if rank_witnesses:
            assert first >= event["stop"]


def lean_stem(prime, support):
    primes = {3: "Three", 5: "Five", 7: "Seven"}
    supports = (
        "", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
    )
    p = primes.get(prime, f"Prime{prime}")
    k = supports[support] if support < len(supports) else f"Support{support}"
    return f"fang{p}{k}"


def emit(trace, output, quota, index_file, prime, support, audit=None, fast=False, bulk=False,
         initial_box=None, theorem_name=None, prefix_bulk=False, rank_witnesses=False,
         unbounded=False, guided_witnesses=False, parity=False, last_prime=False,
         joint_exponent=False):
    if parity and (not fast or unbounded):
        raise ValueError("Parity replay requires bounded fast mode")
    if last_prime and not parity:
        raise ValueError("Last-prime replay requires parity mode")
    if joint_exponent and not last_prime:
        raise ValueError("Joint-exponent replay requires last-prime mode")
    events = {}
    with trace.open() as rows:
        for line in rows:
            event = json.loads(line)
            assert event["box"] not in events
            if unbounded and (
                event["kind"] in ("size", "freeze", "exponent cap") or "afterFreeze" in event
            ):
                raise ValueError("An unbounded trace cannot use size-dependent pruning")
            events[event["box"]] = event
    box = initial_box or root_box(prime, support)
    root = key(box)
    missing = {child for row in events.values() for child in row["children"] if child not in events}
    if root not in events or missing:
        raise ValueError(f"Wrong root or incomplete trace ({len(missing)} missing children)")
    blocks = split_blocks(events, root, quota)
    if initial_box is not None:
        prime, support = box[2][0][0], box[1] + len(box[2])
    stem = lean_stem(prime, support)
    if theorem_name is None:
        if initial_box is not None:
            suffix = root.replace(";", "_").replace(":", "_").replace(",", "_")
            stem = f"{stem}From{suffix}"
        theorem_name = f"{stem}Root_closed"
    else:
        stem = theorem_name.removesuffix("_closed")
    names = {box: f"{stem}Block{i}" for i, (box, _) in enumerate(blocks)}
    checked = set()
    counts = Counter()
    index = []
    if unbounded:
        module = "UnboundedRankedCertificate"
    elif joint_exponent:
        module = "FangJointExponentReplay"
    elif last_prime:
        module = "FangLastPrimeReplay"
    elif parity:
        module = "FangParityCertificate"
    else:
        module = "FangBoundedCertificate"
    conclusion = "Closed" if unbounded else "ClosedBelow (10 ^ 21)"
    print(f"import {module}\n", file=output)
    print("namespace OddWeirdSubproblems\n", file=output)
    print("set_option maxRecDepth 32000\nset_option maxHeartbeats 0\n", file=output)
    if audit is not None:
        print(f"import {module}\nopen OddWeirdSubproblems", file=audit)
        print("set_option maxRecDepth 32000\nset_option maxHeartbeats 0", file=audit)
        print("private def checks : List Bool := [", file=audit)
    for box, cuts in blocks:
        name = names[box]
        start, lean = lean_box(box)
        data = bytearray()
        fuel = 0
        nodes = 0
        assert all(cut in checked for cut in cuts)
        for node, depth, cut in walk(events, box, set(cuts)):
            fuel = max(fuel, depth)
            if not cut:
                encode_event(events[node], data, fast, bulk, prefix_bulk, rank_witnesses,
                             guided_witnesses, parity, last_prime, joint_exponent)
                nodes += 1
        assert nodes <= quota
        packed = encode_lz(bytes(data))
        assert expand_lz(packed) == data
        cut_chain = ".nil"
        for cut in reversed(cuts):
            cut_chain = f".cons {names[cut]} ({cut_chain})"
        print(f"private theorem {name} : {lean}.{conclusion} :=", file=output)
        check = "checkBoundedBlockWith_closes (fast := true)" if fast else "checkBoundedBlock_closes"
        if unbounded:
            print(f"  checkUnboundedRankedBlock_closes ({cut_chain})", file=output)
        elif joint_exponent:
            print(f"  checkJointExponentBlock_closes (B := 10 ^ 21) ({cut_chain})", file=output)
        elif last_prime:
            print(f"  checkLastPrimeBlock_closes (B := 10 ^ 21) ({cut_chain})", file=output)
        elif parity:
            print(f"  checkParityBoundedBlock_closes (B := 10 ^ 21) ({cut_chain})", file=output)
        else:
            print(f"  {check} (B := 10 ^ 21) ({cut_chain})", file=output)
        print(f"    {fuel} {len(packed)} {hex(int.from_bytes(packed, 'little'))}", file=output)
        print(f"    (by decide) ⟨{start // 2}, rfl⟩ (by decide +kernel)\n", file=output)
        if audit is not None:
            terms = ", ".join(lean_box(cut)[1] for cut in cuts)
            value = hex(int.from_bytes(packed, "little"))
            check_value = "checkBoundedBlockWith true" if fast else "checkBoundedBlock"
            if unbounded:
                call = "checkUnboundedRankedBlock"
            elif joint_exponent:
                call = "checkJointExponentBlock (10 ^ 21)"
            elif last_prime:
                call = "checkLastPrimeBlock (10 ^ 21)"
            elif parity:
                call = "checkParityBoundedBlock (10 ^ 21)"
            else:
                call = f"{check_value} (10 ^ 21)"
            print(f"  {call} {fuel} {lean} [{terms}] {len(packed)} {value},",
                  file=audit)
        counts["states"] += nodes
        counts["raw payload bytes"] += len(data)
        counts["packed payload bytes"] += len(packed)
        counts["largest block"] = max(counts["largest block"], nodes)
        counts["maximum fuel"] = max(counts["maximum fuel"], fuel)
        checked.add(box)
        index.append([name, box, cuts, nodes, fuel, len(data), len(packed)])
    assert len(checked) == len(blocks) and counts["states"] == len(events)
    print(f"theorem {theorem_name} : {lean_box(root)[1]}.{conclusion} :=", file=output)
    print(f"  {names[root]}\n\nend OddWeirdSubproblems", file=output)
    if audit is not None:
        print("  true]\n\ndef main : IO Unit := do", file=audit)
        print("  let failures := checks.zipIdx.filterMap (fun (ok, i) => if ok then none else some i)",
              file=audit)
        print("  unless failures.isEmpty do throw (IO.userError (toString failures))", file=audit)
        print(f"  IO.println \"Verified {len(blocks)} executable replay blocks\"", file=audit)
    if index_file is not None:
        index_file.write_text(json.dumps(index, separators=(",", ":")) + "\n")
    print(f"{len(blocks)} blocks", dict(counts))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--quota", type=int, default=100)
    parser.add_argument("--index", type=Path)
    parser.add_argument("--audit", type=Path, help="emit a Lean executable replay of the same blocks")
    parser.add_argument("--fast", action="store_true", help="expect a trace generated with --fast")
    parser.add_argument("--bulk", action="store_true", help="allow literal interval sweep actions")
    parser.add_argument("--prefix-bulk", action="store_true", help="allow prefix and literal interval sweeps")
    parser.add_argument("--rank-witnesses", action="store_true",
                        help="encode excess witnesses as mixed-radix rank gaps")
    parser.add_argument("--guided-witnesses", action="store_true",
                        help="use guided encoding when it shortens a minimum witness")
    parser.add_argument("--unbounded", action="store_true",
                        help="emit size-independent ranked closure theorems")
    parser.add_argument("--parity", action="store_true",
                        help="emit checked conditional parity splits in bounded fast mode")
    parser.add_argument("--last-prime", action="store_true",
                        help="emit terminal checks of small excesses in parity mode")
    parser.add_argument("--joint-exponent", action="store_true",
                        help="emit the shared exponent budget check")
    parser.add_argument("--prime", type=int, default=3)
    parser.add_argument("--support", type=int, default=14)
    parser.add_argument("--initial-box", "--root", type=parse_initial_box,
                        help="override the root with cutoff;remaining;prime,exponent,fixed[:...]")
    parser.add_argument("--theorem-name", help="override the generated root theorem name")
    args = parser.parse_args()
    if args.quota < 1 or not is_prime(args.prime) or args.support < 1:
        parser.error("expected positive quota/support and an odd prime")
    if args.theorem_name is not None and not args.theorem_name.isidentifier():
        parser.error("expected a Lean identifier for the theorem name")
    if args.parity and (not args.fast or args.unbounded):
        parser.error("--parity requires bounded --fast mode")
    if args.last_prime and not args.parity:
        parser.error("--last-prime requires --parity")
    if args.joint_exponent and not args.last_prime:
        parser.error("--joint-exponent requires --last-prime")
    with args.output.open("w") as output:
        if args.audit is None:
            emit(args.trace, output, args.quota, args.index, args.prime, args.support,
                 fast=args.fast, bulk=args.bulk, initial_box=args.initial_box,
                 theorem_name=args.theorem_name, prefix_bulk=args.prefix_bulk,
                 rank_witnesses=args.rank_witnesses, unbounded=args.unbounded,
                 guided_witnesses=args.guided_witnesses, parity=args.parity, last_prime=args.last_prime,
                 joint_exponent=args.joint_exponent)
        else:
            with args.audit.open("w") as audit:
                emit(args.trace, output, args.quota, args.index, args.prime, args.support,
                     audit, args.fast, args.bulk, args.initial_box, args.theorem_name,
                     args.prefix_bulk, args.rank_witnesses, args.unbounded, args.guided_witnesses,
                     args.parity, args.last_prime, args.joint_exponent)
