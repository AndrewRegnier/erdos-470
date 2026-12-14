import LiftedSweep
import GuidedPoint

namespace OddWeirdSubproblems

open Finset

private theorem close_minimum_with_excess {b : Box}
    (h : PrimeCoordinates b.minimum →
      ∃ t ⊆ (number b.minimum).properDivisors, divisorSum b.minimum = 2 * number b.minimum + ∑ d ∈ t, d) :
    b.Closed := by
  intro xs ys hmatch hvalid hw hproper
  have hminimum := minimum_valid hmatch.1 (primeCoordinates_left hvalid)
  obtain ⟨t, ht, hs⟩ := h hminimum
  apply close_minimum_witness (ds := t.toList) (Finset.nodup_toList t) _ _ xs ys hmatch hvalid hw hproper
  · intro d hd
    exact Nat.mem_properDivisors.mp (ht (Finset.mem_toList.mp hd))
  · simpa only [Finset.sum_toList] using hs

def liftedPointOk (b : Box) (p e q f a h : ℕ) (addCore : Bool) : Bool :=
  let fs := b.minimum
  let rest := fs.erase (p, e)
  let data := buildCentralCover ((q, a) :: rest.erase (q, f))
  let n := number fs
  let m := number rest
  let shift := p * h
  let used := 2 * n + shift + (if addCore then m else 0)
  let s := divisorSum fs
  liftCoverOk rest q f a data &&
    decide (m < n ∧ (shift = 0 ∨ (shift ∣ n ∧ shift < n)) ∧ used ≤ s ∧
      data.low ≤ s - used ∧ s - used ≤ divisorSum rest - m - data.low)

theorem liftedPointOk_closes {b : Box} {p e q f a h : ℕ} {addCore : Bool}
    (houter : (p, e) ∈ b.minimum) (hinner : (q, f) ∈ b.minimum.erase (p, e))
    (hok : liftedPointOk b p e q f a h addCore = true) : b.Closed := by
  apply close_minimum_with_excess
  intro hv
  obtain ⟨hrest, _, hnot, hn⟩ := erase_coordinate hv houter
  simp only [liftedPointOk, Bool.and_eq_true, decide_eq_true_eq] at hok
  obtain ⟨hcover, hlt, hshift, hused, hlo, hhi⟩ := hok
  let m := number (b.minimum.erase (p, e))
  let n := number b.minimum
  let s := divisorSum b.minimum
  let shift := p * h
  let extra := if addCore then m else 0
  have hused' : 2 * n + shift + extra ≤ s := hused
  obtain ⟨t, ht, hs⟩ := liftCoverOk_sound hrest hinner hcover _ hlo hhi
  have hsum : ∑ d ∈ t, d = s - (2 * n + shift + extra) := hs
  have hmn : m ∣ n := by
    change m ∣ number b.minimum
    rw [hn]
    exact dvd_mul_right m (p ^ e)
  have hsub : t ⊆ n.properDivisors := by
    intro d hd
    obtain ⟨hdv, hdlt⟩ := Nat.mem_properDivisors.mp (ht hd)
    exact Nat.mem_properDivisors.mpr ⟨hdv.trans hmn, hdlt.trans hlt⟩
  obtain ⟨u, hu, hus, hdvd⟩ : ∃ u ⊆ n.properDivisors,
      (∑ d ∈ u, d) = (∑ d ∈ t, d) + extra ∧ ∀ d ∈ u, d ∣ m := by
    cases addCore
    · refine ⟨t, hsub, by simp [extra], ?_⟩
      exact fun d hd => (Nat.mem_properDivisors.mp (ht hd)).1
    · have hm : m ∉ t := fun hm => Nat.self_notMem_properDivisors (ht hm)
      refine ⟨insert m t, insert_subset (Nat.mem_properDivisors.mpr ⟨hmn, hlt⟩) hsub, ?_, ?_⟩
      · rw [sum_insert hm, Nat.add_comm]
        rfl
      · intro d hd
        rcases Finset.mem_insert.mp hd with rfl | hd
        · exact dvd_rfl
        · exact (Nat.mem_properDivisors.mp (ht hd)).1
  change ∃ v ⊆ n.properDivisors, s = 2 * n + ∑ d ∈ v, d
  change shift = 0 ∨ (shift ∣ n ∧ shift < n) at hshift
  rcases hshift with hzero | hpositive
  · exact ⟨u, hu, by omega⟩
  · have hfresh : shift ∉ u := fun hm => hnot ((dvd_mul_right p h).trans (hdvd shift hm))
    refine ⟨insert shift u, insert_subset (Nat.mem_properDivisors.mpr hpositive) hu, ?_⟩
    rw [sum_insert hfresh]
    omega

private def verifyLiftedPoint (b : Box) (tag : ℕ) (data : List ℕ) : Option (List ℕ) := do
  let (code, tail) ← readVarNat 64 data
  let (p, e) ← b.minimum[tag / 8]?
  let rest := b.minimum.erase (p, e)
  let (q, f) ← rest[code / 16]?
  let j := tag % 8
  let h := if j < 2 then j else (rest[j - 2]?.map Prod.fst).getD 0
  if liftedPointOk b p e q f (code % 16 / 2) h (code % 2 == 1) then some tail else none

private theorem verifyLiftedPoint_sound {b : Box} {tag : ℕ} {data tail : List ℕ}
    (h : verifyLiftedPoint b tag data = some tail) : b.Closed := by
  unfold verifyLiftedPoint at h
  obtain ⟨⟨code, rest⟩, _, h⟩ := Option.bind_eq_some_iff.mp h
  dsimp only at h
  obtain ⟨⟨p, e⟩, hp, h⟩ := Option.bind_eq_some_iff.mp h
  dsimp only at h
  obtain ⟨⟨q, f⟩, hq, h⟩ := Option.bind_eq_some_iff.mp h
  dsimp only at h
  generalize hok : liftedPointOk b p e q f (code % 16 / 2) _ (code % 2 == 1) = ok at h
  cases ok
  · contradiction
  · exact liftedPointOk_closes (List.mem_of_getElem? hp) (List.mem_of_getElem? hq) hok

def liftedPoint : PointReplay where
  verify b data := match data with
    | [] => none
    | tag :: rest => if 128 ≤ tag then verifyLiftedPoint b (tag - 128) rest else hybridPoint.verify b data
  sound := by
    intro b data tail h
    cases data with
    | nil => contradiction
    | cons tag rest =>
      dsimp only at h
      split at h
      · exact verifyLiftedPoint_sound h
      · exact hybridPoint.sound h

end OddWeirdSubproblems
