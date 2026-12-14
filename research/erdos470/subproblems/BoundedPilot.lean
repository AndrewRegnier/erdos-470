import BoundedSearch
import PrimitiveDivisor
import Mathlib.Tactic.IntervalCases

namespace OddWeirdSubproblems

def witness10000 : ℕ → List ℕ
  | 945 => [1, 5, 9, 15]
  | 1575 => [1, 3, 9, 15, 21, 25]
  | 2205 => [5, 7, 9, 15]
  | 3465 => [1, 9, 15, 21, 33, 35, 45, 55, 63, 77, 99, 105]
  | 4095 => [21, 39, 45, 63, 65, 91, 105, 117]
  | 5355 => [1, 3, 15, 35, 45, 51, 63, 85, 105, 119]
  | 5775 => [7, 11, 15, 21, 25, 33, 35, 55, 75, 77]
  | 5985 => [3, 9, 45, 57, 63, 95, 105, 133]
  | 6435 => [1, 3, 11, 15, 39, 45, 55, 65]
  | 6825 => [3, 21, 35, 39, 65, 75]
  | 7245 => [1, 9, 21, 23, 35, 45, 63, 69, 105, 115]
  | 7425 => [1, 3, 11, 15]
  | 8085 => [1, 3, 5, 21, 35, 49, 55, 77]
  | 8415 => [1, 3, 5, 9]
  | 8925 => [1, 5]
  | 9135 => [5, 45, 63, 87, 105, 145]
  | 9555 => [1, 5, 15, 21]
  | 9765 => [1, 21, 63, 93, 105, 155]
  | _ => []

private theorem pilot_root {r : ℕ} (h : replayBelow 10000 witness10000 100
    ⟨[], 3, r⟩ = true) : (⟨[], 3, r⟩ : Box).ClosedBelow 10000 :=
  replayBelow_closes (show 1 < 3 by decide) ⟨1, rfl⟩ h

set_option maxRecDepth 3000 in
set_option maxHeartbeats 1000000 in
theorem noOddWeirdBelow10000 : ∀ n < 10000, Odd n → ¬ n.Weird := by
  intro n hn ho hw
  obtain ⟨d, hd, hdw, hproper⟩ := primitiveWeirdDivisor hw
  apply noPrimitiveWeirdBelow_of_roots (k := 5) (by decide +kernel) _
    ((Nat.le_of_dvd hw.1.pos hd).trans_lt hn) (ho.of_dvd_nat hd) hdw hproper
  intro r hr
  interval_cases r <;> exact pilot_root (by decide +kernel)

end OddWeirdSubproblems
