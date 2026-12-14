import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1

/-! Separate low valuations at five by the presence of seventeen and nineteen. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1_H3_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 ≤ 2 → ¬ 17 ∣ n → ¬ 19 ∣ n → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 ≤ 2 → ¬ 17 ∣ n → 19 ∣ n → n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 ≤ 2 → 17 ∣ n → ¬ 19 ∣ n → n.Pseudoperfect

def H4 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    ¬ 3 ∣ n → n.primeFactors.card = 11 → 7 ∣ n → 11 ∣ n → 13 ∣ n →
    n.factorization 5 ≤ 2 → 17 ∣ n → 19 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1.H3 := by
  intro h1 h2 h3 h4 n hn ho ha hp h3nd hc _ h7 h11 h13 hval
  by_cases d17 : 17 ∣ n
  · by_cases d19 : 19 ∣ n
    · exact h4 n hn ho ha hp h3nd hc h7 h11 h13 hval d17 d19
    · exact h3 n hn ho ha hp h3nd hc h7 h11 h13 hval d17 d19
  · by_cases d19 : 19 ∣ n
    · exact h2 n hn ho ha hp h3nd hc h7 h11 h13 hval d17 d19
    · exact h1 n hn ho ha hp h3nd hc h7 h11 h13 hval d17 d19

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H3_R1_H3_R1_H3_R1_H4_R1_H3_R1
