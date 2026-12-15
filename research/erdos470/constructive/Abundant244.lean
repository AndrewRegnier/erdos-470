import Square243
open Internal470 Primitive215
namespace Abundant244
variable {w q r i j : ℕ}

theorem margin (ord : q ≤ r) (pos : 1 < q)
    (left : 2*sig w*q < q^3) (right : 2*sig w*r < q^4) :
    sig w*(q^5+r^4) < q^4*r^3 := by
  have rp : 0<r := by omega
  have qp : 0<q := by omega
  have lo : 2*sig w*q < r^3 := left.trans_le (Nat.pow_le_pow_left ord 3)
  nlinarith only [Nat.mul_lt_mul_of_pos_right lo (pow_pos qp 4),
    Nat.mul_lt_mul_of_pos_right right (pow_pos rp 3)]

theorem abundant (pq : q.Prime) (pr : r.Prime) (fq : ¬q ∣ w) (fr : ¬r ∣ w*q^4)
    (ord : q ≤ r) (left : 2*sig w*q < q^3) (right : 2*sig w*r < q^4)
    (sat : 2*w*(q-1)*(r-1) < sig w*q*r) :
    2*(w*q^4*r^3) < sig (w*q^4*r^3) := by
  have m := margin ord pq.one_lt left right
  have s := Nat.mul_le_mul_right (q^4*r^3) (show 2*w*(q-1)*(r-1)+1 ≤ sig w*q*r from sat)
  have eq : sig (w*q^4*r^3)*(q-1)*(r-1)+sig w*(q^5+r^4)
      = sig w*q*r*(q^4*r^3)+sig w := by
    rw [sigPow pr fr,sigPow pq fq]
    simp only [Finset.sum_range_succ,Finset.sum_range_zero,pow_zero]
    generalize hq : q-1 = a
    generalize hr : r-1 = b
    have eq1 : q=a+1 := by have := pq.one_lt; omega
    have eq2 : r=b+1 := by have := pr.one_lt; omega
    rw [eq1,eq2]
    ring
  apply Nat.lt_of_mul_lt_mul_right (a:=(q-1)*(r-1))
  nlinarith only [s,m,eq,Nat.zero_le (sig w)]

theorem oneTwo (pq : q.Prime) (pr : r.Prime) (fq : ¬q ∣ w) (fr : ¬r ∣ w*q^4)
    (ord : q ≤ r) (left : 2*sig w*q < q^3) (right : 2*sig w*r < q^4)
    (sat : 2*w*(q-1)*(r-1) < sig w*q*r) (wp : 0<w)
    (ip : 0 < i) (jp : 0 < j) (ie : Even i) (je : Even j)
    (prim : Primitive (w*q^i*r^j)) : i=2 ∨ j=2 := by
  by_contra! bad
  have ei := Nat.even_iff.mp ie
  have ej := Nat.even_iff.mp je
  have il : 4 ≤ i := by omega
  have jl : 3 < j := by omega
  have dv : w*q^4*r^3 ∣ w*q^i*r^j :=
    Nat.mul_dvd_mul (Nat.mul_dvd_mul_left _ (pow_dvd_pow _ il)) (pow_dvd_pow _ jl.le)
  have lt : w*q^4*r^3 < w*q^i*r^j :=
    lt_of_le_of_lt (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right pq.pos il)))
      (Nat.mul_lt_mul_of_pos_left (pow_lt_pow_right₀ pr.one_lt jl)
        (Nat.mul_pos wp (pow_pos pq.pos _)))
  exact (prim _ dv lt).not_gt (abundant pq pr fq fr ord left right sat)
end Abundant244
