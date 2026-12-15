import Prime231
open Finset Internal470 Target214
namespace Cut232
variable {N M u z d k B E : ℕ} {A : Finset ℕ}

theorem margin (mp : 0<M) (ud : u<d) (dd : d ∣ M)
    (cap : d≤u^2) (large : u^5≤M) (small : sig M<2*M+u^3) :
    (∑ x ∈ M.properDivisors.erase (M/d),x) + 1 ≤ M := by
  have dp : 0<d := by omega
  have up : 0<u := by by_contra! h; simp [show u=0 by omega] at cap; omega
  have dv : M/d ∈ M.properDivisors := Nat.mem_properDivisors.mpr
    ⟨Nat.div_dvd_of_dvd dd,Nat.div_lt_self mp (by omega)⟩
  have mul : u^3*d≤M := (Nat.mul_le_mul_left _ cap).trans (by rwa [← pow_add])
  have high := (Nat.le_div_iff_mul_le dp).mpr mul
  have a := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=M)
  have b := add_sum_erase M.properDivisors (fun x : ℕ => x) dv
  unfold sig at small
  omega

theorem payment (np : 0<N) (prod : N=M*k) (cut : N=z*u) (ud : u<d)
    (pre : ∀ t, t ∣ N → t≤u → t ∣ M)
    (pay : (∑ x ∈ M.properDivisors.erase (M/d),x) + 1 ≤ M)
    (low : B≤k) (tot : sig N=2*N+E)
    (earlier : ∀ t ∈ N.properDivisors, t<z → t ∈ A) :
    E+B ≤ ∑ x ∈ A,x := by
  have kp : 0<k := Nat.pos_of_mul_pos_left (show 0<M*k by omega)
  have zp : 0<z := Nat.pos_of_mul_pos_right (show 0<z*u by omega)
  let T := M.properDivisors.erase (M/d)
  have sub : N.properDivisors \ A ⊆ T.image (· * k) := by
    intro t ht
    obtain ⟨h,na⟩ := mem_sdiff.mp ht
    obtain ⟨dv,lt⟩ := Nat.mem_properDivisors.mp h
    have tp := Nat.pos_of_dvd_of_pos dv np
    have le : z≤t := le_of_not_gt (fun g => na (earlier t h g))
    obtain ⟨r,eq⟩ := dv
    have rp := Nat.pos_of_mul_pos_left (show 0<t*r by omega)
    have ru : r≤u := Nat.le_of_mul_le_mul_left (by
      rw [← eq,cut]; exact Nat.mul_le_mul_right _ le) tp
    obtain ⟨s,ms⟩ := pre r (by rw [eq]; exact dvd_mul_left _ _) ru
    have tk : s*k=t := by
      apply Nat.eq_of_mul_eq_mul_left rp
      calc
        _ = M*k := by rw [ms,mul_assoc]
        _ = r*t := by rw [← prod,eq,mul_comm]
    have sp := Nat.pos_of_mul_pos_right (show 0<s*k by omega)
    have less : s<M := Nat.lt_of_mul_lt_mul_right (by rw [tk,← prod];exact lt)
    have ne : s ≠ M/d := by
      intro e
      have b := Nat.div_mul_le_self M d
      rw [← e,ms,mul_comm r] at b
      exact (Nat.mul_lt_mul_of_pos_left (ru.trans_lt ud) sp).not_ge b
    exact mem_image.mpr ⟨s,mem_erase.mpr ⟨ne,Nat.mem_properDivisors.mpr
      ⟨by rw [ms];exact dvd_mul_left _ _,less⟩⟩,tk⟩
  have upper := sum_le_sum_of_subset (f:=fun x : ℕ => x) sub
  rw [sum_image (fun _ _ _ _ h => mul_right_cancel₀ kp.ne' h),← Finset.sum_mul] at upper
  have bound := Nat.mul_le_mul_right k pay
  rw [add_mul,one_mul,← prod] at bound
  have split := sum_sdiff (f:=fun x : ℕ => x) (inter_subset_left (s₁:=N.properDivisors) (s₂:=A))
  have eq : N.properDivisors \ (N.properDivisors ∩ A) = N.properDivisors \ A := by
    ext; simp
  rw [eq] at split
  have h := sum_le_sum_of_subset (f:=fun x : ℕ => x)
    (show N.properDivisors ∩ A ⊆ A from inter_subset_right)
  have t := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=N)
  unfold sig at tot
  unfold T at upper
  omega

theorem exclude (np : 0<N) (prod : N=M*k) (cut : N=z*u) (ud : u<d)
    (dd : d ∣ M) (cap : d≤u^2) (large : u^5≤M) (small : sig M<2*M+u^3)
    (pre : ∀ t, t ∣ N → t≤u → t ∣ M)
    (low : B≤k) (tot : sig N=2*N+E) (be : B≤E)
    (earlier : ∀ t ∈ N.properDivisors, t<z → t ∈ A)
    (sub : A ⊆ N.properDivisors) (cov : ReadyAt A B) : ¬N.Weird := by
  have mp := Nat.pos_of_mul_pos_right (show 0<M*k by omega)
  have pay := margin mp ud dd cap large small
  have high := payment np prod cut ud pre pay low tot earlier
  have eq := Nat.sum_divisors_eq_sum_properDivisors_add_self (n:=N)
  unfold sig at tot
  exact finish np (by omega) be sub cov high
end Cut232
