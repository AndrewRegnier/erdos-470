import Mathlib.Algebra.BigOperators.Associated
import Mathlib.Data.Nat.Prime.Basic

/-! Noncancellation at the largest active base of a repunit product. -/

namespace OddWeird

/-- The largest base separates the cross-products when it is prime and its
net exponent is positive. The smaller bases may be composite. -/
theorem repunitLeadingProduct_ne {p : ℕ} {s : Finset ℕ} {m u v : ℕ → ℕ}
    (hp : p.Prime) (hmem : p ∈ s) (hs : ∀ r ∈ s, 2 ≤ r ∧ r ≤ p)
    (hmp : 0 < m p) (hup : 0 < u p) (hvp : v p = 0) :
    (∏ r ∈ s, (r ^ (m r * u r) * (r - 1) ^ v r)) ≠
      (∏ r ∈ s, (r ^ (m r * v r) * (r - 1) ^ u r)) := by
  have hpPow : p ∣ p ^ (m p * u p) := dvd_pow_self p (Nat.mul_pos hmp hup).ne'
  have hleft : p ∣ ∏ r ∈ s, (r ^ (m r * u r) * (r - 1) ^ v r) :=
    (dvd_mul_of_dvd_left hpPow _).trans (Finset.dvd_prod_of_mem _ hmem)
  have hright : ¬ p ∣ ∏ r ∈ s, (r ^ (m r * v r) * (r - 1) ^ u r) := by
    apply hp.prime.not_dvd_finsetProd
    intro r hr
    obtain ⟨hrlo, hrhi⟩ := hs r hr
    apply hp.not_dvd_mul
    · by_cases hrp : r = p
      · subst r
        simpa only [hvp, mul_zero, pow_zero] using hp.not_dvd_one
      · intro hd
        have hlt := lt_of_le_of_ne hrhi hrp
        exact hlt.not_ge (Nat.le_of_dvd (by omega) (hp.dvd_of_dvd_pow hd))
    · intro hd
      have hle := Nat.le_of_dvd (show 0 < r - 1 by omega) (hp.dvd_of_dvd_pow hd)
      omega
  intro he
  exact hright (he ▸ hleft)

end OddWeird
