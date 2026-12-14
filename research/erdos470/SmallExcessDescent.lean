import Excess
import PrimitiveReduction

namespace OddWeird

/-- A nondeficient proper divisor of a weird number has cofactor strictly
smaller than the excess. -/
theorem cofactorLtExcessOfNotDeficient {n d e : ℕ} (hw : n.Weird)
    (he : (∑ x ∈ n.divisors, x) = 2 * n + e)
    (hd : d ∈ n.properDivisors) (hdef : ¬ d.Deficient) : n / d < e := by
  obtain ⟨hdvd, hlt⟩ := Nat.mem_properDivisors.mp hd
  let k := n / d
  have hnk : d * k = n := by
    simpa [k, Nat.mul_comm] using Nat.div_mul_cancel hdvd
  have hk : 1 < k := by
    by_contra! h
    have hmul := Nat.mul_le_mul_left d h
    rw [hnk, Nat.mul_one] at hmul
    omega
  rcases Nat.deficient_or_perfect_or_abundant (Nat.pos_of_mem_properDivisors hd).ne with
    h | ha | hp
  · exact (hdef h).elim
  · let scaled := d.divisors.image (· * k)
    have hsub : scaled ⊆ n.divisors := by
      intro x hx
      obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
      rw [← hnk]
      exact Nat.mem_divisors.mpr
        ⟨Nat.mul_dvd_mul_right (Nat.dvd_of_mem_divisors ha) k, hnk ▸ hw.1.pos.ne'⟩
    have h1 : 1 ∉ scaled := by
      intro h
      obtain ⟨a, ha, hak⟩ := Finset.mem_image.mp h
      have hmul := Nat.mul_le_mul_right k (Nat.pos_of_mem_divisors ha)
      rw [Nat.one_mul, hak] at hmul
      omega
    have hsum : (∑ x ∈ scaled, x) = (∑ x ∈ d.divisors, x) * k := by
      dsimp [scaled]
      rw [Finset.sum_image, Finset.sum_mul]
      intro a _ b _ hab
      exact mul_right_cancel₀ (by omega : k ≠ 0) hab
    have hbound := Finset.sum_le_sum_of_subset (f := fun x : ℕ => x)
      (Finset.insert_subset (Nat.one_mem_divisors.mpr hw.1.pos.ne') hsub)
    rw [Finset.sum_insert h1, hsum, he] at hbound
    have habundant := Nat.abundant_iff_sum_divisors.mp ha
    have hscaled := Nat.mul_le_mul_right k (show 2 * d + 1 ≤ ∑ x ∈ d.divisors, x by omega)
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc, hnk] at hscaled
    change k < e
    omega
  · exact (hw.2 (hnk ▸ scalePseudoperfect hp.pseudoperfect (by omega))).elim

/-- An odd weird number of excess at most three has only deficient proper
divisors. -/
theorem deficientDivisorsOfOddSmallExcess {n e : ℕ} (hw : n.Weird) (ho : Odd n)
    (he : (∑ x ∈ n.divisors, x) = 2 * n + e) (he3 : e ≤ 3) :
    ∀ d ∈ n.properDivisors, d.Deficient := by
  intro d hd
  by_contra hdef
  have hlt := cofactorLtExcessOfNotDeficient hw he hd hdef
  obtain ⟨hdvd, hdlt⟩ := Nat.mem_properDivisors.mp hd
  obtain ⟨b, hb⟩ := ho.of_dvd_nat (Nat.div_dvd_of_dvd hdvd)
  have hone : n / d = 1 := by omega
  have hprod := Nat.div_mul_cancel hdvd
  rw [hone, Nat.one_mul] at hprod
  omega

theorem deficientDivisorsOfOddExcessTwo {n : ℕ} (ho : Odd n)
    (he : (∑ x ∈ n.divisors, x) = 2 * n + 2) :
    ∀ d ∈ n.properDivisors, d.Deficient :=
  deficientDivisorsOfOddSmallExcess (oddWeirdOfExcessTwo ho he).1 ho he (by decide)

end OddWeird
