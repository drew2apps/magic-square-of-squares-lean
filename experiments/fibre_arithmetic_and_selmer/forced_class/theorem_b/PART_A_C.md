Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (the "wall" session); source file `r27/item3/NOTE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Item 3: an infinite family of ratios closed by the forced class

AI-written (Claude), unreviewed. Nobody has checked any of this. Part A is proved below, Part B is a conjecture
backed by computation only, and Part C is proved. No claim of novelty is made (see §5).

## 0. Setting and the result in one paragraph
m > n ≥ 1 coprime, b = m² + n², E′ = the repository's E_a: y² = (x − e1)(x − e2)(x − e3) with e1 = −2b m²n²,
e2 = −2b m⁴, e3 = −2b n⁴. Kummer classes are written (x − e1, x − e2, x − e3) mod squares, c = (1, 2b, 2b) is the
forced class (item 1).

**Family F.** m, n both odd, and every prime p dividing N = b/2 satisfies p ≡ 1 (mod 8), and N is not a square.
Write x, y for (m + n)/2 and (m − n)/2 in the order that makes x odd and y even (then 4 | y, because N ≡ 1 mod 8).

- **Part A (proved, §2).** On F, s0 = (N, 1, N) lies in Sel²(E′).
- **Part B (conjectured, §3).** On F, ⟨c, s0⟩ = −1 exactly when y ≡ 4 (mod 8). Equivalently, ⟨c, s0⟩ is the
  product over p^e ∥ N of the rational quartic symbol (2/p)₄^e (Gauss: for a prime p = x² + y² ≡ 1 mod 8 with y
  even, 2 is a fourth power mod p exactly when 8 | y). The two forms agreed on all 400 random ratios of §3.
- **Part C (proved, §4).** F contains infinitely many ratios with y ≡ 4 (mod 8), with no prime-value hypothesis: for
  x + iy = (1 + 4i)^k, k odd (N = 17^k).

So, if Part B holds, the forced class alone closes infinitely many ratios (the members of F with y ≡ 4 mod 8): c is
not the class of a rational point, so D(Q) = ∅. Part B is the missing piece; §3 says what a proof needs.

## 1. How it was found (explore.py, mine.py, bword.py)
explore.py lists, for every edge-norm ratio with m ≤ 220 (2b not a square; ratios 127:121 to 127:126 were skipped
after a restart, and the repository's DFull failed on 48, marked FAILED), every "polynomial" class (both
components products of −1, 2, m, n, m − n, m + n and the odd part of b) that is in Sel² and pairs to −1 with c.
No single word was forced on a whole congruence class mod 8 (mine.py); mod 16 one class, (m, n) ≡ (7, 1),
had s0 at −1 on all 41 of its ratios (there the even half of (m ± n)/2 is always 4 mod 8, so this is Part B's rule;
it is not expected to survive ratios where some p ≡ 5 mod 8 divides N, which this range happened not to contain). The word (b_odd, 1), i.e. s0, was in
Sel² for about 93% of odd–odd ratios and paired to −1 for about half. Its failures were exactly the ratios where some
p ≡ 5 (mod 8) divides N (to an even power, by the law); with those removed, the pairing was a function of
(x mod 8, y mod 16): −1 exactly for y ≡ 4 (mod 8) (1,076 of 1,076 ratios of F with m ≤ 220; bword.py and the table in
mine_m220.out).

## 2. Proof of Part A
Put X for the parameter of item 1: x = 2b m²n² X, so x − e1 = 4N m²n²(X + 1), x − e2 = 4N m²(n²X + m²),
x − e3 = 4N n²(m²X + n²). The 2-covering of s0 = (N, 1, N) is
  X + 1 = t²,   N(n²X + m²) = □,   m²X + n² = □,
that is, with X = t² − 1 and a = m² − n² = 4xy:
  D0:  w1² = m²t² − 4xy = m²(t² − 1) + n²,   w2² = N(n²t² + 4xy) = N(n²(t² − 1) + m²).
s0 ∈ Sel² iff D0 has a point over every completion. (The usual reduction: at a place v the Kummer class s lies in the
local image iff the covering of s has a Q_v-point.)

- **t = 1** gives (w1, w2) = (n, m√N). So D0(Q_v) ≠ ∅ wherever N is a square in Q_v: at ∞ (N > 0), at 2 (N ≡ 1
  mod 8), and at every odd p ∤ N with (N/p) = 1.
- **Good primes.** For p ∤ 2mnxyN the curve has good reduction and s0 is unramified there, so there is nothing to check.
- **p | x or p | y (p odd).** N ≡ y² or x² (mod p), a nonzero square, so t = 1 works.
- **p | m, p odd.** N = (m² + n²)/2 ≡ n²/2, so (N/p) = (2/p); if that is 1, t = 1 works. If (2/p) = −1, take
  t ∈ Z_p with t² − 1 a non-residue (for p = 3, t = 0; for p ≥ 5 there are (p − 1)/2 such residues t).
  Then w1² ≡ n² (mod p), a unit square, and w2² ≡ N n²(t² − 1) (mod p), a non-residue times a non-residue.
  Both lift by Hensel.
- **p | n, p odd, (2/p) = −1.** Take v_p(t) = −v_p(n), with t = τ/n and τ a unit, so n²t² = τ². Then
  w2² = N(τ² + m² − n²) ≡ N(τ² + m²) (mod p); choose τ with τ² + m² a non-residue (one exists), so w2² is a
  unit square. And w1² = m²t² − 4xy has leading term m²t², a square. Both lift.
- **p | N** (so p ≡ 1 mod 8; any exponent). Put t² = 2 + δ, δ = 2Nμ/m², μ = 2Nr² − 1 with r ∈ Z_p. Then exactly
  w1² = 2N + m²δ = 4N²r², and w2² = N(2N + n²δ) = N²(8xy + 4Nn²r²)/m². Mod p, 8xy = 2(m² − n²) ≡ 4m², because
  n² ≡ −m² (mod p). So w2² is a unit square times N², and t² ≡ 2 (mod p) is a square because (2/p) = 1. All three
  lift by Hensel.

That covers every place, so s0 ∈ Sel²(E′). The hypothesis p ≡ 1 (mod 8) is used only at p | N, and only through
(2/p) = 1. That is consistent with the controls: with some p ≡ 5 (mod 8) dividing N to an even power, s0 was in Sel²
for only 39 of 100 random ratios.

## 3. Part B: the evidence and what a proof needs
**Evidence.**
- (i) m ≤ 220: 1,076 of 1,076 ratios of F follow the rule, with the repository's pairing.
- (ii) family_test.py: 400 random ratios of F with m ≤ 20000 (seed 20261206; largest m 18433; dim Sel² from 4 to 10;
  204 with y ≡ 4 mod 8). s0 ∈ Sel² for all 400. ⟨c, s0⟩ was computed by the repository's DFull with two seeds and by
  item 2's cassels_own.py with two seeds; all four values equal the prediction on all 400.
- (iii) Controls (odd–odd, law holds, some p ≡ 5 mod 8 to an even power): s0 ∈ Sel² for 39 of 100; pairing +1 for
  19 and −1 for 20. No rule is claimed there.
- (iv) family17.py: N = 17^k, k odd: −1 for every k tested (family17.out).

**What a proof needs.** Cassels' formula needs, for ⟨c, s0⟩, rational points on the two conics of c's covering that are
paired with s0's nontrivial components, Q_r and Q_s in item 2's notation:
- Q_r has the polynomial point (z0, z1) = (m, n), with tangent form m³z0 − n³z1 − ab.
- Q_s (2b z0² − n² z2² = 2ab) has a rational point iff xy is a norm from Q(√N). Its points are not polynomial in
  x, y.

From the other side, s0's covering has polynomial points on two of its conics:
- Q_m′ (N u² − N us² = γ): (u, us) = (2mn, 2n²).
- Q_r′ (um² − N us² = γ − α): (um, us) = (4mN, 4N).

But the third conic, Q_s′, again needs xy to be a norm from Q(√N). Replacing c by c·τ (τ the Kummer image of a
2-torsion point, which leaves the pairing unchanged) moves the difficulty from one conic to another; it does not
remove it (checked for all three τ). So a proof needs the local terms at the primes of the non-polynomial point
evaluated without knowing the point. The repository's DES-32 (Theorem P, a mod-16 law for a prime case) is the
closest model; Gauss's criterion is what should come out at p | N.

## 4. Proof of Part C (infinitely many members with y ≡ 4 mod 8)
Let π = 1 + 4i and k ≥ 1 odd, and write π^k = X + iY.
- (1 + 4i)^k = Σ C(k, j)(4i)^j ≡ 1 + 4ik (mod 16), because (4i)² = −16. So X ≡ 1 (mod 16) and Y ≡ 4k (mod 16);
  since k is odd, Y ≡ 4 (mod 8).
- X and Y are coprime. A rational prime dividing both would divide π^k in Z[i]. The only candidate is 17, and then
  π̄ | π^k, which is impossible because π and π̄ are not associates.
- N = X² + Y² = 17^k: every prime is ≡ 1 (mod 8), and N is not a square because k is odd. Also |X| ≠ |Y|, since
  otherwise N would be even.
- Put x = |X|, y = |Y|, m = x + y, n = |x − y|. Then m > n ≥ 1, m and n are odd and coprime (any common divisor
  divides 2x and 2y), b = 2N, and the even one of (m ± n)/2 is y ≡ 4 (mod 8).
- Distinct k give distinct N, hence distinct ratios.

k = 1, 3, 5, 7 give 5:3, 99:5, 1525:717, 22955:17139. Any product of primes ≡ 1 (mod 8) with y ≡ 4 (mod 8) works
the same way; the condition "every prime of N is 1 mod 8" is a condition on the factorisation of N, not a
prime-value hypothesis, and it holds infinitely often as shown.

## 5. Prior art (searched in the repository only: docs/NOVELTY.md and PRIOR_ART.md by grep; arXiv not searched)
- No row about this class on E_a (= E′) or about the quartic law on E_a was found.
- DES-32 (run 16, X8): a mod-16 law for the Cassels–Tate pairing in a prime case on another curve of the problem,
  quoting the quartic supplementary law.
- The same NOVELTY row cites quartic-symbol pairings for twists of fixed curves: Wang 2016, Zhang arXiv:2303.05059,
  Fisher arXiv:2208.14977. None of these was opened or compared.
- DES-12: closed forms on E_08 and E_LU. K71-CT: Kepler71 excluded G1 ratios by pairing a covering class (1, s, s).
- Gauss's criterion for 2 as a quartic residue is classical.

Whether Part B, or the family, is known was not determined. No "new" or "first" claim is made.

## 6. A correction to the round 26 notes
Round 26 said that closure "never" happens at the minimum Selmer dimension 4; that was in the family m² + n² prime
(opposite parity). For odd–odd ratios it does happen: 5:3 and 99:5 have dim Sel² = 4 and ⟨c, s0⟩ = −1 (both programs).

## Files (commands and times in the top-level README)
- explore.py → poly220.tsv, poly128_220.tsv: polynomial classes, m ≤ 220.
- mine.py → mine_m220.out: per congruence class.
- bword.py: the s0 table.
- family_test.py → ft_20000.txt: 400 family ratios and 100 controls.
- family17.py → family17.out: N = 17^k.
