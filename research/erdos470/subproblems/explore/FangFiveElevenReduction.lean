import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1

/-! Separate support eleven by the exponent at five and the presence of seven. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ≤ n.factorization 5 → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → ¬ 7 ∣ n → n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → n.factorization 5 < 7 → 7 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → H3 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1.H3 := by
  intro hhigh hwithout hwith n hn ho ha hp h3 hc
  by_cases he : 7 ≤ n.factorization 5
  · exact hhigh n hn ho ha hp h3 hc he
  by_cases h7 : 7 ∣ n
  · exact hwith n hn ho ha hp h3 hc (Nat.lt_of_not_ge he) h7
  · exact hwithout n hn ho ha hp h3 hc h7

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1
