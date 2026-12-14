import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H4_R1

/-! Divide support thirteen by the presence of five and seven and by the power of three. -/

namespace OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H4_R1_H4_R1

def H1 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 13 → ¬ 5 ∣ n → n.Pseudoperfect

def H2 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 13 → 105 ∣ n → n.Pseudoperfect

def H3 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 13 → 45 ∣ n → ¬ 7 ∣ n → n.Pseudoperfect

def H4 : Prop :=
  ∀ n < 10 ^ 21, Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) →
    3 ∣ n → n.primeFactors.card = 13 → 5 ∣ n → ¬ 7 ∣ n → ¬ 9 ∣ n → n.Pseudoperfect

theorem main : H1 → H2 → H3 → H4 →
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H4_R1.H4 := by
  intro hnoFive h105 h45 honce n hn ho ha hp h3 hc
  by_cases h5 : 5 ∣ n
  · by_cases h7 : 7 ∣ n
    · have h15 : 15 ∣ n := (by decide : Nat.Coprime 3 5).mul_dvd_of_dvd_of_dvd h3 h5
      exact h105 n hn ho ha hp h3 hc
        ((by decide : Nat.Coprime 15 7).mul_dvd_of_dvd_of_dvd h15 h7)
    · by_cases h9 : 9 ∣ n
      · exact h45 n hn ho ha hp h3 hc
          ((by decide : Nat.Coprime 9 5).mul_dvd_of_dvd_of_dvd h9 h5) h7
      · exact honce n hn ho ha hp h3 hc h5 h7 h9
  · exact hnoFive n hn ho ha hp h3 hc h5

end OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H4_R1_H4_R1
