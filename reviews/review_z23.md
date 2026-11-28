# Report z23 (hostile review: pairing_conjecture/, Theorems E, G, coverage, §0 reduction)

Written by an AI model (z23), not read by a person.

Started: Sat Nov 28 05:42:26 UTC 2026

## Log

- 05:45 Read BRIEF_COMMON13, ROUND7_NOTES §0/§3, PAIRING_CONJECTURE.md (all), NOTES.md, famlib.py, laws_check.py,
  GAUSS_DESCENT §1, LAST_PAIR §11-12, note4 §1-2, §4, COMPLETE §7, LEDGER tiers A/D.
- Definitions agree across files: PAIRING's gamma0..gammaU are LAST_PAIR §11's (gammaL = (1+i)((mu-nv)+i(mv-nu))
  expands to (m+n)(u-v) + i(m-n)(u+v); same for gammaU). N(gammaL) = L = 2C(u^2+v^2) - 8mn uv = GL. Checked by hand,
  symbolic check below.
- Theorem E proof (i)-(iv) read line by line before running anything; my own derivation of each local law agrees with
  the note (details in the section "Theorem E" below).
- 05:55 Own code (scratch /home/claude/conductor/z23/, sympy only, no repository code): `z23lib.py` (Cand from my
  derivation, partner, tuple of a point by Lemma S1), `z23_exc.py`, `z23_local.py` (+ self-test), `z23_g.py`
  (tier A from modp_classes.txt as data, my own Hilbert symbol, S' and Theta from note4 s4 formula (3)),
  `z23_cmp.py` (per-ratio comparison with famlib).
  * Exceptional ratios (legs <= 10^5, 30,486 ratios, 60,972 trivial points): Cand non-empty on ratio and partner at
    every one; delta08 of every trivial point in Cand, deltaLU in Cand(partner); (d0', d8') of the unscaled partner
    point = (dL, dU) at all 60,972. Mutated Cand (v2 parity flipped; QR also at q = 3 mod 4) wrongly excludes 20,312
    and 18,954 of them, so the test has power. (37 s.) "delta = 1 mod 8 only" is NOT caught here (trivial points of
    odd ratios have delta08 = 1), it is caught by nothing global; the local test covers it.
  * Local laws (i)-(iv) on exact p-adic points (integer (u,v), all residues of t mod p^2 / 64 in both charts, random
    lifts; forms tested square exactly; classes of gamma0, gamma8 computed exactly; self-test 21,000 of 21,000):
    300 random H2 ratios m < 3000, 3,332,034 local points: (i) 2,436,806/2,436,806, (ii) 274,532/274,532,
    (iii) 19,200 + 41,592 all hold, (iv) 616,402/616,402. Non-vacuity: 360,292 points with v_p(d0 d8) odd at
    p = +-1 (8) | mn; 52,192 points at (iv)-primes where d0 d8 alone is a non-square (so the factor mn matters). (65 s.)
  * Coverage recount, independent code: tier-A passers m <= 5000: 3,566 (all H2); E 1,851; E or G 3,082;
    m <= 2000: 548 / 283 / 487. Per ratio against famlib: 3,566 of 3,566 verdict pairs equal; Cand equal on all
    7,132 sides and on all 27,448 sides of the 13,724 H2 ratios m <= 300; S' equal on all 5,207 sides with Cand
    non-empty; radical candidates equal on all 7,132. (11 s + 12 s.)
  * Side fact (proved here, one line): every tier-A passer has H2 (mn = 2 mod 4 gives C = 5 mod 8, and odd m, n with
    m != +-n mod 8 give C/2 = 5 mod 8; either forces a prime = 5 (8) to an odd power in C). So "3,566 with H2" is
    automatic, which family_counts.py asserts but the note does not say.
- 06:00 Brute force of ALL four-form solutions (`brute4.c`, exact integer squares): m <= 1000 with coprime
  0 <= u, 1 <= v <= 300 (306 solutions) and m <= 300 with u, v <= 1500 (92): every solution is a trivial point
  (t in {0, +-1, oo}) of an exceptional ratio; each of the 306 (resp. 92) exceptional ratios in range appears;
  delta08 in Cand and deltaLU in Cand(partner) at all 612 (184) signed points; all are five-form (degenerate) points.
  So no ratio with a four-form solution in range has Cand empty (`z23_brute_check.py`; 39 s + 92 s CPU).
  Three-form search (F0, F8, L only; `brute3.c`, m, |u|, v <= 300): 146 points, all trivial at exceptional ratios,
  delta08 in Cand at all 146 (13 s). Reading the proof, the ratio side of Theorem E uses F0, F8 and L only
  (U enters only through the partner side); this is supported, not tested, by the 146 (all trivial).
- Symbolic (`z23_sym.py`, own sympy, 2 s): norms of the five Gaussian forms; exchange (m,n)<->(u,v) fixes all five;
  partner F0->L, F8->U, L->16F0, U->16F8, F4->4F4; L+U = 2F4; F0+F8 = F4/2; gamma0' = gammaL, gamma8' = conj(gammaU),
  gammaL' = 4 gamma0, gammaU' = 4 conj(gamma8); Lemma C1 (x, x-A^2, x-C^2, the point is on E_08 with
  y = 2mn u^4 (m f0 + n f8)^2/(uv)^3), gamma0 gamma8 = g - iAuv. All true.
- Families (`z23_fam.py`, 3 s): **[fix] E3 has 4 classes mod 40, not 8**: p mod 40 in {11, 19, 21, 29} (2 classes
  mod 8 times 2 mod 5); "a quarter of all primes" is right. p < 10^5, p = +-3 (8): 4,807; E3 family 2,403, Cand(p,4)
  empty at all 2,403; (p, 4) passing tier A: only p = 63059 (in the E3 family; E excludes it on the ratio side).
  E1 (17,332 ratios), E2 (12,421), G1 (4,984) hypotheses at opposite-parity m <= 1000, 4 | mn: the claimed criterion
  holds at every one with my Cand / Theta. 8 | mn instead of mn = 4 (8): 1,635 ratios, 15 exceptional (the note's
  remark that G1 is false there is right).
- 06:07 Bundle scripts rerun in place (`python3 -I`, from the repository root, nice; read first: they only print;
  family_verify executes explore4/pipeline.py with its /tmp paths replaced; cassels.py and sel.py still insert
  /tmp/t10 and /tmp/mix, which do not exist and were not created):
  `laws_check.py` 3.4 s, `leftover.py` 28 s, `family_counts.py` 70 s, `family_verify.py` 212 s (3 min 32 s):
  each output identical to the committed .txt (diff empty), each ends `# matches`.
- Per distinct case: the 3,566 tier-A passers m <= 5000 are 2,388 partner classes (1,178 classes have both members
  with m <= 5000; the verdict pairs of the two members are swapped images, 1,178 of 1,178). Per class: E 1,247,
  E or G 2,068, not covered 320 (the note's 1,851 / 3,082 / 484 count ratios, partners separately). [fix]
- The 8 "five-form keepers" of leftover.txt are among its 25, not in addition; none of the 8 is among keepers57.txt
  (only 2 of the 57 keepers have m <= 5000: (3448,105) G, (3553,3343) G): the ten pairings were never run on the 8.
  All 8 and all 25 are emptied by the repository's four-class descent with good primes <= 150
  (`scripts/cover_descent/tuple_scan_5000.txt`, "nothing is left", job scan-5000, tier D). So C5's "decided neither
  by tier A, nor by a proof given here, nor by the local computation" is wrong for "the local computation". [fix]
- Context the note omits: CLASS.md's Lean laws on the product class d (Theorems 2-5b, octic primes < 10^5) exclude
  1,825 of the 3,566 passers by themselves (my implementation; validated: it excludes all 67 ratios of Lean's
  `structZero`); E 1,851; E and the class laws 1,057; E only 794; class laws only 768; class laws or E 2,619; class
  laws or E or G 3,301. COMPLETE.md s7's full criterion (with the good-prime tables) leaves 74 of the 3,566
  (`class_selmer_997.txt`), all emptied by the four-class descent (tier D). So E is complementary to an existing
  Lean-level criterion, not the main exclusion tool; its interest is that it is a law on the pair class delta08,
  elementary and Lean-ready. (`z23_classcrit.py`, 3 s.)
- 06:20 More tests (all `# matches`): `z23_937.py` (my Cand on explore4's 937 ratios: E on no side, as it must be;
  6,904 of 6,904 stored tuples have delta08 in Cand(m,n), deltaLU = sqf((m^2-n^2) dL dU) in Cand(partner); 2 s);
  `z23_937g.py` (my S'/Theta: G on a side at 608 of the 937, 54 of the 71 tier-A passers; keepers57: G 40, E 0;
  3 s); `z23_excG.py 100000` (**a test of Theorem G and of formula (3) on actual rational points**: at all 17,244
  square-type ratios with legs <= 10^5 the points t = +-1 are four-form solutions with uv != 0, so by Lemma C1
  their delta08 is the class of a point of E_08(Q): 34,488 of 34,488 lie in S' and in the radical of my Theta;
  neither E nor G covers any of the 34,488 sides; Theta with its second product deleted puts only 11,712 of them in
  the radical, so the test has power; 51 s).
  Nine open census ratios (all exceptional): Cand non-empty on both sides at all nine, the degenerate deltas in it;
  Cand meet radical = {degenerate delta} on the square side for (195,28), (440,279), (609,200), (627,364); two
  classes for (861,620); on the twice-square side it contains 1 and more (e.g. (719,161): {1, 161, 719, 115759}).

## 1. Theorem E (PAIRING_CONJECTURE.md C2-C3)

**Restated, every hypothesis.** Coprime integers m > n > 0 with H2 (4 | mn, or m, n odd with m = +-n mod 8). Coprime
integers u, v with F0 = m^2v^2 + n^2u^2, F8 = n^2v^2 + m^2u^2, L = 2C(u^2+v^2) - 8mnuv (and U) non-zero squares;
d0, d8 the squarefree positive integers with d0*(mv + i nu), d8*(nv - i mu) squares in Q(i) (they exist by Lemma
S1). delta08 := sqf(mn d0 d8). Cand(m, n) := squarefree delta > 0 with (a) every odd prime of delta divides mn;
(b) a prime p = +-3 (8) of mn divides delta iff v_p(mn) is odd; (c) if mn is even, 2 | delta iff v_2(mn) is even;
if mn is odd, delta = +-1 (mod 8); (d) (delta/q) = 1 for every prime q = 1 (mod 4) dividing (m^2-n^2)(m^2+n^2).
Claim: delta08 is in Cand(m, n); by the partner map (m+n, m-n) (halved if both odd), (u+v, u-v), the same holds for
the partner with deltaLU = sqf((m^2-n^2) dL dU); so Cand(m,n) empty or Cand(partner) empty => no four-form solution.

**Derivation.** I derived the four local laws myself before reading the proof (log above); they are the note's
(i)-(iv): (i) odd p not dividing mn: both components (split) or the valuation (inert) of gamma0, gamma8 are units by
primitivity, so v_p(d0), v_p(d8) are even; (ii) odd p | mn: if p divides neither u nor v the classes are units;
otherwise L = 2n^2v^2 or 2n^2u^2 (p | m; symmetric for p | n) is a non-zero square mod p, so (2/p) = 1;
(iii) 2: opposite parity forces u, v odd (else L = 2 mod 4), then mn gamma0 gamma8 = -i mnAuv (1 + 8x) and
-i r = (1+i)^2 (-r/2) give v_2(d0 d8) odd; both odd forces one of u, v even (F0 = 2 mod 8 otherwise), 16 | A, and
u^2 + v^2 = 1 mod 8 gives mn gamma0 gamma8 a square in Q_2(i), so delta08 = +-1 (mod 8); (iv) at q | m - n,
q | m + n, q | m^2 + n^2 the two components give d0 = d8, d0 d8 = -1, d0 d8 = iota up to squares, and mn = n^2,
-n^2, iota n^2: mn d0 d8 is a square. The partner identities (F0 -> L, F8 -> U, L -> 16F0, U -> 16F8,
gamma0' = gammaL, gamma8' = conj(gammaU)) are checked symbolically (`z23_sym.py`). E1, E2, E3, G1's E-part follow
as written.

**Verdict: holds.** I found no gap in (i)-(iv), in the assembly into Cand, in the partner step, or in E1-E3. It is a
written proof with no computational step (tier C); applying it to a ratio is a factorisation (exact).
Findings:
- [fix] PAIRING_CONJECTURE.md:338-339 "(eight classes modulo 40; a quarter of all primes)": the classes are
  p = 11, 19, 21, 29 (mod 40), **four** of the 16 unit classes (2 mod 8 times 2 mod 5); "a quarter" is right.
  Replacement: "(the four classes 11, 19, 21, 29 modulo 40; a quarter of all primes)".
- [fix] status words, PAIRING_CONJECTURE.md:10 and NOTES.md "Proved": "Theorem E (proved; ...)" -> "Theorem E
  (a written proof, tier C, no computational step; read line by line by one AI reviewer, z23, who found no gap)".
- [nit] C2 (ii) does only "Say p | m"; add: "p | n is the same with m and n exchanged, which exchanges d0 and d8
  and fixes L". (iii) both odd: "with 16 | Auv" -> "with 16 | A and 2 | u, so 32 | Auv".
- [nit] The ratio side of the proof uses F0, F8 and L only (U is never used; L can be replaced by U); the partner
  side uses L, U, F0. So Theorem E (ratio side) and E1, E3 are statements about the three forms F0, F8, L. This is
  by reading; my three-form brute force (m <= 1000, |u|, v <= 200; 485 points) found only trivial points, so it is
  supported, not tested.
- [nit] "Depends on: nothing outside this file" is true, but the note should say how E relates to what is in Lean:
  laws (i), (ii) for a rational solution are the GSq.support / `mod_eight_of_dv` argument of `CoverDescent.lean`
  (CLASS.md Theorems 1-2: every odd prime of d0 or of d8 divides mn and is +-1 (8), individually); (iii), (iv) are
  analogues for the pair of `two_dvd_class` and `isSquare_class_mod`. Theorem E is a law for the pair class delta08,
  the Lean laws are for the product class d. Coverage of the two among the 3,566 passers: section 3.
- Tests (mine, independent code, all pass): 3,332,034 exact local points at 300 random H2 ratios (each law,
  non-vacuity shown); 60,972 trivial points at 30,486 exceptional ratios (legs <= 10^5), with two mutations caught;
  all four-form solutions by brute force (m <= 1000, u, v <= 300 and m <= 300, u, v <= 1500): only trivial points
  of exceptional ratios, delta08 in Cand at all; the 6,904 stored residual tuples of the 937; the nine open ratios.
  **No ratio with a four-form solution has Cand empty in any of these.**
- E3 checked: p = +-3 (8) and p = +-1 (5) give p >= 11 > 4, gcd(p, 4) = 1, H2 (4 | 4p), p : 4 not exceptional
  (p^2 + 16 = c^2 forces p = 3; 2(p^2 + 16) is 2 mod 4, never a square), E1 applies with q = 5
  (5 | p^2 - 16 iff p = +-1 mod 5; 5 = 5 mod 8); "4p : 1" also correct (5 | 16p^2 - 1 iff p = +-1 mod 5).
  Cand(p, 4) = {} at all 2,403 family primes p < 10^5 (my code). Only p = 63059 passes tier A (my tier-A code).

**Lean.** Yes, a good candidate: the statement is about valuations, a class mod 8 and Legendre symbols, the proof is
local algebra of the kind `CoverDescent.lean` / `ClassLocal.lean` already do in integer coordinates (GSq, modular
arithmetic, no p-adics needed for (i), (ii); (iii) and (iv) need new lemmas in the style of `two_dvd_class`,
`isSquare_class_mod`). The cleanest first target is E3 (uniform in p; the class laws in Lean exclude only 169 of the
195 E3 primes below 6000, so E3 is not already a consequence of them). Lean-ready statements (repository names
`P0, P8, PL, nrm, GSqP, NoSq` of `CoverDescent.lean`; Lean's P8 = (nv, mu) is the conjugate of the note's gamma8,
same class):

```lean
/-- H2: the ratio has a 2-adic point. -/
def H2 (m n : ℕ) : Prop := 4 ∣ m * n ∨ (¬ 2 ∣ m * n ∧ ((8 : ℤ) ∣ (m : ℤ) - n ∨ (8 : ℤ) ∣ (m : ℤ) + n))

/-- Membership in `Cand(m, n)` (PAIRING_CONJECTURE.md C2). -/
def InCand (m n δ : ℕ) : Prop :=
  0 < δ ∧ NoSq δ ∧
  (∀ p : ℕ, p.Prime → p ≠ 2 → p ∣ δ → p ∣ m * n) ∧
  (∀ p : ℕ, p.Prime → (p % 8 = 3 ∨ p % 8 = 5) → p ∣ m * n → (p ∣ δ ↔ Odd (padicValNat p (m * n)))) ∧
  (2 ∣ m * n → (2 ∣ δ ↔ Even (padicValNat 2 (m * n)))) ∧
  (¬ 2 ∣ m * n → δ % 8 = 1 ∨ δ % 8 = 7) ∧
  (∀ q : ℕ, q.Prime → q % 4 = 1 → (q : ℤ) ∣ ((m : ℤ) ^ 2 - n ^ 2) * ((m : ℤ) ^ 2 + n ^ 2) →
      IsSquare (δ : ZMod q))

/-- Theorem E, ratio side (uses F0, F8, L only). -/
theorem theoremE {m n : ℕ} (hn : 0 < n) (hnm : n < m) (hcop : Nat.Coprime m n) (hH2 : H2 m n)
    {u v : ℤ} (huv : IsCoprime u v)
    (h0 : IsSquare (nrm (P0 m n u v))) (h8 : IsSquare (nrm (P8 m n u v))) (hL : IsSquare (nrm (PL m n u v)))
    {d0 d8 : ℕ} (hd0 : 0 < d0) (hd8 : 0 < d8) (g0 : GSqP d0 (P0 m n u v)) (g8 : GSqP d8 (P8 m n u v)) :
    ∃ δ s : ℕ, 0 < s ∧ m * n * d0 * d8 = δ * s ^ 2 ∧ InCand m n δ

theorem no_three_squares_of_cand_empty {m n : ℕ} (hn : 0 < n) (hnm : n < m) (hcop : Nat.Coprime m n)
    (hH2 : H2 m n) (hE : ∀ δ, ¬ InCand m n δ) {u v : ℤ} (huv : IsCoprime u v) :
    ¬ (IsSquare (nrm (P0 m n u v)) ∧ IsSquare (nrm (P8 m n u v)) ∧ IsSquare (nrm (PL m n u v)))
-- partner side: the same for the partner (m + n, m - n), halved when m, n are odd, via the partner map
-- (F0, F8, L of the partner at (u + v, u - v) are L, U, 16 F0 of the ratio).

/-- Corollary E3. -/
theorem corollaryE3 {p : ℕ} (hp : p.Prime) (h40 : p % 40 = 11 ∨ p % 40 = 19 ∨ p % 40 = 21 ∨ p % 40 = 29)
    {u v : ℤ} (huv : IsCoprime u v) :
    ¬ (IsSquare (nrm (P0 p 4 u v)) ∧ IsSquare (nrm (P8 p 4 u v)) ∧ IsSquare (nrm (PL p 4 u v)))

theorem IsMSS.ratio_ne_of_E3 {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) {p : ℕ} (hp : p.Prime)
    (h40 : p % 40 = 11 ∨ p % 40 = 19 ∨ p % 40 = 21 ∨ p % 40 = 29) (hne : h + f ≠ 0) :
    (b + d) * 4 ≠ (h + f) * p
```
If the three-form strengthening is not wanted, add `IsSquare (nrm (PU m n u v))` as a hypothesis; nothing else
changes. Emptiness of `InCand m n` for a given ratio is decidable from the factorisations (δ divides
2 * rad(mn)), so ratio-by-ratio corollaries can be certificate checks.

## 2. Theorem G (PAIRING_CONJECTURE.md C4)

**Restated.** Same hypotheses as E. (A, B, C) = (m^2 - n^2, 2mn, m^2 + n^2), halved when m, n are odd; E_08:
y^2 = x(x - A^2)(x - C^2); S' = squarefree beta, products of -1 and primes of B, with beta or -beta a square in Q_p
for every p | AC (and in Q_2 if A is even); Theta = formula (3) of note4 s4; R = radical of Theta on S'. Claim: if
Cand(m, n) meets R in nothing, no four-form solution; same for the partner (whose E_08 is E_LU of the ratio).

**The logic, step by step.** (1) A solution has uv != 0 (opposite parity: u, v odd by E(iii); odd m, n or partner:
uv = 0 forces 2C square, i.e. an exceptional ratio; and if uv = 0 anyway, delta08 = 1, which is in R and, by E, in
Cand). (2) Lemma C1: with uv != 0 the point P = ((w+g)(w+k)/(uv)^2, y) is on E_08 (I re-checked the identities with
my own sympy, including y = 2mn u^4 (m f0 + n f8)^2/(uv)^3) and its 2-descent class is (1, delta', delta') with
delta' = sqf(2mn(w+g)); Lemma S1 on gamma0 gamma8 = g - iAuv (norm w^2) gives d0 d8 = 2(g+w) up to +-squares; both
are positive, so delta' = delta08 exactly. (3) Standard: the image of E(Q) is in the kernel of the Cassels-Tate
pairing on Sel^2. (4) note4 s4 (tier C): every (1, beta, beta), beta in S', is in Sel^2, and the pairing of
(1, delta, delta) with it is Theta(delta, beta) (formula (3), from formula (2), from T1-T4 and H2). (5) Cand is a
subset of S' (from the definitions; asserted in famlib and in my code on all 7,132 + 34,488 sides used). So
delta08 is in Cand and in R. **The logic holds.**

**What it rests on.** Formula (2)/(3) of note4 (tier C: Cassels 1998 never opened, Fisher-Schaefer-Stoll read
through its arXiv version, T2 local constancy and T3 quoted; reviews z12, z13 of earlier revisions; revision 4 not
reviewed as a text), H2 (automatic for tier-A passers, section 3), Lemma C1 (elementary, checked twice
symbolically), Theorem E. **Verdict: holds, conditional on note4's formula (3)** (tier C on tier C/E inputs). The
note's "proved given formula (3)" is accurate; "proved" alone must not be used for G or for counts that use G.

**A test of G on actual rational points** (new; `z23_excG.py`, my own S', Theta, Hilbert symbol): at the 17,244
square-type exceptional ratios with legs <= 10^5, the 34,488 points t = +-1 have uv != 0, so their delta08 must be
in R: 34,488 of 34,488 are, and neither E nor G covers any of these ratios or their partners. Theta with its
second product deleted fails at 22,776 of them. This checks formula (3) against a consequence it must satisfy
(classes of rational points are in the radical), with no pairing engine involved.

Findings:
- [nit] PAIRING_CONJECTURE.md:379 "With tier A: for such m, n a five-form solution can exist only if q^2 | m^2 + n^2
  for a prime q = 5 (mod 8)": under G1's hypotheses m^2 + n^2 has no prime = 5 (8) at all, so the sentence is
  vacuous as written. Replacement: "With E1 and tier A: if m, n have opposite parity, mn = 4 (mod 8) and every odd
  prime of mn is +-3 (mod 8), then a five-form solution can exist only if q^2 | m^2 + n^2 for some prime
  q = 5 (mod 8)." (I checked the three cases: a prime 5 (8) in A gives E1; an odd power in C gives tier A; none gives
  G1.)
- G1 (4,984 ratios with its hypotheses, m <= 1000) and its failure for 8 | mn (1,635 ratios, 15 exceptional):
  confirmed with my code.
- The engine tests of the note (298 + 536 tuples killed on the named curve) reran identically; they test G only
  where residual tuples exist; elsewhere G-covered ratios already have an empty residual set (the note says so).

## 3. The coverage claims

Recomputed with independent code (`z23_g.py`, `z23_fam.py`, `z23_937g.py`; tier A from `modp_classes.txt` read as
data plus my own test for a prime 5 (8) to an odd power in C; my Cand, S', Theta), and by rerunning the bundle:

| claim | note | mine | bundle rerun |
|---|---|---|---|
| tier-A passers, coprime, non-degenerate, m <= 5000 | 3,566 | 3,566 (all H2, see below) | identical |
| Theorem E on a side | 1,851 | 1,851 (verdict pairs equal per ratio, 3,566 of 3,566) | identical |
| E or G on a side | 3,082 | 3,082 | identical |
| m <= 2000: passers / E / E or G | 548 / 283 / 487 | 548 / 283 / 487 | identical |
| not covered / residual set empty / 4-form tuples / 5-form tuples | 484 / 459 / 25 (136) / 8 (56) | 484 not covered (residual sets: rerun only) | identical |
| 937: G on a side; tier-A passers with G | 608; 54 of 71 | 608; 54 of 71 | identical |
| 57 keepers: G / E | 40 / 0 | 40 / 0 | identical |
| exceptional ratios m <= 3000 covered | 0 of 910 | 0 of 910 (E: 0 of 30,486 to legs 10^5; E or G: 0 of 34,488 sides of the square type to 10^5) | identical |
| (p, 4), p < 10^5, p = +-3 (8): count / E3 / E1 / E1 or G1 / pass tier A | 4,807 / 2,403 / 3,797 / 3,798 / 1 (63059) | 4,807 / 2,403 (all with Cand empty) / - / - / 1 (63059, covered) | identical |
| H2 ratios m <= 1000: E / E or G | 103,113 / 130,356 (of 151,846) | 103,113 / 130,356 of 151,846 (`z23_g1000.py`, 29 s) | identical |
| Theorem F, passers m <= 2000 | 89 of 548 | 89 (reading F as: R = {+-1} on a side and a prime +-3 (8) of odd exponent in that side's mn; 98 with "R = {+-1} and 1 not in Cand") | - |

Runs: `laws_check.py` 3.4 s, `leftover.py` 28 s, `family_counts.py` 70 s, `family_verify.py` 212 s; every output
identical to the committed file.

Findings:
- [fix] **Counts not per distinct case.** A ratio and its partner are the same four-form problem. The 3,566 passers
  are 2,388 partner classes (1,178 classes have both members in m <= 5000; their verdicts are exchanged images at
  all 1,178). Per class: E 1,247, E or G 2,068, not covered 320. The note and ROUND7 give only the per-ratio numbers.
- [fix] "Of the 484 not covered, 459 have an empty residual set anyway, 25 keep four-form tuples, 8 keep five-form
  tuples" (ROUND7 s3): the 8 are among the 25 (459 + 25 = 484). Say "8 of these 25 also keep five-form tuples".
- [fix] PAIRING_CONJECTURE.md:404-406 "For m <= 5000 these 8 are the ratios where the five-form problem is decided
  neither by tier A, nor by a proof given here, nor by the local computation, and needs the pairings on the other
  curves": the repository's four-class descent with good primes <= 150 empties all 25 (and the 8):
  `scripts/cover_descent/tuple_scan_5000.txt` says "nothing is left" for each (LEDGER tier D, job scan-5000). And
  the ten pairings were never run on the 8 (none is in keepers57.txt; only 2 keepers have m <= 5000). Replacement:
  "For m <= 5000 these 8 are the ratios where the five-form problem is decided neither by tier A, nor by a proof
  given here, nor by the residual set at the bad primes; the four-class descent with good primes <= 150 empties all
  25 (`scripts/cover_descent/tuple_scan_5000.txt`, tier D). The ten pairings were not run on them; they are not among
  the 57 of `keepers57.txt`."
- [fix] Context for "the value of E and G is the coverage of tier-A passers" (ROUND7 s3, PAIRING C5): CLASS.md's
  laws, which are Lean theorems (product class d: Theorems 2-5b, octic primes < 10^5), exclude 1,825 of the 3,566 by
  themselves (my implementation, which excludes all 67 ratios of Lean's `structZero`); E 1,851; both 1,057; E only
  794; class laws or E 2,619; class laws or E or G 3,301. COMPLETE.md s7's full criterion (adding the computed
  good-prime tables) leaves 74 of the 3,566 (`class_selmer_997.txt`), all emptied by the four-class descent. So E is a
  complementary law (on the pair class) to an existing Lean-level one, not the main exclusion tool.
- [nit] Every tier-A passer has H2 (mn = 2 mod 4 gives C = 5 mod 8; odd m, n with m != +-n mod 8 give C/2 = 5 mod 8;
  both force a prime 5 (8) to an odd power in C). family_counts.py asserts "H2 == ratios"; the note could say why.
- G adds little beyond computation: of its 1,231 ratios (G, not E), 1,165 already have an empty residual set at the
  bad primes and 66 have residual tuples (91 - 25), all killed by the engine and all emptied by good primes (tier D).
  Its value is that it is a proof (given formula (3)), not a new exclusion.
- [nit] famlib's "tier A" omits the census's classes with p | n and the prime 2, so its "passers" are a superset of
  the census's; harmless (conservative), but the note should say "the 484 classes of modp_classes.txt and the
  5 (8) test" rather than "both tier-A tests" without definition.
- Not checked: Theorem F itself (its proof is in the earlier note); the residual sets of leftover.txt beyond the rerun; the internals of z16_five / exact_local and explore4's engine.

## 4. The reduction of ROUND7 s0

**Identities.** Checked symbolically with my own sympy (`z23_sym.py`): the exchange (m,n) <-> (u,v) fixes F0, F8,
L, U, F4; the partner map (m,n,u,v) -> (m+n, m-n, u+v, u-v) sends F0 -> L, F8 -> U, L -> 16 F0, U -> 16 F8,
F4 -> 4 F4; L + U = 2 F4; F0 + F8 = F4/2 (with F4 = 2C(u^2+v^2) as in PAIRING A1; Exchange.lean's
"L + U = 4(m^2+n^2)(u^2+v^2)" is the same identity). Also gamma0 -> gammaL, gamma8 -> conj(gammaU), gammaL -> 4 gamma0,
gammaU -> 4 conj(gamma8), so the partner exchanges the pairs (d0, d8) and (dL, dU). All true.

**Logic.** Let (m:n; t) be a five-form solution with t = u/v. If t is in {0, +-1, oo}, F4 = 2C(u^2+v^2) square gives
2C square (t = 0, oo) or C square (t = +-1): the first ratio is exceptional, and the "second ratio" 0:1 or 1:1 is of
the other type (1 = 1^2, 2 = 2*1^2). Otherwise t = +-(u/v)^{+-1} with coprime 0 < v < u (Lean,
`exists_ratio_of_ne`, `fullSquares_neg`, `fullSquares_inv`), and by the exchange (Lean, `fullSquares_exchange`)
(u:v; m/n) is a five-form solution. Under (W) both ratios are exceptional, and F4 = 2(m^2+n^2)(u^2+v^2) a square
forbids equal types (square*square*2 and 2*2*2*square are not squares) and so forces complementary types. For a
magic square the same reads 8e^2 = (m^2+n^2)(u^2+v^2) (`IsMSS.edge_params`). **The reduction holds**, needs only (W),
and the partner map is not needed for it (it is consistent with it: the partner of a ratio of one type has the other
type, C' = 2C). The partner identities are right as stated.

**What is known for (W), per LEDGER.md (exact statements and tiers):**
- Tier A: for coprime 1 <= n < m <= 1000, `IsMSS.ratio_norm_sq_or_two_sq_of_le_1000` (h + f != 0, b != d,
  (b + d)n = (h + f)m: m^2 + n^2 is a square or twice a square), from the 484 classes and the 119 cover-descent
  certificates; for the second ratio, `CoverDescent.fullSquares_param_mem_exceptions` (any m, n != 0: a parameter
  t not in {0, +-1} of a five-form solution is +-(u/v)^{+-1}, and if u <= 1000, (u, v) is one of the 306 exceptional
  pairs). So (W) holds in Lean for m <= 1000.
- Tier D: "Without the fifth form: for every coprime ratio with m <= 15000, F0, F8, GL, GU are squares together only
  when m^2 + n^2 is a square or twice a square" (COMPLETE.md s7, tests 3, 4, 7; CI `quick`, `scan-5000`,
  `scan-15000`); "Every coprime non-degenerate ratio with 15000 < m <= 30000 (205,172,879): 30,434 keep a class, and
  the four-class descent with every bad prime and the good primes <= 229 empties each" (roadmap-h h2, h4; reviewed:
  holds; CI `descents` reruns the summary and control only). These are four-form statements, so (W) and more hold
  for every non-exceptional ratio with m <= 30000, at tier D.
- Tier D, a sample only: random ratios to m = 10^9, 340,000 coprime ratios (20,000 per dyadic range), no survivor
  (roadmap-g g1); two random hunts beyond 30,000 (2,131 class-keeping ratios, m < 2^37, all emptied).
- (The census and the tables to 11000 / 14000 also close most exceptional ratios, a different statement.)

**The strongest correct sentences** (both ratios meaning (b + d) : (h + f) and (b + d) : (f - h), each normalised as
m : n with coprime 0 < n < m, the second through t = +-(u/v)^{+-1}; "exceptional" = m^2 + n^2 a square or twice a
square, with 0:1 and 1:1 counted as exceptional):
- **Tier A (Lean, with the normalisation of the first ratio as a hypothesis, as in CLASS.md Theorem 7, and
  h + f != 0, b != d, f != h, which hold when the nine squares are distinct; "complementary" is one line of prose on
  `IsMSS.edge_params`):** every 3x3 magic square of squares has both ratios exceptional, of complementary types, or a
  ratio without a trivial point with m > 1000.
- **Tier D (computed; the four-class descent and the class criterion, programs tested and reviewed by AI agents,
  read by no person):** every 3x3 magic square of squares has both ratios exceptional, of complementary types, or a
  ratio without a trivial point with m > 30,000. The same holds for every 3x3 magic square whose eight entries other
  than the centre are squares (the four-form statement), without "complementary".
Nothing in round 7 (Theorems E, G) raises N or the tier: E and G cover part of the tier-A passers to 5000, which the
tier-D descent already empties.

Findings:
- [fix] PAIRING_CONJECTURE.md:96-98, "(W): everything that excludes a ratio. Tier A (...); empty residual sets
  (computed); Theorems E and G ...; and (S) on the 57." omits the main evidence. Replacement: "(W): in Lean for every
  ratio with m <= 1000 (tier A: the 484 classes and the 119 cover-descent certificates; the second ratio by the
  exchange, `fullSquares_param_mem_exceptions`); computed for every non-exceptional ratio with m <= 30,000, already
  for the four forms (tier D: COMPLETE.md s7 to 15,000, roadmap-h h2/h4 from 15,000 to 30,000), and on 340,000 random
  ratios to 10^9 (tier D, roadmap-g g1); Theorem E (a written proof) for 1,851 of the 3,566 tier-A passers with
  m <= 5000 and Theorem G (given note4's formula (3)) for 1,231 more; and (S) on the 57."
- [fix] ROUND7 s0 should say what is known for (W) (the two bullets above) next to "the reduction needs only this
  weak form"; otherwise a reader takes (W) to rest on 57 ratios.

## 5. Replacement text (exact)

1. ROUND7_NOTES_2026-11-27.md:99-103 (the "Coverage." bullet), replace by:
   "- **Coverage.** Of the 3,566 coprime non-degenerate ratios with `m ≤ 5000` that pass both tier-A tests (2,388
   distinct problems: a ratio and its partner are one problem, and 1,178 partner pairs lie in the range), Theorem E
   covers 1,851 (1,247 classes) and E or G covers 3,082 (2,068 classes) (Theorem F covered 89 of the 548 with
   `m ≤ 2000`; E or G covers 487 of them). Of the 484 not covered, 459 have an empty residual set at the bad primes
   and 25 keep four-form tuples, 8 of these also five-form tuples; the four-class descent with good primes ≤ 150
   empties all 25 (tier D, `tuple_scan_5000.txt`). For comparison, the Lean laws of CLASS.md on the product class
   exclude 1,825 of the 3,566 by themselves (E adds 794 to them), and COMPLETE.md §7's criterion leaves 74. No
   exceptional ratio is covered (0 of 910; reviewer z23: 0 of 30,486 for E with legs to 10⁵), as it must be."
2. PAIRING_CONJECTURE.md:338-339: "(eight classes modulo 40; a quarter of all primes)" -> "(the four classes 11,
   19, 21, 29 modulo 40; a quarter of all primes)" (ROUND7 and NOTES.md do not state the number).
3. PAIRING_CONJECTURE.md:10: "**Theorem E (proved; elementary: no elliptic curve, no pairing).**" ->
   "**Theorem E (a written proof, tier C, with no computational step; elementary: no elliptic curve, no pairing;
   read line by line by one AI reviewer, z23, who found no gap).**"
4. PAIRING_CONJECTURE.md:19-24 (item 3 of section 0): after "Theorems E or G cover 3,082" insert "(per partner
   class: 2,388 problems, E 1,247, E or G 2,068)"; replace "8 a five-form tuple (`leftover.txt`)." by "8 of these 25 a
   five-form tuple (`leftover.txt`); the four-class descent with good primes ≤ 150 empties all 25 (tier D)."
5. PAIRING_CONJECTURE.md:96-98 ((W) evidence): the text in section 4 above.
6. PAIRING_CONJECTURE.md:379 (after G1): the text in section 2 above.
7. PAIRING_CONJECTURE.md:404-406 (the 8): the text in section 3 above.
8. PAIRING_CONJECTURE.md C2 (ii), after "Say `p | m`.": "(`p | n` is the same with `m` and `n` exchanged, which
   exchanges `d0` and `d8` and fixes `L`.)"; C2 (iii): "with `16 | Auv`" -> "with `16 | A` and `2 | u`, so `32 | Auv`".
9. PAIRING_CONJECTURE.md, after "Depends on: nothing outside this file.": "The ratio side of the proof uses only
   `F0, F8, L` (and `L` can be replaced by `U`); the partner side uses `L, U, F0`. Laws (i) and (ii) at a rational
   solution are the argument of `GSq.support` and `mod_eight_of_dv` in `CoverDescent.lean` (CLASS.md, Theorems 1, 2),
   applied to `d0` and `d8` separately; (iii) and (iv) are the analogues for the pair of `two_dvd_class` and
   `isSquare_class_mod` (Theorems 3, 4), which concern the product class."
10. ROUND7 s0, after "The reduction is correct.": "What is known for the weak form: in Lean for every ratio with
   `m ≤ 1000` (tier A: `IsMSS.ratio_norm_sq_or_two_sq_of_le_1000`, and `fullSquares_param_mem_exceptions` for the
   second ratio); computed for every non-exceptional ratio with `m ≤ 30,000`, already without the centre (tier D:
   COMPLETE.md §7, roadmap-h h2/h4). So every magic square of squares has both ratios exceptional, of complementary
   types, or a ratio without a trivial point with `m > 1000` (tier A) and `m > 30,000` (tier D)."

## 6. LEDGER rows (proposed text)

Tier C (new rows; not released):
- | **Theorem E: the pair class `δ08 = sqf(mn·d0·d8)` of a four-form solution lies in an explicit set `Cand(m, n)`**
  (valuations at the primes of `2mn`, a class mod 8 when `m, n` are odd, Legendre symbols at the primes `≡ 1 (mod 4)`
  of `(m² − n²)(m² + n²)`); if `Cand` is empty for the ratio or its partner there is no four-form solution;
  Corollary E3: for every prime `p ≡ 11, 19, 21, 29 (mod 40)` the ratio `p : 4` has no four-form solution (infinitely
  many by Dirichlet; of the `p < 10⁵`, only 63059 passes tier A). Covers 1,851 of the 3,566 tier-A passers with
  `m ≤ 5000` (1,247 of 2,388 partner classes) (run 13; not released; research round 7; reviewed by a separate AI
  agent, z23: holds; the four local laws re-derived and tested on 3,332,034 exact local points, 60,972 trivial
  points of 30,486 exceptional ratios never excluded, all four-form solutions to `m ≤ 1000, u, v ≤ 300` by brute
  force, coverage recounted with independent code) | `experiments/research-pairing/pairing_conjecture/`
  (`PAIRING_CONJECTURE.md` C2–C3); `experiments/referee_z23/` | written proof, no computational step; the
  application is a factorisation |
- | **Theorem G: if no element of `Cand(m, n)` lies in the radical of `Θ` on `S′(E_08)` (or the same for the
  partner), there is no four-form solution**; with E it covers 3,082 of the 3,566 (2,068 of 2,388 classes) (run 13;
  not released; research round 7; reviewed by z23: the logic holds given note4's formula (3); formula (3) passes on
  the classes of 34,488 rational points `t = ±1` at 17,244 square-type ratios, all in the radical, where a mutated `Θ`
  fails on 22,776) | `PAIRING_CONJECTURE.md` C4; `experiments/referee_z23/` | note4's formula (3) (tier C: T1–T4,
  Cassels 1998 and Fisher–Schaefer–Stoll quoted, H2), Lemma C1 (symbolic), Theorem E |
Tier D (one row):
- | **What E and G leave to `m ≤ 5000`**: 484 tier-A passers (320 classes); 459 have an empty residual set at the bad
  primes, 25 keep four-form tuples (8 of them five-form tuples); all 25 are emptied by the four-class descent with
  good primes ≤ 150 (row "Every ratio with `m ≤ 5000`"). For comparison CLASS.md's Lean laws exclude 1,825 of the
  3,566 (run 13; not released; reviewed by z23: counts reproduce) | `leftover.py`, `family_counts.py` | `research` |

## 7. CI lines (times measured here, 2 shared cores, nice)

Bundle (from the repository root):
    python3 -I experiments/research-pairing/pairing_conjecture/laws_check.py      #   3 s
    python3 -I experiments/research-pairing/pairing_conjecture/leftover.py        #  28 s
    python3 -I experiments/research-pairing/pairing_conjecture/family_counts.py   #  70 s
    python3 -I experiments/research-pairing/pairing_conjecture/family_verify.py   # 212 s (job `research` or `descents`)
Mine (to be committed as `experiments/referee_z23/` from /home/claude/conductor/z23/; paths are relative to that folder
(REPO = `../..`, or the environment variable `Z23_REPO`); `passers_5000.txt` is written by z23_g.py; do not commit the
binaries brute3, brute4 or the *_s2.txt / brute*.txt outputs unless wanted):
    python3 -I experiments/referee_z23/z23_sym.py              #  2 s  symbolic identities (s0, Lemma C1)
    python3 -I experiments/referee_z23/z23_exc.py 3000         #  1 s  (100000: 37 s) Theorem E on exceptional ratios
    python3 -I experiments/referee_z23/z23_local.py 30 1       #  9 s  (300 2: 65 s) local laws on exact p-adic points
    python3 -I experiments/referee_z23/z23_local_selftest.py   #  1 s
    python3 -I experiments/referee_z23/z23_g.py 5000 0         # 11 s  coverage recount, writes passers_5000.txt
    python3 -I experiments/referee_z23/z23_cmp.py 300          # 12 s  per-ratio comparison with famlib (after z23_g)
    python3 -I experiments/referee_z23/z23_excG.py 20000       #  7 s  (100000: 51 s) Theorem G on trivial points
    python3 -I experiments/referee_z23/z23_fam.py 100000 1000  #  3 s  E1, E2, E3, G1
    python3 -I experiments/referee_z23/z23_937.py              #  2 s ; z23_937g.py 3 s ; z23_classcrit.py 3 s
    python3 -I experiments/referee_z23/z23_classes.py          #  1 s  partner classes (after z23_g)
    python3 -I experiments/referee_z23/z23_g1000.py 1000       # 29 s  E, E or G on all H2 ratios m <= 1000
    python3 -I experiments/referee_z23/z23_Eresid.py 20 7 1000000   #  2 s  (600 8 10^6: 73 s) E vs z16_five.residual
    python3 -I experiments/referee_z23/z23_ptsG.py 300 2 1000  # 20 s  formula (3) vs PARI's rational points
    gcc -O2 -o brute4 brute4.c -lm && ./brute4 1000 300 > b4.txt && python3 -I z23_brute_check.py b4.txt   # 40 s

## 8. Later checks (06:15-06:22)

- Paths in my scripts made relative (REPO = `Z23_REPO` or `../..` when placed in `experiments/referee_z23/`);
  every script rerun after the change, each ends `# matches` (z23_sym 1 s, z23_exc 3000 1 s, z23_local 30 1 4 s,
  selftest 1 s, z23_g 5000 0 6 s, z23_cmp 300 9 s, z23_excG 20000 7 s, z23_fam 3 s, z23_937 1 s, z23_937g 1 s,
  z23_classcrit 2 s, z23_classes 1 s). Exceptional ratios with m <= 5000: 1,523 (as NOTES.md says), none covered by
  E; 864 square-type, 1,728 trivial points, all in the radical.
- `z23_Eresid.py` (Theorem E against the repository's residual code `referee_z16/z16_five.residual(five=False)` at
  larger heights; random coprime non-exceptional H2 ratios): 10^4 <= m < 10^6: 600 ratios with Cand empty on a side,
  600 with an empty residual set; 300 controls (Cand non-empty on both sides), 5 with residual tuples (24), all 24
  with both deltas in Cand (73 s). 10^4 <= m < 10^8: 300 / 300 empty; 150 controls, 3 with tuples (12), 12 of 12 in
  Cand (175 s). No failure.
- Consistency of the populations: of explore4's 937 ratios only 101 have m <= 5000 and only 3 of those are tier-A
  passers, while family_verify finds 91 passers with residual tuples; no conflict: the 937 are drawn from the
  ratios that keep a class under COMPLETE.md s7's criterion (good-prime tables included), and the 25 leftovers are
  excluded by those tables. The B1 numbers (g = 49 from 2g - 2 = 32(-2) + 10*16; 10 + 20 + 15 + 4 = 49) and the B5
  arithmetic (2.4, 0.09, 1.1, 0.35, 3*10^-4, 3.5*10^8 ratios, m about 3*10^4; ROUND7's 2*10^4 tuples) recomputed: right
  as arithmetic (B5 is a heuristic; the density of tier-A passers is taken from m <= 5000 and is not constant).
- 06:30 `z23_g1000.py` (29 s): every coprime non-degenerate H2 ratio m <= 1000: 151,846; E 103,113; E or G 130,356
  (my code, the note's numbers). Theorem F's "89 of the 548" reproduces with the reading "R = {+-1} on a side and a
  prime +-3 (8) of odd exponent in that side's mn" (98 with "R = {+-1} and 1 not in Cand").
- Lean: no Lean toolchain or Mathlib build in this container (`elan` absent, no `.lake`), so the Lean statements of
  section 1 are not type-checked; names follow `CoverDescent.lean` as read.
- `z23_ptsG.py` (formula (3) against classes of rational points found by PARI's `ellrank` on E_08, no four-form
  structure; each point checked on the curve in exact arithmetic; all classes (1, d, d) in the subgroup generated by
  the points and the 2-torsion): 40 random H2 ratios m < 300: 104 classes (24 with d != +-1), all in S' and in the
  radical. Larger run in progress.
- 06:35 `z23_ptsG.py` results: 300 ratios (m < 1000, seed 2): 680 classes (1, d, d) of rational points (80 with
  d != +-1), 680 in S' and in the radical; Theta with its second product deleted keeps only 443 in the radical
  (20 s). 3,000 ratios (m < 3000, seed 3): 6,198 classes (198 with d != +-1), all in S' and the radical (3 min 56 s;
  E_08 mostly has rank 0, PARI found 266 points). With z23_excG this is a second, independent family of tests of
  formula (3) on actual rational points; no failure.
- [nit] ROUND7 s0 last bullet: "the non-exceptional classes of m^2 + n^2 are its quadratic twists. So the weak form
  says: only the trivial twist has rational points." The twist by 2 (2C a square) also has rational points (t = 0
  at every twice-square ratio, and the exchange of any point of the trivial twist). Replacement: "So the weak form
  says: of these twists only those by 1 and by 2 have rational points, and the exchange carries the twist by 2 to
  the twist by 1 (F4 a square gives u^2 + v^2 a square when 2C is one)."
- 06:35 **What Theorem E would add in Lean** (my code on Lean's 119 ratios, `CoverDescentTable.ratios`): E covers 62
  of the 119, E or G 112. Of the 52 that Lean's class laws alone do not exclude (not in `structZero`, so they need
  point-search certificates), E covers 26 and E or G 50; among E's are (889,320) (counted apart in tier B on Magma
  until Lean) and (308,185), (493,123) (two of the four that need four classes). So E in Lean would replace the
  local certificates of 26 ratios by a uniform theorem plus factorisations; G would need note4's pairing formula in
  Lean, which is far off.

## Final

Written by an AI model (z23), not read by a person. 06:33 UTC.

**Bottom line.** Theorem E holds: I re-derived its four local laws, found no gap, and could not break it (3.3·10⁶
exact local points, 60,972 trivial points of 30,486 exceptional ratios, all four-form solutions by brute force in
two boxes, the 937, the nine open ratios, 900 random ratios to 10⁸ against the repository's residual code). E3 holds,
but its family is **four** classes mod 40 (11, 19, 21, 29), not eight. Theorem G's logic holds, conditional on
note4's formula (3); formula (3) passed two new tests on classes of actual rational points of E_08 (34,488 points
t = ±1 and 6,878 classes from PARI points; mutations fail). Every coverage number reproduces with independent code
and by rerun, but the counts are per ratio: per partner class they are 2,388 / 1,247 / 2,068 / 320. The 8 "keepers"
are inside the 25 and are already emptied by the tier-D four-class descent (the note says the local computation
does not decide them: wrong). CLASS.md's Lean laws exclude 1,825 of the 3,566 by themselves; E is complementary
(adds 794), and in Lean would replace point-search certificates for 26 of the 119 ratios. The §0 reduction and the
partner identities hold. Strongest sentence: every magic square of squares has both ratios exceptional, of
complementary types, or a ratio without a trivial point with m > 1000 (tier A) / m > 30,000 (tier D).

**Verdicts.** Theorem E: holds (tier C). E1–E3: hold (fix "eight"). Theorem G: holds given formula (3). Coverage:
holds, with the per-class and context fixes. §0: holds; (W)'s evidence must cite the tier A/D statements; "only the
trivial twist" must include the twist by 2.

**Not checked.** note4's proof of formula (2)/(3) (only tested); explore4's engine and z16_five internals (rerun
only); Theorem F's proof; Part B (Stoll, torsor, B5 beyond arithmetic); the Lean statements are not type-checked (no
Lean in this container).

Scratch: /home/claude/conductor/z23/ (z23lib.py, z23_*.py, brute3.c, brute4.c; outputs *.txt).
