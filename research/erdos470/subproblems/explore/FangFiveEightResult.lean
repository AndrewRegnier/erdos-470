import FangFiveEightSevenAfterFiveRaisedPart020
import FangFiveHigher

/-! The eight-prime root starting at 5, including the generated sector at 7. -/

namespace OddWeirdSubproblems

theorem fangFiveEightRoot_closed :
    (⟨[⟨5, 1, false⟩], 7, 7⟩ : Box).ClosedBelow (10 ^ 21) :=
  fangFiveEightRoot_closed_of_seven_after_fiveRaised fangFiveEightSevenAfterFiveRaised_closed

end OddWeirdSubproblems
