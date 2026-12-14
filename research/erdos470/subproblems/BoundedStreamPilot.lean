import BoundedPilot
import BoundedStream

/-! End-to-end replay at the pilot cutoff with explicit bounds on every swept range. -/

namespace OddWeirdSubproblems

private def pilotPoint : PointReplay :=
  PointReplay.ofDivisors fun b data => some (witness10000 (number b.minimum), data)

private def pilotSweep : SweepVerifier where
  run b first stop data :=
    if closeSweepOk witness10000 b.slots 512 first stop then some (stop, data) else none
  sound := by
    intro b first stop data next tail h
    change (if closeSweepOk witness10000 b.slots 512 first stop then some (stop, data) else none) = some (next, tail) at h
    split at h
    · have hn := congrArg Prod.fst (Option.some.inj h)
      change stop = next at hn
      subst next
      exact closeSweepOk_sound ‹_›
    · contradiction

private def pilotSweepCounts (r : ℕ) : List ℕ :=
  if r = 4 then [1, 1, 1, 1] else []

set_option maxRecDepth 5000 in
set_option maxHeartbeats 0 in
theorem noOddWeirdBelow10000_by_boundedStream : ∀ n < 10000, Odd n → ¬ n.Weird := by
  intro n hn ho hw
  obtain ⟨d, hd, hdw, hproper⟩ := primitiveWeirdDivisor hw
  apply noPrimitiveWeirdBelow_of_roots (k := 5) (by decide +kernel) _
    ((Nat.le_of_dvd hw.1.pos hd).trans_lt hn) (ho.of_dvd_nat hd) hdw hproper
  intro r hr
  have hroot (j : ℕ) (h : boundedStream 10000 pilotPoint pilotSweep .none (fun _ => false)
      110 ⟨[], 3, j⟩ (pilotSweepCounts j) = some []) :
      (⟨[], 3, j⟩ : Box).ClosedBelow 10000 :=
    boundedStream_closes (by simp) (show 1 < (3 : ℕ) by decide) ⟨1, rfl⟩ h
  interval_cases r <;> exact hroot _ (by decide +kernel)

end OddWeirdSubproblems
