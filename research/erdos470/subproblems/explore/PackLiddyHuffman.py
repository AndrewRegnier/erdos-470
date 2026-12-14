"""Pack LiddySweepRatios block bytes using LZ, canonical Huffman, and Base85."""

import argparse
from collections import Counter
from heapq import heapify, heappop, heappush
import json
from pathlib import Path

from PackHintedBlocks import encode_lz


ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&()*+.;<=>?@^_\x60{|}~"


def huffman_lengths(values):
    counts = Counter(values)
    heap = [(frequency, symbol, symbol) for symbol, frequency in counts.items()]
    heapify(heap)
    next_order = 256
    while len(heap) > 1:
        a_count, _, a = heappop(heap)
        b_count, _, b = heappop(heap)
        heappush(heap, (a_count + b_count, next_order, (a, b)))
        next_order += 1

    def collect(tree, depth, result):
        if isinstance(tree, tuple):
            left, right = tree
            collect(left, depth + 1, result)
            collect(right, depth + 1, result)
        else:
            result[tree] = max(1, depth)

    lengths = {}
    if heap:
        collect(heap[0][2], 0, lengths)
    return lengths


def reverse_bits(value, length):
    result = 0
    for _ in range(length):
        result = (result << 1) | (value & 1)
        value >>= 1
    return result


def codebook(streams):
    lengths = huffman_lengths(value for stream in streams for value in stream)
    code = 0
    previous = 0
    codes = {}
    for length, byte in sorted((length, byte) for byte, length in lengths.items()):
        code <<= length - previous
        assert code < 1 << length
        codes[byte] = (length, reverse_bits(code, length))
        code += 1
        previous = length

    primary = [0] * 256
    rare = []
    for byte, (length, reversed_code) in sorted(codes.items(), key=lambda item: item[1]):
        if length <= 8:
            entry = 1 + byte + 256 * (length - 1)
            for slot in range(reversed_code, 256, 1 << length):
                assert primary[slot] == 0
                primary[slot] = entry
        else:
            assert primary[reversed_code & 255] == 0
            rare.append([length, reversed_code, byte])
    packed_primary = sum(entry << (12 * i) for i, entry in enumerate(primary))
    prefixes = sorted({code & 255 for _, code, _ in rare})
    positions = {prefix: i for i, prefix in enumerate(prefixes)}
    packed_spill_index = sum(
        (i + 1) << (8 * prefix) for prefix, i in positions.items()
    )
    width = max(0, max(lengths.values(), default=0) - 8)
    spill = [0] * (len(prefixes) << width)
    for length, code, byte in rare:
        prefix = code & 255
        start = positions[prefix] << width
        for offset in range(code >> 8, 1 << width, 1 << (length - 8)):
            assert spill[start + offset] == 0
            spill[start + offset] = 1 + byte + 256 * (length - 1)
    assert max(spill, default=0) < 4096
    packed_spill = sum(entry << (12 * i) for i, entry in enumerate(spill))
    metadata = {
        "primary": hex(packed_primary),
        "rare": rare,
        "maxLength": max(lengths.values(), default=0),
        "spill": {
            "index": hex(packed_spill_index),
            "entries": hex(packed_spill),
            "lookahead": width,
        },
    }
    return codes, metadata


def huffman_encode(raw, codes):
    result = bytearray()
    pending = bits = 0
    for byte in raw:
        length, code = codes[byte]
        pending |= code << bits
        bits += length
        while bits >= 8:
            result.append(pending & 255)
            pending >>= 8
            bits -= 8
    if bits:
        result.append(pending)
    return bytes(result)


def huffman_decode(encoded, count, metadata, use_spill=False):
    """Reference decoder using the same two lookup forms as the Lean reader."""
    bits = int.from_bytes(encoded, "little")
    primary = int(metadata["primary"], 16)
    rare = metadata["rare"]
    spill = metadata["spill"]
    indices = int(spill["index"], 16)
    entries = int(spill["entries"], 16)
    extra = spill["lookahead"]
    result = bytearray()
    for _ in range(count):
        prefix = bits & 255
        entry = (primary >> (12 * prefix)) & 4095
        if entry:
            length, byte = divmod(entry - 1, 256)
            length += 1
        elif use_spill:
            row = indices >> (8 * prefix) & 255
            assert row > 0
            i = ((row - 1) << extra) + ((bits >> 8) & ((1 << extra) - 1))
            entry = entries >> (12 * i) & 4095
            assert entry > 0
            length, byte = divmod(entry - 1, 256)
            length += 1
        else:
            length, _, byte = next(
                item for item in rare if bits & ((1 << item[0]) - 1) == item[1]
            )
        result.append(byte)
        bits >>= length
    assert bits == 0
    return bytes(result)


def base85le32(data):
    """Five low-first radix-85 digits per low-first 32-bit word."""
    assert len(ALPHABET) == 85 and len(set(ALPHABET)) == 85
    output = []
    for i in range(0, len(data), 4):
        word = int.from_bytes(data[i : i + 4], "little")
        for _ in range(5):
            word, position = divmod(word, 85)
            output.append(ALPHABET[position])
        assert word == 0
    return "".join(output)


def unbase85le32(text):
    assert len(text) % 5 == 0
    values = {character: i for i, character in enumerate(ALPHABET)}
    output = bytearray()
    for i in range(0, len(text), 5):
        word = sum(values[c] * 85**k for k, c in enumerate(text[i : i + 5]))
        output.extend(word.to_bytes(4, "little"))
    return bytes(output)


def read_varint(data, offset):
    result = 0
    bit = 0
    while data[offset] >= 128:
        result |= (data[offset] & 127) << bit
        offset += 1
        bit += 7
    return result | (data[offset] << bit), offset + 1


def expand_lz(data):
    output = bytearray()
    i = 0
    while i < len(data):
        tag = data[i]
        a, i = read_varint(data, i + 1)
        if tag == 0:
            assert i + a <= len(data)
            output.extend(data[i : i + a])
            i += a
        else:
            assert tag == 1
            size, i = read_varint(data, i)
            assert 0 < a <= len(output)
            for _ in range(size):
                output.append(output[-a])
    return bytes(output)


def ratio_rows(dictionary):
    count, offset = read_varint(dictionary, 0)
    rows = []
    for _ in range(count):
        rad, offset = read_varint(dictionary, offset)
        size, offset = read_varint(dictionary, offset)
        pairs = []
        for _ in range(size):
            den, offset = read_varint(dictionary, offset)
            num, offset = read_varint(dictionary, offset)
            assert den > 0 and num > 0
            pairs.append((den, num))
        rows.append((rad, pairs))
    assert offset == len(dictionary)
    assert sorted(set(rad for rad, _ in rows)) == [rad for rad, _ in rows]
    return rows


def fixed_table(pairs):
    width = max(max(pair).bit_length() for pair in pairs)
    bits = 0
    for den, num in reversed(pairs):
        bits = (bits << (2 * width)) + (num << width) + den
    encoded = bits.to_bytes((bits.bit_length() + 7) // 8, "little")
    text = base85le32(encoded)
    check = int.from_bytes(unbase85le32(text), "little")
    mask = (1 << width) - 1
    for den, num in pairs:
        assert check & mask == den
        check >>= width
        assert check & mask == num
        check >>= width
    assert check == 0
    return width, text


def write_lean_dictionary(path, dictionary, name):
    rows = ratio_rows(dictionary)
    with path.open("w") as output:
        print("namespace OddWeirdSubproblems\n", file=output)
        print("private def liddyRatioRows : Array (ℕ × ℕ × ℕ) := #[", file=output)
        for radical, pairs in rows:
            width, text = fixed_table(pairs)
            payload = int.from_bytes(unbase85le32(text), "little")
            print(f"  ({radical}, {width}, {payload:#x}),", file=output)
        print("]\n", file=output)
        print("""private def findLiddyRatioRow (rad : ℕ) : ℕ → ℕ → ℕ → RatioTable
  | 0, _, _ => ⟨0, 0⟩
  | fuel + 1, lo, hi =>
    if hi ≤ lo then ⟨0, 0⟩ else
      let mid := (lo + hi) / 2
      let (key, width, payload) := liddyRatioRows[mid]?.getD (0, 0, 0)
      if rad = key then ⟨width, payload⟩
      else if rad < key then findLiddyRatioRow rad fuel lo mid
      else findLiddyRatioRow rad fuel (mid + 1) hi
""", file=output)
        print(f"def {name} (rad : ℕ) : RatioTable :=", file=output)
        print(f"  findLiddyRatioRow rad {len(rows).bit_length() + 1} 0 liddyRatioRows.size\n",
              file=output)
        print("end OddWeirdSubproblems", file=output)
    print(f"Lean ratio dictionary: {len(rows)} supports, {path.stat().st_size} source bytes")


def write_lean_books(path, block_codec, dictionary_codec):
    with path.open("w") as output:
        print("namespace OddWeirdSubproblems\n", file=output)
        for name, codec in (("liddyBlockBook", block_codec), ("liddyDictionaryBook", dictionary_codec)):
            spill = codec["spill"]
            print(f"def {name} : HuffmanBook :=", file=output)
            print(f"  ⟨{codec['primary']}, {spill['index']}, {spill['lookahead']},", file=output)
            print(f"    {spill['entries']}⟩\n", file=output)
        print("end OddWeirdSubproblems", file=output)


def pack(input_prefix, output_prefix, lean_dictionary, dictionary_name, lean_books):
    raw = Path(f"{input_prefix}.bin").read_bytes()
    dictionary = Path(f"{input_prefix}.dict").read_bytes()
    index = json.loads(Path(f"{input_prefix}.blocks.json").read_text())
    lz_blocks = []
    for _, _, _, offset, length, _ in index:
        source = raw[offset : offset + length]
        packed = encode_lz(source)
        assert expand_lz(packed) == source
        lz_blocks.append(packed)
    block_codes, block_codec = codebook(lz_blocks)
    dictionary_codes, dictionary_codec = codebook([dictionary])

    rows = []
    compressed_blocks = bytearray()
    for spec, lz in zip(index, lz_blocks):
        root, cuts, fuel, _, _, nodes = spec
        data = huffman_encode(lz, block_codes)
        encoded = base85le32(data)
        padded = unbase85le32(encoded)
        assert huffman_decode(padded, len(lz), block_codec) == lz
        assert huffman_decode(padded, len(lz), block_codec, use_spill=True) == lz
        rows.append(
            {
                "root": root,
                "cuts": cuts,
                "fuel": fuel,
                "nodes": nodes,
                "decodedBytes": len(lz),
                "offset": len(compressed_blocks),
                "encodedBytes": len(data),
                "payload": encoded,
            }
        )
        compressed_blocks.extend(data)

    compressed_dict = huffman_encode(dictionary, dictionary_codes)
    dict_payload = base85le32(compressed_dict)
    assert (
        huffman_decode(unbase85le32(dict_payload), len(dictionary), dictionary_codec)
        == dictionary
    )
    assert (
        huffman_decode(unbase85le32(dict_payload), len(dictionary), dictionary_codec, use_spill=True)
        == dictionary
    )
    manifest = {
        "base85Alphabet": ALPHABET,
        "blockCodec": block_codec,
        "dictionaryCodec": dictionary_codec,
        "dictionaryDecodedBytes": len(dictionary),
        "dictionaryEncodedBytes": len(compressed_dict),
        "dictionaryPayload": dict_payload,
        "blocks": rows,
    }
    Path(f"{output_prefix}.huffman.json").write_text(
        json.dumps(manifest, separators=(",", ":")) + "\n"
    )
    Path(f"{output_prefix}.huffman.bin").write_bytes(compressed_blocks)
    Path(f"{output_prefix}.huffman.dict").write_bytes(compressed_dict)
    if lean_dictionary is not None:
        write_lean_dictionary(lean_dictionary, dictionary, dictionary_name)
    if lean_books is not None:
        write_lean_books(lean_books, block_codec, dictionary_codec)
    print(
        f"{len(rows)} blocks, "
        f"{len(compressed_blocks)} Huffman block bytes, "
        f"{len(compressed_dict)} Huffman dictionary bytes, "
        f"{sum(len(row['payload']) for row in rows) + len(dict_payload)} Base85 chars, "
        f"{len(block_codec['rare'])}/{len(dictionary_codec['rare'])} rare codes, "
        f"{block_codec['maxLength']}/{dictionary_codec['maxLength']} max code lengths"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input_prefix", type=Path)
    p.add_argument("output_prefix", type=Path)
    p.add_argument("--lean-dictionary", type=Path)
    p.add_argument("--dictionary-name", default="liddyRatioTable")
    p.add_argument("--lean-books", type=Path)
    options = p.parse_args()
    pack(options.input_prefix, options.output_prefix, options.lean_dictionary,
         options.dictionary_name, options.lean_books)
