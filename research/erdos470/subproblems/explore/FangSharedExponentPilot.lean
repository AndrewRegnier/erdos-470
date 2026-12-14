import FangSharedExponentReplay

namespace OddWeirdSubproblems

/-- A real support-eleven branch with 84 original replay states. -/
theorem fangSharedExponentPilot_closed :
    (⟨[⟨5, 1, false⟩], 9, 10⟩ : Box).ClosedBelow (10 ^ 21) :=
  checkSharedExponentBlock_closes (jointExponentPruning (10 ^ 21)) .nil
    1 4 0x840200 (by decide) ⟨4, rfl⟩ (by decide +kernel)

#print axioms fangSharedExponentPilot_closed

end OddWeirdSubproblems
