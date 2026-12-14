import Mathlib.Tactic.IntervalCases
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination

namespace OddWeird

private abbrev ds (n : ℕ) : ℕ := ∑ d ∈ n.divisors, d

/-- An odd integer with odd divisor sum is a square. -/
theorem isSquareOfOddDivisorSum {m : ℕ} (hm : Odd m) (hs : Odd (∑ d ∈ m.divisors, d)) : IsSquare m := by
  revert hm hs
  induction m using Nat.recOnPrimeCoprime with
  | zero => simp
  | prime_pow p a hp =>
    intro ho h
    by_cases ha : a = 0
    · simp [ha]
    have hpo : Odd p := ho.of_dvd_nat (dvd_pow_self _ ha)
    have hp1 : (p : ZMod 2) = 1 := by
      obtain ⟨k,hk⟩ := hpo
      rw [hk]; push_cast; rw [show (2 : ZMod 2) = 0 by decide]; simp
    obtain ⟨k,hk⟩ := h
    change (∑ d ∈ (p^a).divisors, d) = _ at hk
    rw [Nat.sum_divisors_prime_pow hp] at hk
    have hz := congrArg (fun n : ℕ => (n : ZMod 2)) hk
    push_cast at hz
    simp [hp1] at hz
    have hd : 2 ∣ a := (ZMod.natCast_eq_zero_iff a 2).mp (by simpa [show (2 : ZMod 2) = 0 by decide] using hz)
    obtain ⟨t,ht⟩ := hd
    exact ⟨p^t, by rw [ht, two_mul, pow_add]⟩
  | coprime a b ha hb hc ih1 ih2 =>
    intro hm hs
    change Odd (∑ d ∈ (a*b).divisors, d) at hs
    rw [hc.sum_divisors_mul] at hs
    obtain ⟨hs₁,hs₂⟩ := Nat.odd_mul.mp hs
    obtain ⟨hm₁,hm₂⟩ := Nat.odd_mul.mp hm
    exact (ih1 hm₁ hs₁).mul (ih2 hm₂ hs₂)

/-- Dividing both successors by their gcd reduces the divisibility
condition to a coprime product dividing two. -/
private lemma twiceSuccessor {A B x : ℕ} (hA : 0 < A) (hab : A < B)
    (hx : x+A+B=A*B) (hd : A*B ∣ 2*x^2) : B = 2*A := by
  let g := A.gcd B
  have hg : 0 < g := Nat.gcd_pos_of_pos_left B hA
  let a := A/g
  let b := B/g
  have h₁ : g*a=A := Nat.mul_div_cancel' (Nat.gcd_dvd_left A B)
  have h₂ : g*b=B := Nat.mul_div_cancel' (Nat.gcd_dvd_right A B)
  have hc : a.Coprime b := Nat.coprime_div_gcd_div_gcd hg
  have hpos : 0 < a := by
    by_contra! hn
    have ha0 : a=0 := Nat.eq_zero_of_le_zero hn
    rw [ha0,Nat.mul_zero] at h₁
    omega
  have hlt : a < b := by
    rw [←h₁,←h₂] at hab
    exact (Nat.mul_lt_mul_left hg).mp hab
  have hgx : g ∣ x := by
    use (g*a*b-(a+b))
    have hz : g*(a+b) ≤ g*(g*a*b) := by nlinarith [h₁,h₂,hx]
    have hz' : a+b ≤ g*a*b := Nat.le_of_mul_le_mul_left hz hg
    rw [Nat.mul_sub]
    rw [←h₁,←h₂] at hx
    apply Nat.eq_sub_of_add_eq
    nlinarith only [hx]
  obtain ⟨z,hz⟩ := hgx
  have hk : z+a+b=g*a*b := by
    apply Nat.eq_of_mul_eq_mul_left hg
    calc
      g*(z+a+b) = x+A+B := by rw [hz,←h₁,←h₂]; ring
      _ = g*(g*a*b) := by rw [hx,←h₁,←h₂]; ring
  have hdz : a*b ∣ 2*z^2 := by
    obtain ⟨w,hw⟩ := hd
    use w
    apply Nat.eq_of_mul_eq_mul_left (Nat.mul_pos hg hg)
    rw [hz,←h₁,←h₂] at hw
    simpa only [sq, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using hw
  have hcp : (a*b).Coprime z := by
    apply Nat.Coprime.mul_left
    · apply Nat.coprime_of_dvd
      intro p hp hpa hpz
      have hm : p ∣ g*a*b := dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hpa g) b
      rw [←hk] at hm
      have hpb := (Nat.dvd_add_right (dvd_add hpz hpa)).1 hm
      exact hp.not_dvd_one (hc ▸ Nat.dvd_gcd hpa hpb)
    · apply Nat.coprime_of_dvd
      intro p hp hpb hpz
      have hm : p ∣ g*a*b := dvd_mul_of_dvd_right hpb _
      rw [←hk,add_right_comm] at hm
      have hpa := (Nat.dvd_add_right (dvd_add hpz hpb)).1 hm
      exact hp.not_dvd_one (hc ▸ Nat.dvd_gcd hpa hpb)
  have hbound := Nat.le_of_dvd (by decide : 0 < 2) ((hcp.pow_right 2).dvd_of_dvd_mul_right hdz)
  have ha1 : a = 1 := by nlinarith
  have hb2 : b = 2 := by nlinarith
  rw [←h₁,←h₂,ha1,hb2]; ring

private lemma dsPrime {p : ℕ} (hp : p.Prime) : ds p = p+1 := by
  unfold ds
  rw [hp.divisors]
  simp [hp.ne_one.symm,Nat.add_comm]

private lemma neighbors {n y : ℕ} (ho : Odd n) (hy : n+1=y^2) :
    Even y ∧ 0<y ∧ y-1+1=y ∧ n=(y-1)*(y+1) ∧ (y-1).Coprime (y+1) := by
  have heven : Even y := by
    rcases Nat.even_or_odd y with h | h
    · exact h
    · obtain ⟨i,hi⟩ := ho
      obtain ⟨j,hj⟩ := h.pow (n := 2)
      omega
  have hy0 : 0 < y := by
    by_contra! hz
    rw [Nat.eq_zero_of_le_zero hz] at hy
    simp at hy
  have hm : y-1+1=y := by omega
  have hn : n=(y-1)*(y+1) := by nlinarith [congrArg (·*(y+1)) hm]
  have hc : (y-1).Coprime (y+1) := by
    apply Nat.coprime_of_dvd
    intro r hr ha hb
    have h := Nat.dvd_sub hb ha
    rw [show y+1-(y-1)=2 by omega] at h
    have := Nat.le_of_dvd (by decide : 0<2) h
    have := hr.two_le
    obtain ⟨j,hj⟩ := heven
    have : r=2 := by omega
    subst r
    omega
  exact ⟨heven,hy0,hm,hn,hc⟩

/-- An odd integer of excess two cannot have square successor y² with
the upper neighbor y+1 the product of two distinct primes. -/
theorem noSquareSuccessorUpperSemiprime {n y p q : ℕ} (ho : Odd n)
    (hy : n+1=y^2) (hp : p.Prime) (hq : q.Prime) (hlt : p<q)
    (hupper : y+1=p*q) :
    (∑ d ∈ n.divisors, d) ≠ 2*n+2 := by
  intro he
  obtain ⟨heven,hy0,hm,hn,hc⟩ := neighbors ho hy
  have hcop := (Nat.coprime_primes hp hq).2 hlt.ne
  change ds n = _ at he
  have eq : ds (y-1)*((p+1)*(q+1))=2*y^2 := by
    calc
      _ = ds (y-1)*ds (y+1) := by
        rw [hupper, show ds (p*q) = ds p*ds q from hcop.sum_divisors_mul, dsPrime hp, dsPrime hq]
      _ = ds n := by rw [hn]; exact hc.sum_divisors_mul.symm
      _ = _ := by omega
  have hrel := twiceSuccessor (A:=p+1) (B:=q+1) (x:=y) (by omega) (by omega)
    (by nlinarith [hupper]) (eq ▸ dvd_mul_left _ _)
  have hqv : q=2*p+1 := by omega
  have hp0 := hp.two_le
  by_cases small : p=3
  · subst p
    have : q=7 := by omega
    subst q
    have : y=20 := by omega
    subst y
    have : n=399 := by omega
    subst n
    revert he
    decide
  let t := 2*p-1
  have ht : t+1=2*p := by dsimp [t]; omega
  have hy' : y=(p+1)*t := by nlinarith [hqv,hupper,congrArg (fun v=> (p+1)*v) ht]
  have hds : ds (y-1) = t^2 := by
    apply Nat.eq_of_mul_eq_mul_left (show 0 < 2*(p+1)^2 by positivity)
    rw [hrel,hy'] at eq
    rw [hy']
    nlinarith only [eq]
  have htodd : Odd t := ⟨p-1,by dsimp [t]; omega⟩
  have hyodd : Odd (y-1) := by
    obtain ⟨k,hk⟩ := heven
    exact ⟨k-1,by omega⟩
  obtain ⟨w, hw⟩ := isSquareOfOddDivisorSum hyodd (show Odd (ds (y-1)) from hds ▸ htodd.pow)
  have hn3 : ¬3 ∣ p := fun h => small ((Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).1 h).symm
  have hnq : ¬3 ∣ q := by
    intro h
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hq).1 h
    omega
  have pp : p%3=2 := by omega
  have pq : q%3=2 := by omega
  have hv := congrArg (· % 3) hupper
  rw [Nat.mul_mod,pp,pq] at hv
  have hs := congrArg (· % 3) hw
  rw [Nat.mul_mod] at hs
  have hcases : w%3=0 ∨ w%3=1 ∨ w%3=2 := by omega
  rcases hcases with h|h|h <;> rw [h] at hs <;> omega

private lemma componentDvd {n y m p a : ℕ} (ho : Odd n) (hy : n+1=y^2)
    (hm : m.Coprime p) (hupper : y+1=m*p^a) (he : ds n=2*n+2) :
    ds (p^a) ∣ 2*y^2 := by
  obtain ⟨_,_,_,hn,hc⟩ := neighbors ho hy
  have hh : ds n = ds (y-1)*(ds m*ds (p^a)) := by
    rw [hn, show ds ((y-1)*(y+1)) = ds (y-1)*ds (y+1) from hc.sum_divisors_mul,
      hupper, show ds (m*p^a) = ds m*ds (p^a) from (hm.pow_right a).sum_divisors_mul]
  use ds (y-1)*ds m
  calc
    2*y^2 = ds n := by omega
    _ = _ := by rw [hh]; ring

/-- An exact prime-power factor of the upper neighbor obstructs excess two
through a divisibility independent of its exponent on the right. -/
theorem upperNeighborPowerDvd {n y m p a : ℕ} (ho : Odd n) (hy : n+1=y^2)
    (hp : p.Prime) (hm : m.Coprime p) (hupper : y+1=m*p^a)
    (he : (∑ d ∈ n.divisors,d)=2*n+2) :
    (ds (p^a) : ℤ) ∣ 2*((m:ℤ)-p)^2 := by
  obtain ⟨w,hw⟩ := componentDvd ho hy hm hupper he
  have hs : (ds (p^a) : ℤ)*((p:ℤ)-1) = (p:ℤ)^(a+1)-1 := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    push_cast
    exact geom_sum_mul _ _
  have h := congrArg (fun t : ℕ => (t:ℤ)) hupper
  have h2 := congrArg (fun t : ℕ => (t:ℤ)) hw
  push_cast at h
  simp only [Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat] at h2
  rw [pow_succ] at hs
  have hdiff : (m:ℤ)-p = p*y-m*(ds (p^a):ℤ)*(p-1) := by
    linear_combination -(p:ℤ)*h + (m:ℤ)*hs
  use (p:ℤ)^2*w-4*p*y*m*(p-1)+2*m^2*(ds (p^a):ℤ)*(p-1)^2
  rw [hdiff]
  linear_combination (p:ℤ)^2*h2

/-- Every exact prime power in the upper neighbor of a square successor
is at most twice the square of one plus its complementary cofactor. -/
theorem upperNeighborPowerBound {n y m p a : ℕ} (ho : Odd n) (hy : n+1=y^2)
    (hp : p.Prime) (hm : m.Coprime p) (hupper : y+1=m*p^a)
    (he : (∑ d ∈ n.divisors,d)=2*n+2) : p^a < 2*(m+1)^2 := by
  have hmp : m ≠ p := by
    rintro rfl
    have hd : m ∣ 1 := hm ▸ Nat.dvd_gcd (dvd_refl m) (dvd_refl m)
    exact hp.not_dvd_one hd
  have hmpos : 0<m := by by_contra! h; rw [Nat.eq_zero_of_le_zero h,zero_mul] at hupper; omega
  have hple : p^a ≤ ds (p^a) := Finset.single_le_sum (fun i _ => Nat.zero_le i)
    (Nat.mem_divisors.mpr ⟨dvd_refl _,pow_ne_zero _ hp.ne_zero⟩)
  have hd := upperNeighborPowerDvd ho hy hp hm hupper he
  by_cases hpm : p ≤ m
  · have hn : ds (p^a) ∣ 2*(m-p)^2 := by
      have hsub : ((m-p : ℕ):ℤ) = (m:ℤ)-p := Nat.cast_sub hpm
      rw [←hsub] at hd
      exact_mod_cast hd
    have hpos : 0<m-p := by omega
    have hb := Nat.le_of_dvd (by positivity : 0<2*(m-p)^2) hn
    have hsm : m-p < m+1 := by omega
    nlinarith [Nat.pow_lt_pow_left hsm (by decide : 2≠0)]
  · have hpm' : m < p := by omega
    have hn : ds (p^a) ∣ 2*(p-m)^2 := by
      have hsub : ((p-m : ℕ):ℤ) = (p:ℤ)-m := Nat.cast_sub hpm'.le
      rw [show ((m:ℤ)-p)^2 = ((p:ℤ)-m)^2 by ring,←hsub] at hd
      exact_mod_cast hd
    have hdpos : 0<p-m := by omega
    have hb := Nat.le_of_dvd (by positivity : 0<2*(p-m)^2) hn
    have hsmall := Nat.pow_lt_pow_left (show p-m<p by omega) (by decide : 2≠0)
    have hpa := hp.two_le
    have h3 : a < 3 := by
      by_contra! h
      have hu := Nat.pow_le_pow_right hp.pos h
      change p^3 ≤ p^a at hu
      nlinarith [Nat.mul_le_mul_right (p^2) hpa]
    interval_cases a
    · simp; nlinarith
    · simp only [pow_one] at hupper ⊢
      obtain ⟨w,hw⟩ := componentDvd (a:=1) ho hy hm (by simpa using hupper) he
      rw [pow_one, dsPrime hp] at hw
      have hdn : p+1 ∣ 2*(m+1)^2 := by
        have h : (p+1:ℤ) ∣ 2*((m:ℤ)+1)^2 := by
          use 2*(p+1:ℤ)*m^2 - 4*m*y + w
          have hxy : ((m:ℤ)+1) = m*(p+1)-y := by
            have hnxy : m+1+y=m*(p+1) := by nlinarith [hupper]
            have hi : (m:ℤ)+1+y=m*(p+1) := by exact_mod_cast hnxy
            linarith
          have hw' : 2*(y:ℤ)^2=(p+1)*w := by exact_mod_cast hw
          rw [hxy]
          linear_combination hw'
        exact_mod_cast h
      have hb' := Nat.le_of_dvd (by positivity : 0<2*(m+1)^2) hdn
      omega
    · have heq : ds (p^2) = p^2+p+1 := by
        unfold ds
        rw [Nat.sum_divisors_prime_pow hp]
        simp [geom_sum_succ]; ring
      rw [heq] at hn
      obtain ⟨v,hv⟩ := hn
      have hv1 : v=1 := by
        by_cases z : v=0
        · subst v; simp at hv; omega
        · by_contra! h
          have := Nat.mul_le_mul_left (p^2+p+1) (show 2≤v by omega)
          nlinarith
      rw [hv1,mul_one] at hv
      rcases Nat.even_or_odd p with ⟨j,hj⟩ | ⟨j,hj⟩
      · have ht : Even (p^2+p) := ⟨j+j*p, by nlinarith [congrArg (·*p) hj]⟩
        obtain ⟨i,hi⟩ := ht
        omega
      · have ht : Even (p^2+p) := ⟨p*(j+1), by nlinarith [congrArg (·*p) hj]⟩
        obtain ⟨i,hi⟩ := ht
        omega

theorem noSquareSuccessorUpperPrimePower {n y p a : ℕ} (ho : Odd n)
    (hy : n+1=y^2) (hp : p.Prime) (hupper : y+1=p^a) :
    (∑ d ∈ n.divisors,d) ≠ 2*n+2 := by
  intro he
  have hb := upperNeighborPowerBound (m:=1) ho hy hp (by simp) (by simpa using hupper) he
  norm_num at hb
  have : y ≤ 6 := by omega
  have hpos : n ≤ 35 := by nlinarith [Nat.pow_le_pow_left this 2]
  interval_cases n <;> revert ho he <;> decide

end OddWeird

namespace OddWeird

/-- Local divisor-sum constraint at an exact prime power for arbitrary excess. -/
theorem localPowerDividesCofactor {m p a e : ℕ} (hp : p.Prime) (hc : m.Coprime p)
    (he : ds (m*p^a) = 2*(m*p^a)+e) :
    ds (p^a) ∣ 2*m+e*p := by
  change (∑ d ∈ (m*p^a).divisors, d) = _ at he
  rw [(hc.pow_right a).sum_divisors_mul] at he
  change ds m * ds (p^a) = _ at he
  have h := congrArg (fun v : ℕ => (v : ℤ)) he
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] at h
  have hg : (ds (p^a) : ℤ) * (p-1 : ℤ) = (p : ℤ)^(a+1)-1 := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    push_cast
    exact geom_sum_mul _ _
  have hd : (ds (p^a) : ℤ) ∣ 2*(m : ℤ)+e*p := by
    use (p : ℤ)*ds m - 2*m*(p-1)
    rw [pow_succ] at hg
    linear_combination -(p : ℤ)*h + 2*(m : ℤ)*hg
  exact_mod_cast hd

/-- A dominant exact cube in an odd excess-two number supplies an affine
integral point with first coordinate at least two on the curve 11.a3. -/
theorem dominantCubeGivesCurvePoint {m p : ℕ} (hp : p.Prime) (ho : Odd p)
    (hm : Odd m) (hc : m.Coprime p) (hlt : m<p^3) (he : ds (m*p^3)=2*(m*p^3)+2) :
    ∃ t z : ℕ, 2 ≤ t ∧ p+1=2*t ∧ z^2+z+t^2=t^3 := by
  have hs : ds (p^3)=p^3+p^2+p+1 := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    norm_num [Finset.sum_range_succ]
    ring
  have hd := localPowerDividesCofactor hp hc he
  rw [hs] at hd
  obtain ⟨k,hk⟩ := hd
  have hp0 := hp.two_le
  have hk1 : k = 1 := by
    by_contra hn
    rcases k with _ | k
    · simp at hk
      omega
    · have hh : 2 ≤ k+1 := by omega
      have := Nat.mul_le_mul_left (p^3+p^2+p+1) hh
      nlinarith
  rw [hk1, mul_one] at hk
  have hprod : ds m * (2*m+2*p)=2*(m*p^3)+2 := by
    rw [hk,←hs]
    exact (show ds (m*p^3)=ds m*ds (p^3) from (hc.pow_right 3).sum_divisors_mul).symm.trans he
  have hsig : ds m + 2*p = p^3+2 := by
    apply Nat.eq_of_mul_eq_mul_right (by omega : 0<2*m+2*p)
    nlinarith only [hprod,congrArg (·*(2*p)) hk,congrArg (·*p^3) hk,congrArg (·*(2*m)) hk,hk]
  obtain ⟨r,hr⟩ := ho
  have hpodd : Odd (p^3) := (show Odd p from ⟨r,hr⟩).pow
  obtain ⟨v,hv⟩ := hpodd
  have hso : Odd (ds m) := ⟨v+1-p, by omega⟩
  obtain ⟨x,hx⟩ := isSquareOfOddDivisorSum hm hso
  have hxo : Odd x := (Nat.odd_mul.mp (hx ▸ hm)).1
  obtain ⟨z,hz⟩ := hxo
  refine ⟨r+1,z,by omega,by omega,?_⟩
  rw [hx,hz,hr] at hk
  nlinarith only [hk]

end OddWeird

namespace OddWeird

private theorem dominantPowerEquality {m p a : ℕ} (hp : p.Prime)
    (hc : m.Coprime p) (ha : 2 ≤ a) (hlt : m<p^a) (he : ds (m*p^a)=2*(m*p^a)+2) :
    ds (p^a)=2*m+2*p ∧ ds m+2*p=p^a+2 := by
  have hd := localPowerDividesCofactor hp hc he
  obtain ⟨k,hk⟩ := hd
  have hle : p+1+p^a ≤ ds (p^a) := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp, Finset.sum_range_succ]
    apply Nat.add_le_add_right
    calc
      p+1 = ∑ i ∈ Finset.range 2, p^i := by simp [Finset.sum_range_succ,add_comm]
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono ha) (by simp)
  have hp0 := hp.two_le
  have hk1 : k=1 := by
    by_contra hn
    rcases k with _ | k
    · simp at hk
      omega
    · have := Nat.mul_le_mul_left (ds (p^a)) (show 2≤k+1 by omega)
      omega
  rw [hk1,mul_one] at hk
  have hprod : ds m * (2*m+2*p)=2*(m*p^a)+2 := by
    rw [hk]
    exact (show ds (m*p^a)=ds m*ds (p^a) from (hc.pow_right a).sum_divisors_mul).symm.trans he
  have hg : (ds (p^a) : ℤ) * (p-1 : ℤ) = (p : ℤ)^(a+1)-1 := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    push_cast
    exact geom_sum_mul _ _
  have hz := congrArg (fun n : ℕ => (n : ℤ)) hk
  simp only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] at hz
  rw [←hz,pow_succ] at hg
  have hpz := congrArg (fun n : ℕ => (n : ℤ)) hprod
  simp only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat,Nat.cast_pow] at hpz
  refine ⟨hk.symm,?_⟩
  apply Nat.eq_of_mul_eq_mul_right (by omega : 0<2*m+2*p)
  zify
  push_cast at hpz
  linear_combination hpz + 2*hg

/-- When the prime has the form 2t²+1, no dominant odd prime power
of exponent at least three can occur at excess two. -/
theorem noDominantPowerTwoSquarePlusOne {m p t k : ℕ} (hp : p.Prime)
    (hshape : p=2*t^2+1) (hm : Odd m) (hc : m.Coprime p) (hk : 1 ≤ k)
    (hlt : m<p^(2*k+1)) : ds (m*p^(2*k+1)) ≠ 2*(m*p^(2*k+1))+2 := by
  intro he
  obtain ⟨hS,hs⟩ := dominantPowerEquality hp hc (by omega) hlt he
  have hp0 := hp.two_le
  have ho : Odd p := ⟨t^2,hshape⟩
  obtain ⟨v,hv⟩ := ho.pow (n := 2*k+1)
  obtain ⟨x,hx⟩ := isSquareOfOddDivisorSum hm (show Odd (ds m) from ⟨v+1-p,by omega⟩)
  have hg : (ds (p^(2*k+1)) : ℤ) * (p-1 : ℤ) = (p : ℤ)^((2*k+1)+1)-1 := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    push_cast
    exact geom_sum_mul _ _
  rw [hS,hx,show 2*k+1+1=(k+1)*2 by omega,pow_mul] at hg
  push_cast at hg
  set Q : ℤ := (p : ℤ)^(k+1)
  have ht : (p : ℤ)=2*(t:ℤ)^2+1 := by exact_mod_cast hshape
  have heq : Q^2=(2*(t:ℤ)*x)^2+2*p*((p:ℤ)-1)+1 := by
    linear_combination -hg + 2*(x:ℤ)^2*ht
  have hq : (p : ℤ)^2 ≤ Q := pow_le_pow_right₀ (by exact_mod_cast hp.one_le) (by omega)
  have hlt' : 2*(t:ℤ)*x<Q := by
    by_contra! hh
    have hh' := mul_self_le_mul_self (by dsimp [Q]; positivity) hh
    nlinarith [hp0]
  have hstep : 2*(t:ℤ)*x+1 ≤ Q := by omega
  have hsq := mul_self_le_mul_self (by positivity : (0:ℤ)≤2*(t:ℤ)*x) (show 2*(t:ℤ)*x≤Q-1 by omega)
  nlinarith [show (2:ℤ)≤p by exact_mod_cast hp0]

end OddWeird

namespace OddWeird

/-- The positive quotient in the local divisibility relation determines
the cofactor divisor sum and the prime-power completion. -/
theorem localPowerQuotient {m p a e j : ℕ} (hp : p.Prime) (hc : m.Coprime p)
    (he : ds (m*p^a)=2*(m*p^a)+e) (hj : 2*m+e*p=ds (p^a)*j) :
    p*ds m+2*m=2*m*p+j ∧ ds m+e*(p-1)=j*p^a := by
  have hs : ds m*ds (p^a)=2*(m*p^a)+e :=
    (show ds (m*p^a)=ds m*ds (p^a) from (hc.pow_right a).sum_divisors_mul).symm.trans he
  have hg : (ds (p^a) : ℤ) * (p-1 : ℤ) = (p : ℤ)^(a+1)-1 := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    push_cast
    exact geom_sum_mul _ _
  have hs' := congrArg (fun z : ℕ => (z : ℤ)) hs
  have hj' := congrArg (fun z : ℕ => (z : ℤ)) hj
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] at hs' hj'
  rw [pow_succ] at hg
  have hpos : 0<ds (p^a) := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp]
    exact Finset.sum_pos' (by simp) ⟨0,by simp,by simp⟩
  constructor
  · apply Nat.eq_of_mul_eq_mul_right hpos
    have ht : ((p:ℤ)*(ds m)+2*m)*ds (p^a)=(2*m*p+j)*ds (p^a) := by
      linear_combination (p:ℤ)*hs' - 2*(m:ℤ)*hg + hj'
    exact_mod_cast ht
  · apply Nat.eq_of_mul_eq_mul_right hpos
    have ht : ((ds m:ℤ)+e*(p-1))*ds (p^a)=j*p^a*ds (p^a) := by
      linear_combination hs' + (e:ℤ)*hg + (p:ℤ)^a*hj'
    have h1:=hp.one_le
    exact_mod_cast ht

/-- At excess three a dominant exact prime power of exponent at least
two has local quotient one. -/
theorem dominantExcessThreeQuotientOne {m p a : ℕ} (hp : p.Prime) (ho : Odd p)
    (hc : m.Coprime p) (ha : 2≤a) (hlt : m<p^a) (he : ds (m*p^a)=2*(m*p^a)+3) :
    ds (p^a)=2*m+3*p ∧ p*ds m+2*m=2*m*p+1 := by
  obtain ⟨j,hj⟩ := localPowerDividesCofactor hp hc he
  have hle : p+1+p^a ≤ ds (p^a) := by
    unfold ds
    rw [Nat.sum_divisors_prime_pow hp,Finset.sum_range_succ]
    apply Nat.add_le_add_right
    calc
      p+1 = ∑ i ∈ Finset.range 2, p^i := by simp [Finset.sum_range_succ,add_comm]
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono ha) (by simp)
  have hjodd : Odd j := by
    apply (Nat.odd_mul.mp (show Odd (ds (p^a)*j) from ?_)).2
    rw [←hj]
    obtain ⟨i,hi⟩ := ho
    exact ⟨m+3*i+1,by omega⟩
  have hj1 : j=1 := by
    by_contra hn
    obtain ⟨i,hi⟩:=hjodd
    have := Nat.mul_le_mul_left (ds (p^a)) (show 3≤j by omega)
    omega
  subst j
  exact ⟨by simpa using hj.symm,(localPowerQuotient hp hc he hj).1⟩

end OddWeird
