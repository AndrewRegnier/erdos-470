import BoundedSearch
import RangeSearch

namespace OddWeirdSubproblems

/-- A jump at a fixed size cutoff closes the skipped heads and the continuation. -/
theorem closeBelow_jump_next {ss : List Slot} {B p stop r : ℕ}
    (hskip : (⟨ss, stop, r + 1⟩ : Box).ClosedBelow B)
    (htake : ∀ q, p ≤ q → q < stop → q.Prime → Odd q →
      (⟨ss ++ [⟨q, 1, false⟩], q + 2, r⟩ : Box).ClosedBelow B) :
    (⟨ss, p, r + 1⟩ : Box).ClosedBelow B := by
  intro xs ys ⟨hx, hy, hlen⟩ hcoord hsize hw hprim
  cases ys with
  | nil => simp at hlen
  | cons y ys =>
    obtain ⟨q, e⟩ := y
    obtain ⟨hpq, hqlo, hq, hqodd, he, ht⟩ := hy
    by_cases hqcut : q < stop
    · have hfit : Slot.Fits ⟨q, 1, false⟩ (q, e) := ⟨hq, rfl, he, by simp⟩
      have hsplit : xs ++ (q, e) :: ys = (xs ++ [(q, e)]) ++ ys := by simp [List.append_assoc]
      rw [hsplit] at hcoord hsize hw hprim
      exact htake q hpq hqcut hq hqodd (xs ++ [(q, e)]) ys
        ⟨List.rel_append hx (.cons hfit .nil), ht, by simpa using hlen⟩ hcoord hsize hw hprim
    · exact hskip xs ((q, e) :: ys)
        ⟨hx, ⟨Nat.le_of_not_gt hqcut, hqlo, hq, hqodd, he, ht⟩, hlen⟩ hcoord hsize hw hprim

private theorem tailMinimum_pos_of_pos (p r : ℕ) (hp : 0 < p) : 0 < tailMinimum p r := by
  induction r generalizing p with
  | zero => simp [tailMinimum]
  | succ r ih =>
    rw [tailMinimum]
    exact Nat.mul_pos hp (ih _ (by omega))

/-- If the head of a nonempty tail is at least `stop`, then the slot minimum
multiplied by `stop` is a lower bound for the completed number. -/
theorem minimum_mul_head_le_of_matches {ss : List Slot} {xs ys : Coordinates} {stop r : ℕ}
    (hmatch : (⟨ss, stop, r + 1⟩ : Box).Matches xs ys) (hcoord : PrimeCoordinates (xs ++ ys)) :
    number (ss.map Slot.minimum) * stop ≤ number (xs ++ ys) := by
  obtain ⟨hfit, ht, hlen⟩ := hmatch
  have hslots : number (ss.map Slot.minimum) ≤ number xs :=
    Nat.le_of_dvd (number_pos (primeCoordinates_left hcoord).1) (minimum_dvd hfit)
  have htail := tailMinimum_le_number ht
  change ys.length = r + 1 at hlen
  rw [hlen, tailMinimum] at htail
  have hstop : stop ≤ number ys :=
    (Nat.le_mul_of_pos_right stop (tailMinimum_pos_of_pos (stop + 2) r (by omega))).trans htail
  rw [number_append]
  exact Nat.mul_le_mul hslots hstop

/-- A finite head range closes the box below `B` once the slot minimum
times the first unchecked head reaches `B`. Taking `r = 0` gives the
last-prime cutoff. -/
theorem closeBelow_of_headRange_size_stop {ss : List Slot} {B p stop r : ℕ}
    (hrange : HeadRangeClosed ss r p stop)
    (hsize : B ≤ number (ss.map Slot.minimum) * stop) :
    (⟨ss, p, r + 1⟩ : Box).ClosedBelow B := by
  apply closeBelow_jump_next (stop := stop)
  · intro xs ys hmatch hcoord hlt _ _
    exact hlt.not_ge (hsize.trans (minimum_mul_head_le_of_matches hmatch hcoord))
  · intro q hqlo hqhi hq hodd
    exact closedBelow_of_closed (hrange q hqlo hqhi hq hodd) B

end OddWeirdSubproblems
