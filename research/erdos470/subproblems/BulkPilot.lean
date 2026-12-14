import WideReplay

namespace OddWeirdSubproblems

private def sampleCore : List Slot :=
  [⟨3, 7, false⟩, ⟨5, 6, false⟩, ⟨17, 2, false⟩, ⟨233, 1, false⟩]

set_option maxRecDepth 24000 in
set_option maxHeartbeats 0 in
/-- Verify the large last-prime sweep over the core identified by the independent trace. -/
theorem broadLastPrimeSweep :
    HeadRangeClosed sampleCore 0 235 (nextThreshold ⟨sampleCore, 235, 1⟩) := by
  apply closeSweepOk_sound (fallback := fun _ => []) (fuel := 5000)
  decide +kernel

set_option maxRecDepth 8000 in
set_option maxHeartbeats 0 in
theorem nineDivisible_throughThreeRoots (r : ℕ) (h : r ≤ 2) :
    (⟨[⟨3, 2, false⟩], 5, r⟩ : Box).Closed := by
  have root {k : ℕ} (hk : wideReplay (fun n => if n = 342225 then
      [5, 9, 15, 25, 27, 39, 45, 65, 75, 81, 117, 135, 169, 195, 225, 351, 405] else [])
      (fun _ => false) 500
      ⟨[⟨3, 2, false⟩], 5, k⟩ = true) :
      (⟨[⟨3, 2, false⟩], 5, k⟩ : Box).Closed :=
    wideReplay_closes (by simp) (show 1 < 5 by decide) ⟨2, rfl⟩ hk
  obtain rfl | rfl | rfl : r = 0 ∨ r = 1 ∨ r = 2 := by omega
  all_goals exact root (by decide +kernel)

end OddWeirdSubproblems
