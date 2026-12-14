import SearchReplay

namespace OddWeirdSubproblems

private theorem threeOnceBlock1 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 7 by decide)
  · exact ⟨3, rfl⟩
  · decide +kernel

private theorem threeOnceBlock2 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 7 by decide)
  · exact ⟨3, rfl⟩
  · decide +kernel

private def threeOnceBlock3Rows : List (Nat × List Nat) := [
    (5775, [1, 5, 7, 11, 55, 275]),
    (8085, [1, 245]),
    (12705, [5, 121]),
    (6825, [3, 25, 35, 175]),
    (9555, [7, 35]),
    (8925, [1, 5]),
    (69825, [5, 25, 35, 175, 245, 1225]),
    (49875, [1, 3, 7, 19, 25, 35]),
    (84525, [7, 575]),
    (532875, [1, 29, 35, 1225]),
    (3987375, [1, 31, 49, 217, 1519, 10633]),
    (2848125, [7, 155, 245, 1519]),
    (17658375, [1, 5, 7, 25, 31, 49, 175, 217, 245, 1519]),
]

private theorem threeOnceBlock3 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 2⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock3Rows.lookup n).getD [])) (fuel := 20)
  · exact (show 1 < 7 by decide)
  · exact ⟨3, rfl⟩
  · decide +kernel

private def threeOnceBlock4Rows : List (Nat × List Nat) := [
    (20470125, [1, 13, 19, 95, 1105, 8075, 54587, 104975]),
    (26768625, [5, 65, 95, 475, 7225, 93925]),
    (29917875, [13, 125, 475, 2375, 27625, 45125]),
    (39365625, [85, 125, 1625, 11875]),
    (69598425, [5, 13, 17, 25, 475, 5525, 20995, 104975]),
    (77786475, [1, 19, 221, 1805, 16055, 30685]),
    (9688833375, [13, 169, 5525, 71825, 485875, 8259875]),
    (27381485625, [1, 13, 65, 4225, 50531, 635375, 2429375, 15873325]),
    (10531340625, [1, 5, 5525, 27625, 635375, 3176875]),
    (35806558125, [5, 17, 23, 25, 65, 10625, 186875, 8259875]),
]

private theorem threeOnceBlock4 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 13, 3⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock4Rows.lookup n).getD [])) (fuel := 16)
  · exact (show 1 < 13 by decide)
  · exact ⟨6, rfl⟩
  · decide +kernel

private theorem threeOnceBlock5 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨11, 1, false⟩], 21, 2⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 2)
  · exact (show 1 < 21 by decide)
  · exact ⟨10, rfl⟩
  · decide +kernel

private theorem threeOnceBlock6 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨11, 1, false⟩, ⟨19, 1, false⟩], 27, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 27 by decide)
  · exact ⟨13, rfl⟩
  · decide +kernel

private theorem threeOnceBlock7 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, false⟩, ⟨19, 1, false⟩], 31, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 31 by decide)
  · exact ⟨15, rfl⟩
  · decide +kernel

private theorem threeOnceBlock8 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, true⟩, ⟨19, 1, false⟩, ⟨29, 1, false⟩], 31, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 31 by decide)
  · exact ⟨15, rfl⟩
  · decide +kernel

private def threeOnceBlock9Rows : List (Nat × List Nat) := [
    (266475, [85, 95, 935, 1615]),
    (3548325, [5, 11, 23, 25, 6325, 21505]),
    (1612875, [5, 11, 25, 575, 2125, 6325]),
    (126126825, [5, 11, 23, 935, 3179, 29095, 107525, 224825]),
    (22369875, [11, 55, 319, 1595, 12325, 61625]),
    (24262366425, [5, 121, 3025, 27115, 1014101, 16404575]),
    (25064428125, [1, 5, 25, 85, 1445, 36125, 903125, 3931675]),
    (85219055625, [29, 493, 5423, 27115, 308125, 5238125]),
    (406514625, [1, 5, 11, 17, 425, 3179, 18755, 174845, 492745, 1594175]),
    (119563125, [17, 775, 51425, 144925]),
    (741291375, [17, 31, 1375, 8525, 81685, 724625]),
    (263038875, [1, 5, 17, 31, 5797, 113135]),
    (987371570625, [11, 17, 55, 187, 629, 7225, 53465, 1986875, 14702875, 774409075]),
    (2268286040625, [1, 5, 17, 55, 185, 629, 2125, 10693, 79475, 4371125, 49989775, 568065625]),
    (1467714496875, [1, 5, 37, 187, 1375, 7225, 23375, 180625, 588115, 21855625]),
    (3335714765625, [1, 11, 37, 275, 935, 10693, 837199, 2940575, 9934375, 33415625]),
    (7629689409375, [25, 55, 187, 4913, 174845, 908905, 15353125, 74309125, 568065625, 1857728125]),
    (2244026296875, [5, 85, 3179, 165649, 588115, 109278125]),
    (19828875, [5, 25, 125, 605, 57475, 120175]),
    (75349725, [1, 5, 25, 121, 3971, 99275]),
    (1003341075, [5, 25, 95, 275, 6325, 13915, 320045, 765325]),
    (787747125, [1, 19, 1805, 6325, 66125, 2100659]),
    (171249375, [5, 19, 23, 55, 1045, 2875, 14375, 273125]),
    (207301875, [5, 25, 275, 13225]),
    (68879476875, [1, 11, 25, 55, 725, 6875, 87725, 2544025, 9986875, 109855625]),
    (26126698125, [5, 11, 3625, 115159, 3666905, 18334525]),
    (225639665625, [26125, 344375, 5460125, 54700525]),
    (59378859375, [19, 121, 145, 13775, 130625, 5460125]),
    (151534849125, [1, 5, 25, 55, 21025, 231275, 4394225, 83490275]),
]

private def threeOnceBlock9Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨11, 1, false⟩], 21, 2⟩ : Box)
private def threeOnceBlock9Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨11, 1, false⟩, ⟨19, 1, false⟩], 27, 1⟩ : Box)
private def threeOnceBlock9Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, false⟩, ⟨19, 1, false⟩], 31, 1⟩ : Box)
private def threeOnceBlock9Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, true⟩, ⟨19, 1, false⟩, ⟨29, 1, false⟩], 31, 0⟩ : Box)
private theorem threeOnceBlock9 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨11, 1, false⟩], 15, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock9Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock9Cut0 || boxEqual b threeOnceBlock9Cut1 || boxEqual b threeOnceBlock9Cut2 || boxEqual b threeOnceBlock9Cut3) (fuel := 25)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock5
    · exact threeOnceBlock6
    · exact threeOnceBlock7
    · exact threeOnceBlock8
  · exact (show 1 < 15 by decide)
  · exact ⟨7, rfl⟩
  · decide +kernel

private theorem threeOnceBlock10 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨11, 1, false⟩, ⟨13, 1, false⟩], 27, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 27 by decide)
  · exact ⟨13, rfl⟩
  · decide +kernel

private theorem threeOnceBlock11 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, true⟩, ⟨13, 1, false⟩], 123, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 123 by decide)
  · exact ⟨61, rfl⟩
  · decide +kernel

private theorem threeOnceBlock12 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 2, false⟩, ⟨13, 1, false⟩], 127, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 127 by decide)
  · exact ⟨63, rfl⟩
  · decide +kernel

private def threeOnceBlock13Rows : List (Nat × List Nat) := [
    (718258344375, [65, 1441, 4225, 243529, 21795125, 283336625]),
    (276253209375, [1, 5, 11, 65, 655, 1859, 9295, 46475, 900625, 25757875]),
    (3755778365625, [5, 11, 125, 685, 33275, 120835, 604175, 3310879, 82771975, 940590625]),
    (14715890792191875, [5, 11, 65, 137, 169, 17303, 2346125, 79299025, 651890525, 20103923125, 67007676125, 737084437375]),
    (12451907593393125, [1, 5, 25, 55, 169, 325, 37675, 1219985, 7524725, 738090925, 7170795775, 25772183125]),
    (3810607246875, [25, 65, 1375, 10985, 196625, 2556125, 54071875, 190864375]),
]

private theorem threeOnceBlock13 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨11, 2, false⟩, ⟨13, 1, false⟩], 129, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock13Rows.lookup n).getD [])) (fuel := 15)
  · exact (show 1 < 129 by decide)
  · exact ⟨64, rfl⟩
  · decide +kernel

private theorem threeOnceBlock14 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨11, 2, false⟩, ⟨13, 1, true⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 129 by decide)
  · exact ⟨64, rfl⟩
  · decide +kernel

private theorem threeOnceBlock15 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨11, 2, false⟩, ⟨13, 2, false⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 129 by decide)
  · exact ⟨64, rfl⟩
  · decide +kernel

private theorem threeOnceBlock16 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨11, 2, true⟩, ⟨13, 2, true⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 129 by decide)
  · exact ⟨64, rfl⟩
  · decide +kernel

private theorem threeOnceBlock17 : (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨11, 2, true⟩, ⟨13, 3, false⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 129 by decide)
  · exact ⟨64, rfl⟩
  · decide +kernel

private def threeOnceBlock18Rows : List (Nat × List Nat) := [
    (544454625, [1, 5, 11, 25, 1375, 23075, 1269125, 3299725]),
    (209405625, [71, 4615]),
    (559791375, [1, 5, 65, 949, 1859, 220825, 678535, 3392675]),
    (2368348125, [1, 65, 605, 15125, 166375, 1304875]),
    (78586096875, [1, 5, 55, 803, 6875, 100375, 2509375, 8659625]),
    (605801625, [1, 11, 13, 25, 605, 9875, 282425, 3106675]),
    (636475125, [13, 65, 169, 14027, 232375, 2556125]),
    (682485375, [5, 55, 605, 2225, 24475, 1880125]),
    (743832375, [11, 97, 485, 5335, 196625, 511225]),
    (774505875, [65, 169, 14443, 102245]),
    (3949213125, [715, 1859, 9295, 9205625]),
    (8688268875, [1, 103, 1573, 9295, 957385, 8911045]),
    (10267954125, [845, 9295, 604175, 5657275]),
    (4102580625, [11, 143, 1859, 29425, 1618375, 4972825]),
    (9025677375, [13, 25, 55, 169, 1859, 9295, 198913, 3560425]),
    (1141337929875, [325, 845, 46475, 994565, 8186035, 64646725]),
    (4179264375, [5, 25, 55, 1625, 4225, 21125, 232375, 5065775]),
    (9194381625, [715, 1859, 202631, 511225]),
    (4332631875, [13, 121, 845, 17875, 155375, 2556125]),
    (123913271625, [5, 25, 55, 275, 7345, 54925, 752015, 33229625]),
    (53563599375, [55, 635, 1859, 86515, 536575, 2682875]),
    (316512178125, [1, 11, 65, 715, 21463, 15104375]),
]

private def threeOnceBlock18Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, true⟩, ⟨13, 1, false⟩], 123, 1⟩ : Box)
private def threeOnceBlock18Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 2, false⟩, ⟨13, 1, false⟩], 127, 1⟩ : Box)
private def threeOnceBlock18Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨11, 2, false⟩, ⟨13, 1, false⟩], 129, 1⟩ : Box)
private def threeOnceBlock18Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨11, 2, false⟩, ⟨13, 1, true⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box)
private def threeOnceBlock18Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨11, 2, false⟩, ⟨13, 2, false⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box)
private def threeOnceBlock18Cut5 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨11, 2, true⟩, ⟨13, 2, true⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box)
private def threeOnceBlock18Cut6 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨11, 2, true⟩, ⟨13, 3, false⟩, ⟨127, 1, false⟩], 129, 0⟩ : Box)
private theorem threeOnceBlock18 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, false⟩, ⟨13, 1, false⟩], 69, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock18Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock18Cut0 || boxEqual b threeOnceBlock18Cut1 || boxEqual b threeOnceBlock18Cut2 || boxEqual b threeOnceBlock18Cut3 || boxEqual b threeOnceBlock18Cut4 || boxEqual b threeOnceBlock18Cut5 || boxEqual b threeOnceBlock18Cut6) (fuel := 38)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((((rfl | rfl) | rfl) | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock11
    · exact threeOnceBlock12
    · exact threeOnceBlock13
    · exact threeOnceBlock14
    · exact threeOnceBlock15
    · exact threeOnceBlock16
    · exact threeOnceBlock17
  · exact (show 1 < 69 by decide)
  · exact ⟨34, rfl⟩
  · decide +kernel

private theorem threeOnceBlock19 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, true⟩, ⟨13, 1, false⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 69 by decide)
  · exact ⟨34, rfl⟩
  · decide +kernel

private theorem threeOnceBlock20 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 2, false⟩, ⟨13, 1, true⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 69 by decide)
  · exact ⟨34, rfl⟩
  · decide +kernel

private theorem threeOnceBlock21 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 2, true⟩, ⟨13, 2, false⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 69 by decide)
  · exact ⟨34, rfl⟩
  · decide +kernel

private def threeOnceBlock22Rows : List (Nat × List Nat) := [
    (140784557016675, [11, 25, 65, 737, 9581, 58357, 641927, 8345051, 1009751171, 5966711465]),
    (7981401424714575, [1, 25, 275, 9581, 265837, 12752311, 458977805, 22017355415]),
]

private theorem threeOnceBlock22 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 3, false⟩, ⟨13, 2, false⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock22Rows.lookup n).getD [])) (fuel := 7)
  · exact (show 1 < 69 by decide)
  · exact ⟨34, rfl⟩
  · decide +kernel

private def threeOnceBlock23Rows : List (Nat × List Nat) := [
    (182325, [5, 11, 25, 85, 4675, 5525]),
    (401115, [1, 11, 85, 2057]),
    (474045, [5, 169, 187, 221]),
    (203775, [55, 143, 2717, 6175]),
    (5827965, [1, 5, 65, 95, 247, 2717, 3211, 20449]),
    (93695745, [13, 95, 361, 23465]),
    (246675, [5, 13, 275, 6325]),
    (311025, [25, 275, 725, 1885]),
    (332475, [5, 11, 13, 155, 715, 775]),
    (4365075, [11, 13, 65, 605, 3575, 39325]),
    (1984125, [11, 925, 2405, 12025]),
    (5158725, [1, 5, 11, 55, 3575, 26455]),
    (4836975, [1, 11, 13, 25, 533, 1573, 7865, 13325]),
    (2198625, [11, 25, 533, 5125]),
    (5716425, [5, 13, 325, 3575]),
    (5072925, [1, 5, 11, 25, 65, 215, 1075, 11825]),
    (2305875, [143, 715]),
    (3351358725, [1, 5, 11, 55, 275, 7267, 181675, 1039181]),
    (27724125, [1, 5, 11, 25, 517, 1625, 7865, 39325, 76375, 196625]),
    (72082725, [1, 5, 13, 235, 325, 20449, 168025, 511225]),
    (60993075, [5, 25, 325, 5687]),
    (32764875, [5, 47, 65, 3055, 9295, 232375]),
    (2961440625, [11, 13, 1175, 76375, 446875, 840125]),
    (31263375, [13, 689, 17875, 196625]),
    (81284775, [1, 5, 11, 55, 143, 845, 1859, 17225, 160325, 223925]),
    (36947625, [65, 715, 1859, 98527]),
    (34802625, [143, 3575, 8437, 95875]),
    (90486825, [1, 11, 169, 1859, 4225, 102245]),
    (205651875, [11, 13, 295, 845, 4225, 9971, 49855, 249275]),
    (31546997625, [1, 13, 25, 65, 169, 325, 2197, 54925, 129623, 648115, 3240575, 7647757]),
    (35982375, [143, 8723, 19825, 43615]),
    (93554175, [13, 25, 55, 169, 325, 9295]),
    (212623125, [25, 169, 325, 845, 1859, 89375]),
    (513781125, [1, 5, 121, 335, 871, 15125, 21775, 622765, 1415375, 3113825]),
    (197608125, [1, 5, 143, 335, 92125, 239525]),
    (434737875, [13, 55, 65, 67, 121, 871, 6655, 202675]),
]

private def threeOnceBlock23Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 13, 3⟩ : Box)
private def threeOnceBlock23Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨11, 1, false⟩], 15, 2⟩ : Box)
private def threeOnceBlock23Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨11, 1, false⟩, ⟨13, 1, false⟩], 27, 1⟩ : Box)
private def threeOnceBlock23Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, false⟩, ⟨13, 1, false⟩], 69, 1⟩ : Box)
private def threeOnceBlock23Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨11, 1, true⟩, ⟨13, 1, false⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box)
private def threeOnceBlock23Cut5 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 2, false⟩, ⟨13, 1, true⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box)
private def threeOnceBlock23Cut6 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 2, true⟩, ⟨13, 2, false⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box)
private def threeOnceBlock23Cut7 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨11, 3, false⟩, ⟨13, 2, false⟩, ⟨67, 1, false⟩], 69, 0⟩ : Box)
private theorem threeOnceBlock23 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 9, 3⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock23Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock23Cut0 || boxEqual b threeOnceBlock23Cut1 || boxEqual b threeOnceBlock23Cut2 || boxEqual b threeOnceBlock23Cut3 || boxEqual b threeOnceBlock23Cut4 || boxEqual b threeOnceBlock23Cut5 || boxEqual b threeOnceBlock23Cut6 || boxEqual b threeOnceBlock23Cut7) (fuel := 37)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((((((rfl | rfl) | rfl) | rfl) | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock4
    · exact threeOnceBlock9
    · exact threeOnceBlock10
    · exact threeOnceBlock18
    · exact threeOnceBlock19
    · exact threeOnceBlock20
    · exact threeOnceBlock21
    · exact threeOnceBlock22
  · exact (show 1 < 9 by decide)
  · exact ⟨4, rfl⟩
  · decide +kernel

private theorem threeOnceBlock24 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, false⟩], 27, 2⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 2)
  · exact (show 1 < 27 by decide)
  · exact ⟨13, rfl⟩
  · decide +kernel

private theorem threeOnceBlock25 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩], 51, 2⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private def threeOnceBlock26Rows : List (Nat × List Nat) := [
    (21415419375, [49, 125, 4375, 410375, 2174375, 8158255]),
    (15296728125, [175, 12425, 410375, 4162375]),
    (204976156875, [7, 35, 245, 875, 31423, 121765, 5499025, 40791275]),
    (217213539375, [71, 5041, 62125, 1729063, 6175225, 30876125]),
    (110093353125, [1, 25, 67, 1825, 30625, 1500625, 4381825, 21909125]),
    (1475250931875, [5, 49, 73, 365, 1825, 12775, 89425, 1198295, 53890445, 209701625]),
    (1607362955625, [1, 5, 35, 1825, 114905, 447125, 14363125, 163200625]),
    (76923798590625, [25, 125, 1825, 122275, 5991475, 98196875, 5712021875, 20931645875]),
    (5268753328125, [1, 49, 175, 12775, 327697, 3129875, 16057153, 401428825]),
    (5740581984375, [1, 469, 6125, 114905, 1465625, 62482525]),
]

private theorem threeOnceBlock26 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩], 63, 2⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock26Rows.lookup n).getD [])) (fuel := 15)
  · exact (show 1 < 63 by decide)
  · exact ⟨31, rfl⟩
  · decide +kernel

private def threeOnceBlock27Rows : List (Nat × List Nat) := [
    (6951862903125, [35, 343, 4375, 2615375, 223353025, 2648328725]),
    (9459092146875, [1, 5, 25, 49, 61, 427, 2401, 42875, 732305, 10505725, 91538125, 1519532875]),
    (3988773796875, [1, 49, 61, 10375, 109375, 2615375, 25630675, 326921875]),
    (2849124140625, [49, 343, 3125, 30625, 3164375, 18307625]),
    (5584283315625, [1, 7, 25, 61, 1525, 72625, 632875, 6202175]),
    (115400924191875, [5, 7, 35, 343, 2401, 126575, 13076875, 514780525, 2648328725, 18538301075]),
    (9732608064375, [5, 25, 49, 125, 1525, 14945, 373625, 31907575]),
    (412146157828125, [5, 7, 25, 83, 3721, 74725, 1736609, 46703125, 2648328725, 33779703125]),
]

private theorem threeOnceBlock27 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨61, 1, false⟩], 81, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock27Rows.lookup n).getD [])) (fuel := 13)
  · exact (show 1 < 81 by decide)
  · exact ⟨40, rfl⟩
  · decide +kernel

private theorem threeOnceBlock28 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 81 by decide)
  · exact ⟨40, rfl⟩
  · decide +kernel

private theorem threeOnceBlock29 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 81 by decide)
  · exact ⟨40, rfl⟩
  · decide +kernel

private theorem threeOnceBlock30 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 81 by decide)
  · exact ⟨40, rfl⟩
  · decide +kernel

private def threeOnceBlock31Rows : List (Nat × List Nat) := [
    (15496096875, [4375, 266875, 1334375, 4216625]),
    (189052381875, [1, 7, 49, 61, 245, 625, 4819, 96775, 2057713, 72019955]),
    (244838330625, [1, 25, 79, 343, 14945, 74725, 2664907, 41322925]),
]

private theorem threeOnceBlock31 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock31Rows.lookup n).getD [])) (fuel := 4)
  · exact (show 1 < 81 by decide)
  · exact ⟨40, rfl⟩
  · decide +kernel

private def threeOnceBlock32Rows : List (Nat × List Nat) := [
    (66131625, [1, 5, 25, 61, 305, 6125, 17995, 25193]),
    (508454625, [1, 35, 175, 1475, 101185, 1355879]),
    (363181875, [5, 875, 14455, 138355]),
    (538810125, [1, 49, 42875, 608825]),
    (8060984334375, [7, 497, 146615, 1026305, 60551995, 1821691375]),
    (553987875, [1, 7, 49, 365, 511, 6125, 30149, 211043]),
    (2997605625, [25, 125, 8575, 72275, 258125, 2529625]),
    (136924030217625, [1, 7, 35, 59, 125, 553, 3871, 60025, 1841095, 18042731, 760372235, 11790582125]),
    (91171843549192875, [1, 7, 25, 175, 875, 12005, 101185, 3045875, 29849575, 660272599, 7451647903, 300347032825]),
    (22045681875, [175, 875, 2905, 60025, 1806875, 8398355]),
    (15746915625, [1, 49, 625, 2075, 10375, 72625, 508375, 3558625]),
    (185813604375, [1, 5, 49, 625, 171395, 856975, 7223075, 50561525]),
    (261398799375, [5, 25, 245, 4375, 36875, 363125, 1205575, 8439025]),
    (620651019384375, [5, 59, 175, 1715, 36875, 708295, 133555625, 1212903125, 14312256875, 100185798125]),
    (34868034796875, [1, 25, 89, 445, 15625, 1071875, 16409375, 1355414375]),
    (48815248715625, [7, 343, 12005, 258125, 4594625, 1897580125]),
    (525690375, [5, 67, 875, 16415, 200263, 715225]),
    (114525403125, [1, 7, 49, 2345, 41875, 1001315, 10259375, 31163375]),
    (125790196875, [25, 67, 625, 16415, 1099805, 34228625]),
    (1534640401875, [1, 7, 35, 625, 2345, 22445, 373625, 4558225, 34228625, 417589225]),
    (557074875, [5, 35, 2485, 62125]),
    (2863835625, [73, 427, 38125, 5454925]),
    (4009369875, [5, 35, 61, 125, 511, 4453, 53375, 218197]),
    (2550532007625, [5, 25, 35, 125, 1825, 104615, 666125, 9507155, 79641905, 557493335]),
    (21694535625, [7, 49, 1975, 14945, 948395, 11570419]),
]

private def threeOnceBlock32Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩], 63, 2⟩ : Box)
private def threeOnceBlock32Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨61, 1, false⟩], 81, 1⟩ : Box)
private def threeOnceBlock32Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box)
private def threeOnceBlock32Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box)
private def threeOnceBlock32Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box)
private def threeOnceBlock32Cut5 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨61, 1, false⟩, ⟨79, 1, false⟩], 81, 0⟩ : Box)
private theorem threeOnceBlock32 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩], 55, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock32Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock32Cut0 || boxEqual b threeOnceBlock32Cut1 || boxEqual b threeOnceBlock32Cut2 || boxEqual b threeOnceBlock32Cut3 || boxEqual b threeOnceBlock32Cut4 || boxEqual b threeOnceBlock32Cut5) (fuel := 28)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((((rfl | rfl) | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock26
    · exact threeOnceBlock27
    · exact threeOnceBlock28
    · exact threeOnceBlock29
    · exact threeOnceBlock30
    · exact threeOnceBlock31
  · exact (show 1 < 55 by decide)
  · exact ⟨27, rfl⟩
  · decide +kernel

private def threeOnceBlock33Rows : List (Nat × List Nat) := [
    (6765485278125, [1, 5, 7, 35, 53, 125, 1325, 14045, 1071875, 4962125, 61446875, 602179375]),
    (3756108906046875, [1, 5, 25, 109, 3815, 83167, 2272375, 83453125, 1079923495, 105381390625]),
    (5258552468465625, [7, 25, 35, 53, 2401, 21875, 4453855, 38272625, 998419835, 146010064375]),
    (447459395825859375, [1, 7, 35, 245, 37387, 1159375, 26796875, 2839828775, 113983953125, 5163688140625]),
    (42213150549609375, [1, 5, 7, 265, 1325, 30625, 890771, 12823741, 4089203125, 110575390625]),
    (59098410769453125, [5, 245, 4375, 476875, 191363125, 41309505125]),
    (319613854161328125, [1, 53, 371, 15625, 722125, 397665625, 16283421875, 407085546875]),
]

private theorem threeOnceBlock33 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨53, 1, false⟩], 105, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock33Rows.lookup n).getD [])) (fuel := 18)
  · exact (show 1 < 105 by decide)
  · exact ⟨52, rfl⟩
  · decide +kernel

private def threeOnceBlock34Rows : List (Nat × List Nat) := [
    (57458625, [5, 25, 35, 53, 59, 1225, 7375, 51625, 109445, 153223]),
    (59406375, [1, 49, 61, 305, 6625, 22631, 80825, 158417]),
    (65249625, [1, 5, 25, 1225, 16415, 88775]),
    (484015875, [7, 35, 53, 8875, 131705, 2272375]),
    (345725625, [5, 7, 35, 175, 875, 33125, 184387, 658525]),
    (3664691625, [5, 355, 3763, 2457875]),
    (4909303875, [1, 25, 175, 497, 3763, 12985, 434875, 1335865]),
    (497650125, [5, 25, 35, 53, 365, 96725, 677075, 1327067]),
    (355464375, [1, 5, 7, 53, 2597, 9275, 135415, 483625]),
    (275058333375, [1, 5, 7, 25, 46375, 351125, 1977059, 74845805]),
    (538552875, [35, 175, 553, 4187, 135485, 1025815]),
    (20388073125, [1, 35, 79, 395, 1975, 46375, 732725, 7766885]),
    (1923403125, [1, 5, 25, 79, 625, 4375, 96775, 345625]),
    (30389769375, [5, 7, 175, 395, 31205, 1092175]),
    (565821375, [25, 35, 53, 83, 581, 2905, 30793, 508375]),
    (8889457959375, [1, 5, 35, 53, 2075, 10375, 51875, 861125, 17890733, 96756005]),
    (3033620625, [7, 53, 125, 3115, 33125, 5778325]),
    (4247068875, [5, 49, 53, 9275, 46375, 231133]),
    (32156378625, [49, 245, 875, 9275, 46375, 1617931]),
    (3306305625, [7, 1855, 18179, 251909]),
    (1277222454375, [1, 7, 25, 35, 101, 12985, 70225, 351125, 33722045, 843051125]),
    (120492684375, [53, 1715, 18179, 90895, 3345625, 56809375]),
    (2433952224375, [53, 1855, 46375, 1212505, 4683875, 437367875]),
    (168689758125, [1, 7, 25, 49, 371, 1855, 9275, 46375, 2272375, 12852553]),
    (912301753125, [7, 35, 53, 101, 4949, 688205, 11361875, 430128125]),
    (18428495413125, [1, 7, 25, 101, 2809, 14045, 963487, 35463625, 602179375, 2432804675]),
    (8692686515625, [1, 5, 7, 25, 49, 53, 707, 64925, 540653, 8115625, 45901975, 662299925]),
    (1302513988125, [5, 53, 1325, 33125, 636265, 7233175, 36165875, 354425575]),
    (122878678125, [9275, 46375, 1500625, 13107059]),
    (930367134375, [175, 1855, 21875, 454475, 10126445, 86025625]),
]

private def threeOnceBlock34Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩], 51, 2⟩ : Box)
private def threeOnceBlock34Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩], 55, 2⟩ : Box)
private def threeOnceBlock34Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨53, 1, false⟩], 105, 1⟩ : Box)
private theorem threeOnceBlock34 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 49, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock34Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock34Cut0 || boxEqual b threeOnceBlock34Cut1 || boxEqual b threeOnceBlock34Cut2) (fuel := 37)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock25
    · exact threeOnceBlock32
    · exact threeOnceBlock33
  · exact (show 1 < 49 by decide)
  · exact ⟨24, rfl⟩
  · decide +kernel

private theorem threeOnceBlock35 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨47, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private def threeOnceBlock36Rows : List (Nat × List Nat) := [
    (180424216875, [47, 175, 889, 8575, 31115, 155575, 1089025, 7312025, 51184175, 96226249]),
    (26871691875, [1, 5, 7, 25, 49, 343, 80605, 304927, 3889375, 14331569]),
    (19194065625, [35, 49, 175, 1715, 6223, 43561, 2047367, 7312025]),
    (487529266875, [1, 7, 127, 343, 3175, 80645, 403225, 1462405, 10236835, 37145087]),
    (186106869375, [5, 25, 125, 1225, 11515, 57575, 1123325, 70897855]),
    (27718044375, [1, 7, 25, 175, 655, 32095, 314531, 5616625]),
    (19798603125, [7, 35, 245, 2303, 32095, 224665]),
    (1362415936875, [5, 25, 49, 225365, 77300195, 519015595]),
    (973154240625, [7, 25, 343, 1225, 160975, 2706025, 29369375, 197194375]),
    (144937865625, [7, 25, 49, 625, 4795, 146875, 839125, 8223425]),
    (1382305220625, [175, 1645, 8575, 214375, 851375, 5959625, 29798125, 280102375]),
    (987360871875, [875, 8575, 121625, 1191925, 4256875, 21284375]),
    (5146881140625, [1, 7, 125, 973, 8575, 2240819, 11680865, 292021625]),
    (102202354078125, [5, 7, 25, 125, 343, 3475, 320117, 2415125, 352646875, 5798715125]),
    (143083295709375, [25, 125, 2401, 8575, 434375, 16905875, 422646875, 8118201175]),
    (38636673996703125, [1, 7, 25, 35, 625, 2401, 26075, 30638125, 2428234375, 2943746590225]),
    (1296532684453125, [1, 5, 7, 25, 235, 16807, 465625, 12010145, 570390625, 8816171875]),
    (12187407233859375, [5, 35, 47, 49, 343, 16121, 1225525, 50378125, 798546875, 67679618125]),
    (1815145758234375, [1, 7, 49, 1043, 57575, 2706025, 62606075, 2367771875]),
    (1297088341317890625, [1, 25, 47, 49, 343, 60025, 1788745, 77348135, 11838859375, 98783442625, 928564360675, 16581506440625]),
    (102801150455513671875, [25, 8225, 276125, 3885175, 403197725, 43361328125, 506529690625, 24819954840625]),
    (2542293148983065625, [5, 35, 745, 49021, 465625, 14105875, 223593125, 38723109509, 1166038146875, 17287102459375]),
]

private theorem threeOnceBlock36 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨47, 1, false⟩], 125, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock36Rows.lookup n).getD [])) (fuel := 28)
  · exact (show 1 < 125 by decide)
  · exact ⟨62, rfl⟩
  · decide +kernel

private def threeOnceBlock37Rows : List (Nat × List Nat) := [
    (9154425, [1, 5, 25, 245, 1855, 9275]),
    (50953875, [5, 35, 175, 1475, 41125, 485275]),
    (71335425, [7, 35, 49, 59, 1475, 19411, 20237, 135877]),
    (52681125, [1, 329, 2303, 11515, 100345, 373625]),
    (73753575, [47, 343, 1715, 100345]),
    (57862875, [7, 35, 335, 1225, 78725, 287875]),
    (26651640225, [35, 47, 49, 16415, 82075, 403025, 1036021, 1080107]),
    (61317375, [5, 49, 329, 287875]),
    (63044625, [1, 5, 7, 73, 3431, 12775, 63875, 168119]),
    (68226375, [1, 5, 35, 47, 1645, 3871, 25991, 96775]),
    (71680875, [1, 1175, 6125, 41125]),
    (538038375, [1, 5, 7, 47, 89, 1175, 4361, 21805, 152635, 2015125]),
    (384313125, [1, 5, 7, 47, 89, 4361, 77875, 545125]),
    (321516360375, [1, 7, 125, 623, 983005, 65150225]),
    (586401375, [35, 49, 343, 31913, 166355, 1116955]),
    (19686331875, [5, 47, 49, 245, 2425, 12125, 2970625, 10499377]),
    (2094290625, [25, 97, 3125, 12125, 41125, 594125]),
    (40629238125, [1, 47, 97, 1225, 31913, 329315]),
    (610582875, [25, 1175, 8575, 866075]),
    (102490696875, [1, 7, 125, 329, 11515, 153125, 618625, 39044075]),
    (2070312076875, [7, 101, 875, 2525, 24745, 123725, 618625, 145376875]),
    (622673625, [5, 7, 343, 515, 24205, 630875]),
    (104520215625, [7, 35, 49, 103, 875, 12875, 169435, 630875]),
    (646855125, [1, 5, 7, 47, 245, 6125, 26215, 183505]),
    (3294729375, [5, 545, 4375, 133525, 2015125, 6275675]),
    (30970456125, [1, 35, 49, 3815, 42875, 2015125, 6275675, 18942175]),
    (4612621125, [5, 7, 49, 109, 1225, 42875, 403025, 2821175]),
    (71825100375, [175, 11515, 42875, 186935, 934675, 10395875]),
    (3415636875, [5, 7, 47, 791, 30625, 6505975]),
    (32106986625, [1, 5, 35, 245, 343, 3955, 19775, 108241, 968975, 6505975]),
    (4781891625, [7, 47, 49, 875, 8575, 300125]),
]

private def threeOnceBlock37Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 49, 2⟩ : Box)
private def threeOnceBlock37Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨47, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock37Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨47, 1, false⟩], 125, 1⟩ : Box)
private theorem threeOnceBlock37 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 45, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock37Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock37Cut0 || boxEqual b threeOnceBlock37Cut1 || boxEqual b threeOnceBlock37Cut2) (fuel := 42)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock34
    · exact threeOnceBlock35
    · exact threeOnceBlock36
  · exact (show 1 < 45 by decide)
  · exact ⟨22, rfl⟩
  · decide +kernel

private theorem threeOnceBlock38 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨43, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private theorem threeOnceBlock39 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩], 127, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 127 by decide)
  · exact ⟨63, rfl⟩
  · decide +kernel

private def threeOnceBlock40Rows : List (Nat × List Nat) := [
    (1606525606875, [5, 25, 301, 1351, 2401, 2581075, 36308125, 396379375]),
    (1147518290625, [7, 193, 245, 8575, 134375, 453005, 7261625, 71163925]),
    (6309349113046875, [1, 245, 625, 2401, 33775, 463393, 9218125, 129671875, 1448103125, 26919889549]),
    (61831621307859375, [5, 7, 25, 301, 4375, 16807, 4656125, 46090625, 2746927505, 39926271875]),
    (1639821474375, [7, 215, 8575, 415079, 11325125, 89241985]),
    (1153731537328125, [1, 7, 215, 625, 2107, 73745, 1482425, 72638825, 848946875, 14309848525]),
    (1259148632109375, [25, 35, 43, 49, 343, 6895, 214375, 3359375, 89241985, 8696078125]),
    (8282347040625, [35, 43, 125, 2107, 34825, 940625, 12905375, 110986225, 631035965, 3155179825]),
    (11595285856875, [25, 125, 245, 343, 2401, 90601, 516215, 719087495]),
    (329637412216875, [5, 7, 35, 125, 1075, 10535, 214375, 2581075, 242556125, 3155179825]),
    (43908925265625, [1, 5, 35, 343, 5375, 134375, 9218125, 243836875]),
    (61472495371875, [7, 343, 16807, 516215, 6584375, 322634375]),
]

private theorem threeOnceBlock40 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩], 193, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock40Rows.lookup n).getD [])) (fuel := 18)
  · exact (show 1 < 193 by decide)
  · exact ⟨96, rfl⟩
  · decide +kernel

private theorem threeOnceBlock41 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨43, 1, false⟩, ⟨191, 1, false⟩], 193, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 193 by decide)
  · exact ⟨96, rfl⟩
  · decide +kernel

private theorem threeOnceBlock42 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨43, 1, false⟩, ⟨191, 1, false⟩], 193, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 193 by decide)
  · exact ⟨96, rfl⟩
  · decide +kernel

private theorem threeOnceBlock43 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨43, 1, true⟩, ⟨191, 1, false⟩], 193, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 193 by decide)
  · exact ⟨96, rfl⟩
  · decide +kernel

private def threeOnceBlock44Rows : List (Nat × List Nat) := [
    (757729875, [1, 5, 25, 49, 37625, 73745]),
    (3843958125, [43, 125, 2107, 30625, 368725, 9218125]),
    (33058039875, [1, 49, 1075, 37625, 747125, 32126375]),
    (5381541375, [35, 49, 6811, 73745, 851375, 2581075]),
    (106862035875, [35, 43, 49, 695, 2107, 19321, 238385, 4154015]),
    (4120501875, [5, 745, 4375, 93125, 651875, 5606125]),
    (35436316125, [1, 35, 49, 745, 9245, 1277675]),
    (4175810625, [1, 25, 43, 49, 1075, 2107, 18875, 5681375]),
    (251383799625, [1, 125, 245, 343, 3775, 32465, 1294825, 9771965, 22197245, 110986225]),
    (4341736875, [5, 7, 25, 1225, 8575, 73745, 1346275, 2315593]),
    (261372559875, [25, 43, 175, 343, 6751, 19625, 2315593, 16209151]),
    (4507663125, [5, 35, 49, 1505, 2107, 10535, 55909, 1717205]),
    (4618280625, [5, 25, 245, 8575, 104375, 368725]),
    (205720895625, [25, 35, 49, 245, 875, 21625, 1059625, 3171035, 39984625, 109717811]),
    (33489448125, [1, 43, 125, 625, 10535, 151375, 516215, 12905375]),
    (23921034375, [1, 7, 43, 49, 625, 4375, 214375, 4649375]),
    (212855724375, [5, 7, 215, 12943, 156625, 1654855, 9428825, 66001775]),
    (34650931875, [35, 179, 2401, 26875, 156625, 516215]),
    (110759228671875, [5, 7, 25, 4475, 134375, 1885765, 10990063, 337551935]),
    (215234000625, [35, 49, 54481, 791875, 3171035, 47670875]),
    (175190465625, [1, 7, 43, 49, 1267, 158375, 4864375, 66739225]),
    (44393263989375, [1, 5, 7, 25, 1505, 22625, 310415, 9861061, 246526525, 2415959945]),
    (1716866563125, [7, 43, 49, 5375, 16807, 158375, 2669569, 21294469]),
    (1589877673125, [1, 43, 245, 46795, 119375, 3171035, 44144875, 554931125]),
    (1135626909375, [25, 43, 49, 343, 2107, 26875, 634207, 3171035, 17304791, 179659375]),
    (6470432390625, [5, 7, 25, 49, 175, 955, 21875, 1026625, 18067525, 230453125]),
    (882751847578125, [1, 5, 7, 25, 3125, 26875, 2984375, 46090625, 570015625, 9608183375]),
    (1730193621253125, [1, 5, 7, 43, 49, 301, 6685, 188125, 322634375, 8803309375]),
]

private def threeOnceBlock44Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩], 193, 1⟩ : Box)
private def threeOnceBlock44Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨43, 1, false⟩, ⟨191, 1, false⟩], 193, 0⟩ : Box)
private def threeOnceBlock44Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨43, 1, false⟩, ⟨191, 1, false⟩], 193, 0⟩ : Box)
private def threeOnceBlock44Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨43, 1, true⟩, ⟨191, 1, false⟩], 193, 0⟩ : Box)
private theorem threeOnceBlock44 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩], 133, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock44Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock44Cut0 || boxEqual b threeOnceBlock44Cut1 || boxEqual b threeOnceBlock44Cut2 || boxEqual b threeOnceBlock44Cut3) (fuel := 40)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock40
    · exact threeOnceBlock41
    · exact threeOnceBlock42
    · exact threeOnceBlock43
  · exact (show 1 < 133 by decide)
  · exact ⟨66, rfl⟩
  · decide +kernel

private def threeOnceBlock45Rows : List (Nat × List Nat) := [
    (724544625, [1, 5, 49, 655, 4585, 16375, 197155, 368725]),
    (556346765625, [1, 7, 25, 215, 1225, 16375, 1211095, 20059375]),
    (14576285259375, [7, 25, 35, 655, 4585, 140825, 105111125, 645682625]),
]

private theorem threeOnceBlock45 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩, ⟨131, 1, false⟩], 133, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock45Rows.lookup n).getD [])) (fuel := 7)
  · exact (show 1 < 133 by decide)
  · exact ⟨66, rfl⟩
  · decide +kernel

private def threeOnceBlock46Rows : List (Nat × List Nat) := [
    (7427175, [1, 5, 7, 215, 2303, 70735]),
    (8375325, [5, 301, 2279, 11395, 12985, 15953]),
    (9323475, [25, 43, 49, 413, 1505, 10535]),
    (9639525, [1, 5, 7, 61, 245, 2135]),
    (52938375, [1, 5, 25, 875, 37625, 504175]),
    (74113725, [1, 7, 245, 343, 469, 10535, 22981, 141169]),
    (56098875, [5, 49, 245, 8875, 37625, 434875]),
    (78538425, [7, 215, 3053, 52675]),
    (57679125, [7, 35, 49, 365, 3577, 447125]),
    (3472283325, [5, 49, 365, 511, 125195, 3374425]),
    (565255425, [1, 25, 43, 73, 511, 3139, 3577, 368725]),
    (5894806575, [7, 25, 35, 175, 511, 12775, 52675, 1827847]),
    (62419875, [7, 215, 553, 10535, 84925, 263375]),
    (14545965634725, [1, 7, 43, 49, 215, 2107, 43687, 948395, 8156197, 1252558825]),
    (89353788899025, [1, 5, 25, 35, 79, 395, 553, 31205, 218435, 13149787, 136354505, 681772525]),
    (65580375, [7, 581, 2107, 7525, 24983, 263375]),
    (70321125, [1, 5, 7, 25, 89, 245, 19135, 187523]),
    (76642125, [7, 35, 49, 84875]),
    (79802625, [7, 707, 1505, 21715]),
    (569680125, [5, 175, 8575, 73745, 883225, 1843625]),
    (406914375, [1, 7, 25, 49, 215, 18025, 217021, 775075]),
    (3499463625, [1, 125, 1075, 64715, 1085105, 2265025]),
    (8382436125, [25, 43, 103, 1075, 110725, 775075]),
    (591803625, [1, 35, 49, 1715, 18725, 52675, 575125, 1843625]),
    (422716875, [1, 5, 125, 23005, 66875, 655375]),
    (3635365125, [1, 5, 25, 35, 301, 13375, 115025, 805175]),
    (602865375, [125, 875, 2725, 117175, 368725, 1843625]),
    (430618125, [1, 25, 49, 215, 26705, 585875]),
    (403661430375, [215, 301, 12943, 95375, 5038525, 28707875]),
    (624988875, [1, 5, 25, 113, 301, 1715, 170065, 1843625]),
    (446420625, [5, 25, 35, 43, 125, 245, 2825, 10535, 70625, 263375]),
    (702421125, [1, 25, 49, 15875, 111125, 777875]),
    (107871815625, [1, 5, 7, 49, 175, 635, 3175, 46225, 3413125, 41094025]),
    (2739944116875, [7, 35, 301, 4445, 46225, 1337945, 6689725, 57531635]),
]

private def threeOnceBlock46Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 45, 2⟩ : Box)
private def threeOnceBlock46Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨43, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock46Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩], 127, 1⟩ : Box)
private def threeOnceBlock46Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩], 133, 1⟩ : Box)
private def threeOnceBlock46Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨43, 1, false⟩, ⟨131, 1, false⟩], 133, 0⟩ : Box)
private theorem threeOnceBlock46 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 43, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock46Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock46Cut0 || boxEqual b threeOnceBlock46Cut1 || boxEqual b threeOnceBlock46Cut2 || boxEqual b threeOnceBlock46Cut3 || boxEqual b threeOnceBlock46Cut4) (fuel := 51)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((rfl | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock37
    · exact threeOnceBlock38
    · exact threeOnceBlock39
    · exact threeOnceBlock44
    · exact threeOnceBlock45
  · exact (show 1 < 43 by decide)
  · exact ⟨21, rfl⟩
  · decide +kernel

private theorem threeOnceBlock47 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨41, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private theorem threeOnceBlock48 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 127, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 127 by decide)
  · exact ⟨63, rfl⟩
  · decide +kernel

private def threeOnceBlock49Rows : List (Nat × List Nat) := [
    (9951462215625, [1, 5, 41, 263, 2401, 25625, 528367, 14414575, 307628125, 3236247875]),
    (150229263899518125, [1, 5, 7, 125, 343, 6575, 16807, 98441, 1757875, 360364375, 28486906805, 663430814375]),
    (10178491771875, [25, 35, 625, 7175, 300125, 6893125, 110786305, 1801821875]),
    (10254168290625, [5, 41, 49, 125, 343, 42025, 2059225, 20180405, 257403125, 1093777951]),
    (52405989234375, [1, 7, 205, 343, 3125, 1987475, 43946875, 3992837275]),
    (73368384928125, [5, 7, 41, 343, 3125, 21875, 251125, 6278125, 28252567, 5589972185]),
    (429729111721875, [1, 25, 35, 49, 343, 6125, 344605, 22816213, 136340785, 1117994437]),
    (2903291803584375, [1, 25, 245, 625, 4375, 556493, 36771875, 1801821875]),
    (372139280953125, [5, 35, 49, 875, 3125, 21875, 1071875, 10504375, 162019823, 28353469025]),
    (2179672931296875, [7, 175, 1715, 70315, 1500625, 98792575, 691548025, 5670693805]),
    (74693669962734375, [5, 41, 175, 4375, 25625, 251125, 2882915, 100902025, 1538140625, 20252477875, 361651390625, 1138189256575]),
    (6645344302734375, [5, 25, 35, 49, 21875, 2016175, 16867025, 307628125]),
    (3051542103815625, [1, 35, 41, 343, 2401, 21875, 2059225, 17227175, 1158355247, 6642812743]),
    (146399593126959375, [7, 41, 49, 4375, 1440125, 14706125, 141262835, 12349071875, 141767345125, 1904384951245]),
    (374787959109375, [7, 245, 625, 6125, 568547, 118909525, 815864945, 9009109375]),
    (15530945319807421875, [1, 7, 35, 125, 343, 69335, 1071875, 99495725, 3482350375, 63063765625, 1893296191367, 33808860560125]),
]

private theorem threeOnceBlock49 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 259, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock49Rows.lookup n).getD [])) (fuel := 25)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private theorem threeOnceBlock50 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨41, 1, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private theorem threeOnceBlock51 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨41, 1, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private theorem threeOnceBlock52 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨41, 1, true⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private theorem threeOnceBlock53 : (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 3, true⟩, ⟨41, 2, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private theorem threeOnceBlock54 : (⟨[⟨3, 1, true⟩, ⟨5, 5, true⟩, ⟨7, 3, true⟩, ⟨41, 2, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private theorem threeOnceBlock55 : (⟨[⟨3, 1, true⟩, ⟨5, 6, false⟩, ⟨7, 3, true⟩, ⟨41, 2, false⟩, ⟨257, 1, true⟩], 259, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 259 by decide)
  · exact ⟨129, rfl⟩
  · decide +kernel

private def threeOnceBlock56Rows : List (Nat × List Nat) := [
    (241083766875, [5, 49, 343, 625, 2009, 70315, 448007, 7354375, 18368287, 91841435]),
    (41160643125, [1, 7, 223, 1435, 2401, 1757875]),
    (163907561015625, [25, 49, 1025, 2009, 64001, 1757875, 99905561, 499527805]),
    (245408139375, [5, 25, 41, 49, 343, 1715, 2009, 14063, 1757875, 79807525]),
    (209494753125, [35, 4375, 14063, 278075, 3192301, 79807525]),
    (66577432543125, [1, 227, 1025, 16807, 179375, 3815189, 156422749, 1578075625]),
    (2053048580625, [5, 49, 343, 625, 6125, 16807, 351575, 3815189]),
    (247570325625, [7, 41, 125, 10045, 294175, 2300305, 3220427, 57507625]),
    (211340521875, [1715, 30625, 6278125, 61525625]),
    (251894698125, [5, 35, 49, 125, 625, 2009, 30625, 251125, 7354375, 19191977]),
    (215032059375, [5, 49, 343, 42875, 1194125, 35678125]),
    (1808668798125, [7, 25, 245, 2009, 60025, 14061565, 117636995, 964623359]),
    (1291906284375, [1, 41, 343, 9799, 128125, 10043975, 19686191, 492154775]),
    (1102846828125, [7, 25, 205, 343, 6125, 342965, 3734375, 61525625]),
    (1543985559375, [5, 7, 175, 625, 7175, 1071875, 4016873, 86135875]),
    (1823804101875, [1, 175, 1681, 2401, 25625, 492205, 6175625, 972695521]),
    (1302717215625, [7, 25, 49, 3125, 42875, 484169, 12104225, 423647875]),
    (7784529703125, [7, 25, 35, 41, 125, 25625, 765625, 6278125, 118621405, 593107025]),
    (268010236921875, [35, 49, 875, 7175, 1054375, 26359375, 219734375, 6352609375]),
    (5560378359375, [1, 41, 49, 875, 59045, 896875, 7503125, 51664375]),
    (375214331690625, [5, 7, 25, 125, 1435, 60025, 1255625, 12305125, 181503125, 8893653125]),
    (10898341584375, [25, 343, 625, 5125, 35875, 251125, 4823609, 43946875]),
    (1899480620625, [7, 41, 49, 2401, 31375, 98441, 17649065, 376656875]),
    (1356771871875, [5, 41, 49, 287, 343, 3125, 219625, 7354375]),
    (1944886531875, [1, 5, 49, 343, 6425, 88151, 18070955, 25299337]),
    (365951239042265625, [5, 41, 49, 287, 343, 30625, 8256125, 378014875, 21698053825, 580529429375]),
]

private def threeOnceBlock56Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 259, 1⟩ : Box)
private def threeOnceBlock56Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨41, 1, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box)
private def threeOnceBlock56Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨41, 1, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box)
private def threeOnceBlock56Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨41, 1, true⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box)
private def threeOnceBlock56Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 3, true⟩, ⟨41, 2, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box)
private def threeOnceBlock56Cut5 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 5, true⟩, ⟨7, 3, true⟩, ⟨41, 2, false⟩, ⟨257, 1, false⟩], 259, 0⟩ : Box)
private def threeOnceBlock56Cut6 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 6, false⟩, ⟨7, 3, true⟩, ⟨41, 2, false⟩, ⟨257, 1, true⟩], 259, 0⟩ : Box)
private theorem threeOnceBlock56 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 215, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock56Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock56Cut0 || boxEqual b threeOnceBlock56Cut1 || boxEqual b threeOnceBlock56Cut2 || boxEqual b threeOnceBlock56Cut3 || boxEqual b threeOnceBlock56Cut4 || boxEqual b threeOnceBlock56Cut5 || boxEqual b threeOnceBlock56Cut6) (fuel := 32)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((((rfl | rfl) | rfl) | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock49
    · exact threeOnceBlock50
    · exact threeOnceBlock51
    · exact threeOnceBlock52
    · exact threeOnceBlock53
    · exact threeOnceBlock54
    · exact threeOnceBlock55
  · exact (show 1 < 215 by decide)
  · exact ⟨107, rfl⟩
  · decide +kernel

private def threeOnceBlock57Rows : List (Nat × List Nat) := [
    (785770125, [7, 1043, 26075, 912625]),
    (115059196875, [1, 7, 245, 2009, 42763, 465625, 4563125, 43832075]),
    (3428764066875, [5, 35, 149, 875, 6125, 50225, 651875, 7483525]),
    (796317375, [25, 755, 36995, 773875]),
    (116603615625, [1, 5, 205, 245, 8405, 94375, 1776817, 27085625]),
    (827959125, [7, 41, 287, 5125, 70315, 351575]),
    (859600875, [175, 42875]),
    (4403476875, [1, 7, 41, 49, 343, 2009, 1432025, 8789375]),
    (36108510375, [1, 35, 41, 875, 10045, 70315, 2059225, 2882915, 13755623, 14414575]),
    (6164867625, [1, 7, 41, 49, 875, 47929, 400967, 2461025]),
    (4561685625, [5, 205, 343, 2009, 14063, 8688925]),
    (37405822125, [1, 5, 7, 245, 343, 2009, 151375, 1483475, 2882915, 14414575]),
    (6386359875, [1, 173, 343, 4325, 21625, 351575]),
    (4719894375, [7, 25, 1025, 2009, 51373, 351575, 359611, 6421625]),
    (38703133875, [1, 7, 25, 35, 343, 1715, 2009, 31325, 1757875, 2882915]),
    (4772630625, [1, 35, 205, 2009, 185525, 6493375]),
    (273948997875, [1, 5, 25, 41, 49, 343, 2401, 37105, 98441, 1552075, 89089105, 104361523]),
    (7083538373625, [1, 7, 35, 287, 4525, 14063, 185525, 1818145, 28665875, 385498687]),
    (1604558416125, [25, 35, 49, 205, 1715, 2009, 294175, 576583, 3377129, 38032625]),
    (5036311875, [1, 7, 35, 125, 287, 9359, 14063, 70315, 1370425, 2686033]),
    (289084301625, [25, 125, 287, 343, 65513, 492205, 18802231, 20180405]),
    (5089048125, [5, 7, 25, 41, 125, 1435, 14063, 70315, 844375, 2714159]),
    (292111362375, [1, 193, 343, 47285, 98441, 8274875]),
    (5194520625, [175, 287, 6125, 251125, 395773, 1978865]),
    (16857978292808625, [1, 35, 41, 197, 1715, 24625, 2461025, 49471625, 1158355247, 16968767375]),
    (5247256875, [1, 35, 875, 2009, 124375, 1998955]),
    (228110649375, [5, 205, 343, 5275, 72373, 423899, 5406875, 221681875]),
    (38945720625, [1, 7, 25, 175, 875, 2401, 30625, 131875, 506611, 20771051]),
    (27818371875, [1, 7, 25, 41, 49, 343, 7385, 216275, 423899, 9046625]),
]

private def threeOnceBlock57Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 215, 1⟩ : Box)
private theorem threeOnceBlock57 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 141, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock57Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock57Cut0) (fuel := 42)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock56
  · exact (show 1 < 141 by decide)
  · exact ⟨70, rfl⟩
  · decide +kernel

private def threeOnceBlock58Rows : List (Nat × List Nat) := [
    (6479025, [7, 175, 287, 301, 2009, 2107, 12341, 86387]),
    (7081725, [1, 25, 35, 47, 49, 235, 2009, 2303, 13489, 67445]),
    (7985775, [5, 25, 287, 1435, 2597, 54325]),
    (8889825, [35, 287, 14455, 16933]),
    (9191175, [5, 25, 61, 2135, 2989, 17507]),
    (50476125, [1, 41, 49, 335, 469, 13735, 134603, 480725]),
    (70666575, [7, 25, 287, 1025, 3283, 70315, 114905, 134603]),
    (413904225, [5, 41, 245, 469, 11767, 294175]),
    (676380075, [5, 41, 67, 335, 469, 11725]),
    (53489625, [5, 205, 497, 6125, 62125, 509425]),
    (74885475, [25, 35, 497, 3479, 72775, 142639]),
    (54996375, [7, 175, 511, 7175, 20951, 523775]),
    (76994925, [7, 49, 343, 2009, 17885, 146657]),
    (59516625, [5, 1225, 69125, 404875]),
    (83323275, [35, 287, 553, 8575]),
    (62530125, [35, 41, 581, 5125, 166747, 251125]),
    (3589229175, [1, 5, 7, 49, 1681, 10045, 70315, 166747]),
    (356034025725, [1, 5, 35, 41, 49, 83, 343, 1025, 8575, 50225, 492205, 3445435]),
    (67050375, [5, 41, 245, 3649, 91225, 251125]),
    (73077375, [25, 35, 205, 12125, 35875, 194873]),
    (76090875, [707, 10045, 35875, 144935]),
    (77597625, [1, 5, 41, 5047, 12875, 147805]),
    (80611125, [1, 5, 7, 25, 205, 535, 3745, 109675]),
    (82117875, [7, 49, 245, 2009, 35875, 50225]),
    (85131375, [35, 49, 875, 35875]),
    (669750375, [1, 5, 41, 49, 889, 2009, 26035, 182245, 351575, 1786001]),
    (478393125, [25, 1025, 251125, 255143]),
    (690844875, [5, 7, 131, 655, 2009, 22925, 224665, 1842253]),
    (493460625, [1, 5, 25, 41, 131, 1435, 22925, 263179]),
    (722486625, [5, 49, 205, 343, 6125, 50225, 275233, 1376165]),
    (21158536875, [5, 7, 49, 137, 287, 2009, 28085, 1255625, 10296125, 11284553]),
    (2580309375, [7, 125, 137, 2009, 128125, 982975]),
    (70700476875, [1, 5, 25, 35, 41, 137, 5125, 119875, 275233, 1376165]),
    (733033875, [25, 175, 3475, 10045, 170275, 1396255]),
    (21467420625, [1, 125, 11767, 279251, 6981275, 11449291]),
    (2617978125, [7, 35, 41, 245, 287, 6125, 142475, 434375]),
]

private def threeOnceBlock58Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 43, 2⟩ : Box)
private def threeOnceBlock58Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨41, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock58Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 127, 1⟩ : Box)
private def threeOnceBlock58Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨41, 1, false⟩], 141, 1⟩ : Box)
private theorem threeOnceBlock58 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 39, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock58Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock58Cut0 || boxEqual b threeOnceBlock58Cut1 || boxEqual b threeOnceBlock58Cut2 || boxEqual b threeOnceBlock58Cut3) (fuel := 58)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock46
    · exact threeOnceBlock47
    · exact threeOnceBlock48
    · exact threeOnceBlock57
  · exact (show 1 < 39 by decide)
  · exact ⟨19, rfl⟩
  · decide +kernel

private theorem threeOnceBlock59 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨37, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private theorem threeOnceBlock60 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 127, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 127 by decide)
  · exact ⟨63, rfl⟩
  · decide +kernel

private theorem threeOnceBlock61 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨37, 1, false⟩], 345, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 345 by decide)
  · exact ⟨172, rfl⟩
  · decide +kernel

private theorem threeOnceBlock62 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 627, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 627 by decide)
  · exact ⟨313, rfl⟩
  · decide +kernel

private theorem threeOnceBlock63 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1293, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 3)
  · exact (show 1 < 1293 by decide)
  · exact ⟨646, rfl⟩
  · decide +kernel

private theorem threeOnceBlock64 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1291, 1, false⟩], 1293, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1293 by decide)
  · exact ⟨646, rfl⟩
  · decide +kernel

private theorem threeOnceBlock65 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨1291, 1, false⟩], 1293, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1293 by decide)
  · exact ⟨646, rfl⟩
  · decide +kernel

private theorem threeOnceBlock66 : (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 2, false⟩, ⟨1291, 1, false⟩], 1293, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1293 by decide)
  · exact ⟨646, rfl⟩
  · decide +kernel

private def threeOnceBlock67Rows : List (Nat × List Nat) := [
    (50241475241671875, [1, 5, 25, 49, 6475, 23125, 1772855, 84454979, 1108034375, 21873839561]),
    (237628599116015625, [1, 7, 25, 259, 343, 47915, 2347835, 98359375, 18515011375, 263921809375]),
    (418844168801889140625, [1, 7, 37, 49, 1295, 32375, 239575, 215446375, 10271778125, 106328818561, 4795387946125, 177429354006625]),
    (1783592324008359375, [1, 7, 25, 49, 259, 2401, 23125, 171125, 27934375, 1313046875, 22186571183, 110932855915, 3882649957025, 19413249785125]),
    (1273994517148828125, [5, 7, 25, 37, 49, 343, 1369, 9583, 88837, 1266325, 55523125, 323419405, 5540171875, 56598395875, 554664279575, 2773321397875]),
    (12038993388152996015625, [7, 37, 185, 259, 2401, 16807, 3828125, 121617853, 3691328125, 2481606071875, 428244723484375, 9550777166778125]),
    (1786385734069453125, [7, 49, 1369, 1656305, 262609375, 2267481545, 470228346875, 18622733740625]),
    (1275989810049609375, [1, 5, 37, 259, 625, 6845, 50653, 198296875, 1619629675, 271468421875]),
    (1791972554191640625, [37, 49, 175, 343, 1813, 12691, 88837, 2220925, 82174225, 2720633125, 471698959375, 9951256721875]),
    (9001763921874609375, [5, 125, 259, 343, 6845, 444185, 4353013, 5240703125, 57130252375, 399911766625, 3919135312925, 19595676564625]),
    (12602469490624453125, [37, 49, 1225, 6845, 253265, 21765065, 1388078125, 22395058931, 476110796875, 7681505213333]),
    (85864225345193148984375, [25, 35, 259, 925, 32375, 809375, 91833889, 3040446325, 140275843925, 3506896098125, 1315015987703125, 68117828163021875]),
    (9015730972180078125, [1, 5, 49, 42875, 3109295, 58695875, 1108034375, 16021290635, 340079140625, 2002661329375]),
    (602916189887376108515625, [7, 25, 35, 37, 3125, 1129625, 9370805, 851324971, 28185759175, 26071827236875, 203326199448785, 2733174963435875, 26785114641671575, 262494123488381435]),
]

private def threeOnceBlock67Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1293, 1⟩ : Box)
private def threeOnceBlock67Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1291, 1, false⟩], 1293, 0⟩ : Box)
private def threeOnceBlock67Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨1291, 1, false⟩], 1293, 0⟩ : Box)
private def threeOnceBlock67Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 2, false⟩, ⟨1291, 1, false⟩], 1293, 0⟩ : Box)
private theorem threeOnceBlock67 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1251, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock67Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock67Cut0 || boxEqual b threeOnceBlock67Cut1 || boxEqual b threeOnceBlock67Cut2 || boxEqual b threeOnceBlock67Cut3) (fuel := 34)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock63
    · exact threeOnceBlock64
    · exact threeOnceBlock65
    · exact threeOnceBlock66
  · exact (show 1 < 1251 by decide)
  · exact ⟨625, rfl⟩
  · decide +kernel

private theorem threeOnceBlock68 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1249, 1, false⟩], 1251, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1251 by decide)
  · exact ⟨625, rfl⟩
  · decide +kernel

private theorem threeOnceBlock69 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨1249, 1, false⟩], 1251, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1251 by decide)
  · exact ⟨625, rfl⟩
  · decide +kernel

private def threeOnceBlock70Rows : List (Nat × List Nat) := [
    (1295322580453125, [1, 5, 7, 125, 875, 109375, 27773125, 410871125, 2054355625, 47630909375]),
    (205572319669983984375, [5, 7, 35, 185, 6845, 11104625, 494743543, 12368588575, 309214714375, 220292955859375]),
    (6333202188001171875, [1, 37, 245, 4625, 23125, 1071875, 39659375, 3743359375, 98691244225, 4495774609375]),
    (855838133513671875, [1, 7, 6125, 335405, 18765625, 563949967, 53229971375, 380055790625]),
    (1308265020890625, [35, 259, 9583, 300125, 16434845, 115043915, 1048140625, 27909653779]),
    (1312579167703125, [1, 5, 25, 49, 1715, 16807, 1133125, 21390625, 2054355625, 20001206365]),
    (1319050387921875, [7, 49, 175, 23125, 171125, 1197875, 29946875, 209628125, 1048140625, 10271778125]),
    (1325521608140625, [1, 7, 25, 37, 125, 925, 3125, 34225, 855625, 5989375, 42062525, 994721875]),
    (49124111217234375, [35, 49, 125, 4375, 50653, 7970725, 121617853, 10911922525, 76383457675, 1708724171875]),
    (6638393407734375, [1, 25, 37, 175, 343, 16807, 578125, 4278125, 188496875, 2064417775, 20231294195, 101156470975]),
    (9293750770828125, [1, 5, 7, 25, 37, 49, 343, 34225, 117649, 855625, 19234375, 82576711, 412883555, 2064417775, 14450924425, 101156470975]),
    (49363546365328125, [7, 37, 175, 259, 3125, 23125, 253265, 11854171, 851324971, 5540171875, 39161100625, 1370638521875]),
    (6670749508828125, [37, 3125, 23125, 809375, 19328125, 115043915, 2904271895, 68682105625]),
    (9339049312359375, [1, 5, 175, 343, 15625, 67081, 4046875, 769239583, 7408856875, 37044284375]),
    (49842416661515625, [5, 37, 49, 625, 4625, 88837, 469567, 31658125, 221606875, 5054546875, 108500498855, 542502494275]),
    (47148231977109375, [35, 49, 125, 625, 12691, 239575, 7650125, 42747025, 2876097875, 459198753125]),
    (42062958385292578125, [1, 25, 37, 49, 1369, 4625, 78125, 14994245, 535080343, 7480729375, 1283972265625, 24252516546475]),
    (168386542775390625, [7, 25, 37, 125, 1369, 9583, 47915, 1709881, 586489183, 23906640625]),
]

private def threeOnceBlock70Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1251, 1⟩ : Box)
private def threeOnceBlock70Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1249, 1, false⟩], 1251, 0⟩ : Box)
private def threeOnceBlock70Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨1249, 1, false⟩], 1251, 0⟩ : Box)
private theorem threeOnceBlock70 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1195, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock70Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock70Cut0 || boxEqual b threeOnceBlock70Cut1 || boxEqual b threeOnceBlock70Cut2) (fuel := 40)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock67
    · exact threeOnceBlock68
    · exact threeOnceBlock69
  · exact (show 1 < 1195 by decide)
  · exact ⟨597, rfl⟩
  · decide +kernel

private def threeOnceBlock71Rows : List (Nat × List Nat) := [
    (1286694286828125, [7, 25, 35, 37, 49, 343, 9583, 67081, 855625, 20050751, 1467396875, 62658596875]),
    (34005491866171875, [1, 5, 37, 185, 925, 58457, 3828125, 193116875, 5540171875, 223780703125]),
    (66650764057696875, [1, 7, 125, 343, 23125, 171125, 7724675, 209628125, 1551248125, 27449478119]),
]

private theorem threeOnceBlock71 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨1193, 1, false⟩], 1195, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock71Rows.lookup n).getD [])) (fuel := 8)
  · exact (show 1 < 1195 by decide)
  · exact ⟨597, rfl⟩
  · decide +kernel

private def threeOnceBlock72Rows : List (Nat × List Nat) := [
    (173952562546875, [1, 35, 37, 49, 245, 4625, 115625, 8385125, 100296973, 7336984375]),
    (243533587565625, [1, 25, 49, 625, 12005, 276605, 54096035, 10271778125]),
    (177342249328125, [1, 5, 35, 245, 1813, 23125, 239575, 21390625, 102251387, 1467396875]),
    (248279149059375, [1, 259, 343, 1813, 115625, 469567, 73036705, 2054355625]),
    (177650402671875, [35, 125, 15625, 469567, 10451945, 1048140625]),
    (248710563740625, [1, 35, 5765, 34225, 1500625, 1381149875]),
    (1254338185734375, [1, 7, 25, 625, 2401, 16807, 239575, 2347835, 97732705, 1950380075, 19113724735, 95568623675]),
    (6630073267453125, [1, 7, 37, 49, 185, 6845, 67081, 1772855, 49863625, 434349475, 10858736875, 184091996875]),
    (895955846953125, [259, 343, 214375, 8385125, 58695875, 10271778125]),
    (9282102574434375, [1, 25, 37, 49, 343, 239575, 44321375, 1246590625, 10858736875, 257728795625]),
    (1756073460028125, [35, 245, 259, 6125, 2941225, 41925625, 410871125, 8726134375]),
    (1262966479359375, [1, 7, 175, 343, 8197, 286895, 7582225, 200387375, 6275828125, 96226017475]),
    (6675679962328125, [25, 175, 5855, 216635, 8015495, 1482866575, 15202231625, 101724647045]),
    (4510594569140625, [1, 5, 25, 35, 625, 47915, 2008265, 11739175, 640390625, 16924609375]),
    (1056381248092734375, [49, 175, 1813, 67081, 1197875, 67190809, 549862957, 5240703125, 96226017475, 1227372671875]),
    (9345951947259375, [1, 7, 49, 259, 343, 4625, 50653, 621859, 14861161, 351446375, 19245203495, 142414505863]),
    (1273751846390625, [25, 37, 49, 925, 21875, 469567, 14177905, 149734375, 13114562125, 71902446875]),
    (6732688330921875, [1, 5, 25, 35, 21875, 354571, 3286969, 70889525, 1551248125, 20518669199]),
    (9425763663290625, [5, 35, 37, 1295, 9583, 88837, 38234875, 27173372723]),
    (1280223066609375, [1, 5, 25, 37, 49, 625, 47915, 239575, 10178525, 115043915, 2636237975, 71902446875]),
    (33834466760390625, [5, 35, 37, 1187, 67081, 578125, 192145625, 1551248125, 25390671875, 487704025375]),
    (66315554850365625, [259, 343, 16807, 1500625, 161061481, 4026537025, 54293684375, 532078106875]),
]

private def threeOnceBlock72Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1195, 1⟩ : Box)
private def threeOnceBlock72Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨1193, 1, false⟩], 1195, 0⟩ : Box)
private theorem threeOnceBlock72 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1125, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock72Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock72Cut0 || boxEqual b threeOnceBlock72Cut1) (fuel := 40)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (rfl | rfl)
    · exact threeOnceBlock70
    · exact threeOnceBlock71
  · exact (show 1 < 1125 by decide)
  · exact ⟨562, rfl⟩
  · decide +kernel

private theorem threeOnceBlock73 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1123, 1, false⟩], 1125, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1125 by decide)
  · exact ⟨562, rfl⟩
  · decide +kernel

private theorem threeOnceBlock74 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨1123, 1, false⟩], 1125, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1125 by decide)
  · exact ⟨562, rfl⟩
  · decide +kernel

private theorem threeOnceBlock75 : (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 2, false⟩, ⟨1123, 1, false⟩], 1125, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1125 by decide)
  · exact ⟨562, rfl⟩
  · decide +kernel

private def threeOnceBlock76Rows : List (Nat × List Nat) := [
    (32695069771875, [30625, 5665625, 71172941, 1683143875]),
    (32756700440625, [5, 7, 37, 49, 175, 259, 30625, 1133125, 50933645, 1595164375]),
    (32941592446875, [5, 37, 1295, 52381, 366667, 3340625, 24720625, 1280528375]),
    (33496268465625, [1, 25, 37, 49, 5435, 88837, 679375, 293479375]),
    (33619529803125, [5, 7, 37, 49, 925, 3125, 171125, 469567, 2619491, 65487275]),
    (168405802359375, [343, 7651, 161875, 6694625, 82174225, 513236731, 3592657117, 12830918275]),
    (235768123303125, [1, 175, 625, 4625, 855625, 39659375, 126378125, 935198125, 4675990625, 17963285585]),
    (1246202937459375, [35, 245, 12691, 88837, 469567, 12409985, 410871125, 45824708125]),
    (36813508395759375, [1, 37, 125, 343, 5465, 12691, 67081, 855625, 11739175, 126378125, 513236731, 12830918275]),
    (169022109046875, [5, 35, 49, 185, 109375, 3428125, 17140625, 487270945, 2575574995, 12877874975]),
    (236630952665625, [245, 343, 12691, 1071875, 39659375, 575219575, 3605804993, 18029024965]),
    (1250763606946875, [7, 37, 185, 259, 6845, 12691, 376271, 310249625, 3040446325, 34728963125]),
    (169946569078125, [5, 7, 35, 185, 5515, 28328125, 1388078125, 12948310025]),
    (237925196709375, [5, 25, 37, 49, 8575, 137875, 1677025, 35709625, 1849758575, 18127634035]),
    (1257604611178125, [1, 7, 37, 49, 1295, 60025, 1586375, 55870259, 6606280625, 19163498837]),
    (170871029109375, [1, 7, 25, 35, 37, 4375, 214375, 41925625, 410871125, 12315029125]),
    (239219440753125, [5, 37, 875, 21875, 809375, 16434845, 520749803, 17241040775]),
    (1264445615409375, [1, 7, 25, 49, 625, 9065, 1071875, 33963125, 520749803, 13018745075]),
    (172103642484375, [1, 5, 25, 37, 175, 343, 1813, 27925, 1197875, 11739175, 354396175, 10271778125]),
    (240945099478125, [1, 5, 25, 35, 37, 625, 12691, 67081, 469567, 5989375, 410871125, 14380489375]),
    (52635248657751834375, [7, 25, 37, 185, 343, 2401, 12691, 115625, 8864275, 3899028125, 3096760354933, 21677322484531]),
    (173028102515625, [5, 35, 37, 925, 207755, 4913125, 129846875, 8907495625]),
    (242239343521875, [1, 5, 37, 343, 6845, 115625, 855625, 8385125, 82174225, 12470493875]),
]

private def threeOnceBlock76Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1125, 1⟩ : Box)
private def threeOnceBlock76Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1123, 1, false⟩], 1125, 0⟩ : Box)
private def threeOnceBlock76Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨1123, 1, false⟩], 1125, 0⟩ : Box)
private def threeOnceBlock76Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 2, false⟩, ⟨1123, 1, false⟩], 1125, 0⟩ : Box)
private theorem threeOnceBlock76 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1053, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock76Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock76Cut0 || boxEqual b threeOnceBlock76Cut1 || boxEqual b threeOnceBlock76Cut2 || boxEqual b threeOnceBlock76Cut3) (fuel := 42)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock72
    · exact threeOnceBlock73
    · exact threeOnceBlock74
    · exact threeOnceBlock75
  · exact (show 1 < 1053 by decide)
  · exact ⟨526, rfl⟩
  · decide +kernel

private theorem threeOnceBlock77 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1051, 1, false⟩], 1053, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 1053 by decide)
  · exact ⟨526, rfl⟩
  · decide +kernel

private def threeOnceBlock78Rows : List (Nat × List Nat) := [
    (29798428340625, [37, 259, 343, 2401, 63455, 894475, 22361875, 85905379, 1158345125, 5791725625]),
    (29921689678125, [5, 7, 35, 185, 259, 34225, 179635, 4490875, 16434845, 166162375, 830811875, 5815683125]),
    (30106581684375, [34225, 1500625, 16434845, 167189125, 458766959, 5851619375]),
    (30291473690625, [1, 7, 37, 125, 6475, 115625, 469567, 33643175, 235502225, 5887555625]),
    (30537996365625, [1, 37, 991, 12691, 317275, 3286969, 88037467, 5614634375]),
    (30722888371875, [1, 5, 259, 1813, 1807561, 32277875, 1068659375, 4265290625]),
    (31092672384375, [1, 5, 25, 37, 3125, 115625, 1829317, 34533025, 338423645, 4316628125]),
    (31215933721875, [7, 25, 875, 5065, 12691, 67081, 2220925, 12855983, 117128125, 4333740625]),
    (31400825728125, [5, 25, 35, 37, 875, 7133, 12691, 127375, 6241375, 293479375, 478488773, 3349421411]),
    (31462456396875, [1, 49, 259, 343, 1813, 161875, 4722125, 174718625, 479427907, 3355995349]),
    (31770609740625, [1, 7, 25, 125, 343, 3125, 50519, 469567, 61885775, 3388865039]),
    (31832240409375, [5, 49, 185, 1813, 36155, 645625, 4777625, 23888125, 883860625, 2425313555]),
    (32017132415625, [35, 245, 259, 6125, 3286969, 69697159, 487880113, 2439400565]),
    (32325285759375, [1, 7, 25, 35, 37, 7343, 257005, 13312859, 93190013, 2329750325]),
    (32386916428125, [1, 25, 37, 175, 1813, 47915, 1133125, 16434845, 251793325, 2054355625]),
]

private def threeOnceBlock78Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 1053, 1⟩ : Box)
private def threeOnceBlock78Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨1051, 1, false⟩], 1053, 0⟩ : Box)
private theorem threeOnceBlock78 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 961, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock78Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock78Cut0 || boxEqual b threeOnceBlock78Cut1) (fuel := 50)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (rfl | rfl)
    · exact threeOnceBlock76
    · exact threeOnceBlock77
  · exact (show 1 < 961 by decide)
  · exact ⟨480, rfl⟩
  · decide +kernel

private def threeOnceBlock79Rows : List (Nat × List Nat) := [
    (27025048246875, [1, 25, 35, 37, 49, 8575, 2347835, 11739175, 58830037, 294150185, 1470750925, 10295256475]),
    (37835067545625, [1, 7, 25, 35, 37, 49, 1813, 2401, 153475, 3286969, 73698695, 1391250875]),
    (27148309584375, [5, 37, 49, 30835, 5704475, 82174225, 1477459025, 10342213175]),
    (38007633418125, [7, 37, 185, 259, 1813, 34225, 335405, 3286969, 23008783, 1055327875]),
    (27209940253125, [35, 925, 3125, 115625, 1208827, 27041875, 1400769125, 10365691525]),
    (38093916354375, [5, 35, 37, 343, 12691, 110375, 1677025, 16434845, 115043915, 755516875]),
    (27333201590625, [175, 343, 12691, 239575, 11739175, 82174225, 1062515125, 10412648225]),
    (38266482226875, [5, 7, 37, 49, 343, 9583, 420175, 3286969, 82174225, 416505929]),
    (27949508278125, [1, 5, 125, 259, 343, 6845, 12691, 239575, 2834375, 11739175, 155210375, 10271778125]),
    (1447784528806875, [7, 175, 625, 50653, 354571, 38887625, 434349475, 2251171279]),
    (28072769615625, [1, 911, 34225, 115625, 1247159, 16434845, 82174225, 10116313375]),
    (10179186262625625, [175, 1369, 6845, 50653, 2347835, 23008783, 2023262675, 66986399375]),
    (28319292290625, [1, 7, 37, 1295, 6845, 171125, 574375, 4278125, 2054355625, 7705929875]),
    (28627445634375, [5, 37, 343, 63455, 1203055, 16434845, 1394080625, 7789781125]),
    (28873968309375, [5, 35, 37, 125, 625, 242683, 8493905, 83240269, 801720625, 7856862125]),
    (28997229646875, [12005, 1288229, 30464875, 161028625, 441862547, 7890402625]),
    (29182121653125, [7, 25, 185, 8575, 88837, 335405, 2347835, 16434845, 226877525, 7940713375]),
    (29367013659375, [1, 5, 37, 185, 171125, 3286969, 286019125, 7559076875]),
]

private def threeOnceBlock79Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 961, 1⟩ : Box)
private theorem threeOnceBlock79 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 865, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock79Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock79Cut0) (fuel := 49)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock78
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private theorem threeOnceBlock80 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private theorem threeOnceBlock81 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private def threeOnceBlock82Rows : List (Nat × List Nat) := [
    (26593633565625, [49, 1295, 9583, 317275, 185005625, 410871125, 2054355625, 10271778125]),
    (37231086991875, [1, 175, 12005, 107875, 2347835, 19956875, 115043915, 2683321585]),
    (196792888385625, [1, 7, 25, 37, 343, 4625, 50653, 3286969, 221606875, 2171747375]),
]

private theorem threeOnceBlock82 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 4, false⟩, ⟨37, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock82Rows.lookup n).getD [])) (fuel := 4)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private def threeOnceBlock83Rows : List (Nat × List Nat) := [
    (4985921101875, [1, 5, 7, 49, 343, 4625, 171125, 34685875, 193816175, 410871125]),
    (17806861078125, [7, 25, 37, 1295, 32375, 67081, 335405, 1677025, 39659375, 467703125]),
    (4998247235625, [1, 7, 25, 245, 1813, 34225, 239575, 5251225, 194295325, 410871125]),
    (17850882984375, [1, 5, 25, 35, 37, 875, 115625, 2347835, 18754375, 380818837]),
    (5059877904375, [35, 925, 6845, 12691, 55523125, 410871125]),
    (668626723078125, [175, 3125, 109375, 1266325, 21390625, 930295625, 2171747375, 17561703125]),
    (90354962578125, [5, 25, 37, 625, 9583, 855625, 125715625, 1048140625]),
    (5072204038125, [5, 7, 37, 49, 259, 42875, 26644625, 410871125]),
    (670255533609375, [1, 5, 25, 37, 259, 6475, 67081, 855625, 8864275, 293479375, 2171747375, 14298784717]),
    (90575072109375, [7, 49, 259, 1369, 12691, 171125, 11739175, 630109375]),
    (5096856305625, [7, 25, 35, 37, 49, 343, 1813, 764975, 11739175, 367340995]),
    (673513154671875, [1, 25, 343, 23125, 67081, 578125, 21390625, 62049925, 1108034375, 7756240625]),
    (376348228995703125, [625, 23125, 115625, 1197875, 23407470025, 866812296875]),
    (2275382279296875, [25, 125, 875, 3125, 15625, 1013075, 64609375, 534765625]),
    (5109182439375, [37, 185, 625, 9583, 214711, 1677025, 55610149, 293479375]),
    (675141965203125, [1, 5, 125, 1369, 45325, 8385125, 62049925, 4965191875]),
    (5170813108125, [1, 7, 37, 49, 625, 2401, 34225, 239575, 5432525, 201003425]),
    (17082150446484375, [7, 25, 185, 9583, 239575, 26796875, 2294140625, 54293684375]),
    (2866384844920078125, [1, 5, 35, 37, 125, 1369, 9583, 78125, 855625, 35972125, 1487425345, 37185633625, 271468421875, 5583413381875]),
    (126407913303984375, [1, 7, 25, 49, 259, 1369, 47915, 578125, 4278125, 717869375, 2425234375, 29283765625]),
    (5257096044375, [5, 49, 343, 30625, 746375, 3945125]),
    (26408741559375, [1, 5, 7, 35, 125, 343, 158545, 5249125, 19818125, 146654125, 2816932433, 10271778125]),
    (36972238183125, [35, 259, 925, 9583, 226625, 1677025, 29330825, 82174225, 410871125, 2876097875]),
    (195424687539375, [5, 7, 125, 4625, 12691, 88837, 2347835, 31658125, 86869895, 5426202625]),
    (26470372228125, [35, 49, 125, 925, 21875, 115625, 855625, 51561475, 2823506371, 10271778125]),
    (37058521119375, [7, 175, 343, 30065, 751625, 36829625, 293479375, 2876097875]),
    (195880754488125, [1, 25, 185, 1369, 12691, 300125, 3286969, 12409985, 1440564475, 3040446325]),
]

private def threeOnceBlock83Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 865, 1⟩ : Box)
private def threeOnceBlock83Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private def threeOnceBlock83Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private def threeOnceBlock83Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 4, false⟩, ⟨37, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private theorem threeOnceBlock83 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 809, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock83Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock83Cut0 || boxEqual b threeOnceBlock83Cut1 || boxEqual b threeOnceBlock83Cut2 || boxEqual b threeOnceBlock83Cut3) (fuel := 32)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock79
    · exact threeOnceBlock80
    · exact threeOnceBlock81
    · exact threeOnceBlock82
  · exact (show 1 < 809 by decide)
  · exact ⟨404, rfl⟩
  · decide +kernel

private def threeOnceBlock84Rows : List (Nat × List Nat) := [
    (4369614414375, [1, 5, 25, 175, 4963, 88837, 335405, 3286969, 24265525, 2054355625]),
    (3121153153125, [1, 5, 35, 37, 125, 343, 47915, 469567, 6794347, 849293375]),
    (4431245083125, [1, 5, 25, 1369, 176155, 8631595, 241156195, 1688093365]),
    (3165175059375, [1, 7, 37, 125, 1813, 17975, 246617, 6165425, 123038875, 615194375]),
    (4480549618125, [7, 259, 2401, 161875, 469567, 32951275, 82174225, 1706876045]),
    (3200392584375, [1, 5, 185, 259, 6125, 115625, 32951275, 622039375]),
    (4517528019375, [5, 35, 37, 12005, 67081, 3286969, 11739175, 1720963055]),
    (3226805728125, [1, 5, 125, 733, 23125, 189847, 1677025, 9302503, 232562575, 344192611]),
    (4554506420625, [1, 25, 37, 259, 5173, 300125, 7931875, 1641263575]),
    (3253218871875, [125, 625, 6845, 47915, 253477, 5989375, 167475875, 347010013]),
    (4579158688125, [5, 25, 49, 343, 5201, 12691, 67081, 469567, 3436375, 11739175, 330029455, 1246029575]),
    (3270827634375, [5, 49, 185, 343, 5201, 12691, 92875, 6735295, 120273125, 348888281]),
    (4628463223125, [5, 37, 259, 42875, 972545, 35984165, 179920825, 1259445775]),
    (3306045159375, [25, 125, 245, 1813, 23125, 1586375, 32199125, 352644817]),
    (4665441624375, [5, 37, 1295, 26495, 1817557, 36271655, 82174225, 1269507925]),
    (3332458303125, [1, 5, 35, 37, 125, 343, 5299, 1298255, 24507875, 293479375]),
    (4690093891875, [5, 35, 37, 343, 12691, 335405, 55523125, 1276216025]),
    (3350067065625, [7, 37, 1295, 19025, 67081, 1586375, 17598125, 255243205]),
    (4739398426875, [1, 5, 49, 343, 6845, 88837, 335405, 3556625, 58695875, 1153980625]),
    (3385284590625, [1, 175, 5383, 12691, 711325, 184233175]),
    (4764050694375, [7, 25, 37, 49, 259, 3865, 47915, 946925, 231996625, 925957375]),
    (3402893353125, [1, 5, 25, 35, 259, 3125, 12691, 483125, 7407659, 132279625]),
    (4850333630625, [1, 5, 25, 35, 37, 2401, 145595, 2347835, 11739175, 942727625]),
    (17322620109375, [25, 35, 37, 49, 925, 1813, 23125, 269941, 1677025, 12296875, 209628125, 1467396875]),
    (128187388809375, [5, 25, 35, 1369, 12691, 3443125, 942727625, 3366884375]),
    (4911964299375, [1, 5, 35, 37, 1813, 9583, 47915, 1677025, 129014375, 681933125]),
    (17542729640625, [6475, 153125, 1197875, 12453125, 92153125, 1048140625]),
    (129816199340625, [5, 7, 49, 175, 625, 1813, 63455, 354571, 11739175, 221606875]),
]

private def threeOnceBlock84Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 809, 1⟩ : Box)
private theorem threeOnceBlock84 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 707, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock84Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock84Cut0) (fuel := 52)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock83
  · exact (show 1 < 707 by decide)
  · exact ⟨353, rfl⟩
  · decide +kernel

private def threeOnceBlock85Rows : List (Nat × List Nat) := [
    (566121714375, [1, 5, 7, 185, 343, 1813, 23791, 335405, 1197875, 27568625]),
    (18743218921875, [49, 259, 2401, 9065, 63455, 3109295, 104085625, 1020039125]),
    (569643466875, [1, 5, 185, 343, 12691, 404375, 2992375, 14961875]),
    (18859817484375, [7, 25, 37, 49, 9065, 226625, 38836175, 733131875]),
    (574926095625, [7, 37, 49, 175, 9065, 81625, 469567, 1677025]),
    (19034715328125, [1, 1295, 12691, 88837, 444185, 2220925, 29597225, 207180575]),
    (4061461070625, [1, 5, 35, 49, 1225, 4625, 34225, 3286969, 11739175, 58695875, 563856875, 2166112571]),
    (2901043621875, [1, 25, 875, 1813, 24383, 1677025, 309444653, 1105159475]),
    (21467722801875, [1, 49, 185, 659, 1813, 50653, 253265, 310249625]),
    (96048065859375, [5, 25, 37, 3295, 24383, 621859, 2220925, 11104625, 77732375, 409805081]),
    (88613945561859375, [1, 35, 245, 8575, 45325, 4353013, 14059847375, 332496390625]),
    (941271045421875, [245, 21875, 121915, 4117715, 262609375, 1045421125]),
    (4073787204375, [1, 7, 343, 1813, 9583, 413125, 4524545, 31671815, 565568125, 2172686509]),
    (2909848003125, [35, 37, 245, 925, 12691, 469567, 4524545, 58695875, 221702705, 1108513525]),
    (21532875223125, [1, 5, 35, 37, 1813, 45325, 904909, 113113625]),
    (674376935859375, [1, 5, 35, 37, 49, 1715, 12691, 45325, 226723, 11109427, 209718775, 6943391875]),
    (481697811328125, [1, 7, 49, 185, 343, 4627, 161945, 1587061, 11109427, 58721257]),
    (63680450657578125, [1, 49, 343, 82625, 317275, 76461175, 792137773, 38814750877]),
    (4147744006875, [1, 5, 7, 35, 49, 925, 4711, 47915, 335405, 1677025, 11739175, 59787301, 316018591, 2212130137]),
    (2962674290625, [35, 9065, 214375, 15563125, 115167125, 1128637825]),
    (4172396274375, [5, 35, 125, 343, 25049, 829325, 317896859, 2225278013]),
    (2980283053125, [5, 25, 35, 49, 343, 4739, 25049, 1161055, 78278125, 1135345925]),
    (4209374675625, [1, 7, 25, 35, 37, 343, 1813, 45325, 884485, 6545189, 204985375, 2244999827]),
    (3006696196875, [1, 5, 49, 1295, 21875, 85375, 2134375, 1145408075]),
    (4258679210625, [25, 185, 343, 3455, 25567, 88837, 469567, 8769481, 61386367, 2271295579]),
    (3041913721875, [1, 25, 37, 1225, 1813, 9583, 2347835, 8769481, 219237025, 827731625]),
    (4320309879375, [1, 37, 175, 1295, 12691, 88837, 648425, 22694875, 119958625, 2054355625]),
    (3085935628125, [1, 7, 25, 37, 185, 259, 1813, 129685, 1270913, 23991725, 81053125, 839710375]),
]

private def threeOnceBlock85Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 707, 1⟩ : Box)
private theorem threeOnceBlock85 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 643, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock85Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock85Cut0) (fuel := 34)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock84
  · exact (show 1 < 643 by decide)
  · exact ⟨321, rfl⟩
  · decide +kernel

private theorem threeOnceBlock86 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 1, true⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 643 by decide)
  · exact ⟨321, rfl⟩
  · decide +kernel

private theorem threeOnceBlock87 : (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 643 by decide)
  · exact ⟨321, rfl⟩
  · decide +kernel

private def threeOnceBlock88Rows : List (Nat × List Nat) := [
    (18684919640625, [5, 7, 125, 1715, 161875, 3109295, 284722585, 1016866375]),
]

private theorem threeOnceBlock88 : (⟨[⟨3, 1, true⟩, ⟨5, 5, false⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock88Rows.lookup n).getD [])) (fuel := 3)
  · exact (show 1 < 643 by decide)
  · exact ⟨321, rfl⟩
  · decide +kernel

private def threeOnceBlock89Rows : List (Nat × List Nat) := [
    (502730169375, [5, 25, 175, 4625, 161875, 3697225, 27359465, 191516255]),
    (475555565625, [1, 5, 25, 49, 259, 8575, 161875, 528175, 24481625, 92430625]),
    (508012798125, [1, 5, 25, 35, 37, 49, 343, 32375, 106745, 1197875, 11739175, 193528685]),
    (480552646875, [5, 35, 37, 259, 6125, 32375, 7931875, 93401875]),
    (516817179375, [1, 5, 35, 37, 259, 6845, 152033, 1677025, 37248085, 140630525]),
    (488881115625, [1, 5, 175, 1295, 9065, 760165, 5665625, 67871875]),
    (522099808125, [1, 25, 49, 4375, 14825, 1197875, 20295425, 142067975]),
    (493878196875, [1, 25, 37, 1715, 6475, 317275, 2220925, 55523125]),
    (527382436875, [1, 5, 25, 35, 259, 1369, 12691, 47915, 3878525, 143505425]),
    (498875278125, [37, 175, 343, 9065, 63455, 226625, 1871875, 39659375]),
    (529143313125, [1, 7, 25, 35, 37, 49, 1813, 105175, 5759383, 136201625]),
    (500540971875, [1, 25, 37, 185, 2401, 23125, 317275, 36075025]),
    (534425941875, [7, 25, 3035, 9583, 75875, 1197875, 20774575, 103872875]),
    (505538053125, [5, 7, 49, 1225, 6475, 75875, 444185, 19651625]),
    (539708570625, [5, 37, 343, 23125, 113405, 567025, 4195985, 104899625]),
    (510535134375, [7, 37, 49, 175, 925, 23125, 161875, 3754625]),
    (543230323125, [35, 259, 1715, 12691, 47915, 1133125, 39151735, 58695875]),
    (2569332609375, [1, 5, 185, 875, 4625, 15625, 115625, 1928125, 28328125, 198296875]),
    (3597065653125, [7, 343, 1813, 9065, 300125, 1133125, 39659375, 277615625]),
    (544991199375, [7, 245, 1813, 5307925, 29659385, 58695875]),
    (2577661078125, [7, 25, 37, 49, 259, 1813, 15625, 115625, 4046875, 198296875]),
    (3608725509375, [1, 5, 25, 35, 259, 1295, 4625, 386875, 4008025, 277615625]),
    (555556456875, [1, 7, 37, 1715, 15775, 335405, 2347835, 58695875]),
    (2627631890625, [1, 35, 37, 343, 1813, 1071875, 4085725, 40040105]),
    (3678684646875, [1, 5, 7, 125, 875, 23347, 5720015, 56056147]),
    (564360838125, [1715, 6845, 34225, 785225, 2964625, 30713515]),
]

private def threeOnceBlock89Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 627, 1⟩ : Box)
private def threeOnceBlock89Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 643, 1⟩ : Box)
private def threeOnceBlock89Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 1, true⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box)
private def threeOnceBlock89Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box)
private def threeOnceBlock89Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 5, false⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box)
private theorem threeOnceBlock89 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 571, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock89Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock89Cut0 || boxEqual b threeOnceBlock89Cut1 || boxEqual b threeOnceBlock89Cut2 || boxEqual b threeOnceBlock89Cut3 || boxEqual b threeOnceBlock89Cut4) (fuel := 41)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((rfl | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock62
    · exact threeOnceBlock85
    · exact threeOnceBlock86
    · exact threeOnceBlock87
    · exact threeOnceBlock88
  · exact (show 1 < 571 by decide)
  · exact ⟨285, rfl⟩
  · decide +kernel

private theorem threeOnceBlock90 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 571 by decide)
  · exact ⟨285, rfl⟩
  · decide +kernel

private theorem threeOnceBlock91 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 1, true⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 571 by decide)
  · exact ⟨285, rfl⟩
  · decide +kernel

private theorem threeOnceBlock92 : (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 571 by decide)
  · exact ⟨285, rfl⟩
  · decide +kernel

private def threeOnceBlock93Rows : List (Nat × List Nat) := [
    (473889871875, [35, 49, 343, 12691, 1031597, 121979375]),
]

private theorem threeOnceBlock93 : (⟨[⟨3, 1, true⟩, ⟨5, 5, false⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock93Rows.lookup n).getD [])) (fuel := 1)
  · exact (show 1 < 571 by decide)
  · exact ⟨285, rfl⟩
  · decide +kernel

private def threeOnceBlock94Rows : List (Nat × List Nat) := [
    (432295119375, [5, 7, 125, 9065, 47915, 890183, 16804475, 420111875]),
    (81785563125, [1, 5, 35, 37, 125, 2401, 85925, 317275, 2270875, 22254575]),
    (58418259375, [1, 5, 25, 37, 1715, 18167, 317275, 5665625]),
    (439338624375, [25, 37, 49, 499, 92315, 3231025, 119547925, 293479375]),
    (83118118125, [37, 245, 1813, 6475, 63455, 461575, 3231025, 16155125]),
    (59370084375, [25, 35, 245, 2495, 45325, 2183125]),
    (442860376875, [1, 5, 23125, 130277, 688607, 3443035, 107830625, 293479375]),
    (83784395625, [1, 5, 35, 503, 2515, 214375, 911939, 16284625]),
    (59845996875, [7, 3521, 24647, 317275]),
    (448143005625, [5, 7, 49, 343, 3563, 18833, 470825, 8385125, 87102625, 293479375]),
    (84783811875, [7, 343, 1295, 6475, 63625, 226625, 1586375, 11770625]),
    (302799328125, [5, 175, 1295, 4625, 45325, 470825, 1590625, 16478875]),
    (458708263125, [7, 25, 125, 875, 23125, 4992743, 58695875, 293479375]),
    (86782644375, [1, 7, 25, 37, 49, 521, 1813, 161875, 1250921, 4722865]),
    (4036942653515625, [5, 25, 35, 49, 343, 1813, 9065, 65125, 1133125, 16867375, 465521315, 11638032875]),
    (460469139375, [35, 245, 8575, 47915, 335405, 16016875, 41925625, 293479375]),
    (87115783125, [1, 25, 185, 8575, 135457, 4740995]),
    (476317025625, [7, 185, 875, 9583, 338125, 1197875, 8385125, 293479375]),
    (450570159375, [1, 35, 343, 2705, 132545, 2502125, 24520825, 171645775]),
    (630798223125, [7, 25, 125, 925, 4625, 500425, 1586375, 17514875]),
    (481599654375, [5, 25, 125, 259, 469567, 3744215, 26209505, 256853149]),
    (455567240625, [1, 5, 35, 37, 125, 343, 12005, 1071875, 7931875, 173549425]),
    (4464558958125, [5, 1715, 6475, 32375, 1313347, 21765065]),
    (490404035625, [1, 7, 25, 37, 185, 2785, 69625, 239575, 1677025, 12880625, 58695875, 186820585]),
    (463895709375, [1, 245, 625, 69625, 348125, 3606575, 25246025, 126230125]),
    (495686664375, [7, 37, 49, 4375, 469567, 13019375, 41925625, 188833015]),
    (468892790625, [25, 35, 245, 1813, 45325, 520775, 11104625, 127589875]),
    (500969293125, [35, 875, 32375, 1133125, 36105895, 190845445]),
]

private def threeOnceBlock94Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 571, 1⟩ : Box)
private def threeOnceBlock94Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box)
private def threeOnceBlock94Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 1, true⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box)
private def threeOnceBlock94Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, true⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box)
private def threeOnceBlock94Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 5, false⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨569, 1, false⟩], 571, 0⟩ : Box)
private theorem threeOnceBlock94 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 489, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock94Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock94Cut0 || boxEqual b threeOnceBlock94Cut1 || boxEqual b threeOnceBlock94Cut2 || boxEqual b threeOnceBlock94Cut3 || boxEqual b threeOnceBlock94Cut4) (fuel := 46)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((rfl | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock89
    · exact threeOnceBlock90
    · exact threeOnceBlock91
    · exact threeOnceBlock92
    · exact threeOnceBlock93
  · exact (show 1 < 489 by decide)
  · exact ⟨244, rfl⟩
  · decide +kernel

private theorem threeOnceBlock95 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨487, 1, false⟩], 489, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 489 by decide)
  · exact ⟨244, rfl⟩
  · decide +kernel

private def threeOnceBlock96Rows : List (Nat × List Nat) := [
    (57942346875, [1, 7, 2435, 119315, 1586375, 6180517]),
]

private theorem threeOnceBlock96 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 1, true⟩, ⟨487, 1, false⟩], 489, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock96Rows.lookup n).getD [])) (fuel := 2)
  · exact (show 1 < 489 by decide)
  · exact ⟨244, rfl⟩
  · decide +kernel

private def threeOnceBlock97Rows : List (Nat × List Nat) := [
    (81119285625, [1, 7, 25, 37, 185, 2435, 63455, 882931, 4414655, 22073275]),
]

private theorem threeOnceBlock97 : (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨487, 1, false⟩], 489, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock97Rows.lookup n).getD [])) (fuel := 1)
  · exact (show 1 < 489 by decide)
  · exact ⟨244, rfl⟩
  · decide +kernel

private def threeOnceBlock98Rows : List (Nat × List Nat) := [
    (9732410625, [25, 245, 2045, 10225, 226625, 3707585]),
    (3528972092625, [1, 7, 25, 35, 37, 343, 701435, 3919447, 27436129, 254340331]),
    (18653138203875, [7, 25, 49, 343, 12691, 105931, 17373979, 310249625]),
    (9970366875, [875, 6475, 161875, 2713025]),
    (133764436068375, [185, 2933, 16807, 1266325, 8864275, 410871125]),
    (10017958125, [25, 185, 2105, 10525, 77885, 2578625]),
    (396085434110653875, [1, 5, 7, 4625, 52625, 2100875, 28241101, 261802639, 7599207875, 2508854689537]),
    (10255914375, [5, 25, 343, 2155, 15947, 1586375]),
    (10303505625, [35, 245, 1295, 30625, 226625, 1133125]),
    (10446279375, [5, 175, 185, 752885]),
    (10541461875, [185, 925, 9065, 317275]),
    (395316718125, [7, 25, 37, 125, 875, 3143, 16613, 1197875, 11739175, 537845875]),
    (74789649375, [5, 7, 125, 449, 22001, 226625, 11104625, 39887813]),
    (53421178125, [5, 259, 625, 22001, 226625, 1133125, 4070185, 20350925]),
    (402360223125, [5, 35, 185, 6125, 23125, 855625, 10568125, 517838125]),
    (76122204375, [5, 35, 625, 3199, 23125, 118363, 5486285, 40598509]),
    (54373003125, [1, 5, 37, 457, 23125, 161875, 1133125, 20713525]),
    (405881975625, [7, 25, 125, 343, 4625, 226625, 1677025, 11739175, 110444075, 394443125]),
    (76788481875, [1, 25, 37, 49, 343, 16135, 88837, 444185, 2220925, 40953857]),
    (54848915625, [245, 63455, 317275, 19765375]),
    (407642851875, [1, 7, 37, 4375, 85655, 5989375, 110923225, 396154375]),
    (77121620625, [5, 35, 259, 1813, 42875, 161875, 1133125, 41131531]),
    (55086871875, [1, 5, 7, 49, 463, 16205, 4197095, 14989625]),
    (411164604375, [1, 25, 35, 49, 4375, 23125, 335405, 2347835, 100113125, 399576875]),
    (77787898125, [1, 5, 25, 37, 259, 17279, 161875, 2220925, 7931875, 29633485]),
    (55562784375, [25, 125, 6125, 32375, 2159875, 15119125]),
    (421729861875, [1, 25, 49, 925, 4625, 1586375, 58695875, 409844375]),
    (79786730625, [7, 25, 625, 4625, 17723, 444185, 1586375, 30394945]),
    (56990521875, [1, 7, 25, 37, 125, 3353, 12691, 124061, 443075, 11076875]),
    (428773366875, [7, 175, 625, 18019, 126133, 882931, 30902585, 416689375]),
]

private def threeOnceBlock98Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 489, 1⟩ : Box)
private def threeOnceBlock98Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨487, 1, false⟩], 489, 0⟩ : Box)
private def threeOnceBlock98Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 3, true⟩, ⟨37, 1, true⟩, ⟨487, 1, false⟩], 489, 0⟩ : Box)
private def threeOnceBlock98Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 4, false⟩, ⟨7, 4, false⟩, ⟨37, 1, true⟩, ⟨487, 1, false⟩], 489, 0⟩ : Box)
private theorem threeOnceBlock98 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 403, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock98Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock98Cut0 || boxEqual b threeOnceBlock98Cut1 || boxEqual b threeOnceBlock98Cut2 || boxEqual b threeOnceBlock98Cut3) (fuel := 47)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock94
    · exact threeOnceBlock95
    · exact threeOnceBlock96
    · exact threeOnceBlock97
  · exact (show 1 < 403 by decide)
  · exact ⟨201, rfl⟩
  · decide +kernel

private theorem threeOnceBlock99 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨401, 1, false⟩], 403, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 403 by decide)
  · exact ⟨201, rfl⟩
  · decide +kernel

private def threeOnceBlock100Rows : List (Nat × List Nat) := [
    (7448030625, [1, 5, 7, 37, 49, 1295, 15337, 161875, 567469, 13419875]),
    (55115426625, [1, 25, 37, 49, 259, 32375, 469567, 567469, 19861415, 20996353]),
    (10427242875, [5, 125, 259, 343, 12691, 536795]),
    (7543213125, [5, 25, 35, 37, 317, 39625, 108731, 13591375]),
    (55819777125, [1, 35, 37, 317, 343, 6845, 47915, 1466125, 15189055, 21264677]),
    (73923488625, [5, 37, 317, 343, 2401, 60025, 108731, 5327819]),
    (7876351875, [5, 185, 343, 2317, 1530875, 10716125]),
    (58285003875, [1, 25, 1369, 4625, 16219, 239575, 1677025, 22203811]),
    (8019125625, [1, 5, 25, 35, 37, 49, 2359, 87283, 610981, 10910375]),
    (59341529625, [1, 5, 37, 125, 343, 2359, 2064125, 16147355]),
    (8257081875, [25, 35, 37, 49, 925, 2429, 45325, 226625, 2246825, 8024375]),
    (61102405875, [35, 49, 9583, 595105, 3325301, 4403777]),
    (8304673125, [7, 25, 875, 2443, 2259775, 8070625]),
    (61454581125, [1, 245, 349, 1813, 9583, 239575, 1677025, 4429159]),
    (8399855625, [1, 5, 25, 49, 925, 2471, 17297, 91427, 1632625, 8163125]),
    (62158931625, [7, 25, 185, 9583, 47915, 2347835]),
    (8542629375, [1, 25, 185, 359, 1813, 314125, 650867, 8301875]),
    (442508201625, [5, 37, 259, 9065, 67081, 2347835, 120410395, 168574553]),
    (8732994375, [5, 35, 1295, 9175, 475265, 7931875]),
    (452369108625, [25, 37, 49, 925, 4625, 17983, 3286969, 4657597, 62802875, 172331089]),
    (8875768125, [1, 5, 25, 125, 625, 18277, 127939, 483035, 2415175, 4733743]),
    (459764788875, [25, 49, 125, 925, 2611, 239575, 1725125, 4733743, 25021213, 175148491]),
    (9018541875, [7, 25, 379, 8575, 2321375, 4809889]),
    (467160469125, [5, 25, 37, 1715, 2653, 70115, 2220925, 168346115]),
    (9113724375, [5, 35, 37, 1915, 9575, 70855, 1771375, 4860653]),
    (472090922625, [1, 7, 35, 37, 49, 1915, 9583, 656845, 17359475, 128460115]),
    (9256498125, [1, 5, 25, 245, 925, 4625, 1133125, 4936799]),
    (479486602875, [25, 259, 925, 4625, 19061, 359825, 16678375, 93194675]),
    (9446863125, [1, 5, 7, 185, 625, 23125, 161875, 5038327]),
    (489347509875, [5, 25, 35, 37, 925, 2779, 19453, 514115, 2717465, 58695875]),
    (9542045625, [1, 5, 7, 25, 35, 37, 49, 401, 6475, 23125, 1133125, 3635065]),
    (494277963375, [35, 245, 1369, 317275, 1854625, 35623637]),
]

private def threeOnceBlock100Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨37, 1, false⟩], 345, 1⟩ : Box)
private def threeOnceBlock100Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩], 403, 1⟩ : Box)
private def threeOnceBlock100Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, true⟩, ⟨401, 1, false⟩], 403, 0⟩ : Box)
private theorem threeOnceBlock100 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 313, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock100Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock100Cut0 || boxEqual b threeOnceBlock100Cut1 || boxEqual b threeOnceBlock100Cut2) (fuel := 50)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock61
    · exact threeOnceBlock98
    · exact threeOnceBlock99
  · exact (show 1 < 313 by decide)
  · exact ⟨156, rfl⟩
  · decide +kernel

private theorem threeOnceBlock101 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨37, 1, false⟩, ⟨311, 1, false⟩], 313, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 313 by decide)
  · exact ⟨156, rfl⟩
  · decide +kernel

private def threeOnceBlock102Rows : List (Nat × List Nat) := [
    (54763251375, [5, 37, 259, 9065, 317275, 2980313, 19734505, 20862191]),
    (10360615125, [1, 5, 25, 37, 875, 12691, 15239, 88837, 106673, 746711]),
]

private theorem threeOnceBlock102 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨311, 1, false⟩], 313, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock102Rows.lookup n).getD [])) (fuel := 3)
  · exact (show 1 < 313 by decide)
  · exact ⟨156, rfl⟩
  · decide +kernel

private def threeOnceBlock103Rows : List (Nat × List Nat) := [
    (1108876125, [5, 25, 175, 343, 11417, 12691, 79919, 1586375]),
    (29306011875, [1, 5, 7, 259, 5825, 60347, 67081, 1197875, 2232839, 11164195]),
    (1137430875, [35, 125, 1813, 11711, 12691, 1463875]),
    (30060673125, [5, 35, 625, 30625, 239575, 8385125]),
    (1146949125, [7, 25, 175, 259, 343, 12691, 295225, 1114625]),
    (30312226875, [1, 35, 185, 1813, 32375, 171125, 436933, 5989375]),
    (1194540375, [1, 49, 185, 925, 4625, 46435, 65009, 86093, 430465, 455063]),
    (157849978125, [1, 5, 1813, 855625, 2405333, 60133325]),
    (1223095125, [5, 7, 49, 257, 925, 88151, 332815, 465941]),
    (161623284375, [1, 7, 125, 259, 4625, 23125, 239575, 465941, 4278125, 29946875]),
    (1251649875, [1, 7, 37, 49, 1715, 1841, 48655, 68117, 90209, 476819]),
    (165396590625, [1, 25, 49, 1369, 9731, 68117, 360047, 6081875]),
    (1280204625, [1, 5, 49, 343, 1883, 9953, 13181, 461335]),
    (31296430921875, [7, 25, 49, 259, 1883, 34225, 115625, 2577827, 9206525, 340641425]),
    (227533511296875, [1, 7, 175, 269, 33625, 1841305, 18741499, 66933925]),
    (1289722875, [25, 245, 343, 1897, 66395, 350945]),
    (42721955080546875, [49, 185, 1897, 13279, 78125, 1266325, 29946875, 158290625, 791453125, 5796859375, 42896759375, 130200244055]),
    (1318277625, [1, 5, 35, 185, 925, 51245, 71743, 95011]),
    (1337314125, [7, 25, 175, 1967, 10397, 72779]),
    (1346832375, [1, 37, 125, 283, 343, 1813, 1981, 13867]),
    (6972118125, [5, 25, 125, 4625, 36625, 317275, 2656045, 13280225]),
    (51593674125, [1, 5, 25, 35, 49, 925, 12691, 171125, 2807819, 58695875]),
    (9760965375, [1, 7, 35, 37, 49, 293, 343, 4625, 14357, 317275, 703493, 3718463]),
    (7305256875, [1, 5, 35, 925, 15043, 317275, 556591, 13914775]),
    (54058900875, [1, 5, 925, 9583, 376075, 556591, 2941981, 3896137, 19480685, 20593867]),
    (10227359625, [49, 2149, 2401, 12691, 15043, 88837, 105301, 1586375]),
    (7400439375, [5, 25, 1555, 9065, 272125, 14096075]),
]

private def threeOnceBlock103Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 313, 1⟩ : Box)
private def threeOnceBlock103Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨37, 1, false⟩, ⟨311, 1, false⟩], 313, 0⟩ : Box)
private def threeOnceBlock103Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 3, false⟩, ⟨37, 1, false⟩, ⟨311, 1, false⟩], 313, 0⟩ : Box)
private theorem threeOnceBlock103 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 233, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock103Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock103Cut0 || boxEqual b threeOnceBlock103Cut1 || boxEqual b threeOnceBlock103Cut2) (fuel := 43)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock100
    · exact threeOnceBlock101
    · exact threeOnceBlock102
  · exact (show 1 < 233 by decide)
  · exact ⟨116, rfl⟩
  · decide +kernel

private def threeOnceBlock104Rows : List (Nat × List Nat) := [
    (86344125, [25, 35, 49, 1225, 4699, 32893, 45325, 230251]),
    (89063625, [5, 25, 37, 49, 1225, 9065, 33929, 237503]),
    (93142875, [1, 5, 37, 49, 6125, 226625]),
    (94502625, [245, 259, 36001, 180005]),
    (101301375, [5, 745, 3725, 130375]),
    (102661125, [5, 25, 125, 259, 1295, 32375, 39109, 45325]),
    (106740375, [1, 5, 35, 37, 125, 185, 259, 3925, 19625, 45325]),
    (110819625, [1, 25, 125, 20375]),
    (794773875, [1, 7, 175, 5845, 32375, 154475, 1586375, 2119397]),
    (567695625, [49, 875, 1813, 32375, 226625, 1133125]),
    (4200947625, [35, 37, 4625, 47915, 67081, 5406625]),
    (823328625, [5, 25, 37, 49, 6125, 12691, 1483475, 2195543]),
    (588091875, [7, 25, 259, 23125, 45325, 1133125]),
    (4351879875, [1, 5, 35, 37, 245, 259, 6845, 9583, 239575, 335405, 1657859, 1677025]),
    (851883375, [1, 5, 37, 1225, 1813, 63455, 1159025, 2271689]),
    (608488125, [1, 5, 35, 49, 6265, 9065, 165575, 827875]),
    (4502812125, [1, 7, 25, 259, 31325, 245051, 335405, 1715357]),
    (861401625, [1, 5, 25, 185, 1813, 22625, 1108625, 2297071]),
    (615286875, [1, 5, 37, 181, 1295, 4625, 9065, 45325, 46879, 837125]),
    (4553122875, [1, 7, 181, 259, 1813, 9583, 47915, 1734523]),
    (908992875, [5, 25, 259, 955, 7067, 317275, 346283, 2423981]),
    (649280625, [5, 7, 35, 49, 245, 259, 4775, 23875, 247345, 346283]),
    (918511125, [5, 25, 245, 965, 1813, 226625, 349909, 2449363]),
    (656079375, [5, 7, 185, 965, 4825, 24125, 178525, 349909]),
    (937547625, [1, 37, 1379, 36445, 357161, 2500127]),
    (669676875, [7, 175, 985, 1813, 9065, 9653, 51023, 357161]),
    (947065875, [5, 343, 1813, 42875, 257705, 2525509]),
    (676475625, [1, 5, 7, 125, 4625, 360787]),
    (1004175375, [1, 5, 25, 37, 49, 925, 1715, 1813, 54649, 72373, 382543, 1912715]),
    (26538920625, [7, 185, 245, 30625, 855625, 36107375]),
    (3586340625, [25, 35, 49, 1295, 39035, 54649, 273245, 1366225]),
    (151343574375, [25, 37, 49, 1055, 1813, 10339, 258475, 2181529]),
    (1061284875, [35, 49, 343, 1715, 1813, 2021495]),
    (28048243125, [1, 35, 37, 49, 1369, 1813, 57757, 1443925, 8385125, 14959063]),
    (18951515625, [1, 25, 37, 49, 245, 259, 39025, 1443925]),
    (845237596875, [1, 7, 49, 185, 5575, 161875, 404299, 12879811]),
    (1080321375, [5, 7, 175, 11123, 293965, 1586375]),
    (28551350625, [1, 7, 25, 125, 259, 1813, 11123, 310763, 5249375, 15227387]),
    (1089839625, [1, 185, 343, 11221, 226625, 1586375]),
    (28802904375, [7, 175, 1813, 9583, 11221, 1197875, 2194507, 15361549]),
]

private def threeOnceBlock104Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 127, 1⟩ : Box)
private def threeOnceBlock104Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 233, 1⟩ : Box)
private theorem threeOnceBlock104 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 123, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock104Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock104Cut0 || boxEqual b threeOnceBlock104Cut1) (fuel := 59)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (rfl | rfl)
    · exact threeOnceBlock60
    · exact threeOnceBlock103
  · exact (show 1 < 123 by decide)
  · exact ⟨61, rfl⟩
  · decide +kernel

private def threeOnceBlock105Rows : List (Nat × List Nat) := [
    (5574975, [1, 25, 41, 49, 1025, 2009, 53095, 74333]),
    (3982125, [5, 25, 1435, 1517]),
    (5846925, [1, 7, 25, 43, 185, 301, 45325, 77959]),
    (20881875, [1, 25, 35, 625, 1505, 1591, 7955, 11137]),
    (6644612625, [25, 185, 1075, 1591, 1849, 12943, 68413, 1710325, 2394455, 2531281]),
    (6390825, [1, 5, 7, 175, 1295, 11515, 12173, 85211]),
    (198457940625, [37, 1739, 12173, 81733, 450401, 8042875]),
    (7206675, [1, 53, 1295, 6475, 13727, 68635]),
    (8022525, [1, 25, 49, 59, 15281, 54575]),
    (8294475, [1, 37, 61, 259, 6475, 56425]),
    (9110325, [7, 37, 185, 9065, 16415, 17353]),
    (9654225, [1, 71, 259, 1813, 9065, 18389]),
    (9926175, [1, 49, 73, 259, 3577, 18907]),
    (10742025, [1, 25, 37, 79, 553, 1975]),
    (56429625, [49, 875, 6475, 21497, 107485, 537425]),
    (79001475, [1, 7, 25, 37, 2905, 317275]),
    (417579225, [5, 7, 35, 9583, 34225, 150479]),
    (60508875, [1, 5, 89, 3115, 45325, 576275]),
    (84712425, [1, 35, 89, 343, 45325, 161357]),
    (65947875, [7, 25, 245, 485, 2425, 17945, 89725, 448625]),
    (92327025, [1, 49, 97, 1813, 9065, 45325]),
    (68667375, [1, 5, 35, 37, 125, 245, 1295, 12625, 45325, 467125]),
    (3556970025, [1, 5, 7, 37, 49, 343, 4949, 26159, 866075, 3456725]),
    (672940275, [1, 5, 25, 35, 37, 3737, 26159, 317275]),
    (70027125, [7, 175, 259, 1295, 32375, 476375]),
    (3627405075, [5, 7, 721, 5047, 705035, 2347835]),
    (686265825, [5, 7, 35, 103, 3811, 88837]),
    (72746625, [1, 5, 35, 37, 925, 1813, 9065, 45325, 193991, 226625]),
    (3768275175, [1, 49, 185, 535, 131075, 335405]),
    (74106375, [1, 25, 37, 185, 4625, 32375, 197617, 226625]),
    (26870971575, [1, 7, 49, 1225, 6845, 261709, 1383319, 11739175]),
    (76825875, [1, 5, 175, 1295, 9065, 45325, 146335, 226625]),
    (3147848037075, [1, 7, 25, 49, 113, 6475, 12769, 67081, 335405, 30658369]),
    (50504853904575, [1, 5, 7, 25, 35, 37, 49, 4181, 20905, 1024345, 50192905, 434349475]),
]

private def threeOnceBlock105Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 39, 2⟩ : Box)
private def threeOnceBlock105Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨37, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock105Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 2, false⟩, ⟨37, 1, false⟩], 123, 1⟩ : Box)
private theorem threeOnceBlock105 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 33, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock105Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock105Cut0 || boxEqual b threeOnceBlock105Cut1 || boxEqual b threeOnceBlock105Cut2) (fuel := 51)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock58
    · exact threeOnceBlock59
    · exact threeOnceBlock104
  · exact (show 1 < 33 by decide)
  · exact ⟨16, rfl⟩
  · decide +kernel

private def threeOnceBlock106Rows : List (Nat × List Nat) := [
    (4312875, [1, 5, 155, 265]),
    (744174375, [25, 175, 625, 9145, 64015, 600625]),
    (35408296875, [5, 155, 413, 3481, 320075, 2175625]),
    (3847003125, [1, 5, 31, 3125, 66185, 1181875]),
    (46933438125, [7, 31, 61, 427, 26047, 135625, 1465525, 14418875]),
]

private theorem threeOnceBlock106 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨31, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock106Rows.lookup n).getD [])) (fuel := 12)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private def threeOnceBlock107Rows : List (Nat × List Nat) := [
    (5957935725, [5, 31, 35, 245, 343, 329623, 413315, 2562553]),
    (6205152975, [37975, 1361675]),
    (6353483325, [1, 7, 35, 155, 8575, 246977]),
    (45512695725, [5, 35, 155, 10633, 12887, 372155, 6318575, 19575353]),
    (46551008175, [1, 5, 25, 31, 35, 49, 961, 13181, 2860277, 16146725]),
    (46897112325, [5, 7, 35, 49, 245, 1715, 329623, 16266775]),
    (47935424775, [1, 35, 49, 961, 12005, 9316895]),
    (48627633075, [1, 49, 245, 343, 8711, 426839, 674681, 3373405]),
    (48973737225, [1, 7, 35, 217, 343, 60025, 97069, 1903741]),
    (22566791984159325, [5, 175, 293, 10255, 100499, 1177225, 21808283, 172355785, 4732397411, 141489024635]),
]

private theorem threeOnceBlock107 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨31, 1, false⟩], 241, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock107Rows.lookup n).getD [])) (fuel := 35)
  · exact (show 1 < 241 by decide)
  · exact ⟨120, rfl⟩
  · decide +kernel

private theorem threeOnceBlock108 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩, ⟨239, 1, false⟩], 241, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 241 by decide)
  · exact ⟨120, rfl⟩
  · decide +kernel

private def threeOnceBlock109Rows : List (Nat × List Nat) := [
    (14468475, [5, 7, 35, 49, 217, 245, 5425, 7595]),
    (14924175, [1, 217, 245, 6419]),
    (109254075, [5, 35, 137, 175, 343, 23975, 234955, 265825]),
    (483839475, [961, 1519, 131657, 743225]),
    (110849025, [7, 25, 31, 35, 217, 5425, 238385, 265825]),
    (490902825, [33635, 754075]),
    (118823775, [5, 7, 35, 49, 245, 4619, 161665, 265825]),
    (526219575, [1, 25, 49, 245, 3725, 7301, 7595, 37975, 47089, 235445]),
    (120418725, [31, 217, 1085, 32767, 117025, 265825]),
    (533282925, [31, 6727, 7595, 235445]),
    (125203575, [7, 31, 49, 217, 8575, 38465, 53851, 269255]),
    (87052257075, [1, 5, 35, 155, 157, 175, 245, 1519, 7595, 7693, 172543, 3820595]),
    (17188662225, [5, 25, 35, 245, 1519, 47089, 235445, 238483]),
    (129988425, [1, 7, 49, 163, 175, 4075, 39935, 279545]),
    (133178325, [7, 25, 31, 49, 245, 343, 5845, 286405]),
    (137963175, [31, 35, 175, 775, 1519, 1715, 30275, 211925]),
    (142748025, [7, 179, 5549, 194215]),
    (144342975, [5, 25, 343, 4525, 39277, 140275]),
    (152317725, [1, 5, 31, 191, 1519, 1715, 37975, 65513]),
    (153912675, [7, 35, 49, 245, 4825, 9457, 10633, 66199]),
    (157102575, [5, 7, 35, 343, 6895, 53165]),
    (158697525, [31, 217, 1519, 43183]),
    (5216283975, [25, 217, 10339, 10633, 72373, 329623, 361865, 8240575]),
    (1177870575, [7, 217, 775, 1715, 2401, 53165, 74431, 372155]),
    (5512944675, [1, 5, 7, 31, 223, 343, 1715, 168175, 1209775, 5357575]),
    (8714009325, [1, 223, 775, 8575, 16807, 172825]),
    (5611831575, [25, 35, 49, 1135, 53165, 77861, 389305, 5453675]),
    (5661275025, [7, 175, 217, 343, 1715, 11221, 78547, 5501725]),
    (5760161925, [1, 5, 7, 25, 31, 175, 1715, 353927, 1997975, 2477489]),
    (5908492275, [25, 49, 1715, 41825, 329623, 363041, 409885, 2541287]),
]

private def threeOnceBlock109Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨31, 1, false⟩], 241, 1⟩ : Box)
private def threeOnceBlock109Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩, ⟨239, 1, false⟩], 241, 0⟩ : Box)
private theorem threeOnceBlock109 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨31, 1, false⟩], 127, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock109Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock109Cut0 || boxEqual b threeOnceBlock109Cut1) (fuel := 60)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (rfl | rfl)
    · exact threeOnceBlock107
    · exact threeOnceBlock108
  · exact (show 1 < 127 by decide)
  · exact ⟨63, rfl⟩
  · decide +kernel

private def threeOnceBlock110Rows : List (Nat × List Nat) := [
    (516649875, [1, 5, 155, 175, 217, 245, 4535, 158725]),
    (518928375, [1, 7, 35, 49, 245, 159425]),
    (523485375, [1, 35, 175, 919, 7595, 142445]),
    (529181625, [1, 25, 125, 929, 23225, 116125]),
    (533738625, [1, 5, 7, 35, 49, 217, 245, 6559, 7595, 117125]),
    (536017125, [1, 5, 35, 125, 175, 217, 245, 1519, 7595, 117625]),
    (539434875, [5, 7, 245, 947, 1519, 118375]),
    (542852625, [1, 7, 31, 155, 245, 29543, 37975, 46697]),
    (550827375, [5, 7, 31, 35, 217, 245, 6125, 7595, 37975, 47383]),
    (553105875, [1, 5, 31, 155, 217, 245, 1519, 7595, 37975, 47579]),
    (556523625, [1, 5, 35, 245, 1225, 1519, 37975, 47873]),
    (559941375, [1, 31, 35, 983, 1225, 1519, 30473, 48167]),
    (564498375, [1, 7, 31, 49, 175, 245, 24775, 48559]),
    (567916125, [5, 7, 35, 49, 3875, 6979, 7595, 48853]),
    (574751625, [25, 35, 49, 1085, 3875, 49441]),
    (577030125, [31, 35, 49, 217, 245, 49637]),
    (580447875, [125, 245, 5425, 37975]),
    (581587125, [1, 5, 7, 31, 35, 49, 775, 1225, 1519, 37975]),
    (587283375, [1, 5, 7, 125, 875, 1225, 1519, 27125]),
    (588422625, [1, 5, 35, 49, 1519, 27125]),
    (591840375, [1, 5, 31, 35, 1225, 6125, 7273, 7595]),
    (597536625, [31, 49, 3875, 7595]),
    (598675875, [1, 7, 35, 245, 1519, 7595]),
]

private theorem threeOnceBlock110 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩], 905, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock110Rows.lookup n).getD [])) (fuel := 80)
  · exact (show 1 < 905 by decide)
  · exact ⟨452, rfl⟩
  · decide +kernel

private def threeOnceBlock111Rows : List (Nat × List Nat) := [
    (383357625, [5, 7, 245, 1519, 20863, 37975, 164885, 189875]),
    (385636125, [7, 31, 155, 245, 16925, 37975, 165865, 189875]),
    (389053875, [1, 5, 35, 49, 245, 1519, 7595, 37975, 167335, 189875]),
    (393610875, [5, 25, 35, 49, 155, 1225, 1519, 33859, 169295, 189875]),
    (399307125, [5, 7, 175, 245, 1519, 21731, 171745, 189875]),
    (403864125, [1, 25, 35, 49, 5425, 7595, 173705, 189875]),
    (409560375, [1, 31, 35, 49, 217, 245, 1519, 17975, 156023, 189875]),
    (414117375, [1, 5, 7, 155, 217, 245, 1519, 7595, 157759, 189875]),
    (417535125, [5, 25, 49, 155, 245, 1519, 159061, 189875]),
    (420952875, [7, 31, 49, 775, 1519, 22909, 129325, 189875]),
    (423231375, [25, 175, 1519, 18575, 130025, 189875]),
    (427788375, [5, 7, 25, 31, 35, 1085, 1519, 7595, 131425, 189875]),
    (431206125, [1, 7, 25, 31, 1225, 1519, 132475, 189875]),
    (433484625, [5, 7, 5425, 7595, 117955, 189875]),
    (438041625, [1, 35, 175, 245, 1225, 1519, 119195, 189875]),
    (440320125, [1, 5, 7, 155, 217, 245, 1519, 19325, 96625, 189875]),
    (448294875, [5, 7, 217, 1519, 98375, 192815]),
    (453991125, [49, 125, 155, 217, 245, 1519, 7595, 37975, 39053, 195265]),
    (460826625, [5, 155, 245, 1225, 1519, 28315, 39641, 198205]),
    (461965875, [7, 25, 31, 35, 245, 28385, 39739, 198695]),
    (467662125, [5, 7, 25, 31, 35, 1225, 6125, 7595, 40229, 201145]),
    (468801375, [25, 31, 35, 49, 217, 245, 4115, 7595, 40327, 201635]),
    (471079875, [5, 7, 31, 35, 175, 217, 245, 6125, 40523, 202615]),
    (472219125, [5, 7, 217, 3875, 40621, 203105]),
    (477915375, [1, 7, 25, 31, 125, 217, 245, 1519, 29365, 205555]),
    (485890125, [49, 5425, 7595, 208985]),
    (488168625, [1, 7, 35, 155, 7595, 209965]),
    (489307875, [1, 859, 4295, 210455]),
    (491586375, [1, 7, 25, 175, 245, 1225, 6041, 6125, 7595, 189875]),
    (499561125, [1, 7, 25, 49, 217, 245, 5425, 190309]),
    (501839625, [5, 25, 775, 191177]),
    (502978875, [1, 31, 35, 217, 245, 3875, 30905, 154525]),
    (505257375, [1, 5, 31, 35, 1225, 1519, 27497, 155225]),
]

private def threeOnceBlock111Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩], 905, 1⟩ : Box)
private theorem threeOnceBlock111 : (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩], 671, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock111Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock111Cut0) (fuel := 118)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock110
  · exact (show 1 < 671 by decide)
  · exact ⟨335, rfl⟩
  · decide +kernel

private def threeOnceBlock112Rows : List (Nat × List Nat) := [
    (255761625, [7, 31, 35, 49, 775, 7595, 97433, 550025]),
    (260318625, [1, 7, 25, 175, 1225, 6125, 79975, 559825]),
    (262597125, [5, 25, 49, 217, 461, 6125, 71455, 564725]),
    (263736375, [35, 175, 245, 1519, 71765, 567175]),
    (266014875, [1, 7, 35, 6125, 58375, 572075]),
    (272850375, [1, 5, 7, 49, 175, 479, 1519, 7595, 27125, 586775]),
    (277407375, [1, 5, 7, 35, 245, 1225, 17045, 596575]),
    (279685875, [1, 7, 245, 1519, 7595, 601475]),
    (284242875, [1, 1519, 3875, 17465, 37975, 541415]),
    (286521375, [5, 125, 1519, 12575, 37975, 545755]),
    (289939125, [5, 25, 155, 1085, 37975, 552265]),
    (296774625, [1, 31, 35, 245, 13025, 565285]),
    (297913875, [1, 5, 7, 31, 155, 1225, 7595, 567455]),
    (308167125, [1, 5, 7, 1085, 1519, 13525, 67625, 473375]),
    (311584875, [1, 7, 31, 49, 875, 2735, 68375, 478625]),
    (317281125, [1, 125, 557, 13925, 37975, 487375]),
    (320698875, [1, 7, 25, 31, 35, 2815, 37975, 492625]),
    (324116625, [5, 35, 49, 1225, 27881, 497875]),
    (325255875, [1, 5, 35, 49, 1225, 3997, 19985, 499625]),
    (328673625, [1, 5, 577, 5425, 7595, 504875]),
    (334369875, [1, 7, 155, 14675, 37975, 454925]),
    (337787625, [31, 155, 593, 2965, 37975, 459575]),
    (341205375, [49, 1225, 29351, 464225]),
    (342344625, [5, 217, 245, 5425, 21035, 465775]),
    (345762375, [1, 5, 35, 155, 217, 245, 15175, 470425]),
    (349180125, [1, 5, 7, 35, 155, 245, 4291, 475075]),
    (351458625, [5, 7, 31, 35, 49, 217, 245, 133889, 151165, 189875]),
    (352597875, [1, 5, 31, 49, 245, 1519, 21665, 108325, 151655, 189875]),
    (359433375, [7, 155, 5425, 110425, 154595, 189875]),
    (365129625, [7, 31, 49, 175, 3205, 99355, 157045, 189875]),
    (366268875, [1, 7, 49, 217, 245, 99665, 157535, 189875]),
    (368547375, [1, 7, 25, 35, 245, 6125, 7595, 80875, 158515, 189875]),
    (371965125, [5, 25, 31, 35, 49, 653, 4571, 81625, 159985, 189875]),
    (375382875, [1, 7, 25, 31, 35, 245, 875, 7595, 32291, 37975, 161455, 189875]),
    (376522125, [1, 35, 155, 217, 245, 5425, 32389, 37975, 161945, 189875]),
]

private def threeOnceBlock112Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, true⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩], 671, 1⟩ : Box)
private theorem threeOnceBlock112 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩], 445, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock112Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock112Cut0) (fuel := 115)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock111
  · exact (show 1 < 445 by decide)
  · exact ⟨222, rfl⟩
  · decide +kernel

private def threeOnceBlock113Rows : List (Nat × List Nat) := [
    (129304875, [1, 49, 227, 245, 1519, 1589, 11123, 879625]),
    (130444125, [25, 31, 49, 875, 3875, 887375]),
    (132722625, [1, 7, 49, 3875, 40775, 203875, 285425, 353927]),
    (136140375, [1, 7, 31, 49, 875, 3875, 11711, 209125, 292775, 363041]),
    (137279625, [1, 7, 155, 875, 6125, 210875, 295225, 366079]),
    (142975875, [5, 7, 35, 125, 1225, 6275, 12299, 43925, 54467, 61495, 307475, 381269]),
    (146393625, [31, 35, 175, 37975, 55769, 62965, 314825, 390383]),
    (149811375, [175, 1315, 1841, 9205, 57071, 64435, 322175, 399497]),
    (153229125, [7, 125, 1519, 1883, 41695, 65905, 329525, 408611]),
    (154368375, [1, 25, 31, 49, 1225, 1897, 33875, 66395, 331975, 411649]),
    (157786125, [1, 5, 1085, 1939, 9695, 67865, 339325, 420763]),
    (160064625, [5, 25, 155, 281, 3875, 60977, 344225, 426839]),
    (161203875, [1, 5, 7, 49, 217, 283, 7595, 49525, 346675, 429877]),
    (166900125, [5, 25, 155, 1085, 3875, 14357, 358925, 445067]),
    (174874875, [5, 125, 1225, 7675, 333095, 466333]),
    (177153375, [5, 7, 25, 31, 35, 1225, 3875, 54425, 272125, 472409]),
    (178292625, [1, 7, 49, 245, 3875, 48515, 273875, 475447]),
    (180571125, [31, 35, 217, 245, 317, 37975, 277375, 481523]),
    (188545875, [1, 31, 217, 775, 6125, 16219, 256525, 502789]),
    (191963625, [1, 25, 775, 2359, 261175, 511903]),
    (197659875, [1, 5, 49, 1225, 3875, 43375, 189875, 527093]),
    (198799125, [5, 25, 35, 49, 155, 1225, 3875, 37975, 189875, 530131]),
    (201077625, [1, 5, 7, 25, 31, 353, 5425, 27125, 189875, 536207]),
    (204495375, [1, 7, 25, 31, 35, 875, 3875, 12565, 189875, 545321]),
    (209052375, [1, 25, 245, 3875, 12845, 79639, 89915, 557473]),
    (212470125, [5, 7, 35, 1225, 13055, 65275, 91385, 566587]),
    (215887875, [7, 35, 49, 1085, 2653, 58745, 92855, 575701]),
    (218166375, [7, 31, 245, 383, 2681, 47875, 93835, 581777]),
    (221584125, [1, 5, 7, 25, 31, 875, 6125, 27125, 95305, 590891]),
    (226141125, [1, 7, 31, 35, 49, 217, 1225, 9925, 97265, 603043]),
    (228419625, [1, 5, 7, 125, 98245, 609119]),
    (232976625, [1, 5, 7, 217, 409, 5425, 71575, 621271]),
    (238672875, [1, 31, 49, 245, 419, 12989, 37975, 636461]),
    (239812125, [5, 7, 31, 35, 875, 7595, 37975, 639499]),
    (245508375, [5, 25, 35, 49, 1519, 3875, 15085, 654689]),
    (246647625, [7, 245, 15155, 657727]),
    (250065375, [1, 5, 125, 439, 5425, 15365, 107555, 537775]),
    (252343875, [25, 35, 49, 11075, 108535, 542675]),
]

private def threeOnceBlock113Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, true⟩, ⟨31, 1, false⟩], 445, 1⟩ : Box)
private theorem threeOnceBlock113 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨31, 1, false⟩], 225, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock113Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock113Cut0) (fuel := 112)
  · intro b hb
    simp only [boxEqual_iff_eq] at hb
    subst b
    exact threeOnceBlock112
  · exact (show 1 < 225 by decide)
  · exact ⟨112, rfl⟩
  · decide +kernel

private def threeOnceBlock114Rows : List (Nat × List Nat) := [
    (602175, [1, 7, 175, 185, 259, 1295]),
    (4670925, [49, 217, 287, 44485, 50225, 62279]),
    (3336375, [5, 7, 31, 35, 41, 217, 287, 35875]),
    (20685525, [31, 1271]),
    (4898775, [7, 217, 245, 301, 2107, 33325, 52675, 65317]),
    (3499125, [5, 217, 301, 1333, 1505, 27125]),
    (5354475, [5, 31, 35, 1519, 5425, 11515, 57575, 71393]),
    (3824625, [7, 31, 8225, 10199]),
    (6038025, [25, 265, 2597, 12985, 41075, 80507]),
    (6721575, [31, 175, 10325, 12803, 14455, 89621]),
    (6949425, [1, 7, 49, 175, 2989, 13237, 14945, 92659]),
    (7632975, [5, 25, 155, 335, 11725, 101773]),
    (8088675, [1, 5, 35, 71, 355, 2485, 17395, 86975]),
    (8316525, [7, 31, 217, 1519, 12775, 89425]),
    (9000075, [1, 31, 35, 553, 7595, 85715]),
    (9455775, [1, 2573, 20335, 64325]),
    (10139325, [175, 445, 7595, 68975]),
    (11050725, [5, 49, 485, 1519, 23765, 37975]),
    (11506425, [1, 5, 31, 35, 155, 1225, 17675, 37975]),
    (11734275, [1, 31, 49, 103, 2575, 5425, 7595, 37975]),
    (12189975, [1, 7, 31, 49, 175, 1225, 7595, 37975]),
    (12417825, [5, 25, 35, 245, 5425, 37975]),
    (12873525, [5, 35, 175, 1519, 7595, 27685]),
    (78038625, [1, 5, 7, 49, 217, 245, 1225, 1519, 148645, 839125]),
    (79177875, [7, 35, 217, 1225, 6811, 7595, 121625, 851375]),
    (84874125, [5, 175, 245, 27125, 37975, 912625]),
    (86013375, [7, 125, 5425, 7595, 37975, 924875]),
    (89431125, [5, 25, 35, 175, 7693, 961625]),
    (92848875, [5, 49, 875, 37975, 39935, 884275]),
    (95127375, [1, 125, 875, 1225, 1519, 8183, 40915, 905975]),
    (98545125, [5, 7, 35, 125, 875, 4325, 8477, 938525]),
    (101962875, [7, 179, 1519, 31325, 219275, 693625]),
    (103102125, [7, 25, 31, 35, 245, 3875, 7595, 8869, 221725, 701375]),
    (108798375, [31, 155, 1337, 1519, 189875, 740125]),
    (109937625, [1, 5, 31, 775, 3875, 9457, 168875, 747875]),
    (112216125, [5, 31, 35, 49, 775, 9653, 152675, 763375]),
    (113355375, [5, 49, 125, 217, 245, 5425, 7595, 9751, 37975, 43183, 48755, 771125]),
    (120190875, [7, 25, 31, 35, 49, 245, 3875, 37975, 51695, 817625]),
    (127026375, [1, 31, 49, 223, 245, 6125, 27875, 864125]),
]

private def threeOnceBlock114Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 33, 2⟩ : Box)
private def threeOnceBlock114Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨31, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock114Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨31, 1, false⟩], 127, 1⟩ : Box)
private def threeOnceBlock114Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 2, false⟩, ⟨31, 1, false⟩], 225, 1⟩ : Box)
private theorem threeOnceBlock114 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 31, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock114Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock114Cut0 || boxEqual b threeOnceBlock114Cut1 || boxEqual b threeOnceBlock114Cut2 || boxEqual b threeOnceBlock114Cut3) (fuel := 100)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock105
    · exact threeOnceBlock106
    · exact threeOnceBlock109
    · exact threeOnceBlock113
  · exact (show 1 < 31 by decide)
  · exact ⟨15, rfl⟩
  · decide +kernel

private def threeOnceBlock115Rows : List (Nat × List Nat) := [
    (4034625, [35, 371, 6625, 10759]),
    (4491375, [1, 59, 725, 2065]),
    (23218125, [1, 5, 61, 203, 4375, 44225]),
    (134665125, [1, 5, 7, 61, 145, 1015, 25375, 221125]),
    (283261125, [7, 203, 1015, 18605]),
    (739554375, [1, 5, 25, 335, 11725, 29435, 340025, 735875]),
    (8543128125, [1, 5, 7, 67, 3125, 25375, 157115, 1214375]),
    (3918534375, [1, 5, 7, 35, 125, 203, 1015, 14413, 126875, 1286875]),
    (55643188125, [1, 5, 355, 2485, 5887, 1023323, 2089885, 10449425]),
    (1470554203125, [1, 35, 725, 1015, 26645, 112042225]),
    (8529214378125, [7, 25, 29, 35, 73, 725, 1015, 18125, 429751, 4662875, 135223375, 311569475]),
]

private theorem threeOnceBlock115 : (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨29, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock115Rows.lookup n).getD [])) (fuel := 20)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private theorem threeOnceBlock116 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, true⟩, ⟨29, 1, false⟩], 345, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 345 by decide)
  · exact ⟨172, rfl⟩
  · decide +kernel

private theorem threeOnceBlock117 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, true⟩], 843, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 843 by decide)
  · exact ⟨421, rfl⟩
  · decide +kernel

private def threeOnceBlock118Rows : List (Nat × List Nat) := [
    (26961562085325, [1, 7, 25, 49, 1015, 7105, 127165, 3687785, 61064633, 903507325]),
    (27084533862225, [1, 5, 7, 35, 49, 4405, 638725, 4471075, 150406963, 537167725]),
    (27146019750675, [1, 203, 1015, 8575, 84035, 1514345, 14840581, 538387175]),
    (27268991527575, [1, 29, 35, 49, 343, 24389, 84035, 1521205, 21633043, 255866681]),
]

private theorem threeOnceBlock118 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 2, false⟩], 865, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock118Rows.lookup n).getD [])) (fuel := 19)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private theorem threeOnceBlock119 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, true⟩, ⟨29, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private theorem threeOnceBlock120 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 4, true⟩, ⟨29, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private def threeOnceBlock121Rows : List (Nat × List Nat) := [
    (6404073312525, [1, 5, 7, 25, 35, 49, 245, 60025, 1057175, 51801575]),
]

private theorem threeOnceBlock121 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 5, false⟩, ⟨29, 2, true⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock121Rows.lookup n).getD [])) (fuel := 2)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private def threeOnceBlock122Rows : List (Nat × List Nat) := [
    (26531160866175, [1, 29, 203, 1015, 2401, 30205, 725783, 12185075, 177816835, 1742604983]),
]

private theorem threeOnceBlock122 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 5, false⟩, ⟨29, 3, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock122Rows.lookup n).getD [])) (fuel := 1)
  · exact (show 1 < 865 by decide)
  · exact ⟨432, rfl⟩
  · decide +kernel

private def threeOnceBlock123Rows : List (Nat × List Nat) := [
    (115248180075, [5, 29, 35, 1715, 29435, 69629, 772415, 22400035]),
    (116459724675, [25, 49, 245, 343, 2401, 263767, 3902675, 16168225]),
    (117065496975, [29, 49, 37877, 560425, 2019241, 16252325]),
    (119185700025, [1, 5, 7, 35, 725, 2401, 35525, 288463, 3309335, 10096205]),
    (120700130775, [35, 49, 203, 245, 7105, 139475, 348145, 9567985]),
    (122517447675, [1, 7, 25, 35, 245, 343, 5887, 69629, 821135, 4762583]),
    (122820333825, [1, 7, 29, 49, 175, 4205, 147175, 4774357]),
    (124334764575, [5, 25, 29, 35, 49, 1015, 7105, 12005, 69629, 1166641]),
    (124637650725, [1, 7, 25, 49, 245, 7105, 167069, 348145]),
    (876703961175, [5, 7, 203, 1225, 21025, 2019241, 10096205, 70673435]),
    (3632059267725, [1, 145, 4205, 1442315, 20169703, 238558901]),
    (878824164225, [25, 5075, 7211575, 70673435]),
    (3640842966075, [5, 7, 35, 145, 1421, 2401, 29435, 69629, 348145, 239135827]),
    (889425179475, [1, 5, 7, 35, 49, 841, 16807, 348145, 2437015, 50481025]),
    (3684761457825, [1, 5, 29, 35, 49, 1225, 7105, 12005, 1030225, 2019241, 10096205, 123479825]),
    (904266600825, [25, 203, 5075, 29855, 865795, 17934325]),
    (108641173041975, [5, 7, 29, 35, 145, 245, 5075, 208985, 348145, 2048053, 17934325, 59393537]),
    (3195548986372575, [1, 5, 7, 25, 49, 203, 1421, 9947, 123685, 348145, 5093263, 35652841, 611919169, 1746989209]),
    (908507006925, [25, 35, 5999, 41993, 420175, 8524579]),
    (910627209975, [1, 29, 35, 49, 245, 1015, 2401, 35525, 420175, 3612095]),
]

private def threeOnceBlock123Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, true⟩], 843, 1⟩ : Box)
private def threeOnceBlock123Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 2, false⟩], 865, 1⟩ : Box)
private def threeOnceBlock123Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, true⟩, ⟨29, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private def threeOnceBlock123Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 4, true⟩, ⟨29, 2, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private def threeOnceBlock123Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 5, false⟩, ⟨29, 2, true⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private def threeOnceBlock123Cut5 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 5, false⟩, ⟨29, 3, false⟩, ⟨863, 1, false⟩], 865, 0⟩ : Box)
private theorem threeOnceBlock123 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 759, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock123Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock123Cut0 || boxEqual b threeOnceBlock123Cut1 || boxEqual b threeOnceBlock123Cut2 || boxEqual b threeOnceBlock123Cut3 || boxEqual b threeOnceBlock123Cut4 || boxEqual b threeOnceBlock123Cut5) (fuel := 58)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((((rfl | rfl) | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock117
    · exact threeOnceBlock118
    · exact threeOnceBlock119
    · exact threeOnceBlock120
    · exact threeOnceBlock121
    · exact threeOnceBlock122
  · exact (show 1 < 759 by decide)
  · exact ⟨379, rfl⟩
  · decide +kernel

private theorem threeOnceBlock124 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, true⟩, ⟨757, 1, false⟩], 759, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 759 by decide)
  · exact ⟨379, rfl⟩
  · decide +kernel

private def threeOnceBlock125Rows : List (Nat × List Nat) := [
    (114642407775, [1, 25, 175, 203, 343, 21025, 69629, 348145, 2019241, 22282295]),
]

private theorem threeOnceBlock125 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 2, false⟩, ⟨757, 1, false⟩], 759, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock125Rows.lookup n).getD [])) (fuel := 2)
  · exact (show 1 < 759 by decide)
  · exact ⟨379, rfl⟩
  · decide +kernel

private def threeOnceBlock126Rows : List (Nat × List Nat) := [
    (97377897225, [1, 7, 35, 49, 725, 12005, 540763, 2019241, 13519075, 50481025]),
    (403422717075, [7, 203, 343, 9947, 652645, 18926705]),
    (97983669525, [5, 7, 35, 245, 343, 7105, 93815, 919387, 13603175, 50481025]),
    (405932345175, [35, 1225, 18763, 248675, 3283525, 8365427]),
    (98892327975, [1, 7, 29, 35, 175, 245, 1715, 16325, 288463, 2019241, 10096205, 50481025]),
    (409696787325, [725, 5887, 114275, 288463]),
    (99800986425, [1, 659, 8575, 115325, 10096205, 50481025]),
    (100103872575, [1, 7, 25, 145, 1225, 12005, 95845, 1442315, 7935305, 50481025]),
    (101921189475, [1, 29, 343, 1015, 12005, 288463, 4781665, 50481025]),
    (102526961775, [5, 29, 343, 1715, 12005, 165865, 3435775, 50481025]),
    (103435620225, [1, 7, 25, 35, 49, 1225, 7105, 234269, 1171345, 50481025]),
    (104647164825, [1, 35, 4205, 140273, 701365, 48113639]),
    (106161595575, [1, 5, 49, 245, 343, 3505, 12005, 248675, 2947705, 42077525]),
    (107373140175, [5, 7, 35, 175, 4205, 35525, 7052423, 35262115]),
    (108887570925, [1, 5, 35, 343, 25165, 880775, 2019241, 35759465]),
    (110099115525, [1, 7, 49, 1715, 12005, 611407, 5165335, 29958943]),
    (111007773975, [7, 25, 35, 733, 7105, 251419, 3082265, 30206197]),
    (111916432425, [1, 25, 203, 1015, 12005, 129325, 750085, 30453451]),
    (112522204725, [5, 7, 25, 29, 35, 743, 9947, 348145, 3124315, 26395075]),
    (113733749325, [1, 5, 7, 25, 49, 203, 343, 5257, 257593, 26679275]),
]

private def threeOnceBlock126Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 759, 1⟩ : Box)
private def threeOnceBlock126Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, true⟩, ⟨757, 1, false⟩], 759, 0⟩ : Box)
private def threeOnceBlock126Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 2, false⟩, ⟨757, 1, false⟩], 759, 0⟩ : Box)
private theorem threeOnceBlock126 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 643, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock126Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock126Cut0 || boxEqual b threeOnceBlock126Cut1 || boxEqual b threeOnceBlock126Cut2) (fuel := 60)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock123
    · exact threeOnceBlock124
    · exact threeOnceBlock125
  · exact (show 1 < 643 by decide)
  · exact ⟨321, rfl⟩
  · decide +kernel

private def threeOnceBlock127Rows : List (Nat × List Nat) := [
    (97075011075, [1, 5, 7, 25, 29, 35, 245, 2401, 92945, 3253075, 13477025, 50481025]),
    (402167903025, [5, 25, 29, 203, 343, 3205, 650615, 22771525]),
]

private theorem threeOnceBlock127 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock127Rows.lookup n).getD [])) (fuel := 4)
  · exact (show 1 < 643 by decide)
  · exact ⟨321, rfl⟩
  · decide +kernel

private def threeOnceBlock128Rows : List (Nat × List Nat) := [
    (10536111075, [1, 25, 49, 841, 8575, 70615, 2866969, 7211575]),
    (10622649975, [1, 7, 175, 1015, 14239, 168413, 2491825, 7211575]),
    (10795727775, [1, 5, 29, 35, 5075, 29435, 2098295, 7211575]),
    (10882266675, [7, 35, 503, 4205, 49735, 364675, 1442315, 7211575]),
    (11012075025, [1, 5, 49, 343, 1715, 9947, 1442315, 7211575]),
    (11271691725, [7, 25, 203, 1715, 638225, 7211575]),
    (11314961175, [7, 25, 49, 145, 175, 1421, 13075, 49735, 439843, 7211575]),
    (11704386225, [7, 541, 4205, 78445, 1030225, 5381327]),
    (11834194575, [7, 25, 35, 49, 343, 1715, 9947, 79315, 555205, 5441009]),
    (12050541825, [1, 7, 203, 1421, 16153, 49735, 565355, 4776275]),
    (12180350175, [35, 203, 5887, 21025, 147175, 4827725]),
    (12310158525, [7, 29, 35, 2845, 21025, 49735, 478529, 4042745]),
    (12353427975, [1, 5, 35, 49, 1015, 2855, 9947, 99925, 288463, 4056955]),
    (12483236325, [343, 2885, 16733, 49735, 585655, 3396799]),
    (12699583575, [5, 49, 203, 245, 2935, 102725, 288463, 2979025]),
    (12829391925, [1, 5, 7, 25, 49, 343, 1421, 41209, 429925, 2493565]),
    (12959200275, [1, 5, 49, 5075, 35525, 2518795]),
    (13002469725, [7, 35, 49, 245, 5075, 122003, 854021, 1442315]),
    (13132278075, [7, 25, 35, 49, 1015, 3035, 9947, 49735, 510487, 1442315]),
    (13262086425, [5, 25, 29, 245, 1421, 15325, 150185, 1442315]),
    (13348625325, [1, 7, 29, 35, 1015, 30233, 248675, 1058155]),
    (13391894775, [1, 5, 35, 145, 5075, 9947, 125657, 1061585]),
    (13651511475, [5, 7, 25, 29, 35, 245, 841, 7105, 91495, 288463]),
]

private def threeOnceBlock128Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 643, 1⟩ : Box)
private def threeOnceBlock128Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩, ⟨641, 1, false⟩], 643, 0⟩ : Box)
private theorem threeOnceBlock128 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 481, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock128Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock128Cut0 || boxEqual b threeOnceBlock128Cut1) (fuel := 82)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (rfl | rfl)
    · exact threeOnceBlock126
    · exact threeOnceBlock127
  · exact (show 1 < 481 by decide)
  · exact ⟨240, rfl⟩
  · decide +kernel

private theorem threeOnceBlock129 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, true⟩, ⟨479, 1, false⟩], 481, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 481 by decide)
  · exact ⟨240, rfl⟩
  · decide +kernel

private def threeOnceBlock130Rows : List (Nat × List Nat) := [
    (10363033275, [5, 7, 35, 49, 2395, 41209, 586775, 10070975]),
]

private theorem threeOnceBlock130 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 2, false⟩, ⟨479, 1, false⟩], 481, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock130Rows.lookup n).getD [])) (fuel := 1)
  · exact (show 1 < 481 by decide)
  · exact ⟨240, rfl⟩
  · decide +kernel

private def threeOnceBlock131Rows : List (Nat × List Nat) := [
    (267822975, [7, 359, 1015, 2513, 12565, 17591]),
    (273791175, [1, 25, 203, 1421]),
    (8069752425, [1, 5, 7, 25, 35, 49, 245, 1865, 10817, 313693, 2195851, 15370957]),
    (1947871275, [1, 35, 1421, 65275, 270425, 895573]),
    (8199560775, [1, 7, 49, 203, 379, 4205, 21025, 248675, 1593695, 15618211]),
    (1979204325, [7, 145, 343, 379, 8575, 35525, 129997, 909979]),
    (8286099675, [1, 7, 203, 1715, 11107, 388745, 1030225, 15783047]),
    (2000093025, [7, 25, 1715, 5075, 60025, 919583]),
    (8415908025, [1, 25, 343, 1225, 13615, 95305, 667135, 16030301]),
    (2031426075, [1, 25, 203, 389, 1945, 35525, 133427, 667135]),
    (8588985825, [1, 7, 35, 49, 343, 397, 9947, 136171, 2014775, 14103425]),
    (2073203475, [1, 5, 7, 35, 49, 245, 397, 7105, 69629, 564137]),
    (8675524725, [1, 7, 25, 49, 145, 841, 2807, 58145, 1686205, 14245525]),
    (2094092175, [5, 7, 29, 35, 49, 2005, 49735, 491225]),
    (8848602525, [5, 49, 409, 1421, 11861, 206045, 701435, 14529725]),
    (2135869575, [35, 245, 1715, 12005, 35525, 296525]),
    (9064949775, [7, 25, 35, 343, 8575, 303775, 2126425, 12333265]),
    (2188091325, [1, 25, 29, 49, 343, 2095, 12151, 85057]),
    (9108219225, [1, 5, 25, 35, 203, 421, 4205, 103145, 2136575, 12392135]),
    (2198535675, [1, 29, 725, 49735]),
    (9324566475, [1, 5, 25, 29, 35, 49, 841, 5075, 29435, 206045, 1030225, 12686485]),
    (15755301975, [29, 1015, 87493, 147833]),
    (9367835925, [1, 7, 245, 433, 5075, 41209, 1030225, 12745355]),
    (110798886975, [1, 5, 7, 29, 35, 49, 1015, 15155, 148519, 742595]),
    (6853702580025, [29, 49, 725, 7105, 21217, 248675, 1740725, 27185905]),
    (9497644275, [1, 29, 49, 725, 5887, 41209, 445585, 12921965]),
    (9584183175, [1, 343, 1225, 12847, 89929, 13039705]),
    (9713991525, [1, 5, 7, 25, 35, 175, 449, 1715, 13021, 91147, 3190145, 9440225]),
    (9887069325, [1, 29, 35, 1715, 15995, 248675, 2319275, 9608425]),
    (9973608225, [1, 29, 3227, 288463, 1938505, 9692525]),
    (10016877675, [203, 1421, 9947, 93989, 1946915, 9734575]),
    (10103416575, [5, 29, 35, 841, 5075, 248675, 1442315, 9818675]),
]

private def threeOnceBlock131Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 481, 1⟩ : Box)
private def threeOnceBlock131Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, true⟩, ⟨479, 1, false⟩], 481, 0⟩ : Box)
private def threeOnceBlock131Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 2, false⟩, ⟨479, 1, false⟩], 481, 0⟩ : Box)
private theorem threeOnceBlock131 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 355, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock131Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock131Cut0 || boxEqual b threeOnceBlock131Cut1 || boxEqual b threeOnceBlock131Cut2) (fuel := 65)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock128
    · exact threeOnceBlock129
    · exact threeOnceBlock130
  · exact (show 1 < 355 by decide)
  · exact ⟨177, rfl⟩
  · decide +kernel

private def threeOnceBlock132Rows : List (Nat × List Nat) := [
    (166363575, [1, 5, 25, 29, 35, 49, 1561, 39025, 161675, 382445]),
    (689220525, [7, 1421, 1561, 7805, 226345, 316883]),
    (169347675, [343, 1589, 1715, 11123, 164575, 389305]),
    (701583225, [7, 49, 245, 7945, 21025, 46081, 55615, 322567]),
    (170839725, [1, 25, 49, 1715, 166025, 392735]),
    (707764575, [1, 25, 725, 21025, 56105, 325409]),
    (173823825, [1, 5, 29, 35, 233, 343, 7105, 57085, 79919, 399595]),
    (720127275, [1, 5, 7, 25, 35, 5887, 11417, 285425]),
    (178299975, [1, 7, 29, 175, 343, 5975, 9947, 11711, 81977, 409885]),
    (738671325, [1, 5, 25, 175, 239, 245, 4205, 147175]),
    (179792025, [1, 35, 725, 1687, 1715, 11809, 82663, 413315]),
    (744852675, [7, 29, 35, 49, 241, 245, 42175, 59045]),
    (187252275, [25, 29, 49, 1015, 1715, 1757, 36395, 430465]),
    (191728425, [35, 1285, 5075, 440755]),
    (196204575, [1, 35, 1225, 1841, 46025, 373723]),
    (200680725, [5, 7, 1225, 1883, 13181, 382249]),
    (202172775, [1, 5, 7, 271, 5075, 385091]),
    (206648925, [1, 7, 343, 1015, 1939, 9947, 13573, 339325]),
    (209633025, [1, 25, 281, 343, 5075, 344225]),
    (211125075, [1, 203, 245, 725, 1715, 1981, 49735, 287245]),
    (218585325, [5, 7, 35, 49, 343, 1465, 2051, 297395]),
    (229029675, [7, 25, 35, 175, 1715, 5075, 15043, 222575]),
    (232013775, [1, 5, 7, 25, 35, 725, 2177, 225475]),
    (233505825, [7, 49, 725, 35525, 76685, 107359]),
    (236489925, [1, 7, 29, 49, 175, 245, 1715, 15533, 77665, 108731]),
    (246934275, [1, 7, 25, 35, 245, 725, 5075, 11585, 16219, 113533]),
    (251410425, [1, 7, 25, 29, 49, 343, 7105, 115591]),
    (258870675, [29, 35, 12145, 70441]),
    (260362725, [35, 1225, 2443, 70847]),
    (263346825, [25, 35, 7105, 51185]),
]

private def threeOnceBlock132Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, true⟩, ⟨29, 1, false⟩], 345, 1⟩ : Box)
private def threeOnceBlock132Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 3, false⟩, ⟨29, 1, false⟩], 355, 1⟩ : Box)
private theorem threeOnceBlock132 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨29, 1, false⟩], 213, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock132Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock132Cut0 || boxEqual b threeOnceBlock132Cut1) (fuel := 73)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (rfl | rfl)
    · exact threeOnceBlock116
    · exact threeOnceBlock131
  · exact (show 1 < 213 by decide)
  · exact ⟨106, rfl⟩
  · decide +kernel

private def threeOnceBlock133Rows : List (Nat × List Nat) := [
    (157411275, [1, 1055, 1715, 10339, 258475, 361865]),
    (652132425, [725, 30595, 51695, 214165, 258475, 299831]),
]

private theorem threeOnceBlock133 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨29, 1, false⟩, ⟨211, 1, false⟩], 213, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock133Rows.lookup n).getD [])) (fuel := 3)
  · exact (show 1 < 213 by decide)
  · exact ⟨106, rfl⟩
  · decide +kernel

private def threeOnceBlock134Rows : List (Nat × List Nat) := [
    (471975, [1, 7, 25, 29, 31, 899, 1085, 6293]),
    (563325, [25, 175, 185, 203, 259, 1015, 1073, 1295]),
    (624225, [35, 1435]),
    (654675, [5, 7, 35, 43]),
    (5009025, [5, 7, 1421, 34075, 57575, 66787]),
    (3577875, [1, 7, 203, 329, 6815, 25375]),
    (5648475, [5, 35, 53, 265, 1855, 10759, 64925, 75313]),
    (6287925, [1, 35, 725, 2065, 59885, 83839]),
    (6501075, [1, 25, 1015, 12383, 44225, 86681]),
    (7140525, [1, 5, 7, 175, 1675, 5075, 35525, 95207]),
    (7566825, [5, 29, 497, 14413, 17395, 100891]),
    (7779975, [25, 145, 2117, 7105, 17885, 103733]),
    (8419425, [5, 29, 49, 553, 11455, 112259]),
    (8845725, [1, 5, 7, 35, 83, 415, 1421, 117943]),
    (9485175, [1, 5, 89, 1015, 3115, 109025]),
    (10337775, [1, 5, 25, 35, 49, 725, 5075, 98455]),
    (10764075, [5, 29, 505, 1421, 24745, 73225]),
    (10977225, [1, 5, 7, 25, 49, 103, 515, 1421, 20909, 74675]),
    (11403525, [5, 175, 15515, 77575]),
    (11616675, [1, 5, 35, 49, 1015, 3815, 7105, 79025]),
    (12042975, [5, 725, 3955, 81925]),
    (13535025, [1, 5, 49, 127, 145, 175, 245, 3683, 31115, 35525]),
    (13961325, [1, 5, 35, 49, 175, 203, 245, 3799, 26593, 35525]),
    (14600775, [1, 49, 175, 245, 23975, 35525]),
    (14813925, [1, 25, 175, 203, 245, 1421, 20155, 35525]),
    (15879675, [49, 149, 1225, 1421, 7301, 36505]),
    (16092825, [1, 35, 7399, 36995]),
    (16732275, [7, 49, 145, 175, 203, 245, 1421, 35525]),
    (17371725, [1, 25, 29, 49, 245, 815, 1421, 28525]),
    (17798025, [7, 25, 167, 835, 1421, 24215]),
    (18437475, [25, 29, 49, 4325, 7105, 8477]),
    (19076925, [1, 25, 29, 49, 4475, 8771]),
    (19290075, [1, 5, 25, 35, 49, 725, 1421, 8869]),
    (20355825, [1, 29]),
    (143982825, [29, 35, 49, 1015, 33775, 66199, 274253, 330995]),
    (596500275, [29, 175, 203, 245, 1421, 7105, 162313, 1136191]),
    (146966925, [5, 29, 35, 203, 1379, 1421, 1715, 67571, 279937, 337855]),
    (608862975, [1, 29, 35, 49, 245, 5887, 41209, 1159739]),
    (148458975, [1, 5, 145, 995, 7105, 49735, 282779, 341285]),
    (615044325, [5, 7, 29, 35, 145, 1015, 35525, 41209, 48755, 1030225]),
]

private def threeOnceBlock134Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, false⟩], 27, 2⟩ : Box)
private def threeOnceBlock134Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, false⟩], 31, 2⟩ : Box)
private def threeOnceBlock134Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, false⟩, ⟨7, 1, true⟩, ⟨29, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock134Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨29, 1, false⟩], 213, 1⟩ : Box)
private def threeOnceBlock134Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 2, false⟩, ⟨29, 1, false⟩, ⟨211, 1, false⟩], 213, 0⟩ : Box)
private theorem threeOnceBlock134 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 25, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock134Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock134Cut0 || boxEqual b threeOnceBlock134Cut1 || boxEqual b threeOnceBlock134Cut2 || boxEqual b threeOnceBlock134Cut3 || boxEqual b threeOnceBlock134Cut4) (fuel := 98)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((rfl | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock24
    · exact threeOnceBlock114
    · exact threeOnceBlock115
    · exact threeOnceBlock132
    · exact threeOnceBlock133
  · exact (show 1 < 25 by decide)
  · exact ⟨12, rfl⟩
  · decide +kernel

private def threeOnceBlock135Rows : List (Nat × List Nat) := [
    (490245, [1, 7, 1127, 3335]),
    (524055, [1, 5, 23, 161, 805, 1519]),
    (100703085, [1, 5, 23, 37, 529, 5957, 29785, 291893]),
    (162000615, [5, 23, 35, 37, 49, 1295, 12691, 157435]),
    (30648765, [1, 5, 49, 343, 1295, 9065]),
    (736604962905, [35, 41, 49, 943, 12167, 276115, 6350645, 102263635]),
    (224184119145, [5, 115, 805, 2645, 576583, 20180405]),
    (1313078412135, [5, 23, 35, 161, 805, 129605, 1062761, 23639903]),
]

private theorem threeOnceBlock135 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, false⟩, ⟨23, 1, false⟩], 27, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock135Rows.lookup n).getD [])) (fuel := 17)
  · exact (show 1 < 27 by decide)
  · exact ⟨13, rfl⟩
  · decide +kernel

private theorem threeOnceBlock136 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨23, 1, false⟩], 127, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 127 by decide)
  · exact ⟨63, rfl⟩
  · decide +kernel

private def threeOnceBlock137Rows : List (Nat × List Nat) := [
    (226345875, [1, 5, 23, 25, 35, 875, 13225, 28525]),
    (1159501875, [1, 115, 167, 175, 4375, 5845, 441715, 2400625]),
    (5333708625, [7, 23, 25, 35, 575, 5845, 134435, 146125]),
    (1201160625, [1, 23, 25, 35, 875, 4375, 139265, 2314375]),
    (1242819375, [5, 125, 875, 14375, 31325, 514625, 720475, 783125]),
    (1256705625, [5, 35, 125, 625, 1267, 14375, 66125, 330625, 728525, 791875]),
    (1326136875, [1, 191, 575, 109825, 330625, 835625]),
    (1340023125, [1, 5, 7, 23, 35, 161, 193, 4439, 6755, 120625, 168875, 844375]),
    (1367795625, [5, 7, 161, 625, 20125, 861875]),
    (1381681875, [5, 23, 25, 125, 14375, 736897]),
    (7324996875, [7, 23, 25, 35, 161, 211, 5275, 26375, 503125, 3033125]),
    (33694985625, [1, 5, 23, 125, 211, 24265, 184625, 4246375]),
    (309114868125, [5, 7, 175, 2875, 14375, 44521, 462875, 5565125]),
    (178056440625, [7, 25, 35, 115, 175, 625, 35903, 195125, 1653125, 22439375]),
    (38707921875, [1, 223, 625, 20125, 195125, 2949175]),
    (1726373315625, [5, 23, 35, 115, 125, 175, 5575, 100625, 2314375, 31080625]),
    (906251390625, [5, 7, 23, 25, 35, 4025, 4965625, 69047725]),
    (41143813134375, [5, 161, 1589, 5675, 100625, 2129225, 53230625, 681471025]),
    (914235984375, [1, 7, 25, 35, 529, 1603, 15625, 4608625]),
]

private theorem threeOnceBlock137 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 1, true⟩, ⟨23, 1, false⟩], 159, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock137Rows.lookup n).getD [])) (fuel := 42)
  · exact (show 1 < 159 by decide)
  · exact ⟨79, rfl⟩
  · decide +kernel

private def threeOnceBlock138Rows : List (Nat × List Nat) := [
    (236971875, [5, 7, 625, 25277]),
]

private theorem threeOnceBlock138 : (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 1, true⟩, ⟨23, 1, true⟩, ⟨157, 1, false⟩], 159, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock138Rows.lookup n).getD [])) (fuel := 3)
  · exact (show 1 < 159 by decide)
  · exact ⟨79, rfl⟩
  · decide +kernel

private def threeOnceBlock139Rows : List (Nat × List Nat) := [
    (350175, [1, 5, 115, 4025, 4669, 5075]),
    (374325, [5, 7, 175, 713, 805, 1085, 4991, 5425]),
    (446775, [1, 5, 7, 37, 115, 259, 4255, 6475]),
    (495075, [1, 35, 115, 1025, 1435, 7175]),
    (519225, [1, 5, 23, 43, 1505, 7525]),
    (567525, [1, 5, 161, 7567]),
    (639975, [7, 25, 35, 265, 1325, 4025]),
    (712425, [1, 5, 25, 59, 1475, 2065]),
    (736575, [1, 5, 805, 2135]),
    (809025, [1, 5, 23, 25, 35, 805]),
    (4286625, [1, 23, 71, 575, 11431, 40825]),
    (19718475, [7, 25, 115, 575, 2645, 57155]),
    (4407375, [1, 23, 73, 575, 8395, 41975]),
    (20273925, [1, 23, 175, 575, 4025, 41975]),
    (4769625, [115, 575, 875, 9875, 13825, 20125]),
    (21940275, [7, 25, 115, 553, 805, 4025]),
    (5011125, [7, 35, 2905, 4025, 14525, 20125]),
    (5373375, [1, 5, 89, 175, 15575, 20125]),
    (5856375, [1, 23, 25, 35, 805, 3395, 4025, 20125]),
    (6097875, [7, 23, 25, 125, 161, 175, 4025, 20125]),
    (6218625, [5, 7, 115, 161, 2369, 20125]),
    (6460125, [7, 107, 175, 18725]),
    (6580875, [7, 23, 25, 575, 2875, 13625]),
    (6822375, [1, 5, 25, 161, 175, 12995]),
    (7667625, [1, 5, 7, 161]),
    (181909875, [5, 7, 23, 35, 161, 175, 4585, 21091, 22925, 527275]),
    (39545625, [7, 25, 115, 131, 161, 175, 917, 81875]),
    (190241625, [1, 137, 13225, 462875]),
    (41356875, [1, 5, 23, 25, 137, 161, 175, 4025, 4375, 4795, 22057, 23975]),
    (193018875, [1, 5, 23, 25, 35, 161, 175, 18515, 24325, 399625]),
    (41960625, [1, 125, 175, 4865, 22379, 24325]),
    (206905125, [5, 23, 25, 745, 1043, 23989, 119945, 130375]),
    (44979375, [5, 7, 125, 805, 875, 1043, 4375, 5215]),
    (209682375, [1, 161, 575, 17365, 92575, 132125]),
    (45583125, [5, 25, 161, 4375]),
    (218014125, [1, 23, 25, 35, 175, 1099, 4025, 137375]),
]

private def threeOnceBlock139Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 25, 2⟩ : Box)
private def threeOnceBlock139Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, false⟩, ⟨23, 1, false⟩], 27, 1⟩ : Box)
private def threeOnceBlock139Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨23, 1, false⟩], 127, 1⟩ : Box)
private def threeOnceBlock139Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 1, true⟩, ⟨23, 1, false⟩], 159, 1⟩ : Box)
private def threeOnceBlock139Cut4 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 3, false⟩, ⟨7, 1, true⟩, ⟨23, 1, true⟩, ⟨157, 1, false⟩], 159, 0⟩ : Box)
private theorem threeOnceBlock139 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 21, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock139Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock139Cut0 || boxEqual b threeOnceBlock139Cut1 || boxEqual b threeOnceBlock139Cut2 || boxEqual b threeOnceBlock139Cut3 || boxEqual b threeOnceBlock139Cut4) (fuel := 74)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((((rfl | rfl) | rfl) | rfl) | rfl)
    · exact threeOnceBlock134
    · exact threeOnceBlock135
    · exact threeOnceBlock136
    · exact threeOnceBlock137
    · exact threeOnceBlock138
  · exact (show 1 < 21 by decide)
  · exact ⟨10, rfl⟩
  · decide +kernel

private def threeOnceBlock140Rows : List (Nat × List Nat) := [
    (404985, [1, 5, 19, 35, 245, 665, 2755, 7105]),
    (432915, [19, 95, 217, 245, 1519, 7595]),
    (516705, [5, 49, 1295, 4921]),
    (572565, [95, 3895]),
    (600495, [35, 43, 665, 2107]),
    (656355, [1, 5, 235, 329]),
    (5181015, [5, 265, 665, 5035]),
    (14062755, [1, 5, 7, 19, 53, 133, 371, 19133]),
    (109583355, [1, 7, 49, 133, 14455, 274645]),
    (113298045, [5, 35, 20923, 154147]),
    (1108903686765, [1, 5, 7, 19, 49, 67, 931, 6859, 219961, 1680455, 8296141, 82342295]),
]

private theorem threeOnceBlock140 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, false⟩, ⟨19, 1, false⟩], 27, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock140Rows.lookup n).getD [])) (fuel := 28)
  · exact (show 1 < 27 by decide)
  · exact ⟨13, rfl⟩
  · decide +kernel

private def threeOnceBlock141Rows : List (Nat × List Nat) := [
    (1292750025, [5, 7, 25, 35, 665, 48013]),
]

private theorem threeOnceBlock141 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 1, false⟩], 355, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock141Rows.lookup n).getD [])) (fuel := 7)
  · exact (show 1 < 355 by decide)
  · exact ⟨177, rfl⟩
  · decide +kernel

private theorem threeOnceBlock142 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 1, true⟩, ⟨353, 1, false⟩], 355, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 355 by decide)
  · exact ⟨177, rfl⟩
  · decide +kernel

private def threeOnceBlock143Rows : List (Nat × List Nat) := [
    (1271144175, [25, 95, 175, 167675]),
]

private theorem threeOnceBlock143 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 2, false⟩, ⟨353, 1, false⟩], 355, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock143Rows.lookup n).getD [])) (fuel := 2)
  · exact (show 1 < 355 by decide)
  · exact ⟨177, rfl⟩
  · decide +kernel

private def threeOnceBlock144Rows : List (Nat × List Nat) := [
    (39989775, [19, 665, 5275, 140315]),
    (42264075, [1, 7, 19, 25, 361, 5575, 21185, 105925]),
    (43022175, [1, 5, 25, 95, 175, 7945, 12635, 107825]),
    (43401225, [5, 19, 25, 35, 665, 4351, 12635, 108775]),
    (44159325, [5, 133, 475, 1805, 9025, 110675]),
    (45296475, [25, 175, 1805, 113525]),
    (45675525, [5, 241, 665, 2527, 22895, 87001]),
    (47570775, [1, 5, 7, 25, 35, 175, 665, 1805, 9025, 90611]),
    (48707925, [1, 5, 95, 361, 2527, 92777]),
    (49845075, [1, 19, 25, 133, 175, 665, 24985, 63175]),
    (50982225, [1, 19, 35, 6725, 12635, 63175]),
    (51361275, [5, 19, 95, 475, 665, 3325, 12635, 63175]),
    (52498425, [1, 95, 175, 665, 9695, 63175]),
    (53256525, [25, 35, 175, 665, 5339, 63175]),
    (53635575, [1, 7, 25, 35, 175, 475, 3325, 63175]),
    (55530825, [5, 35, 133, 1465, 3325, 51275]),
    (58184175, [35, 40831]),
    (58942275, [19, 25, 311, 665, 5909, 29545]),
    (59321325, [5, 19, 35, 133, 361, 665, 3325, 29735]),
    (60079425, [133, 6023, 11095, 12635]),
    (62732775, [5, 19, 25, 175, 1655, 12635]),
    (63869925, [1, 7, 19, 133, 337, 361, 665, 6403]),
    (1249538325, [1, 133, 175, 665, 46151, 240065]),
    (1256740275, [7, 19, 25, 475, 6859, 240065]),
]

private def threeOnceBlock144Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 1, false⟩], 355, 1⟩ : Box)
private def threeOnceBlock144Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 1, true⟩, ⟨353, 1, false⟩], 355, 0⟩ : Box)
private def threeOnceBlock144Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 2, false⟩, ⟨353, 1, false⟩], 355, 0⟩ : Box)
private theorem threeOnceBlock144 : (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 1, false⟩], 209, 1⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock144Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock144Cut0 || boxEqual b threeOnceBlock144Cut1 || boxEqual b threeOnceBlock144Cut2) (fuel := 75)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock141
    · exact threeOnceBlock142
    · exact threeOnceBlock143
  · exact (show 1 < 209 by decide)
  · exact ⟨104, rfl⟩
  · decide +kernel

private def threeOnceBlock145Rows : List (Nat × List Nat) := [
    (45885, [1, 95, 133, 161]),
    (289275, [25, 95, 2755, 13775]),
    (309225, [31, 589, 1085, 14725]),
    (369075, [5, 19, 37, 95, 703, 3515, 4921, 6475]),
    (408975, [5, 7, 25, 205, 1025, 1435, 5453, 7175]),
    (428925, [25, 35, 301, 1505, 5719, 7525]),
    (468825, [19, 175, 6251, 8225]),
    (528675, [7, 25, 53, 1325, 3325, 9275]),
    (588525, [295, 665, 2065, 10325]),
    (608475, [5, 7, 133, 175, 2135, 10675]),
    (668325, [1, 5, 7, 67, 665, 11725]),
    (708225, [7, 95, 2485, 9443]),
    (728175, [1, 5, 95, 175, 1825, 9709]),
    (788025, [35, 133, 475, 10507]),
    (827925, [1, 5, 19, 25, 35, 665, 2075, 7885]),
    (887775, [5, 7, 25, 95, 175, 623, 665, 8455]),
    (967575, [25, 2425, 3325, 3395]),
    (1007475, [1, 7, 175, 475, 505, 707, 3325, 3535]),
    (1027425, [19, 175, 665, 721, 3325, 3605]),
    (1067325, [5, 19, 25, 95, 107, 749, 3325, 3745]),
    (1087275, [1, 19, 25, 665, 3325, 3815]),
    (1127175, [35, 95, 3325, 3955]),
    (1266825, [1, 25, 35, 475, 889, 4445]),
    (1306725, [5, 175, 665, 4585]),
    (1366575, [1, 5, 7, 35, 137, 475, 685, 3425]),
    (1386525, [7, 95, 973, 3475]),
    (1486275, [5, 25, 95, 3325]),
    (1506225, [35, 151, 175, 2869]),
    (1566075, [1, 35, 175, 475, 785, 1099]),
    (1625925, [5, 19, 95, 175, 475, 1141]),
    (1665825, [1, 5, 25, 95, 175, 1169]),
    (1725675, [5, 7, 133, 665]),
    (1785525, [1, 19, 35, 95]),
    (34304025, [7, 25, 181, 361, 2527, 24073, 31675, 120365]),
    (326790975, [5, 7, 25, 133, 665, 6335]),
    (36199275, [5, 19, 35, 95, 955, 6685, 33425, 127015]),
    (36578325, [1, 5, 7, 19, 25, 175, 361, 3325, 33775, 128345]),
    (37336425, [7, 25, 665, 3743, 26201, 131005]),
    (37715475, [5, 35, 133, 475, 26467, 132335]),
]

private def threeOnceBlock145Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 21, 2⟩ : Box)
private def threeOnceBlock145Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, false⟩, ⟨19, 1, false⟩], 27, 1⟩ : Box)
private def threeOnceBlock145Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 2, true⟩, ⟨7, 1, true⟩, ⟨19, 1, false⟩], 209, 1⟩ : Box)
private theorem threeOnceBlock145 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 19, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock145Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock145Cut0 || boxEqual b threeOnceBlock145Cut1 || boxEqual b threeOnceBlock145Cut2) (fuel := 99)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock139
    · exact threeOnceBlock140
    · exact threeOnceBlock144
  · exact (show 1 < 19 by decide)
  · exact ⟨9, rfl⟩
  · decide +kernel

private theorem threeOnceBlock146 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, true⟩, ⟨17, 1, false⟩], 51, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun _ => [])) (fuel := 1)
  · exact (show 1 < 51 by decide)
  · exact ⟨25, rfl⟩
  · decide +kernel

private def threeOnceBlock147Rows : List (Nat × List Nat) := [
    (15081465, [17, 355, 4165, 70805]),
    (6210015, [1, 5, 7, 17, 71, 595, 3479, 17395]),
    (15506295, [1, 5, 7, 17, 35, 595, 4165, 60809]),
    (6384945, [1, 5, 17, 85, 595, 1715, 6205, 8687]),
    (16780785, [85, 119, 595, 2765, 10115, 22831]),
    (6909735, [5, 17, 343, 4165]),
    (17630445, [5, 7, 17, 35, 49, 83, 119, 595, 2023, 14161]),
    (50817165, [1, 5, 49, 415, 833, 7055]),
    (132334545, [1, 7, 35, 289, 833, 5831, 52955, 518959]),
    (486253833135, [1, 7, 17, 245, 2023, 4913, 74137, 437257, 1260329, 7433369]),
    (144229785, [49, 3395, 166355, 196231]),
    (150177405, [1, 7, 119, 505, 5831, 14161, 34643, 204323]),
    (153151215, [1, 5, 49, 515, 29155, 176645]),
    (159098835, [5, 49, 749, 99127]),
    (162072645, [1, 5, 17, 35, 9265, 37387]),
    (1176141855, [1, 7, 119, 343, 10115, 40817, 99127, 271313]),
    (2856344505, [7, 35, 289, 2023, 5831, 70805]),
]

private theorem threeOnceBlock147 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 2, false⟩, ⟨17, 1, false⟩], 69, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock147Rows.lookup n).getD [])) (fuel := 28)
  · exact (show 1 < 69 by decide)
  · exact ⟨34, rfl⟩
  · decide +kernel

private def threeOnceBlock148Rows : List (Nat × List Nat) := [
    (23205, [5, 17, 65, 119, 221, 1547]),
    (25935, [1, 65, 95, 1729]),
    (31395, [1, 65, 161, 1495]),
    (39585, [455, 1015]),
    (42315, [1, 5, 13, 65, 217, 1085]),
    (50505, [13, 185, 455, 481]),
    (55965, [1, 13, 41, 91, 287, 533]),
    (58695, [43, 65, 215, 559]),
    (64155, [5, 7, 91, 611]),
    (72345, [7, 455]),
    (80535, [1, 5, 13, 35, 65, 91]),
    (83265, [35, 91]),
    (1188915, [1, 5, 13, 35, 67, 845, 4355, 6097]),
    (1259895, [7, 35, 91, 923, 2485, 6461]),
    (1295385, [5, 91, 2555, 6643]),
    (1401855, [7, 65, 1183, 5915]),
    (1472835, [7, 35, 65, 83, 169, 5395]),
    (1579305, [5, 7, 13, 35, 455, 3115]),
    (1721265, [1, 5, 13, 35, 65, 679]),
    (23299185, [5, 7, 13, 35, 505, 10985]),
    (23760555, [5, 13, 515, 2197]),
    (33915, [1, 5, 7, 17, 595, 665]),
    (41055, [1, 5, 23, 805]),
    (51765, [5, 145]),
    (387345, [1, 5, 17, 31, 49, 85, 245, 1085, 4165, 7595]),
    (940695, [1, 5, 7, 31, 1085, 3689]),
    (1715385, [5, 31, 35, 155, 217, 595]),
    (462315, [85, 119, 1813, 9065]),
    (512295, [1, 41, 245, 287, 4165, 4879]),
    (537285, [5, 7, 17, 85, 3655, 5117]),
    (587265, [1, 17, 47, 119, 1645, 5593]),
    (662235, [7, 119, 595, 4505]),
    (737205, [5, 49, 85, 2891]),
    (762195, [17, 61, 85, 2135]),
    (837165, [17, 85]),
]

private def threeOnceBlock148Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 19, 2⟩ : Box)
private def threeOnceBlock148Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, true⟩, ⟨17, 1, false⟩], 51, 1⟩ : Box)
private def threeOnceBlock148Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 2, false⟩, ⟨17, 1, false⟩], 69, 1⟩ : Box)
private theorem threeOnceBlock148 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 13, 2⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock148Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock148Cut0 || boxEqual b threeOnceBlock148Cut1 || boxEqual b threeOnceBlock148Cut2) (fuel := 51)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with ((rfl | rfl) | rfl)
    · exact threeOnceBlock145
    · exact threeOnceBlock146
    · exact threeOnceBlock147
  · exact (show 1 < 13 by decide)
  · exact ⟨6, rfl⟩
  · decide +kernel

private def threeOnceBlock149Rows : List (Nat × List Nat) := [
    (257565, [1, 7, 11, 55, 223, 669]),
    (262185, [1, 33, 227, 681]),
    (264495, [1, 11, 231, 687]),
    (269115, [3, 7, 11, 21, 33, 55, 77, 699]),
    (276045, [1, 3, 7, 11, 21, 33, 77, 717]),
    (278355, [5, 7, 11, 35, 77, 723]),
    (289905, [1, 5, 11, 33, 35, 77, 251, 385]),
    (296835, [1, 7, 35, 77, 257, 385]),
    (303765, [1, 77, 263, 385]),
    (310695, [1, 35, 269, 385]),
    (313005, [1, 3, 7, 11, 271, 385]),
    (319935, [3, 21, 33, 77, 231, 277]),
    (324555, [1, 7, 21, 77, 231, 281]),
    (326865, [1, 3, 11, 77, 231, 283]),
    (338415, [1, 7, 21, 55, 77, 385]),
    (354585, [77, 385]),
    (359205, [7, 11, 35, 385]),
    (361515, [1, 5, 35, 385]),
    (366135, [1, 5, 11, 385]),
    (382305, [3, 7, 77, 231]),
    (389235, [7, 11, 33, 231]),
    (400785, [1, 3, 5, 15, 33, 165]),
    (403095, [1, 11, 33, 165]),
    (407715, [1, 7, 11, 35, 55, 77]),
    (414645, [7, 11, 55, 77]),
    (423885, [1, 11, 35, 55]),
    (430815, [11, 55]),
    (437745, [1, 3, 5, 21]),
    (442365, [1, 5]),
]

private theorem threeOnceBlock149 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, true⟩, ⟨11, 1, true⟩], 213, 1⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock149Rows.lookup n).getD [])) (fuel := 87)
  · exact (show 1 < 213 by decide)
  · exact ⟨106, rfl⟩
  · decide +kernel

private def threeOnceBlock150Rows : List (Nat × List Nat) := [
    (243705, [1, 7, 21, 33, 35, 77, 231, 633]),
]

private theorem threeOnceBlock150 : (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, true⟩, ⟨11, 1, true⟩, ⟨211, 1, false⟩], 213, 0⟩ : Box).Closed := by
  apply replay_closes (witness := (fun n => (threeOnceBlock150Rows.lookup n).getD [])) (fuel := 1)
  · exact (show 1 < 213 by decide)
  · exact ⟨106, rfl⟩
  · decide +kernel

private def threeOnceBlock151Rows : List (Nat × List Nat) := [
    (15015, [55, 455, 715, 1001]),
    (19635, [1, 5, 11, 17, 77, 187, 595, 1309]),
    (21945, [7, 55, 665, 1463]),
    (26565, [7, 23, 35, 77, 253, 1771]),
    (33495, [5, 145, 385, 1595]),
    (35805, [1, 5, 11, 55, 341, 1705]),
    (42735, [1, 11, 35, 2035]),
    (47355, [5, 35, 55, 77, 451, 1435]),
    (49665, [1, 5, 7, 55, 473, 1505]),
    (54285, [1, 47, 329, 1645]),
    (61215, [1, 53, 77, 1855]),
    (68145, [1, 5, 11, 55, 59, 77, 295, 385, 413, 649]),
    (70455, [1, 11, 61, 77, 305, 385, 427, 671]),
    (77385, [1, 7, 35, 67, 201, 385, 469, 737]),
    (82005, [1, 11, 55, 71, 77, 385, 497, 781]),
    (84315, [1, 5, 11, 73, 77, 385, 511, 803]),
    (91245, [1, 5, 7, 395, 553, 869]),
    (95865, [5, 11, 77, 385, 415, 913]),
    (102795, [1, 5, 7, 11, 55, 89, 623, 979]),
    (112035, [7, 11, 55, 97, 485, 1067]),
    (116655, [5, 77, 505, 1111]),
    (118965, [1, 35, 55, 77, 385, 1133]),
    (123585, [5, 7, 11, 77, 385, 1177]),
    (125895, [11, 55, 385, 1199]),
    (130515, [1, 5, 7, 11, 21, 35, 77, 113, 565, 791]),
    (146685, [7, 11, 127, 1397]),
    (151305, [77, 1441]),
    (158235, [1, 137, 385, 959]),
    (160545, [35, 77, 385, 973]),
    (172095, [1, 7, 11, 35, 77, 149, 385, 745]),
    (174405, [5, 7, 11, 35, 55, 77, 151, 1057]),
    (181335, [5, 11, 35, 55, 157, 1099]),
    (188265, [7, 11, 35, 55, 77, 1141]),
    (192885, [1, 55, 77, 1169]),
    (199815, [55, 1211]),
    (206745, [1, 5, 7, 11, 55, 77, 179, 895]),
    (209055, [55, 77, 181, 905]),
    (220605, [1, 11, 191, 955]),
    (222915, [3, 11, 35, 55, 77, 965]),
    (227535, [5, 55, 77, 985]),
    (229845, [3, 35, 77, 995]),
]

private def threeOnceBlock151Cut0 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 9, 3⟩ : Box)
private def threeOnceBlock151Cut1 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩, ⟨7, 1, false⟩], 13, 2⟩ : Box)
private def threeOnceBlock151Cut2 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, true⟩, ⟨11, 1, true⟩], 213, 1⟩ : Box)
private def threeOnceBlock151Cut3 : Box := (⟨[⟨3, 1, true⟩, ⟨5, 1, true⟩, ⟨7, 1, true⟩, ⟨11, 1, true⟩, ⟨211, 1, false⟩], 213, 0⟩ : Box)
private theorem threeOnceBlock151 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 3⟩ : Box).Closed := by
  apply replayWithCuts_closes (witness := (fun n => (threeOnceBlock151Rows.lookup n).getD [])) (cut := fun b => boxEqual b threeOnceBlock151Cut0 || boxEqual b threeOnceBlock151Cut1 || boxEqual b threeOnceBlock151Cut2 || boxEqual b threeOnceBlock151Cut3) (fuel := 107)
  · intro b hb
    simp only [Bool.or_eq_true, boxEqual_iff_eq] at hb
    rcases hb with (((rfl | rfl) | rfl) | rfl)
    · exact threeOnceBlock23
    · exact threeOnceBlock148
    · exact threeOnceBlock149
    · exact threeOnceBlock150
  · exact (show 1 < 7 by decide)
  · exact ⟨3, rfl⟩
  · decide +kernel

theorem threeOnceComputed0 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 0⟩ : Box).Closed :=
  threeOnceBlock1

theorem threeOnceComputed1 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 1⟩ : Box).Closed :=
  threeOnceBlock2

theorem threeOnceComputed2 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 2⟩ : Box).Closed :=
  threeOnceBlock3

theorem threeOnceComputed3 : (⟨[⟨3, 1, true⟩, ⟨5, 1, false⟩], 7, 3⟩ : Box).Closed :=
  threeOnceBlock151

end OddWeirdSubproblems
