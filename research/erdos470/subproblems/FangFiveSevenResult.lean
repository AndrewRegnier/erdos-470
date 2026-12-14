import FangIntegration
import FangFiveSeven

namespace OddWeirdSubproblems

/-- The bounded nonmultiple-of-three branch through seven distinct primes. -/
theorem noOddWeird10Pow21_coprimeThree_throughSeven {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (h3 : ¬ 3 ∣ n)
    (hc : n.primeFactors.card ≤ 7) : ¬ n.Weird := by
  intro hw
  obtain ⟨d, hdn, hdw, hproper⟩ := primitiveWeirdDivisor hw
  have hdlt : d < 10 ^ 21 := (Nat.le_of_dvd hw.1.pos hdn).trans_lt hn
  have hdo := ho.of_dvd_nat hdn
  have hd3 : ¬ 3 ∣ d := fun h => h3 (h.trans hdn)
  have hhigh := (Finset.card_le_card (Nat.primeFactors_mono hdn hw.1.pos.ne')).trans hc
  have hlow := coprimeThree_oddAbundant_primeFactors_card_ge_seven hdo hdw.1 hd3
  obtain ⟨p, a, ys, hp, heq, hfit, ht, hlen⟩ := fangRoots_cover hdlt hdo hdw.1
  have hlen' : ys.length = 6 := by omega
  have hp5 : p = 5 := by
    rcases hp with hp | hp
    · subst p
      have hm : (3, a) ∈ primeCoordinates d := by rw [heq]; simp
      exact (hd3 (Nat.dvd_of_mem_primeFactors (mem_primeCoordinates.mp hm).1)).elim
    · exact hp
  subst p
  have hnum : number ([(5, a)] ++ ys) = d := by
    rw [← heq]
    exact primeCoordinates_prod hdo.pos.ne'
  have hcoords : PrimeCoordinates ([(5, a)] ++ ys) := by
    rw [← heq]
    exact ⟨fun x hx => (primeCoordinates_prime_pos hx).1, primeCoordinates_pairwise d⟩
  exact fangFiveSevenRoot_closed [(5, a)] ys ⟨.cons hfit .nil, ht, hlen'⟩ hcoords
    (hnum.symm ▸ hdlt) (hnum.symm ▸ hdw) (hnum.symm ▸ hproper)

end OddWeirdSubproblems
