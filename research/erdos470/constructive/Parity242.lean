import Tail239
import Core241
open Internal470 Primitive215
namespace Parity242
variable {L F l z m u b : ℕ}

theorem noClass (ol : Odd L) (ofac : F=4^b*u) (ou : Odd u) (odd : Odd l) :
    2*L*F ≠ l*m^2 := by
  rw [ofac]
  clear ofac
  induction b generalizing m with
  | zero =>
    simp only [pow_zero,one_mul]
    intro h
    have h₁ := Nat.odd_iff.mp (ol.mul ou)
    by_cases hm : Odd m
    · have := Nat.odd_iff.mp (odd.mul (hm.pow (n:=2)))
      rw [mul_assoc] at h
      omega
    obtain ⟨t,ht⟩ := Nat.not_odd_iff_even.mp hm
    rw [ht,show l*(t+t)^2=4*(l*t^2) by ring, mul_assoc] at h
    omega
  | succ i ih =>
    intro h
    by_cases hm : Odd m
    · have := Nat.odd_iff.mp (odd.mul (hm.pow (n:=2)))
      rw [mul_assoc] at h
      omega
    obtain ⟨t,ht⟩ := Nat.not_odd_iff_even.mp hm
    rw [ht,pow_succ,show l*(t+t)^2=4*(l*t^2) by ring,
      show 2*L*(4^i*4*u)=4*(2*L*(4^i*u)) by ring] at h
    exact ih (m:=t) (by omega)

theorem oddSigma (oz : Odd z) : Odd (sig (z^2)) := by
  induction z using Nat.strong_induction_on with
  | h z ih =>
    by_cases one : z=1
    · simp [one,sig]
    have pr := Nat.minFac_prime one
    have dv := Nat.minFac_dvd z
    obtain ⟨c,i,fr,eq⟩ := splitPower (show 0<z by
      have := Nat.odd_iff.mp oz
      omega) pr
    have ip : 0 < i := by
      by_contra! bad
      rw [show i=0 by omega,pow_zero,mul_one] at eq
      exact fr (eq ▸ dv : z.minFac ∣ c)
    have cp : 0 < c := by
      by_contra! bad
      have := Nat.odd_iff.mp oz
      rw [show c=0 by omega,zero_mul] at eq
      omega
    have lt : c < z := (lt_mul_of_one_lt_right cp (one_lt_pow₀ pr.one_lt ip.ne')).trans_eq eq.symm
    have oddc := oz.of_dvd_nat (show c ∣ z from ⟨_,eq⟩)
    have e : z^2=c^2*z.minFac^(i*2) := (congrArg (· ^ 2) eq).trans (by rw [mul_pow,pow_mul])
    have op := oz.of_dvd_nat dv
    have par : ∀ j, (∑ k ∈ Finset.range j, z.minFac^k)%2=j%2 := by
      intro j
      induction j with
      | zero => simp
      | succ j h =>
        rw [Finset.sum_range_succ]
        have := Nat.odd_iff.mp (op.pow (n:=j))
        omega
    rw [e,sigPow pr (fun h => fr (pr.dvd_of_dvd_pow h)), Nat.odd_mul]
    exact ⟨ih c lt oddc,Nat.odd_iff.mpr (by rw [par];omega)⟩

theorem square (oz : Odd z) (eq : sig (z^2)=2*z^2+F) (odd : Odd l) :
    Odd F ∧ 2*F ≠ l*m^2 := by
  have h := Nat.odd_iff.mp (oddSigma oz)
  have o := Nat.odd_iff.mpr (show F%2=1 by rw [eq] at h; omega)
  have hh := noClass (m:=m) (b:=0) (L:=1) (F:=F) (by decide) (by simp) o odd
  exact ⟨o, by simpa using hh⟩

theorem linear {p C N v e : ℕ} {E : ℤ} (pr : p.Prime) (fr : ¬p ∣ C)
    (split : N=C*p^e) (sq : N=L*z^2) (eq : E=(sig N : ℤ)-2*N)
    (oe : Odd e) (bad : ¬IsSquare (-2*(L : ZMod v)*(E : ZMod v))) :
    ¬v ∣ p+1 := by
  have h := Nat.odd_iff.mp oe
  have ex := Core241.exclude pr fr split sq eq (show 2 ∣ e+1 by omega) bad
  simpa [Finset.sum_range_succ,add_comm] using ex
end Parity242
