import LeanRank.RankZeroCert3

/-!
# The certificate `c991` and its 512 row checks

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proof of
`NoMSS991Final.lean`, on which the census counts (991,263) and (627,364) as closed (`docs/DECISIONS.md`).

`C991 : y² = x(x − 42978642333)(x + 43697445792)`; `c991 : Cert3` and **`c991_check : c991.check = true`**, checked
by the kernel one row `d₁` at a time (512 rows of 256 classes).  Used in `RankZero991`.
-/

open LeanRank.RankZeroGen

namespace LeanRank.RankZero991

def sq16 : List ℤ := [0, 1, 4, 9]
def sq32 : List ℤ := [0, 1, 4, 9, 16, 17, 25]

def c991 : Cert3 where
  e₂ := 42978642333
  e₃ := -43697445792
  S₁ := [2, 3, 7, 11, 13, 19, 263, 991]
  S₂ := [3, 5, 11, 19, 29, 263, 991]
  good := [(1, 1), (621357, 260633), (-521266, -621357), (-329802, -164901)]
  tests := [.base (.twE 3 14326214111 (-14565815264)), .base (.twE 11 3907149303 (-3972495072)),
    .base (.twE 19 2262033807 (-2299865568)), .m1E 991 43368963, .x2 263 621357 (-166149984),
    .m0E 7 (-891784608), .m0E 13 (-258564768), .m2E 29 103063125, .base (.tab 2 16 sq16),
    .base (.tab 2 32 sq32)]

/-- The 512 classes `d₁`, in eight blocks of 64 (one `rfl` on all 512 exceeds the elaborator's recursion depth). -/
def L991a : List ℤ := [1, 991, 263, 260633, 19, 18829, 4997, 4952027, 13, 12883, 3419, 3388229, 247, 244777, 64961, 64376351, 11, 10901, 2893, 2866963, 209, 207119, 54967, 54472297, 143, 141713, 37609, 37270519, 2717, 2692547, 714571, 708139861, 7, 6937, 1841, 1824431, 133, 131803, 34979, 34664189, 91, 90181, 23933, 23717603, 1729, 1713439, 454727, 450634457, 77, 76307, 20251, 20068741, 1463, 1449833, 384769, 381306079, 1001, 991991, 263263, 260893633, 19019, 18847829, 5001997, 4956979027]

def L991b : List ℤ := [3, 2973, 789, 781899, 57, 56487, 14991, 14856081, 39, 38649, 10257, 10164687, 741, 734331, 194883, 193129053, 33, 32703, 8679, 8600889, 627, 621357, 164901, 163416891, 429, 425139, 112827, 111811557, 8151, 8077641, 2143713, 2124419583, 21, 20811, 5523, 5473293, 399, 395409, 104937, 103992567, 273, 270543, 71799, 71152809, 5187, 5140317, 1364181, 1351903371, 231, 228921, 60753, 60206223, 4389, 4349499, 1154307, 1143918237, 3003, 2975973, 789789, 782680899, 57057, 56543487, 15005991, 14870937081]

def L991c : List ℤ := [2, 1982, 526, 521266, 38, 37658, 9994, 9904054, 26, 25766, 6838, 6776458, 494, 489554, 129922, 128752702, 22, 21802, 5786, 5733926, 418, 414238, 109934, 108944594, 286, 283426, 75218, 74541038, 5434, 5385094, 1429142, 1416279722, 14, 13874, 3682, 3648862, 266, 263606, 69958, 69328378, 182, 180362, 47866, 47435206, 3458, 3426878, 909454, 901268914, 154, 152614, 40502, 40137482, 2926, 2899666, 769538, 762612158, 2002, 1983982, 526526, 521787266, 38038, 37695658, 10003994, 9913958054]

def L991d : List ℤ := [6, 5946, 1578, 1563798, 114, 112974, 29982, 29712162, 78, 77298, 20514, 20329374, 1482, 1468662, 389766, 386258106, 66, 65406, 17358, 17201778, 1254, 1242714, 329802, 326833782, 858, 850278, 225654, 223623114, 16302, 16155282, 4287426, 4248839166, 42, 41622, 11046, 10946586, 798, 790818, 209874, 207985134, 546, 541086, 143598, 142305618, 10374, 10280634, 2728362, 2703806742, 462, 457842, 121506, 120412446, 8778, 8698998, 2308614, 2287836474, 6006, 5951946, 1579578, 1565361798, 114114, 113086974, 30011982, 29741874162]

def L991e : List ℤ := [-1, -991, -263, -260633, -19, -18829, -4997, -4952027, -13, -12883, -3419, -3388229, -247, -244777, -64961, -64376351, -11, -10901, -2893, -2866963, -209, -207119, -54967, -54472297, -143, -141713, -37609, -37270519, -2717, -2692547, -714571, -708139861, -7, -6937, -1841, -1824431, -133, -131803, -34979, -34664189, -91, -90181, -23933, -23717603, -1729, -1713439, -454727, -450634457, -77, -76307, -20251, -20068741, -1463, -1449833, -384769, -381306079, -1001, -991991, -263263, -260893633, -19019, -18847829, -5001997, -4956979027]

def L991f : List ℤ := [-3, -2973, -789, -781899, -57, -56487, -14991, -14856081, -39, -38649, -10257, -10164687, -741, -734331, -194883, -193129053, -33, -32703, -8679, -8600889, -627, -621357, -164901, -163416891, -429, -425139, -112827, -111811557, -8151, -8077641, -2143713, -2124419583, -21, -20811, -5523, -5473293, -399, -395409, -104937, -103992567, -273, -270543, -71799, -71152809, -5187, -5140317, -1364181, -1351903371, -231, -228921, -60753, -60206223, -4389, -4349499, -1154307, -1143918237, -3003, -2975973, -789789, -782680899, -57057, -56543487, -15005991, -14870937081]

def L991g : List ℤ := [-2, -1982, -526, -521266, -38, -37658, -9994, -9904054, -26, -25766, -6838, -6776458, -494, -489554, -129922, -128752702, -22, -21802, -5786, -5733926, -418, -414238, -109934, -108944594, -286, -283426, -75218, -74541038, -5434, -5385094, -1429142, -1416279722, -14, -13874, -3682, -3648862, -266, -263606, -69958, -69328378, -182, -180362, -47866, -47435206, -3458, -3426878, -909454, -901268914, -154, -152614, -40502, -40137482, -2926, -2899666, -769538, -762612158, -2002, -1983982, -526526, -521787266, -38038, -37695658, -10003994, -9913958054]

def L991h : List ℤ := [-6, -5946, -1578, -1563798, -114, -112974, -29982, -29712162, -78, -77298, -20514, -20329374, -1482, -1468662, -389766, -386258106, -66, -65406, -17358, -17201778, -1254, -1242714, -329802, -326833782, -858, -850278, -225654, -223623114, -16302, -16155282, -4287426, -4248839166, -42, -41622, -11046, -10946586, -798, -790818, -209874, -207985134, -546, -541086, -143598, -142305618, -10374, -10280634, -2728362, -2703806742, -462, -457842, -121506, -120412446, -8778, -8698998, -2308614, -2287836474, -6006, -5951946, -1579578, -1565361798, -114114, -113086974, -30011982, -29741874162]

theorem c991_S1 : classesOf c991.S₁ = L991a ++ L991b ++ L991c ++ L991d ++ L991e ++ L991f ++ L991g ++ L991h := by decide +kernel

theorem c991_row_p1 : c991.row (1) = true := by decide +kernel
theorem c991_row_p991 : c991.row (991) = true := by decide +kernel
theorem c991_row_p263 : c991.row (263) = true := by decide +kernel
theorem c991_row_p260633 : c991.row (260633) = true := by decide +kernel
theorem c991_row_p19 : c991.row (19) = true := by decide +kernel
theorem c991_row_p18829 : c991.row (18829) = true := by decide +kernel
theorem c991_row_p4997 : c991.row (4997) = true := by decide +kernel
theorem c991_row_p4952027 : c991.row (4952027) = true := by decide +kernel
theorem c991_row_p13 : c991.row (13) = true := by decide +kernel
theorem c991_row_p12883 : c991.row (12883) = true := by decide +kernel
theorem c991_row_p3419 : c991.row (3419) = true := by decide +kernel
theorem c991_row_p3388229 : c991.row (3388229) = true := by decide +kernel
theorem c991_row_p247 : c991.row (247) = true := by decide +kernel
theorem c991_row_p244777 : c991.row (244777) = true := by decide +kernel
theorem c991_row_p64961 : c991.row (64961) = true := by decide +kernel
theorem c991_row_p64376351 : c991.row (64376351) = true := by decide +kernel
theorem c991_row_p11 : c991.row (11) = true := by decide +kernel
theorem c991_row_p10901 : c991.row (10901) = true := by decide +kernel
theorem c991_row_p2893 : c991.row (2893) = true := by decide +kernel
theorem c991_row_p2866963 : c991.row (2866963) = true := by decide +kernel
theorem c991_row_p209 : c991.row (209) = true := by decide +kernel
theorem c991_row_p207119 : c991.row (207119) = true := by decide +kernel
theorem c991_row_p54967 : c991.row (54967) = true := by decide +kernel
theorem c991_row_p54472297 : c991.row (54472297) = true := by decide +kernel
theorem c991_row_p143 : c991.row (143) = true := by decide +kernel
theorem c991_row_p141713 : c991.row (141713) = true := by decide +kernel
theorem c991_row_p37609 : c991.row (37609) = true := by decide +kernel
theorem c991_row_p37270519 : c991.row (37270519) = true := by decide +kernel
theorem c991_row_p2717 : c991.row (2717) = true := by decide +kernel
theorem c991_row_p2692547 : c991.row (2692547) = true := by decide +kernel
theorem c991_row_p714571 : c991.row (714571) = true := by decide +kernel
theorem c991_row_p708139861 : c991.row (708139861) = true := by decide +kernel
theorem c991_row_p7 : c991.row (7) = true := by decide +kernel
theorem c991_row_p6937 : c991.row (6937) = true := by decide +kernel
theorem c991_row_p1841 : c991.row (1841) = true := by decide +kernel
theorem c991_row_p1824431 : c991.row (1824431) = true := by decide +kernel
theorem c991_row_p133 : c991.row (133) = true := by decide +kernel
theorem c991_row_p131803 : c991.row (131803) = true := by decide +kernel
theorem c991_row_p34979 : c991.row (34979) = true := by decide +kernel
theorem c991_row_p34664189 : c991.row (34664189) = true := by decide +kernel
theorem c991_row_p91 : c991.row (91) = true := by decide +kernel
theorem c991_row_p90181 : c991.row (90181) = true := by decide +kernel
theorem c991_row_p23933 : c991.row (23933) = true := by decide +kernel
theorem c991_row_p23717603 : c991.row (23717603) = true := by decide +kernel
theorem c991_row_p1729 : c991.row (1729) = true := by decide +kernel
theorem c991_row_p1713439 : c991.row (1713439) = true := by decide +kernel
theorem c991_row_p454727 : c991.row (454727) = true := by decide +kernel
theorem c991_row_p450634457 : c991.row (450634457) = true := by decide +kernel
theorem c991_row_p77 : c991.row (77) = true := by decide +kernel
theorem c991_row_p76307 : c991.row (76307) = true := by decide +kernel
theorem c991_row_p20251 : c991.row (20251) = true := by decide +kernel
theorem c991_row_p20068741 : c991.row (20068741) = true := by decide +kernel
theorem c991_row_p1463 : c991.row (1463) = true := by decide +kernel
theorem c991_row_p1449833 : c991.row (1449833) = true := by decide +kernel
theorem c991_row_p384769 : c991.row (384769) = true := by decide +kernel
theorem c991_row_p381306079 : c991.row (381306079) = true := by decide +kernel
theorem c991_row_p1001 : c991.row (1001) = true := by decide +kernel
theorem c991_row_p991991 : c991.row (991991) = true := by decide +kernel
theorem c991_row_p263263 : c991.row (263263) = true := by decide +kernel
theorem c991_row_p260893633 : c991.row (260893633) = true := by decide +kernel
theorem c991_row_p19019 : c991.row (19019) = true := by decide +kernel
theorem c991_row_p18847829 : c991.row (18847829) = true := by decide +kernel
theorem c991_row_p5001997 : c991.row (5001997) = true := by decide +kernel
theorem c991_row_p4956979027 : c991.row (4956979027) = true := by decide +kernel
theorem c991_row_p3 : c991.row (3) = true := by decide +kernel
theorem c991_row_p2973 : c991.row (2973) = true := by decide +kernel
theorem c991_row_p789 : c991.row (789) = true := by decide +kernel
theorem c991_row_p781899 : c991.row (781899) = true := by decide +kernel
theorem c991_row_p57 : c991.row (57) = true := by decide +kernel
theorem c991_row_p56487 : c991.row (56487) = true := by decide +kernel
theorem c991_row_p14991 : c991.row (14991) = true := by decide +kernel
theorem c991_row_p14856081 : c991.row (14856081) = true := by decide +kernel
theorem c991_row_p39 : c991.row (39) = true := by decide +kernel
theorem c991_row_p38649 : c991.row (38649) = true := by decide +kernel
theorem c991_row_p10257 : c991.row (10257) = true := by decide +kernel
theorem c991_row_p10164687 : c991.row (10164687) = true := by decide +kernel
theorem c991_row_p741 : c991.row (741) = true := by decide +kernel
theorem c991_row_p734331 : c991.row (734331) = true := by decide +kernel
theorem c991_row_p194883 : c991.row (194883) = true := by decide +kernel
theorem c991_row_p193129053 : c991.row (193129053) = true := by decide +kernel
theorem c991_row_p33 : c991.row (33) = true := by decide +kernel
theorem c991_row_p32703 : c991.row (32703) = true := by decide +kernel
theorem c991_row_p8679 : c991.row (8679) = true := by decide +kernel
theorem c991_row_p8600889 : c991.row (8600889) = true := by decide +kernel
theorem c991_row_p627 : c991.row (627) = true := by decide +kernel
theorem c991_row_p621357 : c991.row (621357) = true := by decide +kernel
theorem c991_row_p164901 : c991.row (164901) = true := by decide +kernel
theorem c991_row_p163416891 : c991.row (163416891) = true := by decide +kernel
theorem c991_row_p429 : c991.row (429) = true := by decide +kernel
theorem c991_row_p425139 : c991.row (425139) = true := by decide +kernel
theorem c991_row_p112827 : c991.row (112827) = true := by decide +kernel
theorem c991_row_p111811557 : c991.row (111811557) = true := by decide +kernel
theorem c991_row_p8151 : c991.row (8151) = true := by decide +kernel
theorem c991_row_p8077641 : c991.row (8077641) = true := by decide +kernel
theorem c991_row_p2143713 : c991.row (2143713) = true := by decide +kernel
theorem c991_row_p2124419583 : c991.row (2124419583) = true := by decide +kernel
theorem c991_row_p21 : c991.row (21) = true := by decide +kernel
theorem c991_row_p20811 : c991.row (20811) = true := by decide +kernel
theorem c991_row_p5523 : c991.row (5523) = true := by decide +kernel
theorem c991_row_p5473293 : c991.row (5473293) = true := by decide +kernel
theorem c991_row_p399 : c991.row (399) = true := by decide +kernel
theorem c991_row_p395409 : c991.row (395409) = true := by decide +kernel
theorem c991_row_p104937 : c991.row (104937) = true := by decide +kernel
theorem c991_row_p103992567 : c991.row (103992567) = true := by decide +kernel
theorem c991_row_p273 : c991.row (273) = true := by decide +kernel
theorem c991_row_p270543 : c991.row (270543) = true := by decide +kernel
theorem c991_row_p71799 : c991.row (71799) = true := by decide +kernel
theorem c991_row_p71152809 : c991.row (71152809) = true := by decide +kernel
theorem c991_row_p5187 : c991.row (5187) = true := by decide +kernel
theorem c991_row_p5140317 : c991.row (5140317) = true := by decide +kernel
theorem c991_row_p1364181 : c991.row (1364181) = true := by decide +kernel
theorem c991_row_p1351903371 : c991.row (1351903371) = true := by decide +kernel
theorem c991_row_p231 : c991.row (231) = true := by decide +kernel
theorem c991_row_p228921 : c991.row (228921) = true := by decide +kernel
theorem c991_row_p60753 : c991.row (60753) = true := by decide +kernel
theorem c991_row_p60206223 : c991.row (60206223) = true := by decide +kernel
theorem c991_row_p4389 : c991.row (4389) = true := by decide +kernel
theorem c991_row_p4349499 : c991.row (4349499) = true := by decide +kernel
theorem c991_row_p1154307 : c991.row (1154307) = true := by decide +kernel
theorem c991_row_p1143918237 : c991.row (1143918237) = true := by decide +kernel
theorem c991_row_p3003 : c991.row (3003) = true := by decide +kernel
theorem c991_row_p2975973 : c991.row (2975973) = true := by decide +kernel
theorem c991_row_p789789 : c991.row (789789) = true := by decide +kernel
theorem c991_row_p782680899 : c991.row (782680899) = true := by decide +kernel
theorem c991_row_p57057 : c991.row (57057) = true := by decide +kernel
theorem c991_row_p56543487 : c991.row (56543487) = true := by decide +kernel
theorem c991_row_p15005991 : c991.row (15005991) = true := by decide +kernel
theorem c991_row_p14870937081 : c991.row (14870937081) = true := by decide +kernel
theorem c991_row_p2 : c991.row (2) = true := by decide +kernel
theorem c991_row_p1982 : c991.row (1982) = true := by decide +kernel
theorem c991_row_p526 : c991.row (526) = true := by decide +kernel
theorem c991_row_p521266 : c991.row (521266) = true := by decide +kernel
theorem c991_row_p38 : c991.row (38) = true := by decide +kernel
theorem c991_row_p37658 : c991.row (37658) = true := by decide +kernel
theorem c991_row_p9994 : c991.row (9994) = true := by decide +kernel
theorem c991_row_p9904054 : c991.row (9904054) = true := by decide +kernel
theorem c991_row_p26 : c991.row (26) = true := by decide +kernel
theorem c991_row_p25766 : c991.row (25766) = true := by decide +kernel
theorem c991_row_p6838 : c991.row (6838) = true := by decide +kernel
theorem c991_row_p6776458 : c991.row (6776458) = true := by decide +kernel
theorem c991_row_p494 : c991.row (494) = true := by decide +kernel
theorem c991_row_p489554 : c991.row (489554) = true := by decide +kernel
theorem c991_row_p129922 : c991.row (129922) = true := by decide +kernel
theorem c991_row_p128752702 : c991.row (128752702) = true := by decide +kernel
theorem c991_row_p22 : c991.row (22) = true := by decide +kernel
theorem c991_row_p21802 : c991.row (21802) = true := by decide +kernel
theorem c991_row_p5786 : c991.row (5786) = true := by decide +kernel
theorem c991_row_p5733926 : c991.row (5733926) = true := by decide +kernel
theorem c991_row_p418 : c991.row (418) = true := by decide +kernel
theorem c991_row_p414238 : c991.row (414238) = true := by decide +kernel
theorem c991_row_p109934 : c991.row (109934) = true := by decide +kernel
theorem c991_row_p108944594 : c991.row (108944594) = true := by decide +kernel
theorem c991_row_p286 : c991.row (286) = true := by decide +kernel
theorem c991_row_p283426 : c991.row (283426) = true := by decide +kernel
theorem c991_row_p75218 : c991.row (75218) = true := by decide +kernel
theorem c991_row_p74541038 : c991.row (74541038) = true := by decide +kernel
theorem c991_row_p5434 : c991.row (5434) = true := by decide +kernel
theorem c991_row_p5385094 : c991.row (5385094) = true := by decide +kernel
theorem c991_row_p1429142 : c991.row (1429142) = true := by decide +kernel
theorem c991_row_p1416279722 : c991.row (1416279722) = true := by decide +kernel
theorem c991_row_p14 : c991.row (14) = true := by decide +kernel
theorem c991_row_p13874 : c991.row (13874) = true := by decide +kernel
theorem c991_row_p3682 : c991.row (3682) = true := by decide +kernel
theorem c991_row_p3648862 : c991.row (3648862) = true := by decide +kernel
theorem c991_row_p266 : c991.row (266) = true := by decide +kernel
theorem c991_row_p263606 : c991.row (263606) = true := by decide +kernel
theorem c991_row_p69958 : c991.row (69958) = true := by decide +kernel
theorem c991_row_p69328378 : c991.row (69328378) = true := by decide +kernel
theorem c991_row_p182 : c991.row (182) = true := by decide +kernel
theorem c991_row_p180362 : c991.row (180362) = true := by decide +kernel
theorem c991_row_p47866 : c991.row (47866) = true := by decide +kernel
theorem c991_row_p47435206 : c991.row (47435206) = true := by decide +kernel
theorem c991_row_p3458 : c991.row (3458) = true := by decide +kernel
theorem c991_row_p3426878 : c991.row (3426878) = true := by decide +kernel
theorem c991_row_p909454 : c991.row (909454) = true := by decide +kernel
theorem c991_row_p901268914 : c991.row (901268914) = true := by decide +kernel
theorem c991_row_p154 : c991.row (154) = true := by decide +kernel
theorem c991_row_p152614 : c991.row (152614) = true := by decide +kernel
theorem c991_row_p40502 : c991.row (40502) = true := by decide +kernel
theorem c991_row_p40137482 : c991.row (40137482) = true := by decide +kernel
theorem c991_row_p2926 : c991.row (2926) = true := by decide +kernel
theorem c991_row_p2899666 : c991.row (2899666) = true := by decide +kernel
theorem c991_row_p769538 : c991.row (769538) = true := by decide +kernel
theorem c991_row_p762612158 : c991.row (762612158) = true := by decide +kernel
theorem c991_row_p2002 : c991.row (2002) = true := by decide +kernel
theorem c991_row_p1983982 : c991.row (1983982) = true := by decide +kernel
theorem c991_row_p526526 : c991.row (526526) = true := by decide +kernel
theorem c991_row_p521787266 : c991.row (521787266) = true := by decide +kernel
theorem c991_row_p38038 : c991.row (38038) = true := by decide +kernel
theorem c991_row_p37695658 : c991.row (37695658) = true := by decide +kernel
theorem c991_row_p10003994 : c991.row (10003994) = true := by decide +kernel
theorem c991_row_p9913958054 : c991.row (9913958054) = true := by decide +kernel
theorem c991_row_p6 : c991.row (6) = true := by decide +kernel
theorem c991_row_p5946 : c991.row (5946) = true := by decide +kernel
theorem c991_row_p1578 : c991.row (1578) = true := by decide +kernel
theorem c991_row_p1563798 : c991.row (1563798) = true := by decide +kernel
theorem c991_row_p114 : c991.row (114) = true := by decide +kernel
theorem c991_row_p112974 : c991.row (112974) = true := by decide +kernel
theorem c991_row_p29982 : c991.row (29982) = true := by decide +kernel
theorem c991_row_p29712162 : c991.row (29712162) = true := by decide +kernel
theorem c991_row_p78 : c991.row (78) = true := by decide +kernel
theorem c991_row_p77298 : c991.row (77298) = true := by decide +kernel
theorem c991_row_p20514 : c991.row (20514) = true := by decide +kernel
theorem c991_row_p20329374 : c991.row (20329374) = true := by decide +kernel
theorem c991_row_p1482 : c991.row (1482) = true := by decide +kernel
theorem c991_row_p1468662 : c991.row (1468662) = true := by decide +kernel
theorem c991_row_p389766 : c991.row (389766) = true := by decide +kernel
theorem c991_row_p386258106 : c991.row (386258106) = true := by decide +kernel
theorem c991_row_p66 : c991.row (66) = true := by decide +kernel
theorem c991_row_p65406 : c991.row (65406) = true := by decide +kernel
theorem c991_row_p17358 : c991.row (17358) = true := by decide +kernel
theorem c991_row_p17201778 : c991.row (17201778) = true := by decide +kernel
theorem c991_row_p1254 : c991.row (1254) = true := by decide +kernel
theorem c991_row_p1242714 : c991.row (1242714) = true := by decide +kernel
theorem c991_row_p329802 : c991.row (329802) = true := by decide +kernel
theorem c991_row_p326833782 : c991.row (326833782) = true := by decide +kernel
theorem c991_row_p858 : c991.row (858) = true := by decide +kernel
theorem c991_row_p850278 : c991.row (850278) = true := by decide +kernel
theorem c991_row_p225654 : c991.row (225654) = true := by decide +kernel
theorem c991_row_p223623114 : c991.row (223623114) = true := by decide +kernel
theorem c991_row_p16302 : c991.row (16302) = true := by decide +kernel
theorem c991_row_p16155282 : c991.row (16155282) = true := by decide +kernel
theorem c991_row_p4287426 : c991.row (4287426) = true := by decide +kernel
theorem c991_row_p4248839166 : c991.row (4248839166) = true := by decide +kernel
theorem c991_row_p42 : c991.row (42) = true := by decide +kernel
theorem c991_row_p41622 : c991.row (41622) = true := by decide +kernel
theorem c991_row_p11046 : c991.row (11046) = true := by decide +kernel
theorem c991_row_p10946586 : c991.row (10946586) = true := by decide +kernel
theorem c991_row_p798 : c991.row (798) = true := by decide +kernel
theorem c991_row_p790818 : c991.row (790818) = true := by decide +kernel
theorem c991_row_p209874 : c991.row (209874) = true := by decide +kernel
theorem c991_row_p207985134 : c991.row (207985134) = true := by decide +kernel
theorem c991_row_p546 : c991.row (546) = true := by decide +kernel
theorem c991_row_p541086 : c991.row (541086) = true := by decide +kernel
theorem c991_row_p143598 : c991.row (143598) = true := by decide +kernel
theorem c991_row_p142305618 : c991.row (142305618) = true := by decide +kernel
theorem c991_row_p10374 : c991.row (10374) = true := by decide +kernel
theorem c991_row_p10280634 : c991.row (10280634) = true := by decide +kernel
theorem c991_row_p2728362 : c991.row (2728362) = true := by decide +kernel
theorem c991_row_p2703806742 : c991.row (2703806742) = true := by decide +kernel
theorem c991_row_p462 : c991.row (462) = true := by decide +kernel
theorem c991_row_p457842 : c991.row (457842) = true := by decide +kernel
theorem c991_row_p121506 : c991.row (121506) = true := by decide +kernel
theorem c991_row_p120412446 : c991.row (120412446) = true := by decide +kernel
theorem c991_row_p8778 : c991.row (8778) = true := by decide +kernel
theorem c991_row_p8698998 : c991.row (8698998) = true := by decide +kernel
theorem c991_row_p2308614 : c991.row (2308614) = true := by decide +kernel
theorem c991_row_p2287836474 : c991.row (2287836474) = true := by decide +kernel
theorem c991_row_p6006 : c991.row (6006) = true := by decide +kernel
theorem c991_row_p5951946 : c991.row (5951946) = true := by decide +kernel
theorem c991_row_p1579578 : c991.row (1579578) = true := by decide +kernel
theorem c991_row_p1565361798 : c991.row (1565361798) = true := by decide +kernel
theorem c991_row_p114114 : c991.row (114114) = true := by decide +kernel
theorem c991_row_p113086974 : c991.row (113086974) = true := by decide +kernel
theorem c991_row_p30011982 : c991.row (30011982) = true := by decide +kernel
theorem c991_row_p29741874162 : c991.row (29741874162) = true := by decide +kernel
theorem c991_row_m1 : c991.row (-1) = true := by decide +kernel
theorem c991_row_m991 : c991.row (-991) = true := by decide +kernel
theorem c991_row_m263 : c991.row (-263) = true := by decide +kernel
theorem c991_row_m260633 : c991.row (-260633) = true := by decide +kernel
theorem c991_row_m19 : c991.row (-19) = true := by decide +kernel
theorem c991_row_m18829 : c991.row (-18829) = true := by decide +kernel
theorem c991_row_m4997 : c991.row (-4997) = true := by decide +kernel
theorem c991_row_m4952027 : c991.row (-4952027) = true := by decide +kernel
theorem c991_row_m13 : c991.row (-13) = true := by decide +kernel
theorem c991_row_m12883 : c991.row (-12883) = true := by decide +kernel
theorem c991_row_m3419 : c991.row (-3419) = true := by decide +kernel
theorem c991_row_m3388229 : c991.row (-3388229) = true := by decide +kernel
theorem c991_row_m247 : c991.row (-247) = true := by decide +kernel
theorem c991_row_m244777 : c991.row (-244777) = true := by decide +kernel
theorem c991_row_m64961 : c991.row (-64961) = true := by decide +kernel
theorem c991_row_m64376351 : c991.row (-64376351) = true := by decide +kernel
theorem c991_row_m11 : c991.row (-11) = true := by decide +kernel
theorem c991_row_m10901 : c991.row (-10901) = true := by decide +kernel
theorem c991_row_m2893 : c991.row (-2893) = true := by decide +kernel
theorem c991_row_m2866963 : c991.row (-2866963) = true := by decide +kernel
theorem c991_row_m209 : c991.row (-209) = true := by decide +kernel
theorem c991_row_m207119 : c991.row (-207119) = true := by decide +kernel
theorem c991_row_m54967 : c991.row (-54967) = true := by decide +kernel
theorem c991_row_m54472297 : c991.row (-54472297) = true := by decide +kernel
theorem c991_row_m143 : c991.row (-143) = true := by decide +kernel
theorem c991_row_m141713 : c991.row (-141713) = true := by decide +kernel
theorem c991_row_m37609 : c991.row (-37609) = true := by decide +kernel
theorem c991_row_m37270519 : c991.row (-37270519) = true := by decide +kernel
theorem c991_row_m2717 : c991.row (-2717) = true := by decide +kernel
theorem c991_row_m2692547 : c991.row (-2692547) = true := by decide +kernel
theorem c991_row_m714571 : c991.row (-714571) = true := by decide +kernel
theorem c991_row_m708139861 : c991.row (-708139861) = true := by decide +kernel
theorem c991_row_m7 : c991.row (-7) = true := by decide +kernel
theorem c991_row_m6937 : c991.row (-6937) = true := by decide +kernel
theorem c991_row_m1841 : c991.row (-1841) = true := by decide +kernel
theorem c991_row_m1824431 : c991.row (-1824431) = true := by decide +kernel
theorem c991_row_m133 : c991.row (-133) = true := by decide +kernel
theorem c991_row_m131803 : c991.row (-131803) = true := by decide +kernel
theorem c991_row_m34979 : c991.row (-34979) = true := by decide +kernel
theorem c991_row_m34664189 : c991.row (-34664189) = true := by decide +kernel
theorem c991_row_m91 : c991.row (-91) = true := by decide +kernel
theorem c991_row_m90181 : c991.row (-90181) = true := by decide +kernel
theorem c991_row_m23933 : c991.row (-23933) = true := by decide +kernel
theorem c991_row_m23717603 : c991.row (-23717603) = true := by decide +kernel
theorem c991_row_m1729 : c991.row (-1729) = true := by decide +kernel
theorem c991_row_m1713439 : c991.row (-1713439) = true := by decide +kernel
theorem c991_row_m454727 : c991.row (-454727) = true := by decide +kernel
theorem c991_row_m450634457 : c991.row (-450634457) = true := by decide +kernel
theorem c991_row_m77 : c991.row (-77) = true := by decide +kernel
theorem c991_row_m76307 : c991.row (-76307) = true := by decide +kernel
theorem c991_row_m20251 : c991.row (-20251) = true := by decide +kernel
theorem c991_row_m20068741 : c991.row (-20068741) = true := by decide +kernel
theorem c991_row_m1463 : c991.row (-1463) = true := by decide +kernel
theorem c991_row_m1449833 : c991.row (-1449833) = true := by decide +kernel
theorem c991_row_m384769 : c991.row (-384769) = true := by decide +kernel
theorem c991_row_m381306079 : c991.row (-381306079) = true := by decide +kernel
theorem c991_row_m1001 : c991.row (-1001) = true := by decide +kernel
theorem c991_row_m991991 : c991.row (-991991) = true := by decide +kernel
theorem c991_row_m263263 : c991.row (-263263) = true := by decide +kernel
theorem c991_row_m260893633 : c991.row (-260893633) = true := by decide +kernel
theorem c991_row_m19019 : c991.row (-19019) = true := by decide +kernel
theorem c991_row_m18847829 : c991.row (-18847829) = true := by decide +kernel
theorem c991_row_m5001997 : c991.row (-5001997) = true := by decide +kernel
theorem c991_row_m4956979027 : c991.row (-4956979027) = true := by decide +kernel
theorem c991_row_m3 : c991.row (-3) = true := by decide +kernel
theorem c991_row_m2973 : c991.row (-2973) = true := by decide +kernel
theorem c991_row_m789 : c991.row (-789) = true := by decide +kernel
theorem c991_row_m781899 : c991.row (-781899) = true := by decide +kernel
theorem c991_row_m57 : c991.row (-57) = true := by decide +kernel
theorem c991_row_m56487 : c991.row (-56487) = true := by decide +kernel
theorem c991_row_m14991 : c991.row (-14991) = true := by decide +kernel
theorem c991_row_m14856081 : c991.row (-14856081) = true := by decide +kernel
theorem c991_row_m39 : c991.row (-39) = true := by decide +kernel
theorem c991_row_m38649 : c991.row (-38649) = true := by decide +kernel
theorem c991_row_m10257 : c991.row (-10257) = true := by decide +kernel
theorem c991_row_m10164687 : c991.row (-10164687) = true := by decide +kernel
theorem c991_row_m741 : c991.row (-741) = true := by decide +kernel
theorem c991_row_m734331 : c991.row (-734331) = true := by decide +kernel
theorem c991_row_m194883 : c991.row (-194883) = true := by decide +kernel
theorem c991_row_m193129053 : c991.row (-193129053) = true := by decide +kernel
theorem c991_row_m33 : c991.row (-33) = true := by decide +kernel
theorem c991_row_m32703 : c991.row (-32703) = true := by decide +kernel
theorem c991_row_m8679 : c991.row (-8679) = true := by decide +kernel
theorem c991_row_m8600889 : c991.row (-8600889) = true := by decide +kernel
theorem c991_row_m627 : c991.row (-627) = true := by decide +kernel
theorem c991_row_m621357 : c991.row (-621357) = true := by decide +kernel
theorem c991_row_m164901 : c991.row (-164901) = true := by decide +kernel
theorem c991_row_m163416891 : c991.row (-163416891) = true := by decide +kernel
theorem c991_row_m429 : c991.row (-429) = true := by decide +kernel
theorem c991_row_m425139 : c991.row (-425139) = true := by decide +kernel
theorem c991_row_m112827 : c991.row (-112827) = true := by decide +kernel
theorem c991_row_m111811557 : c991.row (-111811557) = true := by decide +kernel
theorem c991_row_m8151 : c991.row (-8151) = true := by decide +kernel
theorem c991_row_m8077641 : c991.row (-8077641) = true := by decide +kernel
theorem c991_row_m2143713 : c991.row (-2143713) = true := by decide +kernel
theorem c991_row_m2124419583 : c991.row (-2124419583) = true := by decide +kernel
theorem c991_row_m21 : c991.row (-21) = true := by decide +kernel
theorem c991_row_m20811 : c991.row (-20811) = true := by decide +kernel
theorem c991_row_m5523 : c991.row (-5523) = true := by decide +kernel
theorem c991_row_m5473293 : c991.row (-5473293) = true := by decide +kernel
theorem c991_row_m399 : c991.row (-399) = true := by decide +kernel
theorem c991_row_m395409 : c991.row (-395409) = true := by decide +kernel
theorem c991_row_m104937 : c991.row (-104937) = true := by decide +kernel
theorem c991_row_m103992567 : c991.row (-103992567) = true := by decide +kernel
theorem c991_row_m273 : c991.row (-273) = true := by decide +kernel
theorem c991_row_m270543 : c991.row (-270543) = true := by decide +kernel
theorem c991_row_m71799 : c991.row (-71799) = true := by decide +kernel
theorem c991_row_m71152809 : c991.row (-71152809) = true := by decide +kernel
theorem c991_row_m5187 : c991.row (-5187) = true := by decide +kernel
theorem c991_row_m5140317 : c991.row (-5140317) = true := by decide +kernel
theorem c991_row_m1364181 : c991.row (-1364181) = true := by decide +kernel
theorem c991_row_m1351903371 : c991.row (-1351903371) = true := by decide +kernel
theorem c991_row_m231 : c991.row (-231) = true := by decide +kernel
theorem c991_row_m228921 : c991.row (-228921) = true := by decide +kernel
theorem c991_row_m60753 : c991.row (-60753) = true := by decide +kernel
theorem c991_row_m60206223 : c991.row (-60206223) = true := by decide +kernel
theorem c991_row_m4389 : c991.row (-4389) = true := by decide +kernel
theorem c991_row_m4349499 : c991.row (-4349499) = true := by decide +kernel
theorem c991_row_m1154307 : c991.row (-1154307) = true := by decide +kernel
theorem c991_row_m1143918237 : c991.row (-1143918237) = true := by decide +kernel
theorem c991_row_m3003 : c991.row (-3003) = true := by decide +kernel
theorem c991_row_m2975973 : c991.row (-2975973) = true := by decide +kernel
theorem c991_row_m789789 : c991.row (-789789) = true := by decide +kernel
theorem c991_row_m782680899 : c991.row (-782680899) = true := by decide +kernel
theorem c991_row_m57057 : c991.row (-57057) = true := by decide +kernel
theorem c991_row_m56543487 : c991.row (-56543487) = true := by decide +kernel
theorem c991_row_m15005991 : c991.row (-15005991) = true := by decide +kernel
theorem c991_row_m14870937081 : c991.row (-14870937081) = true := by decide +kernel
theorem c991_row_m2 : c991.row (-2) = true := by decide +kernel
theorem c991_row_m1982 : c991.row (-1982) = true := by decide +kernel
theorem c991_row_m526 : c991.row (-526) = true := by decide +kernel
theorem c991_row_m521266 : c991.row (-521266) = true := by decide +kernel
theorem c991_row_m38 : c991.row (-38) = true := by decide +kernel
theorem c991_row_m37658 : c991.row (-37658) = true := by decide +kernel
theorem c991_row_m9994 : c991.row (-9994) = true := by decide +kernel
theorem c991_row_m9904054 : c991.row (-9904054) = true := by decide +kernel
theorem c991_row_m26 : c991.row (-26) = true := by decide +kernel
theorem c991_row_m25766 : c991.row (-25766) = true := by decide +kernel
theorem c991_row_m6838 : c991.row (-6838) = true := by decide +kernel
theorem c991_row_m6776458 : c991.row (-6776458) = true := by decide +kernel
theorem c991_row_m494 : c991.row (-494) = true := by decide +kernel
theorem c991_row_m489554 : c991.row (-489554) = true := by decide +kernel
theorem c991_row_m129922 : c991.row (-129922) = true := by decide +kernel
theorem c991_row_m128752702 : c991.row (-128752702) = true := by decide +kernel
theorem c991_row_m22 : c991.row (-22) = true := by decide +kernel
theorem c991_row_m21802 : c991.row (-21802) = true := by decide +kernel
theorem c991_row_m5786 : c991.row (-5786) = true := by decide +kernel
theorem c991_row_m5733926 : c991.row (-5733926) = true := by decide +kernel
theorem c991_row_m418 : c991.row (-418) = true := by decide +kernel
theorem c991_row_m414238 : c991.row (-414238) = true := by decide +kernel
theorem c991_row_m109934 : c991.row (-109934) = true := by decide +kernel
theorem c991_row_m108944594 : c991.row (-108944594) = true := by decide +kernel
theorem c991_row_m286 : c991.row (-286) = true := by decide +kernel
theorem c991_row_m283426 : c991.row (-283426) = true := by decide +kernel
theorem c991_row_m75218 : c991.row (-75218) = true := by decide +kernel
theorem c991_row_m74541038 : c991.row (-74541038) = true := by decide +kernel
theorem c991_row_m5434 : c991.row (-5434) = true := by decide +kernel
theorem c991_row_m5385094 : c991.row (-5385094) = true := by decide +kernel
theorem c991_row_m1429142 : c991.row (-1429142) = true := by decide +kernel
theorem c991_row_m1416279722 : c991.row (-1416279722) = true := by decide +kernel
theorem c991_row_m14 : c991.row (-14) = true := by decide +kernel
theorem c991_row_m13874 : c991.row (-13874) = true := by decide +kernel
theorem c991_row_m3682 : c991.row (-3682) = true := by decide +kernel
theorem c991_row_m3648862 : c991.row (-3648862) = true := by decide +kernel
theorem c991_row_m266 : c991.row (-266) = true := by decide +kernel
theorem c991_row_m263606 : c991.row (-263606) = true := by decide +kernel
theorem c991_row_m69958 : c991.row (-69958) = true := by decide +kernel
theorem c991_row_m69328378 : c991.row (-69328378) = true := by decide +kernel
theorem c991_row_m182 : c991.row (-182) = true := by decide +kernel
theorem c991_row_m180362 : c991.row (-180362) = true := by decide +kernel
theorem c991_row_m47866 : c991.row (-47866) = true := by decide +kernel
theorem c991_row_m47435206 : c991.row (-47435206) = true := by decide +kernel
theorem c991_row_m3458 : c991.row (-3458) = true := by decide +kernel
theorem c991_row_m3426878 : c991.row (-3426878) = true := by decide +kernel
theorem c991_row_m909454 : c991.row (-909454) = true := by decide +kernel
theorem c991_row_m901268914 : c991.row (-901268914) = true := by decide +kernel
theorem c991_row_m154 : c991.row (-154) = true := by decide +kernel
theorem c991_row_m152614 : c991.row (-152614) = true := by decide +kernel
theorem c991_row_m40502 : c991.row (-40502) = true := by decide +kernel
theorem c991_row_m40137482 : c991.row (-40137482) = true := by decide +kernel
theorem c991_row_m2926 : c991.row (-2926) = true := by decide +kernel
theorem c991_row_m2899666 : c991.row (-2899666) = true := by decide +kernel
theorem c991_row_m769538 : c991.row (-769538) = true := by decide +kernel
theorem c991_row_m762612158 : c991.row (-762612158) = true := by decide +kernel
theorem c991_row_m2002 : c991.row (-2002) = true := by decide +kernel
theorem c991_row_m1983982 : c991.row (-1983982) = true := by decide +kernel
theorem c991_row_m526526 : c991.row (-526526) = true := by decide +kernel
theorem c991_row_m521787266 : c991.row (-521787266) = true := by decide +kernel
theorem c991_row_m38038 : c991.row (-38038) = true := by decide +kernel
theorem c991_row_m37695658 : c991.row (-37695658) = true := by decide +kernel
theorem c991_row_m10003994 : c991.row (-10003994) = true := by decide +kernel
theorem c991_row_m9913958054 : c991.row (-9913958054) = true := by decide +kernel
theorem c991_row_m6 : c991.row (-6) = true := by decide +kernel
theorem c991_row_m5946 : c991.row (-5946) = true := by decide +kernel
theorem c991_row_m1578 : c991.row (-1578) = true := by decide +kernel
theorem c991_row_m1563798 : c991.row (-1563798) = true := by decide +kernel
theorem c991_row_m114 : c991.row (-114) = true := by decide +kernel
theorem c991_row_m112974 : c991.row (-112974) = true := by decide +kernel
theorem c991_row_m29982 : c991.row (-29982) = true := by decide +kernel
theorem c991_row_m29712162 : c991.row (-29712162) = true := by decide +kernel
theorem c991_row_m78 : c991.row (-78) = true := by decide +kernel
theorem c991_row_m77298 : c991.row (-77298) = true := by decide +kernel
theorem c991_row_m20514 : c991.row (-20514) = true := by decide +kernel
theorem c991_row_m20329374 : c991.row (-20329374) = true := by decide +kernel
theorem c991_row_m1482 : c991.row (-1482) = true := by decide +kernel
theorem c991_row_m1468662 : c991.row (-1468662) = true := by decide +kernel
theorem c991_row_m389766 : c991.row (-389766) = true := by decide +kernel
theorem c991_row_m386258106 : c991.row (-386258106) = true := by decide +kernel
theorem c991_row_m66 : c991.row (-66) = true := by decide +kernel
theorem c991_row_m65406 : c991.row (-65406) = true := by decide +kernel
theorem c991_row_m17358 : c991.row (-17358) = true := by decide +kernel
theorem c991_row_m17201778 : c991.row (-17201778) = true := by decide +kernel
theorem c991_row_m1254 : c991.row (-1254) = true := by decide +kernel
theorem c991_row_m1242714 : c991.row (-1242714) = true := by decide +kernel
theorem c991_row_m329802 : c991.row (-329802) = true := by decide +kernel
theorem c991_row_m326833782 : c991.row (-326833782) = true := by decide +kernel
theorem c991_row_m858 : c991.row (-858) = true := by decide +kernel
theorem c991_row_m850278 : c991.row (-850278) = true := by decide +kernel
theorem c991_row_m225654 : c991.row (-225654) = true := by decide +kernel
theorem c991_row_m223623114 : c991.row (-223623114) = true := by decide +kernel
theorem c991_row_m16302 : c991.row (-16302) = true := by decide +kernel
theorem c991_row_m16155282 : c991.row (-16155282) = true := by decide +kernel
theorem c991_row_m4287426 : c991.row (-4287426) = true := by decide +kernel
theorem c991_row_m4248839166 : c991.row (-4248839166) = true := by decide +kernel
theorem c991_row_m42 : c991.row (-42) = true := by decide +kernel
theorem c991_row_m41622 : c991.row (-41622) = true := by decide +kernel
theorem c991_row_m11046 : c991.row (-11046) = true := by decide +kernel
theorem c991_row_m10946586 : c991.row (-10946586) = true := by decide +kernel
theorem c991_row_m798 : c991.row (-798) = true := by decide +kernel
theorem c991_row_m790818 : c991.row (-790818) = true := by decide +kernel
theorem c991_row_m209874 : c991.row (-209874) = true := by decide +kernel
theorem c991_row_m207985134 : c991.row (-207985134) = true := by decide +kernel
theorem c991_row_m546 : c991.row (-546) = true := by decide +kernel
theorem c991_row_m541086 : c991.row (-541086) = true := by decide +kernel
theorem c991_row_m143598 : c991.row (-143598) = true := by decide +kernel
theorem c991_row_m142305618 : c991.row (-142305618) = true := by decide +kernel
theorem c991_row_m10374 : c991.row (-10374) = true := by decide +kernel
theorem c991_row_m10280634 : c991.row (-10280634) = true := by decide +kernel
theorem c991_row_m2728362 : c991.row (-2728362) = true := by decide +kernel
theorem c991_row_m2703806742 : c991.row (-2703806742) = true := by decide +kernel
theorem c991_row_m462 : c991.row (-462) = true := by decide +kernel
theorem c991_row_m457842 : c991.row (-457842) = true := by decide +kernel
theorem c991_row_m121506 : c991.row (-121506) = true := by decide +kernel
theorem c991_row_m120412446 : c991.row (-120412446) = true := by decide +kernel
theorem c991_row_m8778 : c991.row (-8778) = true := by decide +kernel
theorem c991_row_m8698998 : c991.row (-8698998) = true := by decide +kernel
theorem c991_row_m2308614 : c991.row (-2308614) = true := by decide +kernel
theorem c991_row_m2287836474 : c991.row (-2287836474) = true := by decide +kernel
theorem c991_row_m6006 : c991.row (-6006) = true := by decide +kernel
theorem c991_row_m5951946 : c991.row (-5951946) = true := by decide +kernel
theorem c991_row_m1579578 : c991.row (-1579578) = true := by decide +kernel
theorem c991_row_m1565361798 : c991.row (-1565361798) = true := by decide +kernel
theorem c991_row_m114114 : c991.row (-114114) = true := by decide +kernel
theorem c991_row_m113086974 : c991.row (-113086974) = true := by decide +kernel
theorem c991_row_m30011982 : c991.row (-30011982) = true := by decide +kernel
theorem c991_row_m29741874162 : c991.row (-29741874162) = true := by decide +kernel

theorem c991_rows_a : ∀ d ∈ L991a, c991.row d = true := by
  intro d hd
  simp only [L991a, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_p1, c991_row_p991, c991_row_p263, c991_row_p260633, c991_row_p19, c991_row_p18829, c991_row_p4997, c991_row_p4952027, c991_row_p13, c991_row_p12883, c991_row_p3419, c991_row_p3388229, c991_row_p247, c991_row_p244777, c991_row_p64961, c991_row_p64376351, c991_row_p11, c991_row_p10901, c991_row_p2893, c991_row_p2866963, c991_row_p209, c991_row_p207119, c991_row_p54967, c991_row_p54472297, c991_row_p143, c991_row_p141713, c991_row_p37609, c991_row_p37270519, c991_row_p2717, c991_row_p2692547, c991_row_p714571, c991_row_p708139861, c991_row_p7, c991_row_p6937, c991_row_p1841, c991_row_p1824431, c991_row_p133, c991_row_p131803, c991_row_p34979, c991_row_p34664189, c991_row_p91, c991_row_p90181, c991_row_p23933, c991_row_p23717603, c991_row_p1729, c991_row_p1713439, c991_row_p454727, c991_row_p450634457, c991_row_p77, c991_row_p76307, c991_row_p20251, c991_row_p20068741, c991_row_p1463, c991_row_p1449833, c991_row_p384769, c991_row_p381306079, c991_row_p1001, c991_row_p991991, c991_row_p263263, c991_row_p260893633, c991_row_p19019, c991_row_p18847829, c991_row_p5001997, c991_row_p4956979027]

theorem c991_rows_b : ∀ d ∈ L991b, c991.row d = true := by
  intro d hd
  simp only [L991b, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_p3, c991_row_p2973, c991_row_p789, c991_row_p781899, c991_row_p57, c991_row_p56487, c991_row_p14991, c991_row_p14856081, c991_row_p39, c991_row_p38649, c991_row_p10257, c991_row_p10164687, c991_row_p741, c991_row_p734331, c991_row_p194883, c991_row_p193129053, c991_row_p33, c991_row_p32703, c991_row_p8679, c991_row_p8600889, c991_row_p627, c991_row_p621357, c991_row_p164901, c991_row_p163416891, c991_row_p429, c991_row_p425139, c991_row_p112827, c991_row_p111811557, c991_row_p8151, c991_row_p8077641, c991_row_p2143713, c991_row_p2124419583, c991_row_p21, c991_row_p20811, c991_row_p5523, c991_row_p5473293, c991_row_p399, c991_row_p395409, c991_row_p104937, c991_row_p103992567, c991_row_p273, c991_row_p270543, c991_row_p71799, c991_row_p71152809, c991_row_p5187, c991_row_p5140317, c991_row_p1364181, c991_row_p1351903371, c991_row_p231, c991_row_p228921, c991_row_p60753, c991_row_p60206223, c991_row_p4389, c991_row_p4349499, c991_row_p1154307, c991_row_p1143918237, c991_row_p3003, c991_row_p2975973, c991_row_p789789, c991_row_p782680899, c991_row_p57057, c991_row_p56543487, c991_row_p15005991, c991_row_p14870937081]

theorem c991_rows_c : ∀ d ∈ L991c, c991.row d = true := by
  intro d hd
  simp only [L991c, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_p2, c991_row_p1982, c991_row_p526, c991_row_p521266, c991_row_p38, c991_row_p37658, c991_row_p9994, c991_row_p9904054, c991_row_p26, c991_row_p25766, c991_row_p6838, c991_row_p6776458, c991_row_p494, c991_row_p489554, c991_row_p129922, c991_row_p128752702, c991_row_p22, c991_row_p21802, c991_row_p5786, c991_row_p5733926, c991_row_p418, c991_row_p414238, c991_row_p109934, c991_row_p108944594, c991_row_p286, c991_row_p283426, c991_row_p75218, c991_row_p74541038, c991_row_p5434, c991_row_p5385094, c991_row_p1429142, c991_row_p1416279722, c991_row_p14, c991_row_p13874, c991_row_p3682, c991_row_p3648862, c991_row_p266, c991_row_p263606, c991_row_p69958, c991_row_p69328378, c991_row_p182, c991_row_p180362, c991_row_p47866, c991_row_p47435206, c991_row_p3458, c991_row_p3426878, c991_row_p909454, c991_row_p901268914, c991_row_p154, c991_row_p152614, c991_row_p40502, c991_row_p40137482, c991_row_p2926, c991_row_p2899666, c991_row_p769538, c991_row_p762612158, c991_row_p2002, c991_row_p1983982, c991_row_p526526, c991_row_p521787266, c991_row_p38038, c991_row_p37695658, c991_row_p10003994, c991_row_p9913958054]

theorem c991_rows_d : ∀ d ∈ L991d, c991.row d = true := by
  intro d hd
  simp only [L991d, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_p6, c991_row_p5946, c991_row_p1578, c991_row_p1563798, c991_row_p114, c991_row_p112974, c991_row_p29982, c991_row_p29712162, c991_row_p78, c991_row_p77298, c991_row_p20514, c991_row_p20329374, c991_row_p1482, c991_row_p1468662, c991_row_p389766, c991_row_p386258106, c991_row_p66, c991_row_p65406, c991_row_p17358, c991_row_p17201778, c991_row_p1254, c991_row_p1242714, c991_row_p329802, c991_row_p326833782, c991_row_p858, c991_row_p850278, c991_row_p225654, c991_row_p223623114, c991_row_p16302, c991_row_p16155282, c991_row_p4287426, c991_row_p4248839166, c991_row_p42, c991_row_p41622, c991_row_p11046, c991_row_p10946586, c991_row_p798, c991_row_p790818, c991_row_p209874, c991_row_p207985134, c991_row_p546, c991_row_p541086, c991_row_p143598, c991_row_p142305618, c991_row_p10374, c991_row_p10280634, c991_row_p2728362, c991_row_p2703806742, c991_row_p462, c991_row_p457842, c991_row_p121506, c991_row_p120412446, c991_row_p8778, c991_row_p8698998, c991_row_p2308614, c991_row_p2287836474, c991_row_p6006, c991_row_p5951946, c991_row_p1579578, c991_row_p1565361798, c991_row_p114114, c991_row_p113086974, c991_row_p30011982, c991_row_p29741874162]

theorem c991_rows_e : ∀ d ∈ L991e, c991.row d = true := by
  intro d hd
  simp only [L991e, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_m1, c991_row_m991, c991_row_m263, c991_row_m260633, c991_row_m19, c991_row_m18829, c991_row_m4997, c991_row_m4952027, c991_row_m13, c991_row_m12883, c991_row_m3419, c991_row_m3388229, c991_row_m247, c991_row_m244777, c991_row_m64961, c991_row_m64376351, c991_row_m11, c991_row_m10901, c991_row_m2893, c991_row_m2866963, c991_row_m209, c991_row_m207119, c991_row_m54967, c991_row_m54472297, c991_row_m143, c991_row_m141713, c991_row_m37609, c991_row_m37270519, c991_row_m2717, c991_row_m2692547, c991_row_m714571, c991_row_m708139861, c991_row_m7, c991_row_m6937, c991_row_m1841, c991_row_m1824431, c991_row_m133, c991_row_m131803, c991_row_m34979, c991_row_m34664189, c991_row_m91, c991_row_m90181, c991_row_m23933, c991_row_m23717603, c991_row_m1729, c991_row_m1713439, c991_row_m454727, c991_row_m450634457, c991_row_m77, c991_row_m76307, c991_row_m20251, c991_row_m20068741, c991_row_m1463, c991_row_m1449833, c991_row_m384769, c991_row_m381306079, c991_row_m1001, c991_row_m991991, c991_row_m263263, c991_row_m260893633, c991_row_m19019, c991_row_m18847829, c991_row_m5001997, c991_row_m4956979027]

theorem c991_rows_f : ∀ d ∈ L991f, c991.row d = true := by
  intro d hd
  simp only [L991f, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_m3, c991_row_m2973, c991_row_m789, c991_row_m781899, c991_row_m57, c991_row_m56487, c991_row_m14991, c991_row_m14856081, c991_row_m39, c991_row_m38649, c991_row_m10257, c991_row_m10164687, c991_row_m741, c991_row_m734331, c991_row_m194883, c991_row_m193129053, c991_row_m33, c991_row_m32703, c991_row_m8679, c991_row_m8600889, c991_row_m627, c991_row_m621357, c991_row_m164901, c991_row_m163416891, c991_row_m429, c991_row_m425139, c991_row_m112827, c991_row_m111811557, c991_row_m8151, c991_row_m8077641, c991_row_m2143713, c991_row_m2124419583, c991_row_m21, c991_row_m20811, c991_row_m5523, c991_row_m5473293, c991_row_m399, c991_row_m395409, c991_row_m104937, c991_row_m103992567, c991_row_m273, c991_row_m270543, c991_row_m71799, c991_row_m71152809, c991_row_m5187, c991_row_m5140317, c991_row_m1364181, c991_row_m1351903371, c991_row_m231, c991_row_m228921, c991_row_m60753, c991_row_m60206223, c991_row_m4389, c991_row_m4349499, c991_row_m1154307, c991_row_m1143918237, c991_row_m3003, c991_row_m2975973, c991_row_m789789, c991_row_m782680899, c991_row_m57057, c991_row_m56543487, c991_row_m15005991, c991_row_m14870937081]

theorem c991_rows_g : ∀ d ∈ L991g, c991.row d = true := by
  intro d hd
  simp only [L991g, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_m2, c991_row_m1982, c991_row_m526, c991_row_m521266, c991_row_m38, c991_row_m37658, c991_row_m9994, c991_row_m9904054, c991_row_m26, c991_row_m25766, c991_row_m6838, c991_row_m6776458, c991_row_m494, c991_row_m489554, c991_row_m129922, c991_row_m128752702, c991_row_m22, c991_row_m21802, c991_row_m5786, c991_row_m5733926, c991_row_m418, c991_row_m414238, c991_row_m109934, c991_row_m108944594, c991_row_m286, c991_row_m283426, c991_row_m75218, c991_row_m74541038, c991_row_m5434, c991_row_m5385094, c991_row_m1429142, c991_row_m1416279722, c991_row_m14, c991_row_m13874, c991_row_m3682, c991_row_m3648862, c991_row_m266, c991_row_m263606, c991_row_m69958, c991_row_m69328378, c991_row_m182, c991_row_m180362, c991_row_m47866, c991_row_m47435206, c991_row_m3458, c991_row_m3426878, c991_row_m909454, c991_row_m901268914, c991_row_m154, c991_row_m152614, c991_row_m40502, c991_row_m40137482, c991_row_m2926, c991_row_m2899666, c991_row_m769538, c991_row_m762612158, c991_row_m2002, c991_row_m1983982, c991_row_m526526, c991_row_m521787266, c991_row_m38038, c991_row_m37695658, c991_row_m10003994, c991_row_m9913958054]

theorem c991_rows_h : ∀ d ∈ L991h, c991.row d = true := by
  intro d hd
  simp only [L991h, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  exacts [c991_row_m6, c991_row_m5946, c991_row_m1578, c991_row_m1563798, c991_row_m114, c991_row_m112974, c991_row_m29982, c991_row_m29712162, c991_row_m78, c991_row_m77298, c991_row_m20514, c991_row_m20329374, c991_row_m1482, c991_row_m1468662, c991_row_m389766, c991_row_m386258106, c991_row_m66, c991_row_m65406, c991_row_m17358, c991_row_m17201778, c991_row_m1254, c991_row_m1242714, c991_row_m329802, c991_row_m326833782, c991_row_m858, c991_row_m850278, c991_row_m225654, c991_row_m223623114, c991_row_m16302, c991_row_m16155282, c991_row_m4287426, c991_row_m4248839166, c991_row_m42, c991_row_m41622, c991_row_m11046, c991_row_m10946586, c991_row_m798, c991_row_m790818, c991_row_m209874, c991_row_m207985134, c991_row_m546, c991_row_m541086, c991_row_m143598, c991_row_m142305618, c991_row_m10374, c991_row_m10280634, c991_row_m2728362, c991_row_m2703806742, c991_row_m462, c991_row_m457842, c991_row_m121506, c991_row_m120412446, c991_row_m8778, c991_row_m8698998, c991_row_m2308614, c991_row_m2287836474, c991_row_m6006, c991_row_m5951946, c991_row_m1579578, c991_row_m1565361798, c991_row_m114114, c991_row_m113086974, c991_row_m30011982, c991_row_m29741874162]

theorem c991_check : c991.check = true := by
  apply Cert3.check_of_rows
  rw [c991_S1]
  intro d hd
  simp only [List.mem_append, or_assoc] at hd
  rcases hd with h | h | h | h | h | h | h | h
  exacts [c991_rows_a d h, c991_rows_b d h, c991_rows_c d h, c991_rows_d d h, c991_rows_e d h, c991_rows_f d h, c991_rows_g d h, c991_rows_h d h]

end LeanRank.RankZero991

#print axioms LeanRank.RankZero991.c991_check
