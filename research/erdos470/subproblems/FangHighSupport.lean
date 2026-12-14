import BoundedSearch

/-! The largest supports permitted by the size cutoff close through
minimum size, abundancy, and primitive-divisor pruning alone. -/

namespace OddWeirdSubproblems

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem fangThreeFifteenRoot_closed :
    (⟨[⟨3, 1, false⟩], 5, 14⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply replayBelow_closes (witness := fun _ => []) (fuel := 150)
  · decide
  · exact ⟨2, rfl⟩
  · decide +kernel

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem fangThreeSixteenRoot_closed :
    (⟨[⟨3, 1, false⟩], 5, 15⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply replayBelow_closes (witness := fun _ => []) (fuel := 150)
  · decide
  · exact ⟨2, rfl⟩
  · decide +kernel

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem fangFiveFifteenRoot_closed :
    (⟨[⟨5, 1, false⟩], 7, 14⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply replayBelow_closes (witness := fun _ => []) (fuel := 150)
  · decide
  · exact ⟨3, rfl⟩
  · decide +kernel

end OddWeirdSubproblems
