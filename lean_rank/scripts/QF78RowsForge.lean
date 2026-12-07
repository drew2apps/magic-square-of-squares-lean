-- Written by an AI model (LR78), not read by a person.
import LeanRank.QF78.Rows1
import LeanRank.QF78.Rows2
import LeanRank.QF78.Rows3
import LeanRank.QF78.Rows4
import LeanRank.QF78.Rows5
import LeanRank.QF78.Rows6
import LeanRank.QF78.Rows7
import LeanRank.QF78.Rows8
import LeanRank.QF78.Rows9
import LeanRank.QF78.Rows10
import LeanRank.QF78.Rows11

/-!
# Forged claims against the class certificates and census batches of `LeanRank.QF78` (each must FAIL)

Written by an AI model (LR78); not read by a person. Not part of the library. Run with
`lake env lean scripts/QF78RowsForge.lean` from `lean_rank/`.

**Expected: exactly 83 errors, one per forged claim, and no other error.** Per class `E_{m,n}`:
(a) the survivors of the first field of the first coset claimed to include the class `0` as well (`decide` refuses);
(b) `finrank_m_n` claimed for the curve with `e₃ + 1` (refused: another curve). Per census batch: (c) its
statement claimed with the ratio `2 : 1` added (refused: another statement).
-/

open LeanRank.QF78 MagicSquareOfSquares
open LeanRank.RankZeroGen (classesOf)

-- F1a (49, 31)
example : survOf ((classesOf C49_31.F0_0.S).zip C49_31.sp0_0) = (0 : ℤ) :: C49_31.L0_0 := by
  decide +kernel

-- F1b (49, 31)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-5764801) (-923520)).Point = 0 :=
  C49_31.finrank_49_31

-- F-Rows1
example : ∀ p ∈ ((2, 1) :: Rows1.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows1.no_mss_batch

-- F2a (161, 127)
example : survOf ((classesOf C161_127.F0_0.S).zip C161_127.sp0_0) = (0 : ℤ) :: C161_127.L0_0 := by
  decide +kernel

-- F2b (161, 127)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-671898241) (-260144640)).Point = 0 :=
  C161_127.finrank_161_127

-- F3a (881, 799)
example : survOf ((classesOf C881_799.F0_0.S).zip C881_799.sp0_0) = (0 : ℤ) :: C881_799.L0_0 := by
  decide +kernel

-- F3b (881, 799)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-602425897921) (-407555836800)).Point = 0 :=
  C881_799.finrank_881_799

-- F4a (119, 41)
example : survOf ((classesOf C119_41.F0_0.S).zip C119_41.sp0_0) = (0 : ℤ) :: C119_41.L0_0 := by
  decide +kernel

-- F4b (119, 41)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-200533921) (-2825760)).Point = 0 :=
  C119_41.finrank_119_41

-- F5a (153, 104)
example : survOf ((classesOf C153_104.F0_0.S).zip C153_104.sp0_0) = (0 : ℤ) :: C153_104.L0_0 := by
  decide +kernel

-- F5b (153, 104)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-547981281) (-116985855)).Point = 0 :=
  C153_104.finrank_153_104

-- F6a (391, 120)
example : survOf ((classesOf C391_120.F0_0.S).zip C391_120.sp0_0) = (0 : ℤ) :: C391_120.L0_0 := by
  decide +kernel

-- F6b (391, 120)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-23372600161) (-207359999)).Point = 0 :=
  C391_120.finrank_391_120

-- F-Rows2
example : ∀ p ∈ ((2, 1) :: Rows2.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows2.no_mss_batch

-- F7a (337, 287)
example : survOf ((classesOf C337_287.F0_0.S).zip C337_287.sp0_0) = (0 : ℤ) :: C337_287.L0_0 := by
  decide +kernel

-- F7b (337, 287)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-12897917761) (-6784652160)).Point = 0 :=
  C337_287.finrank_337_287

-- F8a (525, 92)
example : survOf ((classesOf C525_92.F0_0.S).zip C525_92.sp0_0) = (0 : ℤ) :: C525_92.L0_0 := by
  decide +kernel

-- F8b (525, 92)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-75969140625) (-71639295)).Point = 0 :=
  C525_92.finrank_525_92

-- F9a (55, 48)
example : survOf ((classesOf C55_48.F0_0.S).zip C55_48.sp0_0) = (0 : ℤ) :: C55_48.L0_0 := by
  decide +kernel

-- F9b (55, 48)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-9150625) (-5308415)).Point = 0 :=
  C55_48.finrank_55_48

-- F10a (275, 252)
example : survOf ((classesOf C275_252.F0_0.S).zip C275_252.sp0_0) = (0 : ℤ) :: C275_252.L0_0 := by
  decide +kernel

-- F10b (275, 252)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-5719140625) (-4032758015)).Point = 0 :=
  C275_252.finrank_275_252

-- F11a (805, 348)
example : survOf ((classesOf C805_348.F0_0.S).zip C805_348.sp0_0) = (0 : ℤ) :: C805_348.L0_0 := by
  decide +kernel

-- F11b (805, 348)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-419936400625) (-14666178815)).Point = 0 :=
  C805_348.finrank_805_348

-- F-Rows3
example : ∀ p ∈ ((2, 1) :: Rows3.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows3.no_mss_batch

-- F12a (208, 105)
example : survOf ((classesOf C208_105.F0_0.S).zip C208_105.sp0_0) = (0 : ℤ) :: C208_105.L0_0 := by
  decide +kernel

-- F12b (208, 105)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-1871773696) (-121550624)).Point = 0 :=
  C208_105.finrank_208_105

-- F13a (511, 449)
example : survOf ((classesOf C511_449.F0_0.S).zip C511_449.sp0_0) = (0 : ℤ) :: C511_449.L0_0 := by
  decide +kernel

-- F13b (511, 449)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-68184176641) (-40642963200)).Point = 0 :=
  C511_449.finrank_511_449

-- F14a (728, 615)
example : survOf ((classesOf C728_615.F0_0.S).zip C728_615.sp0_0) = (0 : ℤ) :: C728_615.L0_0 := by
  decide +kernel

-- F14b (728, 615)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-280883040256) (-143054150624)).Point = 0 :=
  C728_615.finrank_728_615

-- F15a (825, 232)
example : survOf ((classesOf C825_232.F0_0.S).zip C825_232.sp0_0) = (0 : ℤ) :: C825_232.L0_0 := by
  decide +kernel

-- F15b (825, 232)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-463250390625) (-2897022975)).Point = 0 :=
  C825_232.finrank_825_232

-- F16a (713, 216)
example : survOf ((classesOf C713_216.F0_0.S).zip C713_216.sp0_0) = (0 : ℤ) :: C713_216.L0_0 := by
  decide +kernel

-- F16b (713, 216)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-258439040161) (-2176782335)).Point = 0 :=
  C713_216.finrank_713_216

-- F-Rows4
example : ∀ p ∈ ((2, 1) :: Rows4.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows4.no_mss_batch

-- F17a (193, 17)
example : survOf ((classesOf C193_17.F0_0.S).zip C193_17.sp0_0) = (0 : ℤ) :: C193_17.L0_0 := by
  decide +kernel

-- F17b (193, 17)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-1387488001) (-83520)).Point = 0 :=
  C193_17.finrank_193_17

-- F18a (953, 721)
example : survOf ((classesOf C953_721.F0_0.S).zip C953_721.sp0_0) = (0 : ℤ) :: C953_721.L0_0 := by
  decide +kernel

-- F18b (953, 721)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-824843587681) (-270234665280)).Point = 0 :=
  C953_721.finrank_953_721

-- F19a (551, 240)
example : survOf ((classesOf C551_240.F0_0.S).zip C551_240.sp0_0) = (0 : ℤ) :: C551_240.L0_0 := by
  decide +kernel

-- F19b (551, 240)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-92173567201) (-3317759999)).Point = 0 :=
  C551_240.finrank_551_240

-- F20a (800, 369)
example : survOf ((classesOf C800_369.F0_0.S).zip C800_369.sp0_0) = (0 : ℤ) :: C800_369.L0_0 := by
  decide +kernel

-- F20b (800, 369)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-409600000000) (-18539817920)).Point = 0 :=
  C800_369.finrank_800_369

-- F-Rows5
example : ∀ p ∈ ((2, 1) :: Rows5.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows5.no_mss_batch

-- F21a (391, 337)
example : survOf ((classesOf C391_337.F0_0.S).zip C391_337.sp0_0) = (0 : ℤ) :: C391_337.L0_0 := by
  decide +kernel

-- F21b (391, 337)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-23372600161) (-12897917760)).Point = 0 :=
  C391_337.finrank_391_337

-- F22a (272, 225)
example : survOf ((classesOf C272_225.F0_0.S).zip C272_225.sp0_0) = (0 : ℤ) :: C272_225.L0_0 := by
  decide +kernel

-- F22b (272, 225)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-5473632256) (-2562890624)).Point = 0 :=
  C272_225.finrank_272_225

-- F23a (231, 160)
example : survOf ((classesOf C231_160.F0_0.S).zip C231_160.sp0_0) = (0 : ℤ) :: C231_160.L0_0 := by
  decide +kernel

-- F23b (231, 160)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-2847396321) (-655359999)).Point = 0 :=
  C231_160.finrank_231_160

-- F-Rows6
example : ∀ p ∈ ((2, 1) :: Rows6.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows6.no_mss_batch

-- F24a (952, 495)
example : survOf ((classesOf C952_495.F0_0.S).zip C952_495.sp0_0) = (0 : ℤ) :: C952_495.L0_0 := by
  decide +kernel

-- F24b (952, 495)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-821386940416) (-60037250624)).Point = 0 :=
  C952_495.finrank_952_495

-- F25a (600, 481)
example : survOf ((classesOf C600_481.F0_0.S).zip C600_481.sp0_0) = (0 : ℤ) :: C600_481.L0_0 := by
  decide +kernel

-- F25b (600, 481)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-129600000000) (-53527912320)).Point = 0 :=
  C600_481.finrank_600_481

-- F26a (168, 95)
example : survOf ((classesOf C168_95.F0_0.S).zip C168_95.sp0_0) = (0 : ℤ) :: C168_95.L0_0 := by
  decide +kernel

-- F26b (168, 95)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-796594176) (-81450624)).Point = 0 :=
  C168_95.finrank_168_95

-- F27a (624, 407)
example : survOf ((classesOf C624_407.F0_0.S).zip C624_407.sp0_0) = (0 : ℤ) :: C624_407.L0_0 := by
  decide +kernel

-- F27b (624, 407)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-151613669376) (-27439591200)).Point = 0 :=
  C624_407.finrank_624_407

-- F-Rows7
example : ∀ p ∈ ((2, 1) :: Rows7.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows7.no_mss_batch

-- F28a (673, 239)
example : survOf ((classesOf C673_239.F0_0.S).zip C673_239.sp0_0) = (0 : ℤ) :: C673_239.L0_0 := by
  decide +kernel

-- F28b (673, 239)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-205144679041) (-3262808640)).Point = 0 :=
  C673_239.finrank_673_239

-- F29a (911, 391)
example : survOf ((classesOf C911_391.F0_0.S).zip C911_391.sp0_0) = (0 : ℤ) :: C911_391.L0_0 := by
  decide +kernel

-- F29b (911, 391)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-688768866241) (-23372600160)).Point = 0 :=
  C911_391.finrank_911_391

-- F30a (967, 881)
example : survOf ((classesOf C967_881.F0_0.S).zip C967_881.sp0_0) = (0 : ℤ) :: C967_881.L0_0 := by
  decide +kernel

-- F30b (967, 881)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-874391437921) (-602425897920)).Point = 0 :=
  C967_881.finrank_967_881

-- F-Rows8
example : ∀ p ∈ ((2, 1) :: Rows8.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows8.no_mss_batch

-- F31a (1319, 679)
example : survOf ((classesOf C1319_679.F0_0.S).zip C1319_679.sp0_0) = (0 : ℤ) :: C1319_679.L0_0 := by
  decide +kernel

-- F31b (1319, 679)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-3026768337121) (-212558803680)).Point = 0 :=
  C1319_679.finrank_1319_679

-- F32a (1687, 23)
example : survOf ((classesOf C1687_23.F0_0.S).zip C1687_23.sp0_0) = (0 : ℤ) :: C1687_23.L0_0 := by
  decide +kernel

-- F32b (1687, 23)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-8099539548961) (-279840)).Point = 0 :=
  C1687_23.finrank_1687_23

-- F-Rows9
example : ∀ p ∈ ((2, 1) :: Rows9.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows9.no_mss_batch

-- F33a (983, 73)
example : survOf ((classesOf C983_73.F0_0.S).zip C983_73.sp0_0) = (0 : ℤ) :: C983_73.L0_0 := by
  decide +kernel

-- F33b (983, 73)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-933714431521) (-28398240)).Point = 0 :=
  C983_73.finrank_983_73

-- F34a (1289, 223)
example : survOf ((classesOf C1289_223.F0_0.S).zip C1289_223.sp0_0) = (0 : ℤ) :: C1289_223.L0_0 := by
  decide +kernel

-- F34b (1289, 223)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-2760652033441) (-2472973440)).Point = 0 :=
  C1289_223.finrank_1289_223

-- F-Rows10
example : ∀ p ∈ ((2, 1) :: Rows10.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows10.no_mss_batch

-- F35a (1103, 529)
example : survOf ((classesOf C1103_529.F0_0.S).zip C1103_529.sp0_0) = (0 : ℤ) :: C1103_529.L0_0 := by
  decide +kernel

-- F35b (1103, 529)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-1480137458881) (-78310985280)).Point = 0 :=
  C1103_529.finrank_1103_529

-- F36a (1279, 47)
example : survOf ((classesOf C1279_47.F0_0.S).zip C1279_47.sp0_0) = (0 : ℤ) :: C1279_47.L0_0 := by
  decide +kernel

-- F36b (1279, 47)
example : Module.finrank ℤ (LeanRank.RankZeroGen.curve (-2675975777281) (-4879680)).Point = 0 :=
  C1279_47.finrank_1279_47

-- F-Rows11
example : ∀ p ∈ ((2, 1) :: Rows11.ratios), ∀ a b c d e f g h i T : ℤ,
    IsMSS a b c d e f g h i T → [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup →
      (b + d) * p.2 ≠ (h + f) * p.1 :=
  Rows11.no_mss_batch

