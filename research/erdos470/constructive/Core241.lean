import Cyclo223
import Mathlib.Data.ZMod.Basic
open Internal470
namespace Core241
variable {N L z p C e l v : ℕ} {F : ℤ}

theorem square (sq : N=L*z^2) (eq : F=(sig N : ℤ)-2*N)
    (dv : v ∣ sig N) : IsSquare (-2*(L : ZMod v)*(F : ZMod v)) := by
  have h : (sig N : ZMod v)=0 := (CharP.cast_eq_zero_iff _ v _).mpr dv
  refine ⟨2*(L : ZMod v)*z, ?_⟩
  rw [eq]
  push_cast
  rw [h,sq]
  push_cast
  ring

theorem nonzero (sq : N=L*z^2) (eq : F=(sig N : ℤ)-2*N)
    (dv : v ∣ sig N) (unit : ¬(v : ℤ) ∣ 2*L*F) :
    IsSquare (-2*(L : ZMod v)*(F : ZMod v)) ∧ -2*(L : ZMod v)*(F : ZMod v) ≠ 0 := by
  refine ⟨square sq eq dv, ?_⟩
  have h := mt (ZMod.intCast_zmod_eq_zero_iff_dvd (2*L*F) v).mp unit
  push_cast at h
  rwa [neg_mul,neg_mul,neg_ne_zero]

theorem exclude (pr : p.Prime) (fr : ¬p ∣ C) (split : N=C*p^e)
    (sq : N=L*z^2) (eq : F=(sig N : ℤ)-2*N) (dl : l ∣ e+1)
    (bad : ¬IsSquare (-2*(L : ZMod v)*(F : ZMod v))) :
    ¬v ∣ ∑ i ∈ Finset.range l, p^i := by
  intro dv
  apply bad
  apply square sq eq
  rw [split,sigPow pr fr]
  exact dvd_mul_of_dvd_right (dv.trans (Cyclo223.block dl)) _
end Core241
