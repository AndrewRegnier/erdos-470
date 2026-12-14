import StreamReplay
import HuffmanReplay

namespace OddWeirdSubproblems

structure RatioTable where
  width : ℕ
  bits : ℕ

def RatioTable.lookup (table : RatioTable) (index : ℕ) : ℕ × ℕ :=
  let digits := table.bits >>> (2 * table.width * index)
  let base := 2 ^ table.width
  (digits % base, (digits >>> table.width) % base)

def decodeGrowthRatios (table : RatioTable) : ℕ → ℕ → List ℕ → Option (List ℕ × List ℕ)
  | 0, _, data => some ([], data)
  | count + 1, previous, data => do
    let (index, data) ← readVarNat 64 data
    let (den, num) := table.lookup index
    let d := (previous / den) * num
    let (tail, data) ← decodeGrowthRatios table count d data
    pure (d :: tail, data)

def decodeSeeds : ℕ → List ℕ → Option (List (ℕ × List ℕ) × List ℕ)
  | 0, data => some ([], data)
  | n + 1, data => do
    let (low, data) ← readVarNat 64 data
    let (seed, data) ← readLengthPrefixed data
    let (seeds, data) ← decodeSeeds n data
    pure ((low, seed) :: seeds, data)

def ratioSweep (dictionary : ℕ → RatioTable) (seeds : List (ℕ × List ℕ)) : SweepReader :=
  fun b first top bs => do
    let (tag, rest) ← readVarNat 64 bs
    if tag = 0 then
      let (gap, rest) ← readVarNat 64 rest
      pure (.composite (first + gap), rest)
    else if tag = 1 then
      let (ds, rest) ← decodeRankDivisors (b.minimum ++ [(first, 1)]) rest
      pure (.point ds, rest)
    else
      let selector := tag - 2
      let j := selector / 2
      let h := if j < 2 then j else (b.slots[j - 2]?.map Slot.prime).getD 0
      let n := number b.minimum
      let s := divisorSum b.minimum
      let shift := (selector % 2) * n
      let (seedIndex, rest) ← readVarNat 64 rest
      let (lo, seed) ← seeds[seedIndex]?
      let (count, rest) ← readVarNat 64 rest
      let support := (b.slots.map Slot.prime).prod
      let (ds, rest) ← decodeGrowthRatios (dictionary support) count 1 rest
      let stop := min top ((s - shift - lo) / (2 * n - s + h) + 1)
      pure (.interval stop ⟨seed, ds, lo, seed.sum - lo, h, shift⟩, rest)

def decodeRatioBlock (book : HuffmanBook) (count : ℕ) (payload : ℕ) :
    Option (List (ℕ × List ℕ) × List ℕ) := do
  let packed ← decodeHuffman book count payload
  let raw ← expandPackedTokens count packed 0 0
  let (seedCount, rest) ← readVarNat 64 raw
  let (seeds, rest) ← decodeSeeds seedCount rest
  let (0, rest) ← readVarNat 64 rest | none
  pure (seeds, rest)

def checkRatio (dictionary : ℕ → RatioTable) (book : HuffmanBook)
    (readPoint : PointReplay) (cut : Box → Bool) (fuel : ℕ) (b : Box)
    (count : ℕ) (payload : ℕ) : Bool :=
  match decodeRatioBlock book count payload with
  | none => false
  | some (seeds, raw) =>
    match streamReplay readPoint (.ofActions (ratioSweep dictionary seeds)) .none cut fuel b raw with
    | some [] => true
    | _ => false

theorem checkRatioBlock
    {dictionary : ℕ → RatioTable} {book : HuffmanBook} {readPoint : PointReplay}
    {cut : Box → Bool} {fuel count : ℕ} {payload : ℕ} {b : Box}
    (hcut : ∀ box, cut box = true → box.Closed) (hlo : 1 < b.next) (hodd : Odd b.next)
    (h : checkRatio dictionary book readPoint cut fuel b count payload = true) : b.Closed := by
  unfold checkRatio at h
  split at h
  · contradiction
  · split at h
    · exact streamReplay_closes hcut hlo hodd ‹_›
    · contradiction

theorem checkRatioCuts {dictionary : ℕ → RatioTable} {book : HuffmanBook}
    {b : Box} {cuts : List Box} (hcuts : ClosedCuts cuts)
    (fuel count : ℕ) (payload : ℕ) (hlo : 1 < b.next) (hodd : Odd b.next)
    (h : checkRatio dictionary book (.ofDivisors decodePoint)
      (fun q => cuts.any (boxEqual q)) fuel b count payload = true) : b.Closed := by
  apply checkRatioBlock _ hlo hodd h
  intro q hq
  obtain ⟨c, hc, he⟩ := List.any_eq_true.mp hq
  have hqc := (boxEqual_iff_eq q c).mp he
  subst c
  exact hcuts.closedOfMem hc

end OddWeirdSubproblems
