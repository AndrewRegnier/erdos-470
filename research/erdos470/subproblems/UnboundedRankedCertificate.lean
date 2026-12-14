import FangBoundedCertificate

/-! Use the same ranked replay and certificate codecs with no size cutoff. -/

namespace OddWeirdSubproblems

def checkUnboundedRankedBlock (fuel : ℕ) (b : Box) (cuts : List Box) (count value : ℕ) : Bool :=
  match expandPackedTokens count (bytesFromNat count value) 0 0 with
  | none => false
  | some data =>
    match unboundedRankedStream boundedPoint boundedSweep (boundedPalettePruningWith true)
        (fun q => cuts.any (boxEqual q)) fuel b data with
    | some [] => true
    | _ => false

theorem checkUnboundedRankedBlock_closes {b : Box} {cuts : List Box}
    (hcuts : ClosedCuts cuts) (fuel count value : ℕ)
    (hlo : 1 < b.next) (hodd : Odd b.next)
    (h : checkUnboundedRankedBlock fuel b cuts count value = true) :
    b.Closed := by
  unfold checkUnboundedRankedBlock at h
  split at h
  · contradiction
  · split at h
    · apply unboundedRankedStream_closes _ hlo hodd ‹_›
      intro q hq
      obtain ⟨c, hc, he⟩ := List.any_eq_true.mp hq
      exact (boxEqual_iff_eq q c).mp he ▸ hcuts.closedOfMem hc
    · contradiction

end OddWeirdSubproblems
