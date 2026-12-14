import CompactCodec

namespace OddWeirdSubproblems

structure HuffmanBook where
  primary : ℕ
  spillIndex : ℕ
  spillWidth : ℕ
  spill : ℕ

def HuffmanBook.lookup (book : HuffmanBook) (bits : ℕ) : Option (ℕ × ℕ) := do
  let lowBits := bits % 256
  let entry := (book.primary >>> (12 * lowBits)) % 4096
  let entry ← if entry = 0 then do
      let group := (book.spillIndex >>> (8 * lowBits)) % 256
      if group = 0 then none else
        let size := 2 ^ book.spillWidth
        let index := (group - 1) * size + (bits >>> 8) % size
        some ((book.spill >>> (12 * index)) % 4096)
    else some entry
  if entry = 0 then none else some ((entry - 1) / 256 + 1, (entry - 1) % 256)

def decodeHuffman (book : HuffmanBook) : ℕ → ℕ → Option (List ℕ)
  | 0, _ => some []
  | count + 1, bits => do
    let (length, byte) ← book.lookup bits
    let rest ← decodeHuffman book count (bits >>> length)
    pure (byte :: rest)

end OddWeirdSubproblems
