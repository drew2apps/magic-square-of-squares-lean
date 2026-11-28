# z19 report — hostile review of round 6: five_form_pairing/ and family_theorem/

Written by an AI model (z19), not read by a person.

Started: Sat Nov 28 05:08:32 UTC 2026. Scratch: /home/claude/conductor/z19/.

## Progress log

- 05:10 Read BRIEF_COMMON13, ROUND6 §2–3, both folders' NOTES, note2 (rev. 3) §0–3, explore3/4/5 NOTES, review z16 in full.
- Reruns (from the repository root, `python3 -I`, nice): `five_form_pairing/check_curves.py` output identical (4.9 s
  wall, not "under 1 min"); `analyse.py` identical (1.0 s); `analyse2.py` identical (0.1 s). Sample 1 rerun in full
  with `run5.run` through my driver (`z19/rerun/drive5.py`, output to scratch): all 800 records identical to
  `out_sample_0/1.jsonl` apart from `time` (2 min 29 s wall, 1 process).
- [fix] `five_form_pairing/five.py:35-39`: importing `explore4/cassels.py` and `sel.py` leaves `/tmp/t10` and `/tmp/mix`
  at the front of `sys.path` (my driver printed `['/tmp/mix', '/tmp/t10']` after `import run5`); every later import in
  `five.py` (`z16_five`, and through it `exact_local`) and in the scripts that import `five` would load a module from
  those folders if they existed. They do not exist here, so no result is affected. `lawb_check.py` restores `sys.path`;
  `five.py` should too (`KEEP = list(sys.path)` before line 38, `sys.path[:] = KEEP` after line 39).
- Own symbolic script `z19/sym/z19_sym.py` (sympy, 4 s; `# matches`): see "Class map" below. All ten pair curves:
  roots rational (full 2-torsion), E_c1/E_c2 models, five's (e_r, e_*, e') for 04, 84, L4, U4 reproduced; the
  invariants of F_j F_k give X^3 - 27IX - 27J with roots {3c + 9e_P}.
- Tier-A filter: my own implementation from the Lean data (484 classes r = m/n mod p with p not dividing n, as in
  `G1Full.lean:314`; a prime = 5 mod 8 to an odd power in C) gives 987 ratios m <= 1000 outside the 484 classes and
  425 passing both, the census's 425 (`LEDGER.md:26`). five.py / shapes_family.py use the same test. Holds.
- Independent ten-curve test (`z19/ten/z19_ten.py`): the repository's `t10_pairct` engine (own base points, e.g.
  t = m/n on C_04 instead of five's t = 1; roots by the resolvent with a uniqueness assertion and a 2-torsion check;
  constants read off every point found; Sel^2 by `rank_second.full_selmer2`; Cassels–Tate by `rank_second.DFull`),
  extended by the fifth form a4(t) = (1+i)(m+in)(t+i) (asserted equal to z16's gamma4); residual tuples from
  `z16_five.residual`. (3448,105) and (15409,11440): residual sets equal, 56 of 56 (tuple, curve) flags equal to the
  bundle's jsonl. At (15409,11440) the 4-tuples (1,2,1,1), (1,2,2,2) survive the six old curves and the four 5-tuples
  die on 04 and 84 only (L4, U4: kernel), PARI ellrank on E_04 [2,2]. Confirmed.
- 05:30 sample 2 rerun in full (2,401 records, 7 min 11 s wall, 1 process): identical to `out_sample2_0/1.jsonl`
  apart from `time`. 05:40 ten-curve batches b, c done (below). `lawb_check.py 4000` (5.1 s) and
  `shapes_family.py 10` (2 min 3 s) rerun: output identical to the committed .txt apart from the PARI "stack size"
  lines, which the committed files omit; both end `# matches`.

## 1. five_form_pairing/ — claims and verdicts

### 1a. The four new pair curves have full rational 2-torsion; E_c1, E_c2 — HOLDS (proved)
Restated: for coprime m > n > 0, F_j = N(g_j) with g_j Gaussian linear forms (tuple_descent's; g4 = (1+i)(m+in)(u+iv),
F4 = 2C(u²+v²)), the quartic F_j·F4 (j = 0, 8, L, U) is a product of two conjugate pairs of linear forms over Q(i), so
each of the three partitions of its roots into pairs is fixed by conjugation: the three 2-torsion points of the
Jacobian are rational. My `z19/sym/z19_sym.py` (sympy, written from the prose, 4 s): the roots
-(A1C2 + A2C1) of the three factorisations are rational for all ten pair curves; for 04, 84 they are
(-2C², ∓2CB, ±2CB), for L4, U4 (-8C², 8CA, -8CA), exactly as in NOTES §2; shifted, {2C(m-n)², 2C(m+n)²} and
{16Cn², 16Cm²}; and for all ten curves {3c + 9e_P} are exactly the roots of X³ - 27IX - 27J (I, J of F_j F_k).
(Also: E_08 shifted is (0, A², C²), E_LU is (0, 16C², 16B²) ~ (0, B², C²), as pipeline.py uses.) A remark the notes do
not make: the partner map (m, n) -> (m+n, m-n) (halved when both odd) sends E_c1 to E_c2 and back (C' = 2C), and
F4 to 4F4, so partner ratios have the same five-form problem and the same ten curves.

### 1b. Class map — HOLDS; the root assignment can be PROVED (z19), so "tested, not proved" understates it
The open step was: which root goes with which factorisation. Proof (exact identities checked by z19_sym.py part 1,
for the generic quartic g = a∏(t - α_k)): put X_P = 3c - 9a(α_iα_j + α_kα_l) for P = {ij|kl}. (i) ∏_P (X - X_P) =
X³ - 27IX - 27J. (ii) t = α1 + 1/s turns y² = g into Y'² = K∏_{k≥2}(s - 1/β_k), β_k = α_k - α1, K = -aβ2β3β4, and
X = 9Ks + ρ, ρ = 3c - 9a(α1(α2+α3+α4) - α1²), maps s_k = 1/β_k to X_{1k} for k = 2, 3, 4: an isomorphism (scale 3²)
onto Y² = X³ - 27IX - 27J that sends the point r_k = (α_k, 0) of C to (X_{1k}, 0) and r1 to O. So the 2-torsion point
[r_k - r1] = [r1 + r_k - ∞⁺ - ∞⁻] (as 2r1 ~ ∞⁺ + ∞⁻) has abscissa X_{1k}; it is the class of D with 2D = div of the
quadratic factor with roots α1, α_k. (iii) No other bijection is affine (generic), so nothing else could fit. These are
polynomial identities in the α's with K ≠ 0, so they hold for every quartic with distinct roots and a ≠ 0; isomorphisms
to E_{I,J} differ by ±1 (j ≠ 0, 1728 for these curves: λ = ((m+n)/(m-n))², (m/n)², (C/A)², ... are never -1, 2, 1/2),
so the X-coordinate of each T_P is canonical. With e_P = -aφ_P = -(A1C2 + A2C1) and X_P = 3c + 9e_P, five.py's
model has the same classes x - e_P. The functions: F_j has divisor 2(r1 + r2 - ∞⁺ - ∞⁻) for {F_j, F_k};
(y + h)² = 2h(y + P) (h = P + iQ, checked) gives y - P ≡ y + P ≡ ±2h modulo squares of functions, so y - P belongs to
{h, conj h}, likewise y - P'. Then the standard description of the Kummer map by functions with divisor 2D, [D] = T
(value h(R)/h(R0) mod squares) gives the class of [R - R0]; at a tuple point y - P = 2D(Im z)² (checked). So the class
map (kr, 2·d_j d_4·k*, 2·d_j d_4·k') is proved, given two standard facts (Jacobian model Y² = X³ - 27IX - 27J over the
base field; Kummer map by functions). The same derivation gives the old classes: E_08 (1, -mn·d0d8) at base point
t = 0 with y0 = -mn, i.e. pipeline's (1, mn·d0d8) times the torsion class (1, -1, -1); E_LU (2C, 2·dLdU, C·dLdU) at
(0, B², C²), pipeline's class exactly. Note: check_curves part 4 ("tuple formula = point class") uses the same
assignment on both sides, so it tests the algebra of y - P = 2D(Im z)², not the assignment [nit, NOTES.md:32].

### 1c. Counts on 3,272 tier-A-passing ratios; none survives the ten pairings — HOLDS (tested), with two context gaps
- Recounted from the jsonl with my own code (`z19/counts/counts5.py`), per distinct ratio and distinct tuple: 71: 71
  ratios, 688 4-tuples, 0 old survivors, 29 ratios / 260 5-tuples (186 extend), kills 208/208/220/220, 0 left; sample 1:
  15 ratios / 110 4-tuples, 7 / 84 (70 extend), kills 82/82/68/68, 0 left; sample 2: 52 / 248, 2 old survivors (both at
  (15409,11440)), 21 / 188 (116 extend, not stated in the notes), old six leave 4, new four leave 0, all ten 0;
  deg: 80 ratios, 184 5-tuples = 160 solution tuples + 24 others, 170 left after all ten (160 + 10). No duplicates; no
  overlap between lists; 0 "outside" flags; 0 sign-dependent flags. All numbers of NOTES §5–6, the coordinator's
  section and ROUND6 §2 reproduce (71 + 800 + 2,401 = 3,272; 29 + 7 + 21 = 57; 260 + 84 + 188 = 532).
- [fix] Partners: 57 ratios with a 5-tuple are 46 partner classes (11 pairs, e.g. (3448,105)/(3553,3343),
  (11431,800)/(12231,10631), and (13297,2040) in the 71 with (15337,11257) in sample 2; n5 equal in every pair); the
  532 5-tuples are 440 up to partners; the 3,272 tested ratios are 3,209 classes. Partners share all ten curves and the
  five-form problem, so they are not independent tests (as z14/z15 noted for the four-form lists).
- [fix] Where the new curves matter at all: at the 71 and in sample 1 the six old curves already leave 0, so the new
  four add nothing there; the only ratio where they decide is (15409,11440) (4 5-tuples).
- Tier-A filter: own code from the Lean data reproduces 987 / 425 for m <= 1000 (the census count); every listed
  ratio passes it, none is degenerate. Holds. sample.py/sample2.py select as described (deterministic; the docstring
  of sample2.py says "from (15176, 8636)", the code starts after (15176, 8635): same thing).

### 1d. Independent ten-curve test — CONFIRMED (totals in §8: 27 ratios, 3,172 flags, 0 differences)
`z19/ten/z19_ten.py` drives the repository's `t10_pairct` (exact: Washington's map from its own base point, e.g.
t = m/n on C_04 and C_84 instead of five's t = 1, so the constants are independent; roots by the resolvent, asserted
unique and checked on the 2-torsion; constants read off every point found and asserted equal; Sel² by
`rank_second.full_selmer2`; Cassels–Tate pairing by `rank_second.DFull`), extended by the fifth form (asserted equal
to z16's gamma4); residual tuples from `z16_five.residual`. Ratios: (3448,105), (6204,3841), (11431,800) of the 71;
(15409,11440), (15376,7095), (15531,11536), (15620,12737), (15057,6103), (15340,1197) of sample 2; (72,65)
degenerate. Residual sets equal at all; every flag equal (interim count; totals in §8). Times 10–219 s per ratio.
- (15409,11440): 4-tuples (1,2,1,1), (1,2,2,2) survive the six old curves; the four 5-tuples die on 04 and 84 and
  not on L4, U4 (kernel); PARI ellrank on E_04 gives [2,2]. Confirmed. Not ghost shape: δ_LU = sqf(m² - n²) =
  26849 ≠ 1 and δ_08 = sqf(2mn) ≠ 1. [fix] Context missing: the good prime 17 (exact_local, `t10_pairct.residual`,
  under 1 s) removes both 4-tuples, so the four-form problem at this ratio is already decided by the good-prime
  four-class test; the counter-example is to the bad-primes-only regularity of EXPLORATION_4. "It is the first such
  ratio seen" is a "first" phrase: say "the only such ratio among the 3,272 tested".
- (72,65) (C = 97²): the two non-solution 5-tuples (2,1,7,137,2) and (2,1,137,7,2)'s partners (2,1,14,274,1),
  (2,1,274,14,1) — i.e. two of the four — are "image" on all four new curves (their class is the class of a rational
  point found by PARI, checked), and their 4-tuples are "image" on E_08 and E_LU and in the kernel on the mixed
  curves. So at (72,65) no descent of any depth on 04, 84, L4, U4, 08, LU can remove them; this answers the "not
  examined" item for one of the five ratios.
- Theorem F context (below): (15620,12737), (15340,1197) (F08) and (15057,6103) (FLU) are family ratios beyond 15000;
  all their 4-tuples die on the named curve with the t10 engine (14 of 14).

### 1e. Degenerate controls — HOLDS as stated
160 solution tuples, none killed; 10 other unkilled 5-tuples at (72,65), (137,7), (180,19), (199,161), (15015,4712):
reproduced from out_deg.jsonl; see 1d for (72,65).

## 2. family_theorem/ — proofs read line by line

### 2a. Lemma 3 — HOLDS (proved)
Line by line: (i) class of (0,0) is (A²C², -A², -C²) = (1, 7, 7) ✓. (ii) A² ≡ 1 (8), c ≡ 20 + w² ≡ 5 (8), x - C² =
16(c - w²) with c - w² ≡ 20 (32) = 4·(5 mod 8) ✓; product a square ✓. (iii) x - C² = 4(1 - 4w²), 1 - 4w² ≡ 5 (8) ✓.
The three classes are independent and generate G = {(a, b, ab)}; |E(Q_2)/2E(Q_2)| = 2·4 = 8 ✓. The direct check
(no (1, 2γ, 2γ)): s(s - 2w²) ≡ 1 - 2s ∈ {3, 7} (8) for s odd ✓; the rest ✓; the 2-torsion classes are (1,7,7),
(1,7,7), (1,1,1) (not mentioned, but harmless). Recomputed with my own 2-adic code (`z19/fam/z19_lemma3.py`, 44 s):
all 644 coprime ratios m <= 80 with mn ≡ 2 (4): genuine Q_2-points (exact rational abscissas, about 3,500 tried per
ratio, near the roots and at random valuations) give exactly the 8 classes of G and no other; the explicit points
have the stated classes; C ≡ 5 (8) at all.

### 2b. Theorem 1 (law (b), all cases) — HOLDS (proved, given note2 Lemmas 1, 2)
Checked against note2 rev. 3 §2: odd p | B: Lemma 1 (no H2 needed at odd p), image = all (1, γ, γ) ✓; odd p | A:
Lemma 2 forces b_* = β ∈ ±□, and β ≡ ±2n² ⇒ "±2 a square", i.e. p ≢ 5 (8); sufficiency by the 2-torsion classes
(1, ±1, ±1) ✓; p | C: 2mn ≡ ((1+ι)n)² ✓; good primes and ∞ ✓; 2-adic: for 4 | mn H2 holds (C ∓ A = 2n², 2m²) and
Lemma 1 at 2 gives all 8; for mn ≡ 2 (4) β = sqf(mn/2) is odd and Lemma 3 applies ✓. (b): halved triple, A' ≡ 0 (4),
Lemma 2 at 2 (I re-read its proof: v(u) <= -2, = -1, u odd, u ≡ 2 (4), u ≡ 0 (4) cases all correct) needs ±β ∈ □_2,
impossible with v_2(β) = 1 ✓. lawb_check reproduces (4,000 of 4,000).
[nit] family_theorem/NOTES.md:34: "1,332 with mn ≡ 2 mod 4" — lawb_check.txt gives 387 + 951 = 1,338.

### 2c. S' = {b ∈ Sel² : b_r = 1} outside H2 (Remark 2) — HOLDS (proved)
The Jacobi argument is right: at p | C (all ≡ 1 mod 4) "± a square" is "a square", so (β/C) = 1, while
(-1/C) = 1, (2/C) = -1 (C ≡ 5 mod 8), (q/C) = (C/q) = 1 for odd q | mn. The partner identification for m, n odd,
m ≢ ±n (8): E_LU(m,n) is E_08 of ((m+n)/2, (m-n)/2), whose mn is (m² - n²)/4 ≡ 2 (4) ✓ (checked by hand).
Remark (1)'s "and have no 2-adic point of the four-form problem" is stated without proof [nit, LAW_B_AND_FAMILY.md:48];
my exhaustive 2-adic check (t = u/v mod 2^12 and v/u ∈ 2Z_2 mod 2^12; every class decided) confirms it for all 163
ratios with mn ≡ 2 (4) and all 80 with m, n odd, m ≢ ±n (8), m <= 40, and finds a 2-adic point at all 246 H2 ratios.
Tested, not proved (say so, or cite note2 §0, which also only states it).

### 2d. Theorem A — HOLDS (proved; elementary)
Every case re-derived: (a1) uses only p | mn (the hypothesis "v_p(mn) odd" is not needed; [nit]); if u, v are units,
γ0, γ8 are units (inert: the imaginary part, resp. real part, is a unit; split: components ≡ ±ιnu, ≡ nv) so v_p(d0),
v_p(d8) are even; else FL ≡ 2n²·(unit)² ✓. (a2): u ≡ ±v, F0 ≡ 2n²v² ✓. (b1): inert ✓; split p | m - n: γ0 ≡
n(v + iu), γ8 ≡ n(v - iu), the unit component gives d0 ≡ d8 ✓; p | m + n: γ0 ≡ in(u + iv), γ8 ≡ in(u - iv), product of
matching components -1·□ = □ ✓. (b2): γL ≡ n(1-i)(u-iv) ≡ -γU (p | m), γL ≡ γU ≡ m(1+i)(u+iv) (p | n) ✓ (checked by
expansion). Corollaries ✓ (S1: (b1) excludes 5 mod 8 at p | m² - n², (a2) gives ±1 mod 8 at odd exponent; S2 and (1,1)
likewise). Own test (`z19/fam/z19_thmA.py`, 7 s): 605,089 genuine Z_p-points with all four F_j squares, at 1,978
(ratio, prime) cases from 300 random ratios m < 6000, with my own class code (split: component at ι; inert: p^w):
0 violations; the configurations Theorem A allows occur (v_p(d0d8) odd at p ≡ ±1 mod 8: 43,015 points; dLdU not ±□ at
p | m² - n²: 106,156), so the test has teeth. [nit] "The set of ratios allowed for a ghost shape has density 0"
(LAW_B_AND_FAMILY.md:91-92) sits in a paragraph headed "now proved" and is not proved; mark it "(not proved)".
[nit] ROUND6:100 "0 exceptions in 82,538 (tuple, prime) cases": 82,538 counts (tuple, prime, implication); the
distinct (tuple, prime) pairs are 29,476 + 30,592 = 60,068.

### 2e. Theorem F — HOLDS as stated (tier C conditional on formula (3)); its reach needs context
The proof is correct line by line: the tuple's class on E_08 is (1, ±δ08) (I derived the sign: (1, -mn·d0d8) at
y0 = -mn, i.e. up to the torsion class (1, -1, -1), which is in the radical); in Sel² with b_r = 1 it lies in S'
(note2 §3, H2); not in the radical ⇒ some β ∈ S' has Θ(δ, β) = -1; in the radical ⇒ δ = 1 ⇒ v_p(d0d8) ≡ v_p(mn)
odd ⇒ (a1) contradiction. A solution's tuple is everywhere locally soluble (z16's Lemma S1 derivation) and its
class is that of a rational point, so it pairs trivially: no solution. FLU: I checked that pipeline's class
(2C, 2dLdU) on (0, B², C²) is (1, δ_LU, δ_LU) times the class (2C, 2A, AC) of the rational point
(C² + CA, CA(C + A)) of order 4 ✓. Dependencies as stated (formula (3) and S' of note2, tier C; class map, now
proved above; Theorem A; Lemma S1). The pairing-free case needs no pairing ✓; note that it is then a local
statement: with S' = {±1} no tuple is locally soluble at all the bad primes (its class would be in Sel² with
δ ∈ {±1}), which is why none of the 937 is pairing-free.
Recounted with my own S'/Θ from the prose of note2 §3 (`z19/fam/z19_theta.py`, own Hilbert symbols), compared curve
by curve with note2's isogeny_part on all 19,472 curves of the 9,736 (0 differences): 9,736 / H2 9,736 / F08 1,544 /
FLU 1,401 / either 2,625 / not tier A 680 / either and not tier A 121 — reproduced. Degenerate ratios: all 6,100
with m <= 20000 (each has a four-form solution): 0 hits (the note: 910 to 3000). Ratios of my own beyond 15000: of
the 67 sample ratios with bad-prime 4-tuples, 6 are in the family; all 20 of their 4-tuples are killed on the named
curve (explore4 engine flags) and none has δ = 1; with the t10 engine (exact) on 3 of them, 14 of 14.
[fix] What it covers, for the four-form problem and for magic squares:
- of the 2,625 family ratios only 177 have a bad-prime residual tuple at all (they are in the 937); for the other
  2,448 the four-form test at the bad primes already leaves nothing. Of the 121 not excluded at tier A, 102 have
  no bad-prime residual tuple and 19 are among the 71, where EXPLORATION_4, z15 (t10) and this round's checks already
  kill every tuple by the pairing. So Theorem F excludes no ratio m <= 15000 that was not already excluded (tier D);
  what it adds is a written proof (tier C, conditional on formula (3)) for those ratios.
- Magic squares (five forms): "no solution of the four-form problem" is what the hypotheses give, and a magic square
  of squares with ratio m : n gives a five-form, hence four-form, solution with every form nonzero (positive
  definite forms), so Theorem F excludes magic squares at these ratios. Of the 425 census ratios m <= 1000 (119
  non-degenerate), 30 are in the family (8 pairing-free), all already closed; the 9 open census ratios are all
  degenerate (C or 2C a square) and so have a degenerate four-form solution, so no ratio of that kind can ever
  satisfy Theorem F's hypotheses: Theorem F says nothing about the open cases.
[fix] LAW_B_AND_FAMILY.md:145-146: the "sharpest conjecture" (every tuple surviving the six pair curves has ghost
shape) is contradicted in this same round by (15409,11440) (five_form_pairing; confirmed by z19 with the t10
engine).
[nit] LAW_B_AND_FAMILY.md:130: "876 on E_08 under F08, 348 on E_LU under FLU" add up to 1,224, not 1,204: 20 tuples
sit at ratios satisfying both (shapes_family.txt).

### 2f. Scripts: lawb_check.py, shapes_family.py — run, `# matches`; the exec of pipeline.py is sound here, fragile
`shapes_family.py:149-156` executes explore4/pipeline.py's text with the two lines naming /tmp/rn and /tmp/mix
replaced; the replaced strings occur verbatim (pipeline.py:4-5), the module name 'pipeline_copy' keeps its
`__main__` block from running, and nothing else in pipeline.py names a path. But during the exec, explore4's
cassels.py inserts /tmp/t10 and sel.py /tmp/mix at the front of sys.path, so `from sel import ...` and later
imports would load from those folders if they existed; line 156 removes them only afterwards; the assert on line
153 checks only the single-quoted forms in pipeline's own text. Sound on this machine (the folders do not exist),
not robust. [fix] Before line 155: `assert not any(os.path.exists(p) for p in ('/tmp/t10', '/tmp/mix', '/tmp/rn'))`
(same in five.py), or import explore4's cassels and sel first and restore sys.path, so that pipeline's imports hit
sys.modules.

Correction to 1d above (my own wording): at (72,65) the solution tuples are (2,1,7,137,2) (point (1,1)) and
(2,1,274,14,1) (point (-1,1)); the two non-solution 5-tuples are (2,1,14,274,1) and (2,1,137,7,2). All four are
"image" on 04, 84, L4, U4 in the t10 engine (classes of rational points found and checked), and all ten 4-tuples are
"image" on E_08, E_LU and "kernel" on the four mixed curves.
Also checked: NOTES §2's remark on G1_FULL_SYSTEM's E04 = y² = x(x + 2Sm²)(x + 2Sn²), S = m² + n²: its 2-isogenous
curve (kernel (0,0)) is x(x - 2S(C+B))(x - 2S(C-B)) = E_c1. Holds.
Reruns of the data: `run5.run` on ratios71.txt --recipe-old (1 min 29 s) and ratios_deg.txt --recipe-old (56 s):
identical to out_71.jsonl and out_deg.jsonl (with sample 1, 2: all five data files reproduce exactly).

## 3. The conductor's question on the centre form

With t = u/v (v ≠ 0), F4 = (m² + n²)(t² + 1)/2 = 2C(u² + v²)/(2v)², so F4 is a nonzero rational square exactly when
2C(u² + v²) is a square (for v = 0, i.e. t = ∞, read the forms projectively: 2C·u²). five.py's F4 = N(γ4) =
2C(u² + v²) and dm.py's s(1 + t²) are the same form up to square factors. Equivalently sqf(C) = sqf(2(u² + v²)).
For a magic square this is Lean's `IsMSS.two_mul_norms_isSquare` (G1_FULL_SYSTEM.md:26, with (u, v) = k(m', n')).
Hence, for a solution of the FIVE-form problem (in particular any magic square of squares):
- C = m² + n² a square ⇒ 2(u² + v²) is a square ⇒ u² + v² = 2w² (twice a square; with u, v coprime both are odd);
- conversely u² + v² = 2w² ⇒ 2C(u² + v²) = (2w)²·C, a square iff C is a square;
- in the same way C = 2·□ ⟺ u² + v² = □.
So "one of the two numbers is a square and the other twice a square" is symmetric, as in the exceptional case of
`IsMSS.centre_two_ratios` (G1_FULL_SYSTEM.md:116). The degenerate points fit: C = □ with (u, v) = (1, ±1),
u² + v² = 2; 2C = □ with (0, 1), u² + v² = 1. For a solution of the FOUR-form problem alone (F4 not imposed) there
is no such constraint. (Also: u² + v² = 2w² means the partner ((u+v)/2, (u-v)/2) of the second ratio has
((u+v)/2)² + ((u-v)/2)² = w².) Checked by hand; no computation needed.

## 4. Findings list (file:line)

- [fix] `five_form_pairing/five.py:35-39` (and so every script importing it): explore4's cassels.py/sel.py leave
  `/tmp/t10`, `/tmp/mix` at the front of `sys.path`; `z16_five` and everything later would be imported from there
  if those folders existed. Restore `sys.path` after the two imports (as `lawb_check.py:19-22` does).
- [fix] `family_theorem/shapes_family.py:149-156`: same exposure during the exec of pipeline.py's text (the assert on
  line 153 covers only pipeline's own single-quoted strings). Sound here (folders absent), not robust.
- [fix] `five_form_pairing/run5.py:41` writes its output into the bundle folder (`HERE/outf`), so a CI rerun in place
  overwrites the committed jsonl; take OUT relative to the working directory (I used a driver in scratch).
- [fix] `ROUND6_NOTES_2026-11-27.md:81-82`, `five_form_pairing/NOTES.md:22-23, 84`: "assignment of roots tested, not
  proved" — now proved (§1b), given standard facts.
- [fix] `ROUND6:87-89`, `five_form_pairing/NOTES.md:110-114`: "first such ratio seen" ("first" phrase); missing that
  the good prime 17 removes both four-form tuples of (15409,11440).
- [fix] `ROUND6:90-91`, `five_form_pairing/NOTES.md:46`: counts per distinct ratio are right, but 11 partner pairs are
  among the 57 (46 classes; 440 5-tuples up to partners); at the 71 and in sample 1 the old six already leave 0.
- [fix] `family_theorem/LAW_B_AND_FAMILY.md:145-146`: the ghost-shape conjecture is false ((15409,11440)).
- [fix] `LAW_B_AND_FAMILY.md:103-104, 117-131`, `ROUND6:101-105`: Theorem F's reach: no ratio m <= 15000 newly
  excluded (102 of the 121 keep no bad-prime tuple, 19 are among the 71 already cleared); for magic squares, 30 of
  the 119 non-degenerate census ratios m <= 1000 (closed already), never a degenerate ratio, so none of the nine open.
- [nit] `five_form_pairing/NOTES.md:32`: the 84 degenerate cases test the algebra y - P = 2D(Im z)², not the root
  assignment (both sides use it).
- [nit] `family_theorem/NOTES.md:34`: 1,332 → 1,338 (387 + 951 in lawb_check.txt).
- [nit] `LAW_B_AND_FAMILY.md:48`: "have no 2-adic point of the four-form problem" is unproved here (tested by z19:
  243 of 243 ratios m <= 40, exhaustive 2-adically).
- [nit] `LAW_B_AND_FAMILY.md:61`: (a1)'s hypothesis "v_p(mn) odd" is not used (only p | mn).
- [nit] `LAW_B_AND_FAMILY.md:91-92`: the density-0 sentence is in a "now proved" paragraph and is not proved.
- [nit] `LAW_B_AND_FAMILY.md:130`: 876 + 348 = 1,224 counts 20 tuples twice (ratios with both F08 and FLU).
- [nit] `ROUND6:100`: "82,538 (tuple, prime) cases" are (tuple, prime, implication) cases; 60,068 distinct pairs.
- [nit] `lawb_check.txt`, `shapes_family.txt`, `analyse.txt` lack the "PARI stack size" lines the scripts print
  (check_curves.txt has one): a plain diff fails; filter `^PARI stack` in CI.
- No [blocker].

## 5. Replacement text

ROUND6_NOTES_2026-11-27.md, §2, replace the bullets "Class map: ..." to "Degenerate controls ..." (lines 81-93) by:

- Class map: derived; the assignment of roots to factorisations is proved by review z19 (an explicit isomorphism
  t = α1 + 1/s, X = 9Ks + ρ sends the root point (α_k, 0) to the 2-torsion point with abscissa
  3c − 9a(α1α_k + α_lα_m); exact identities checked), given the standard Jacobian model and the description of the
  Kummer map by functions. Tests: 5,040 local points, more than 100 rational points, 84 degenerate cases; 0 failures.
- The 71 tier-A ratios of the 937: 29 keep 260 5-tuples; the old six pairings leave 0; the new four alone leave 0.
- First sample beyond 15000 (800 tier-A passers): 7 ratios keep 84 5-tuples; 0 left (the old six alone leave 0).
- Second sample (mine; 2,401 tier-A passers, (15176,8739) to (15700,12433)): 21 ratios keep 188 5-tuples. The old
  six leave 4; the new four alone leave 0; all ten leave 0.
- (15409, 11440) passes both tier-A tests and keeps two four-form tuples, (1,2,1,1) and (1,2,2,2), through all six
  old pairings; it is the only such ratio among the 3,272 tested. The tuples are not of the "ghost shape", so that
  regularity of EXPLORATION_4 (bad primes only) has a counter-example; the good prime 17 removes both tuples, so the
  four-form problem at this ratio is decided without the pairing. Its four 5-tuples are killed on `E_c1` (curves 04,
  84) and not on `E_c2`. Re-checked with explore4's pipeline and, by review z19, with the repository's t10_pairct
  engine (exact descent and Cassels–Tate pairing, its own base points and constants).
- In total: 3,272 tier-A-passing non-degenerate ratios tested (71 + 800 + 2,401; 3,209 up to the partner map
  `(m, n) ↦ (m + n, m − n)`, which preserves the five forms and the ten curves); 57 keep a 5-tuple (46 up to
  partners; 532 5-tuples, 440 up to partners); none is left after the ten pairings. The new curves decide only at
  (15409, 11440). Tested, not proved. Review z19 reran all five data files (identical), recounted every number, and
  found 0 differences in 3,172 (tuple, curve) flags at 27 ratios (all of sample 2's five-form ratios) with the t10 engine.
- Degenerate controls (80 ratios): none of the 160 solution tuples is killed. Ten other 5-tuples survive all ten
  curves at five degenerate ratios; at (72,65) both are classes of rational points on the four new curves and on
  `E_08`, `E_LU` (review z19), so no descent on those six curves removes them; the other four ratios not examined.

ROUND6 §3, replace lines 97-105 by:

- Law (b) is now proved in every case, given note2's Lemmas 1 and 2: a new Lemma 3 gives the 2-adic image when
  `mn ≡ 2 (mod 4)` (there H2 fails). Check: 4,000 of 4,000 ratios; Lemma 3 recomputed from explicit 2-adic points
  by review z19 (644 ratios).
- Side result: `mn ≡ 2 (mod 4)` forces `m² + n² ≡ 5 (mod 8)`, so those ratios are already excluded at tier A; this
  case of law (b) is about the curve only.
- Theorem A (elementary, odd primes only): proves law (a) and a companion; 0 exceptions in 60,068 (tuple, prime)
  pairs of EXPLORATION_4's tables, and in 605,089 local points (review z19).
- Theorem F (conditional on formula (3) of the pairing note, which is tier C): if the radical of Θ is `{±1}` on
  `E_08` and an odd prime `≡ ±3 (mod 8)` divides `mn` to an odd power (or the same on `E_LU` with `m² − n²`), the
  ratio has no four-form solution, hence no magic square of squares. It covers 2,625 of the 9,736 class-keeping
  ratios `m ≤ 15000`; 121 of them are not excluded at tier A, and of these 102 keep no tuple at the bad primes and 19
  are among the 71 whose tuples the pairing already removes, so no ratio is newly excluded: Theorem F gives these
  ratios a written proof. Among the census ratios `m ≤ 1000` it covers 30 of the 119 non-degenerate ones (all closed
  already) and none of the nine open ones, which are degenerate and so never satisfy its hypotheses. No explicit
  congruence family; infinitude not proved.

five_form_pairing/NOTES.md:22-23: "3. **Class map** (derivation in the docstring of `five.py`; the assignment of
roots to factorisations, "root of `{q1, q2}` is `−(A1C2 + A2C1)`", is proved in review z19 by an explicit
isomorphism, given standard facts):". Line 84: "- Proved by review z19, and tested here: which root belongs to which
factorisation (5,040 local points, 0 failures; old-curve cross-check on 5,700 flags);". Lines 110-114: as the
(15409, 11440) bullet above, with "Tested, not proved; one ratio."

family_theorem/LAW_B_AND_FAMILY.md:145-146: "- The conjecture that every tuple surviving all six pair curves has
ghost shape (18 of 18 in EXPLORATION_4 and 5) is false: at (15409, 11440) two tuples of another shape survive them
(`five_form_pairing/`, confirmed by review z19); the good prime 17 removes them."
Line 91-92: "... The set of ratios allowed for a ghost shape should have density 0 (the usual count of integers whose
prime factors lie in prescribed residue classes; not written out, not proved)."
Line 48: "... and have no 2-adic point of the four-form problem (stated in note2 §0, not proved there or here; review
z19 checked it exhaustively for the 243 such ratios `m ≤ 40`)."
Line 103-104: "... no solution of the four-form problem, hence none of the five-form problem and no magic square of
squares, has this ratio."
After line 131, add: "Context (review z19): only 177 of the 2,625 keep a tuple at the bad primes (they are among the
937). Of the 121 not excluded at tier A, 102 keep none and 19 are among the 71, where the pairing already removes every
tuple; so no ratio `m ≤ 15000` is newly excluded, and Theorem F supplies a written proof for them. A degenerate ratio
has a four-form solution, so it never satisfies the hypotheses (0 of 6,100 with `m ≤ 20000`)."
Line 130: "(876 on `E_08` under F08, 348 on `E_LU` under FLU, 20 of them at ratios with both; none has `δ = 1` there)".
family_theorem/NOTES.md:34: "1,338 with `mn ≡ 2 mod 4`".

## 6. LEDGER rows (proposed)

| **Law (b) in all cases and the local shape laws (Theorem A)** (run 13; `family_theorem/`, a separate AI research session; reviewed by a separate AI agent, z19: the proofs hold line by line): for coprime `m > n`, `(1, 2mn, 2mn) ∈ Sel²(E_08)` exactly when `m, n` have opposite parity and no prime `≡ 5 (mod 8)` divides `m² − n²` (new Lemma 3: the 2-adic image when `mn ≡ 2 (mod 4)`); `{b ∈ Sel² : b_r = 1}` is note2's `S′` also outside H2; at an odd prime a locally soluble four-form tuple has `v_p(d0d8)` odd with `p ∣ mn`, or `v_p(dLdU)` odd with `p ∣ m² − n²`, only if `p ≡ ±1 (mod 8)`, and `d0d8` (resp. `dLdU`) is `±` a square at `p ∣ m² − n²` (resp. `p ∣ mn`). Written proofs given note2's Lemmas 1 and 2 | **C** | `family_theorem/LAW_B_AND_FAMILY.md` §1–2 | `lawb_check.py` (5 s); z19: Lemma 3 by explicit 2-adic points (644 ratios), Theorem A on 605,089 local points |
| **Theorem F, a family without four-form solutions** (run 13; same session; reviewed by z19: proof holds): if `4 ∣ mn` or `m ≡ ±n (mod 8)`, and the radical of Θ on `S′(E_08)` is `{±1}` with an odd prime `≡ ±3 (mod 8)` dividing `mn` to an odd power (or the same on `E_LU` with `m² − n²`), then `F0, F8, FL, FU` are never all squares, so no magic square of squares has ratio `m : n`. Rests on note2's formula (3) (tier C) and the class map (proved, z19); without the pairing when `S′ = {±1}`. It covers 2,625 of the 9,736 class-keeping ratios `m ≤ 15000` (121 not excluded at tier A, none newly excluded) and 30 of the 119 non-degenerate census ratios `m ≤ 1000` (all closed); never a degenerate ratio, hence none of the nine open ones. No count changes | **C** (counts D) | `family_theorem/` | `shapes_family.py` (2 min); z19's own S′/Θ (0 differences on 19,472 curves) |
| **The pairing on the five-form problem** (run 13; `five_form_pairing/`; reviewed by z19: holds): the pair curves `y² = F_j·F4` (`j = 0, 8, L, U`) have full rational 2-torsion, Jacobians `Y² = X(X − 2C(m−n)²)(X − 2C(m+n)²)` (04, 84) and `Y² = X(X − 16Cn²)(X − 16Cm²)` (L4, U4), `C = m² + n²`; the class of a 5-tuple is `(k_r, 2d_jd_4k_*, 2d_jd_4k′)` (proved, z19). On 3,272 non-degenerate ratios passing tier A (3,209 up to partners: the 71 of the 937 and the first 3,201 beyond `m = 15000`), 57 (46) keep a 5-tuple at the bad primes (532 5-tuples) and none survives the ten pairings; the new curves decide only at (15409,11440), whose two four-form tuples survive the six old curves (not of ghost shape; the good prime 17 removes them). No count changes | **D** | `five_form_pairing/` | `check_curves.py` (5 s), `analyse.py` (1 s); z19: t10 engine on 27 ratios, 3,172 flags, 0 differences |

## 7. CI lines (times here: one process, PARI 2.17.4 through cypari2, shared cores)

    F=experiments/research-pairing/five_form_pairing; T=experiments/research-pairing/family_theorem
    python3 -I $F/check_curves.py | grep -v '^PARI stack' | diff - <(grep -v '^PARI stack' $F/check_curves.txt)   # 5 s
    python3 -I $F/analyse.py      | grep -v '^PARI stack' | diff - <(grep -v '^PARI stack' $F/analyse.txt)        # 1 s
    python3 -I $F/analyse2.py     | grep -v '^PARI stack' | diff - $F/analyse2.txt                                # 0.1 s
    python3 -I $T/lawb_check.py 4000 | grep -v '^PARI stack' | diff - $T/lawb_check.txt                           # 5 s
    python3 -I $T/shapes_family.py 10 | grep -v '^PARI stack' | diff - $T/shapes_family.txt                       # 2 min 3 s
    # long (after run5.py writes to the working directory): run5 on ratios71 --recipe-old 1 min 29 s,
    # ratios_deg --recipe-old 56 s, ratios_sample 2 min 29 s, ratios_sample2 7 min 11 s; compare without "time".
z19's own checks, if the conductor copies them to `experiments/referee_z19/`: `z19_sym.py` (4 s), `z19_lemma3.py`
(44 s), `z19_thmA.py` (7 s), `z19_famcount.py` (2 min 55 s), `z19_ten.py 15409,11440` (21 s).

## 8. Later checks (05:50–)

- Ten-curve batch c: (15620,12737), (15057,6103), (15340,1197) of sample 2 and (13193,8892) of the 71 (120
  4-tuples, 32 5-tuples, 689 s): residual sets equal, 1,028 flags, 0 differences. Running total at 11 ratios:
  2,312 (tuple, curve) flags, 0 differences. dim Sel² of the two engines agree on 96 (ratio, curve) cases.
- Theorem F's hypothesis without formula (3) (`z19/rad/z19_rad.py`): the radical of the exact Cassels–Tate pairing
  (rank_second.DFull through t10) on {b ∈ Sel² : b_r = 1}, computed from the Gram matrix of a basis, against my Θ:
  |S'| and radical dimension agree on 7 of 7 curves (family ratios (15620,12737), (15340,1197), (15559,1820) on E_08
  and (15057,6103) on E_LU: radical {±1} by both; controls (15409,11440) E_08 dim 5 and E_LU dim 2, (3448,105) E_08
  dim 3: equal). Gram matrices symmetric. Run on all 121 family ratios not excluded at tier A: see below.
- All 121 family ratios not excluded at tier A (128 (ratio, curve) cases; `z19/fam/list121.txt`, 4 min): the exact
  pairing's S' has the size of note2's S' and its radical is {±1} on 128 of 128, Gram matrices symmetric. So at these
  ratios Theorem F's hypothesis is also confirmed by the exact descent and pairing of rank_second (tier D
  computation), without formula (3).
- Ten-curve batch d: the other 16 five-form ratios of sample 2. Totals (all batches): 27 distinct ratios — every one
  of the 21 ratios of sample 2 with a 5-tuple (all 188 5-tuples) plus (15057,6103), four of the 71 ((3448,105),
  (6204,3841), (11431,800), (13193,8892)) and (72,65) — 350 4-tuples and 268 5-tuples, 3,172 distinct (tuple, curve)
  flags: residual sets equal and 0 flags differ from the bundle's jsonl. Replace "1,264 flags at 10 ratios" in §5–6
  above by "3,172 flags at 27 ratios (all of sample 2's five-form ratios)".

## Final

Written by an AI model (z19), not read by a person.

Bottom line: no blocker. Both folders hold; the main gap ("assignment of roots tested, not proved") is closed by a
proof (§1b), and the main missing context is how little the results reach for magic squares.

| claim | verdict |
|---|---|
| pair curves F_j·F4 have full 2-torsion; E_c1, E_c2 | holds (proved; own symbolic check) |
| class map (k_r, 2d_jd_4k_*, 2d_jd_4k') | holds; root assignment proved by z19 (exact identities; standard facts) |
| 3,272 ratios, 57 with a 5-tuple, 532 5-tuples, none left after ten pairings | holds (tested): every count reproduces, all five data files rerun identical, 3,172 flags at 27 ratios equal with the exact t10 engine; gaps: 46 partner classes, new curves decide only at (15409,11440) |
| (15409,11440) | holds; add: good prime 17 removes both 4-tuples; drop "first" |
| degenerate controls | holds; at (72,65) the unkilled tuples are rational-point classes |
| tier-A filter | holds (987 / 425 to m = 1000) |
| Lemma 3, Theorem 1, S' outside H2, Theorem A | hold (proved; recomputed) |
| Theorem F | holds (tier C on formula (3)); radical {±1} also by the exact pairing at all 121; no new exclusion at m ≤ 15000; 30 of 119 non-degenerate census ratios; never a degenerate (open) ratio |
| family conjecture §4 | fails ((15409,11440)) |
| F4 question | 2C(u²+v²) = □; C = □ ⟺ u²+v² = 2□ for five-form solutions |

Not checked: the other four degenerate ratios' unkilled tuples; Lemma S1 and note2's Lemmas (taken as reviewed).
