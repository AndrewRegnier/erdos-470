import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1_H3_R1

/-! Split the two lowest valuations at five when seventeen and nineteen divide. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1_H3_R1_H4_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    17 ∣ n → 19 ∣ n → n.factorization 5 ≤ 1 → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    17 ∣ n → 19 ∣ n → n.factorization 5 = 2 → n.Pseudoperfect

theorem main : H1 → H2 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1_H3_R1.H4 := by
  intro h1 h2 n hn ho ha hp h3 hc h7 h11 h13 hlo h17 h19
  by_cases hone : n.factorization 5 ≤ 1
  · exact h1 n hn ho ha hp h3 hc h7 h11 h13 h17 h19 hone
  · exact h2 n hn ho ha hp h3 hc h7 h11 h13 h17 h19 (by omega)

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1_H3_R1_H4_R1
