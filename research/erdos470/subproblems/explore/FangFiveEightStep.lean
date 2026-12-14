import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1
import FangFiveEightResult
import FangIntegration

open OddWeirdSubproblems

theorem OMA.solution : OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1.H1 := by
  intro n hn ho ha hproper h3 hc
  by_contra hnot
  exact noPrimitiveWeird10Pow21_coprimeThree_of_root fangFiveEightRoot_closed
    hn ho h3 hc hproper ⟨ha, hnot⟩
