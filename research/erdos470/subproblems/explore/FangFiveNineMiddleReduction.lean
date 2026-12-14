import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H2_R1_H2_R1

/-! Split the middle valuations at five by divisibility by eleven and thirteen. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H2_R1_H2_R1_H3_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 9 → 2 ≤ n.factorization 5 →
    n.factorization 5 < 8 → 7 ∣ n → ¬ 11 ∣ n → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 9 → 2 ≤ n.factorization 5 →
    n.factorization 5 < 8 → 7 ∣ n → 11 ∣ n → ¬ 13 ∣ n → n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 9 → 2 ≤ n.factorization 5 →
    n.factorization 5 < 8 → 7 ∣ n → 11 ∣ n → 13 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → H3 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H2_R1_H2_R1.H3 := by
  intro h1 h2 h3 n hn ho ha hp h3nd hc hlo hhi d7
  by_cases d11 : 11 ∣ n
  · by_cases d13 : 13 ∣ n
    · exact h3 n hn ho ha hp h3nd hc hlo hhi d7 d11 d13
    · exact h2 n hn ho ha hp h3nd hc hlo hhi d7 d11 d13
  · exact h1 n hn ho ha hp h3nd hc hlo hhi d7 d11

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H2_R1_H2_R1_H3_R1
