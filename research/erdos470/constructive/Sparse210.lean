import Assembly210
open OddWeird Internal470 Assembly210
namespace Sparse210
def pre (n x : ℕ) := n.divisors.filter (· < x)
def Budget (R G F n : ℕ) : Prop :=
  ∀ x, 1<x → x≤n → x*G+F ≤ (∑ d ∈ pre n x,d)*R

theorem addScale {R G F n p : ℕ} (hp : 0<p) (hn : 0<n)
    (old : Budget R G F n) (fit : p*G+F ≤ sig n*R) :
    Budget R G F (n*p) := by
  intro x hx hxn
  have nz := Nat.mul_pos hn hp
  by_cases sm : x≤n
  · have sub : pre n x ⊆ pre (n*p) x := by
      intro d hd
      obtain ⟨dv,lt⟩ := Finset.mem_filter.mp hd
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr
        ⟨(Nat.mem_divisors.mp dv).1.trans (dvd_mul_right _ _),nz.ne'⟩,lt⟩
    exact (old x hx sm).trans (Nat.mul_le_mul_right _ (Finset.sum_le_sum_of_subset sub))
  by_cases mid : x≤p
  · have sub : n.divisors ⊆ pre (n*p) x := by
      intro d hd
      have dv := (Nat.mem_divisors.mp hd).1
      exact Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨dv.trans (dvd_mul_right _ _),nz.ne'⟩,
        (Nat.le_of_dvd hn dv).trans_lt (by omega)⟩
    exact (Nat.add_le_add_right (Nat.mul_le_mul_right G mid) F).trans
      (fit.trans (Nat.mul_le_mul_right _ (Finset.sum_le_sum_of_subset sub)))
  let y := (x-1)/p+1
  have hy : 1<y := by
    have := (Nat.le_div_iff_mul_le hp).mpr (by omega : 1*p≤x-1)
    unfold y;omega
  have yn : y≤n := (Nat.div_lt_iff_lt_mul hp).mpr (by omega)
  have xy : x≤y*p := by
    have := (Nat.div_lt_iff_lt_mul hp).mp (by unfold y;omega : (x-1)/p<y)
    omega
  have sub : (pre n y).image (· * p) ⊆ pre (n*p) x := by
    intro w hw
    obtain ⟨d,hd,rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨dv,lt⟩ := Finset.mem_filter.mp hd
    refine Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr
      ⟨Nat.mul_dvd_mul_right (Nat.mem_divisors.mp dv).1 p,nz.ne'⟩,?_⟩
    have := (Nat.le_div_iff_mul_le hp).mp (by unfold y at lt;omega : d≤(x-1)/p)
    omega
  have h := Finset.sum_le_sum_of_subset (f:=fun x : ℕ => x) sub
  rw [Finset.sum_image (by intro u _ v _ e;exact Nat.eq_of_mul_eq_mul_right hp e),← Finset.sum_mul] at h
  calc
    _ ≤ y*p*G+F*p := Nat.add_le_add (Nat.mul_le_mul_right _ xy) (Nat.le_mul_of_pos_right _ hp)
    _ = (y*G+F)*p := by ring
    _ ≤ _ := (Nat.mul_le_mul_right p (old y hy yn)).trans (by
      rw [mul_right_comm]; exact Nat.mul_le_mul_right _ h)

inductive Route (R G F : ℕ) : ℕ → Prop where
 | one : Route R G F 1
 | step {n p} (prev : Route R G F n) (hp : 0<p)
     (fit : p*G+F ≤ sig n*R) : Route R G F (n*p)

theorem route {R G F n} (c : Route R G F n) : 0<n ∧ Budget R G F n := by
  induction c with
  | one => exact ⟨by omega,fun _ _ _ => by omega⟩
  | step _ hp fit ih => exact ⟨Nat.mul_pos ih.1 hp,addScale hp ih.1 ih.2 fit⟩

theorem sparseWindow {m T B G P : ℕ} {ys}
    (s : Seed m B G ys) (co : m.Coprime T) (hm : 0<m)
    (ht : 1<T) (margin : 2*B ≤ m+1)
    (low : ∀ t, Nat.Prime t → t ∣ T → P≤t)
    (pay : m ≤ P*ys.sum)
    (c : Route ys.sum G (2*B-1) T) : Window (m*T) B := by
  obtain ⟨tp,budget⟩ := route c
  have one := Nat.mem_divisors.mpr (show 1 ∣ T ∧ T≠0 from ⟨one_dvd _,tp.ne'⟩)
  have all : Ready m T B ys T.divisors ∅ := by
    apply grow (fun S => Ready m T B ys S ∅) (Finset.singleton_subset_iff.mpr one) ⟨_,first s,s.cov⟩
    rintro S h1 _ ⟨xs,h,hc⟩ z hz fresh prev
    have dv := (Nat.mem_divisors.mp hz).1
    have pos := Nat.pos_of_dvd_of_pos dv tp
    have two : 1<z := by
      by_contra! bad; exact fresh (h1 (by simp;omega))
    have sub : pre T z ⊆ S := by
      intro d hd;exact prev d (Finset.mem_filter.mp hd).1 (Finset.mem_filter.mp hd).2
    have u := (budget z two (Nat.le_of_dvd tp dv)).trans
      (Nat.mul_le_mul_right ys.sum (Finset.sum_le_sum_of_subset (f:=fun d : ℕ => d) sub))
    refine ⟨_,layer co tp s h dv fresh,narrow hc s.gap pos ?_⟩
    rw [h.mass];omega
  obtain ⟨xs,h,hc⟩ := all
  obtain ⟨p,pr,dv⟩ := Nat.exists_prime_and_dvd (by omega : T≠1)
  have le := (low p pr dv).trans (Nat.le_of_dvd tp dv)
  have td := Nat.mem_divisors.mpr (show T ∣ T ∧ T≠0 from ⟨dvd_refl _,tp.ne'⟩)
  have sub : ({1,T} : Finset ℕ) ⊆ T.divisors := Finset.insert_subset one (Finset.singleton_subset_iff.mpr td)
  have sum := Finset.sum_le_sum_of_subset (f:=fun d : ℕ => d) sub
  rw [Finset.sum_insert (by simp;omega),Finset.sum_singleton] at sum
  have enough : m+2*B ≤ xs.sum+1 := by
    have a := Nat.mul_le_mul_right ys.sum sum
    rw [add_mul,one_mul] at a
    have u := pay.trans (Nat.mul_le_mul_right ys.sum le)
    have b := budget 2 (by omega) ht
    have eq : pre T 2 = {1} := by
      ext x
      simp only [pre,Finset.mem_filter,Finset.mem_singleton]
      constructor
      · rintro ⟨mem,lt⟩
        have := Nat.pos_of_dvd_of_pos (Nat.mem_divisors.mp mem).1 tp
        omega
      · rintro rfl;exact ⟨one,by omega⟩
    rw [eq,Finset.sum_singleton,one_mul] at b
    rw [h.mass];omega
  have init : Ready m T B ys T.divisors {1} :=
    ⟨_,top co tp h (one_dvd _) ht (by simp),extendInterval hc (by simpa using enough)⟩
  have sub' : ({1} : Finset ℕ) ⊆ T.properDivisors :=
    Finset.singleton_subset_iff.mpr (Nat.mem_properDivisors.mpr ⟨one_dvd _,ht⟩)
  exact assemble co tp hm s init sub' (by simpa using margin) (payOfMin pay tp low)

theorem sparse {m T B G P : ℕ} {ys}
    (s : Seed m B G ys) (co : m.Coprime T) (hm : 0<m)
    (ht : 1<T) (margin : 2*B ≤ m+1)
    (low : ∀ t, Nat.Prime t → t ∣ T → P≤t)
    (pay : m ≤ P*ys.sum)
    (c : Route ys.sum G (2*B-1) T)
    (ab : 2*(m*T)+B ≤ sig (m*T)) : ¬ (m*T).Weird := by
  exact (sparseWindow s co hm ht margin low pay c).exclude (Nat.mul_pos hm (by omega))
    (le_trans (by omega : B≤m) (Nat.le_mul_of_pos_right m (by omega))) ab

theorem restart {m T B P : ℕ} (w : Window m B) (bp : 0<B)
    (len : m+2*B≤sig m) (co : m.Coprime T) (hm : 0<m)
    (ht : 1<T) (margin : 2*B ≤ m+1)
    (low : ∀ t, Nat.Prime t → t ∣ T → P≤t)
    (pay : m ≤ P*(sig m-m))
    (c : Route (sig m-m) B (2*B-1) T) : Window (m*T) B := by
  obtain ⟨xs,s⟩ := w.toSeed bp len
  have tot := s.total
  rw [show sig m-m=xs.sum by omega] at c pay
  exact sparseWindow s co hm ht margin low pay c

#print axioms restart
#print axioms sparseWindow
#print axioms addScale
#print axioms route
#print axioms sparse
end Sparse210
