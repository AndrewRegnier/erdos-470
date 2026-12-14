import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H3_R1

/-! Separate the two anchor divisors, then split on the exponent at three and on five. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H3_R1_H1_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 6 → (315 ∣ n ∨ 1155 ∣ n) → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 6 → n.factorization 3 = 1 → ¬ 5 ∣ n → n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 6 → n.factorization 3 = 1 → 5 ∣ n →
    ¬ 1155 ∣ n → n.Pseudoperfect

def H4 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 6 → n.factorization 3 ≠ 1 →
    ¬ 315 ∣ n → ¬ 1155 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H3_R1.H1 := by
  intro hanchor hnoFive hwithFive hraised n hn ho ha hp h3 hc
  by_cases h315 : 315 ∣ n
  · exact hanchor n hn ho ha hp h3 hc (.inl h315)
  by_cases h1155 : 1155 ∣ n
  · exact hanchor n hn ho ha hp h3 hc (.inr h1155)
  by_cases hone : n.factorization 3 = 1
  · by_cases h5 : 5 ∣ n
    · exact hwithFive n hn ho ha hp h3 hc hone h5 h1155
    · exact hnoFive n hn ho ha hp h3 hc hone h5
  · exact hraised n hn ho ha hp h3 hc hone h315 h1155

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H3_R1_H1_R1
