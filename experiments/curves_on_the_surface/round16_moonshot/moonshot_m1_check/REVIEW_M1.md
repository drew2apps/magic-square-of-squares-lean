# REVIEW_M1: hostile review of `moonshot_m1_local/MOONSHOT_M1.md` (Theorem M1-H and its lemmas)

Written by an AI model, not read by a person. Sub-agent `m1check`, round 16, 29 November 2026. Tier D (review with
own computations). Nothing was sent or published; no existing file was edited; no census count changes; no novelty or
priority is claimed. The reviewed note was written an hour earlier by another AI sub-agent and had been read by nobody.

## 0. Verdict

**Theorem M1-H was not broken.** I read the proofs line by line, rederived every displayed congruence by hand, redid
the quoted computation (LG-6) with my own PARI script, and attacked the mechanism with a local test written from
scratch (no import of `m1_lib.py`, `tuple_descent.py` or `exact_local`). Every disagreement with a lemma or with the
theorem was traced to my own code (two bugs of mine, section 5). What stands against the note: a wording defect in
M1-U2, one wrong cell in the comparison column of the table M1-C5 (at `q = 13`), two unproved one-line steps, a
five-class tail factor in the heuristic model M1-D that is about four times too large, a count in M1-A that is
not per distinct case, and some cosmetic points.

**What this means for the lane.** For tuples (four or five classes) the kill is conditional: "LG-all" is false if
Hypothesis H holds for the six polynomials of any one degenerate base. Unconditional are only: U1 (no fixed finite
set of primes empties the tuple sets), the Jacobi-symbol form of U2 (no parity obstruction on the family), and the
single-class statement M1-A (computed in the note; here only its first example was checked).

Status words: **holds** = I found no gap and my tests agree; **holds with fixes**; **gap**; **wrong**. "Tested on N"
counts distinct cases. "Proved" in this file means: an argument written out here, read by nobody.

| statement | verdict | basis |
|---|---|---|
| M1-1 (`T5 → T4 → S`) | holds | algebra re-read against Lemma 1 of `COMPLETE.md`; not tested numerically |
| M1-X (genus 1, 17, 129, 769; bounds 29, 1340, 67,583, 2,370,560) | holds, given Weil's bound | proof re-read; genus rederived by adjunction; bounds recomputed in exact integers (`ck_octic.txt` part 1) |
| M1-N (lifting, five forms, every prime) | holds | proof re-read; tested on 39,985 (ratio, prime) cases, 12 tuples, 9 bases: all soluble (`ck_pseudo.txt`, `ck_pseudo_more.txt` (i)) |
| M1-B (bad primes `≡ 1 mod 8`) | holds, given M1-X; the LG-6 input is re-verified here | four rows of constants rederived; LG-6 redone exactly in `ℚ(ζ12)` (`ck_octic.txt` part 2); tested at every prime `q ≡ 1 (mod 8)`, `17 ≤ q < 3000`, 8 kinds: 4,188 cases, 0 failures (part 4); 84 cases at four primes from `2.4·10⁶` to `10¹⁵` (part 5) |
| **M1-H** (i), (ii), (iii) | **holds as stated**: (i) proved; (ii) proved given Weil's bound (three curves) and the LG-6 computation; (iii) given Hypothesis H | no gap found (section 2); mechanism tested on 2,599 pseudo-instances (9 bases) and on 108 true prime values of the `f_i` (sections 4.1, 4.2) |
| M1-C5 (closed forms at bad primes) | holds with fixes (CK-2) | 2 × 3,309 cases at `q ≤ 3000` on pseudo-instances and 9,728 at `11 ≤ q ≤ 199`, valuations 1 to 3: only exception `q = 13 ‖ S`, four-class column |
| M1-U1 (no finite set of primes) | holds | follows from M1-N |
| M1-U2 (no reciprocity obstruction) | holds with fixes (CK-3): as printed it is conditional; the unconditional form is a statement about Jacobi symbols | section 2.6 |
| M1-U3 | holds (in fact stronger: "for no `k ≥ 1`") | |
| M1-Z (density 0 for a fixed tuple) | holds, given the row at 2 of Theorem C (as it says) | local steps tested: 4,140 soluble unit tuples at `q = 5, 13, 17, 29`, 0 against; at 2: 1,259 ratios, 2,520 soluble tuples, class of the product always 2 (`ck_seven.txt` part 3) |
| M1-7 | holds | exhaustive modulo 7 and modulo 49 (`ck_seven.txt` part 1) |
| M1-E′ | holds, all four positions | direct proof for `q | m − n` in section 2.8; tested on 1,023 ratios at 7 primes `≡ ±3 (mod 8)`: 0 soluble tuples with an entry divisible by `q` |
| M1-P | holds (a corollary of M1-7 in one line) | 1,057 ratios `m ≤ 200` in the case; none has `7 | mn(m² − n²)` |
| M1-S1, exact stage only | reproduced | the survivor fails at 1949 and 125221 and at no other prime below 70,000 (`ck_survivor.txt`) |
| M1-D, inputs only | tables reproduced to all printed digits; four-class tail factor confirmed (0.64 against 0.60); five-class tail factor about four times too large (CK-4) | `ck_density.txt`, `ck_tail.txt` |

Not reviewed: M1-A (ten ratios, single class; only its first example was checked, CK-8), M1-R (7.6 million
ratios), the sieve run of M1-S1, M1-Q, the heuristic exponents of section 6, section 9 (prior art). See section 6.

## 1. Findings

- **CK-1 (main result of the review; tested and re-derived, no gap found).** Theorem M1-H holds as stated. Its three
  external inputs are: Weil's bound (a theorem; applied to curves whose smoothness, irreducibility and genus I
  re-derived, section 2.1 and 2.4); the exact computation LG-6 in `ℚ(ζ12)` (redone here independently: same result);
  Hypothesis H (open; used only in (iii)). The lane's conclusion "LG-all for tuples is false if Hypothesis H holds for
  these six polynomials" stands.
- **CK-2 (M1-C5: holds with fixes).** (a) The table is headed "at an odd bad prime `q ≥ 11`", and its comparison
  column says for four classes at `q | S`: "`(14/q) = 1`". At `q = 13` with `13 ‖ S` this cell is wrong: `(14/13) = 1`
  but both four-class tuples fail (8 of 8 cases here; it is the exception that LG-C itself lists, and Proposition A).
  Fix: copy the exception, or head the table `q ≥ 17`. No other cell disagrees in 9,728 + 6,618 cases. (b) Status:
  sufficiency is proved there only for `q ≥ 1361`; in fact the bound 1361 is needed only at the octic primes
  (six forms). At `q | mn(m² − n²)` the two components of `γ4` join the existing four groups (no new root), so
  Lemma M1-X with `r = 4` gives `q ≥ 29`; at `q | S` the proof uses no point count at all. So: sufficiency proved for
  `q ≥ 29` (kinds `m, n, m ± n`), every `q ≡ 1 (mod 8)` (kind `S`, odd valuation), `q ≥ 1361` (octic). (c) The table is
  the case `τ5^±` of a law for arbitrary tuples, which I derived to have a two-sided test on other base ratios
  (**CK-C**, section 3): tested on 7,244 cases (four and five classes) for the tuples of `(12, 5)` and `(7, 1)` and on
  3,581 for six more bases, 0 disagreements.
- **CK-3 (M1-U2 and the summary line of M1-U: holds with fixes).** As printed, U2 says the symbol conditions hold
  "whenever the cofactors are prime". Without Hypothesis H there may be no such `k`, so as an *unconditional*
  statement this is empty, and the status "proved (U1, U2)" in the table oversells it. The correct unconditional
  form is in section 2.6: for **every** `k ≥ 1` (prime or not) and every integer `a` supported on the primes `≤ P`,
  the Jacobi symbol `(a / f_i(k))` is `+1`; so the number of prime factors `q` of `f_i(k)` (with multiplicity) with
  `χ_q(a) = −1` is even, and no parity (reciprocity) argument can force a failing bad prime on this family. Also: the table line "no congruence on `(m, n)` … can prove LG-all" must be read as "no congruence of
  fixed modulus" (that is U1); conditions at bad primes that vary with the ratio are congruences too, and they are
  exactly what M1-C5 describes. U3 can be sharpened: LG-all for (b) or (c) implies that the six polynomials are
  simultaneously prime for **no** `k ≥ 1` (not only finitely many), for every degenerate base and every admissible `P`.
- **CK-4 (M1-D, the factor for good primes above 1153: fix for five classes; heuristic section, does not touch
  M1-H).** The note takes "0.60" (four classes) and "`1.0·10⁻⁵`" (five classes) for the good primes in
  `(1153, 40000)`, from a sample of every 8th prime with 16 residues, with "last failure" at 1181 (four) and 7393
  (five). Here: every good residue at every prime of `(1153, 3000]` (491,592 residues, `ck_density.txt` part 3) and a
  sample of 300 residues at each of the 914 primes `≡ 1 (mod 4)` of `(3000, 20000]` (`ck_tail.txt`):

  | range | four classes: failing residues, factor | five classes: failing residues, factor |
  |---|---|---|
  | `(1153, 3000]`, exact | 692; 0.640; largest prime with a failure 2861 | 17,566; `3.54·10⁻⁵` |
  | `(3000, 5000]`, sample | 1 (at 3089); 0.997 | 626; 0.118 |
  | `(5000, 10000]`, sample | 0; 1.000 | 163; 0.579 |
  | `(10000, 20000]`, sample | 0; 1.000 | 10; 0.967; largest prime with a failure seen 15761 |
  | product to 20000 | **0.64** | **`2.3·10⁻⁶`** |

  So the four-class factor 0.60 is confirmed (0.64), although "last failure at 1181" is not a fact (exact failures
  up to 2861, one sampled at 3089; the sieve's own survivor fails at 1949). The five-class factor is about four
  times smaller than the note's `1.0·10⁻⁵`, and failures go on at least to 15761, not 7393. Effect: M1-D2's
  "`≈ 5·10⁻³⁹·H²`, one at `H ≈ 10¹⁹`" becomes about `1.2·10⁻³⁹·H²`, one at `H ≈ 3·10¹⁹`: the conclusion (no search for
  five classes) is unchanged. The inputs below 1153 are right to all printed digits (section 4.4).
- **CK-5 (two unproved one-line steps; both true).** (a) M1-H (ii) uses "the entries of `τ0` divide `2Φ`" without
  proof. Proof: if an odd prime `ℓ | d_j` and `ℓ ∤ N_j`, then at a prime `λ | ℓ` of `ℤ[i]` the valuation of
  `d_jγ_j` is 1, odd, so it is not a square. (b) After M1-E′ the note bounds `T4` by a group of order `2^{4+2k}`; this
  needs that an odd prime dividing `d0` or `d8` divides `mn`, and one dividing `dL` or `dU` divides `m² − n²`. Proof:
  `q | d_j` forces both components of `γ_j` (or `γ_j` itself, `q` inert) to vanish modulo `q`; for `γ0`: `q | mv` and
  `q | nu`; for `γL`: `q | (m + n)(u − v)` and `q | (m − n)(u + v)`; with `(u, v)` primitive this gives `q | mn`, resp.
  `q | m² − n²`.
- **CK-6 (cosmetic).** "least prime 9613" for the genus-49 curve: 9613 is `≡ 1 (mod 4)`; the least prime
  `≡ 3 (mod 4)` above the bound 9602 is 9619. Harmless (the bound is what is used). `B_4 = 29` is the least prime
  above the bound 26. In M1-S1 the remark "for five classes it fails also at 29, 53" omits the prime 5
  (`v_5(S) = 2`; `ck_survivor.txt`) and 43 good primes below 70,000.
- **CK-7 (a trap, for whoever implements the local test; the note is right here).** The point `(u, v)` is a
  primitive *vector* of `ℤ_p²`, not a point of `ℙ¹`: replacing it by `(λu, λv)` multiplies all five `γ_j` by `λ`, which
  changes the answer when `λ` is a unit that is not a square in `ℚ_p ⊗ ℚ(i)` (a non-residue for `p ≡ 1 (mod 4)`; 3 or
  5 at `p = 2`). Lemma M1-X handles this correctly (its curve lives in the `w`-coordinates and returns an affine
  `(u, v)`); my first test normalised `v = 1` and disagreed with the closed forms in 8 of 84 cases until corrected.
  At `p ≡ 3 (mod 4)` the scaling does not matter.
- **CK-8 (M1-A, counts per distinct case; M1-A was not reviewed beyond this).** Two of the "ten ratios" of
  `m1_single_class.txt` are one case under the symmetry `(m, n) ↦ (m + n, m − n)` of `COMPLETE.md` §4:
  `(393, 287) = (340 + 53, 340 − 53)`; they have the same class 238 and the same odd bad primes. So nine distinct
  cases up to that symmetry (and the repository's count 997 presumably contains such pairs as well; not
  recounted). For the first example, `(291, 224)`, `d = 1442`, the 12 printed points do have class 1442 by my own
  test, and none of the 1,024 tuples of the M1-E′ group is locally soluble at all bad primes below `10⁶`
  (`ck_single.txt`): `S ≠ ∅` and `T4 = ∅` there, as the note says.

## 2. The proofs, line by line

Notation as in the note: `a_s = (1 + sι)(u + sιv)`, `χ` the Legendre symbol at `q`, `c2 = (2/q) = χ(ι)` for
`q ≡ 1 (mod 4)` (because `ι` is a square iff `q ≡ 1 (mod 8)`), and `χ(2ι) = 1` always (`2ι = (1 + ι)²`).

### 2.1 M1-X

Steps asserted without proof or quoted: (1) Weil's bound (quoted; a theorem). (2) "smooth complete intersection of
dimension 1, hence connected, hence geometrically irreducible" (standard: a complete intersection of positive
dimension is connected; the Jacobian argument is valid over `𝔽̄_q` because `q` is odd). (3) the Riemann–Hurwitz
count (tame, `q` odd). I checked the Jacobian minors in both cases (no `w_k = 0`; one `w_{k₀} = 0` with `k₀ ≥ 3`, and
the case `k₀ ∈ {1, 2}`, which the proof covers by the first minor). Second derivation of the genus: `X` is a complete
intersection of `r − 2` quadrics in `ℙ^{r−1}`, of degree `2^{r−2}`, with canonical class `𝒪(r − 4)`, so
`2g − 2 = 2^{r−2}(r − 4)`: the same 1, 17, 129, 769. The number of points to discard, `r·2^{r−2}`, is right (over
each root `2^{r−2}` points). The bounds were recomputed with the exact inequality `(q + 1 − r2^{r−2})² > 4g²q`: 26,
1340, 67,583, 2,370,560. The point of the lemma that matters most (CK-7): an `𝔽_q`-point `(w_k)` of `X` gives
`(u, v) ∈ 𝔽_q²` with `c_kℓ_k(u, v) = w_k²` exactly, because `ℓ_1, ℓ_2` are independent; rescaling `w` by `λ` rescales
`(u, v)` by `λ²`. Correct.
Genus 49 (quoted there from `G1_FULL_SYSTEM.md`): `s_j² = F_j(u, v)`, five quadrics in `ℙ⁶`; smooth when the ten
roots are distinct (same Jacobian argument; at a simple root of `F_j` its gradient is not zero); degree 32, canonical
class `𝒪(3)`, `2g − 2 = 96`, `g = 49`; `p + 1 > 98√p` for `p ≥ 9602`. At `p ≡ 3 (mod 4)` a norm form with unit
discriminant has no zero on primitive vectors, so every `𝔽_p`-point has all `s_j ≠ 0`. Holds.

### 2.2 M1-N

Asserted: the classes exist (an element of `ℚ(i)` of square norm is a rational times a square). I recomputed the
tuples of `(4, 3)` at `(1, ±1)`, `(12, 5)` at `(1, 1)`, `(7, 1)` at `(0, 1)` by a square-root search of my own
(`ck_selftest.txt`): `(2,1,1,7;2)`, `(2,1,14,2;1)`, `(2,1,7,17;2)`, `(7,1,1,2;1)`, as printed. **The entry `d4` is
right**: `γ4(4, 3; 1, 1) = −6 + 8i = 2(1 + 2i)²`, `γ4(4, 3; −1, 1) = −8 − 6i = ((1 − i)(2 − i))²`.
The fifth form: `γ4 = (1 + i)(m + in)(u + iv)` is linear in `(m, n)`, so the identity for `ρ_j` holds for `j = 4` as
for the others. The worry "does the degenerate point stay away from the roots `u/v = ±i` of `F4`?" is answered inside
the lemma: the point is fixed, `N_4 = 4S0` or `2S0 ≠ 0`, and the modulus `p^{v_p(Φ)+1}` contains `p^{v_p(N_4)+1}`; at a
prime `p ≡ 1 (mod 4)` dividing `S0` the point *is* `p`-adically close to a root of one component of `γ4`, and the
exponent pays for exactly that. At 2: `1 + 8ℤ_2[i] ⊂ 1 + π⁵ℤ_2[i]` consists of squares (Hensel for `x² − a` at
`x = 1`: `v_π(1 − a) ≥ 5 > 2v_π(2) = 4`). Holds.
Test: all primes `≤ 43` and the primes of `D0Φ` below 3000 (61, 457 for two of the bases), 2,000 ratio-tuples of
three bases: 30,800 cases, and 599 ratios of six more bases: 9,185 cases; all soluble, including `p = 2` for the
twice-square type and both families (`n` fixed; `n` moving).

### 2.3 M1-B

I rederived the four rows of the table of constants and the constants inside each group. Results (mine):

    q | n:    γ0^± ≡ m·v;  γ8^± ≡ ∓ιm·u;  γL^s ≡ γU^s ≡ γ4^s ≡ m·a_s.
    q | m:    γ0^± ≡ ±ιn·u;  γ8^± ≡ n·v;  γL^s ≡ n·a_{−s};  γU^s ≡ −n·a_{−s};  γ4^s ≡ sιn·a_s.
    q | m−n:  γ0^s ≡ sιn/(1 − sι)·a_{−s};  γ8^s ≡ −sιn/(1 + sι)·a_s;  γ4^s ≡ n(1 + sι)·a_s;  γL^± ≡ 2n(u − v);  γU^s ≡ 2sιn(u + v).
    q | m+n:  γ0^s ≡ sιn/(1 + sι)·a_s;  γ8^s ≡ sιn/(1 − sι)·a_{−s};  γ4^s ≡ −n(1 − sι)·a_s;  γL^s ≡ −2sιn(u + v);  γU^± ≡ −2n(u − v).

They agree with the note. In each row there are four forms with four distinct roots, and the constants inside a
group differ by `−1, ι, −2, −2/(sι)`, all squares when `q ≡ 1 (mod 8)`. So **five forms need no more than `r = 4`
here** (bound 29, not 1361).
*`q | S`, odd valuation.* Rederived: with `m ≡ ιn`, `u = ιv + qw`: nine unit components `≡ c·nv·(1 ± ι)` with
`c ∈ {ι, 1, −2, 2ι, −2ι, −4}` and the tenth `γ4^- = (m − ιn)(1 − ι)qw` of even valuation `e + 1` with free unit `w`.
Correct; no point count is used, so this case holds for every `q ≡ 1 (mod 8)`.
*`q | Q1Q2`.* Quoted: LG-6. Redone here (`ck_octic.py` part 2, PARI `nfroots` over `ℚ(ζ12)`; I did not read or run
`lg_octic.py`): the octic has 8 roots in `L`; at each root exactly four proportional pairs among the eight
components, of types `{0,L}, {0,U}, {8,L}, {8,U}`; at the roots of `Q1`: `λ ∈ L^{*2}` for `{0,L}, {8,U}` and
`2λ ∈ L^{*2}` for `{0,U}, {8,L}`; at the roots of `Q2` the other way round; the two components of `γ4` are
proportional to none of the eight and not to each other. This is the statement quoted by the note. Modulo `q`
(part 3; all 99 primes `q ≡ 1 (mod 12)` below 3000, 792 roots): six distinct roots at every root; the Legendre
symbols of the four `λ` are `(1, 1, 1, 1)` for `q ≡ 1 (mod 24)` (368 roots) and two `+1`, two `−1` for
`q ≡ 13 (mod 24)` (424 roots), as the exact statement predicts. So for `q ≡ 1 (mod 8)` the six forms have constants
of trivial character and M1-X (`r = 6`) applies for `q ≥ 1361`.
Exhaustive test in `q` (part 4): every prime `q ≡ 1 (mod 8)` from 17 to 2999 (101 primes), kinds `m, n, m − n, m + n`,
`S` (valuation 1), `S` (valuation 2), `Q1`, `Q2` (46 primes), three ratios each, the tuple `(1,1,1,1,1)` (which
represents every tuple of squares): 4,188 (prime, ratio, four/five) cases, **no failure, also below the proved
bounds** (and none for five classes at `v_q(S) = 2`, which the lemma does not claim). Large primes (part 5): 84 of 84.

### 2.4 M1-H

(i) Checked: `N/c_i` is divisible by `8∏_{p ≤ P} p` because `c_i | D0` and `N = 8ΦD0∏p`; integrality; `f_i(0) = 1`;
irreducibility (`f_1, f_2, f_3` linear and primitive; `f_4` without real root and primitive; `Q1(x, 1)`, `Q2(x, 1)`
irreducible, a linear substitution, constant term 1). Positive leading coefficients. No fixed prime divisor because
the product is 1 at `k = 0`. Tested for 6 (base, point) pairs, `k ≤ 50`, `P = 43` (`ck_family.txt`).
(ii) Every step, with what it uses:
1. coprime: a prime of `n0` divides `N`. Off the locus: `f_4 > P` is prime to `2S0` and `v_{f_4}(S) = 1`. Fine.
   Implicit and true: `f_i(k) > 1` for `k ≥ 1`, and a prime `≡ 1` modulo every prime `≤ P` exceeds `P`.
2. `p ≤ P`: M1-N with `v_p(N) ≥ v_p(Φ) + 1` (and `+ 4` at 2). Fine.
3. good `p > P`: "entries of `τ0` divide `2Φ`" (CK-5a); ten distinct roots modulo `p`: I recomputed the five
   discriminants and the ten resultants (`ck_octic.txt` part 1): every factor is one of `m, n, m ± n, S, Q1, Q2` up to
   constants `2^k`. `p ≡ 1 (mod 4)`: M1-X, `r = 10`. `p ≡ 3 (mod 4)`: a unit of `ℤ_p[i]` is a square iff its norm is
   a square modulo `p`, rational units are squares, the genus-49 curve. Fine; this needs `P ≥ 2,370,560 > 9602`.
4. bad `p > P`: these are exactly `f_1, …, f_6` (the six factors are pairwise coprime away from 2, so the six primes
   are distinct and each divides one factor to the first power); `(ℓ/f_i) = (f_i/ℓ) = 1` for odd `ℓ ≤ P` since
   `f_i ≡ 1 (mod 4)` and `f_i ≡ 1 (mod ℓ)`; `(2/f_i) = 1`; M1-B. Fine.
(iii) Hypothesis H as stated is the standard one; the six polynomials satisfy its hypotheses by (i).
**Where "five forms" is claimed to follow from "four forms"**, and what I found: M1-N (linearity of `γ4`: fine);
M1-B kinds `m, n, m ± n` (`γ4^±` join the groups of `a_±`: fine), kind `S` (new: the point is forced, section 3;
fine), octic (two new roots, `r = 6`: fine); good primes (`r = 10`, genus 49: fine). I found no place where the
fifth form is passed over.
**The definition.** "Locally soluble" in the note is: one primitive `(u, v) ∈ ℤ_p²` at which all five `d_jγ_j` are
non-zero squares in both components (or in the field `ℚ_p(i)`), the same point for the five forms. This is what the
proofs produce and what `tuple_descent.py`'s docstring describes. Allowing a zero component would not change the
set (near a root of one component the other nine classes are constant and the vanishing form takes every class).

### 2.5 M1-C5

Necessity at `q | n` and at `q | S` rederived (they are the cases `τ5^±` of CK-C). Sufficiency: see CK-2 (b). The
remark on 5 ("`v_5(S) = 3, 5` never") is a case of the proved necessity: for odd `v_q(S)` the forced point needs
`χ(ι) = 1`, i.e. `q ≡ 1 (mod 8)`, for **every** `q ≡ 1 (mod 4)` not dividing the entries, 5 and 13 included.

### 2.6 M1-U

U1: for a finite set `Σ` take `M_Σ = ∏_{p ∈ Σ} p^{v_p(Φ)+1}` (with `+3` at 2); M1-N. The ratios in the class that are
coprime and off the locus have positive density. Holds; it is unconditional.
U2, corrected form (proved here, elementary): let `k ≥ 1` be arbitrary and `a` an integer all of whose prime factors
are `≤ P`. Then `f_i(k) ≡ 1 (mod 8)` and `f_i(k) ≡ 1 (mod ℓ)` for every odd `ℓ ≤ P`, so the Jacobi symbols
`(−1/f_i(k)), (2/f_i(k)), (ℓ/f_i(k))` are all `+1`, hence `(a/f_i(k)) = 1`. Every bad-prime condition of M1-C5 / CK-C
is of the form "`q ≡ 3 (mod 4)`, or `χ_q(a) = 1` for certain `a` supported on `2` and the entries of `τ0`". So for
each such `a` the product of `χ_q(a)` over the prime factors `q` of `f_i(k)`, with multiplicity, is `+1`: the
reciprocity law forces no prime factor with `χ_q(a) = −1`. This is the exact sense in which "no product of symbols
obstructs" on the family, and it holds for every `k`. It does not by itself produce a ratio at which all bad
primes pass; that is what Hypothesis H is for.
U3: holds. From M1-H (ii): each single `k ≥ 1` with six prime values gives an off-locus ratio with `T5 ≠ ∅`.

### 2.7 M1-Z

Both local necessary conditions are correct (they are rows of CK-C for four classes) and need only that one of
`a_±` is a unit at a primitive point. The density statement is the standard one for integers free of a set of
primes of positive density. The last case (`d0d8` and `dLdU` both squares) rests on the row at 2 of Theorem C, as
the status says; tested here: 1,259 coprime ratios `m ≤ 64`, all 256 classes of 4-tuples at 2: 630 ratios have a
soluble tuple, 2,520 soluble tuples, the class of `d0d8dLdU` in `ℚ_2^×/⟨−1, □⟩` is 2 in every case, and no tuple
`(a, a, b, b)` is soluble. Holds given that row. Not covered (as the note says): the union over all tuples.

### 2.8 M1-7, M1-E′, M1-P

M1-7. Modulo 7 (`ck_seven.txt` 1a): for `m/n ∈ {2, 3, 4, 5}` and all 48 non-zero vectors `(u, v) ∈ 𝔽_7²` (192 cases)
none of `F0, F8, GL, GU` is 0 and they are never all squares; the same with the fifth norm. Modulo 49 (1b): all
1,176 classes `(m, n)` modulo 49 with `7 ∤ mn(m² − n²)` and all 2,352 primitive `(u, v)` modulo 49 (2,765,952
cases): no norm divisible by 7, never four squares. Because the norms are units at every primitive vector, the
check modulo 7 is already complete for `ℤ_7`. Exact test (1c): 552 coprime ratios `m ≤ 60` with
`7 ∤ mn(m² − n²)`: no soluble tuple among the 16; 549 ratios with `7 | mn(m² − n²)`: all have one. Holds.
M1-E′. The proof for `q | m` is correct. A direct proof for `q | m − n` (so that the quoted symmetries are not
needed): `γ0^s, γ8^s` are unit multiples of `a_{−s}, a_s`, which do not both vanish, so `q ∤ d0, d8`; `γL^± ≡ 2n(u − v)`
vanish in both components iff `u ≡ v`, and then `N(γ0) = m²v² + n²u² ≡ 2n²u²` is a unit that must be a square:
`(2/q) = 1`; `γU^s ≡ 2sιn(u + v)`: `u ≡ −v` and the same norm. `q | n` and `q | m + n` are the same with the roles
exchanged. Tested (part 2): `q = 3, 5, 11, 13, 19, 29, 37`, 1,023 ratios with `q | mn(m² − n²)` (valuations 1 to 3,
all four positions), every 4-tuple over a full set of classes of `ℚ_q^×` (16 or 256): 2,218 soluble tuples, none
with an entry divisible by `q`. Controls `q = 7, 17, 23, 31, 41`: 1,302 soluble tuples with such an entry.
M1-P. Logic: the hypothesis excludes 7 from the odd primes of `mn(m² − n²)` (7 is `≡ 7 (mod 8)`), so M1-7 applies and
there is no 7-adic point of the four forms; then no tuple is locally soluble at 7 and `S(m, n)`, `T4`, `T5` are
empty. Correct, and as the note says it carries no information on tuples. The case is not vacuous: 1,057 coprime
ratios with `m ≤ 200`.

## 3. CK-C: the closed forms for an arbitrary tuple (reviewer's derivation; proved as far as stated, tested)

Let `q` be an odd prime dividing one of `m, n, m − n, m + n, S`, and `τ = (d0, d8, dL, dU, d4)` with all entries
prime to `q`. Necessity holds for every such `q`; sufficiency for `q ≥ 29` in the rows with `q ≡ 1 (mod 4)` (Lemma
M1-X, `r = 4`; no bound in the row "`S`, five classes, odd valuation") and for `q ≥ 5` in the rows with
`q ≡ 3 (mod 4)`. Below 29 the split rows are only tested (and the row "`S`, four classes" is false at `13 ‖ S`).

- `q ≡ 3 (mod 4)`, `q | mn(m² − n²)`: `τ` is locally soluble (five forms). *Proof:* only the five norms matter. For
  `q | m` they are `n²u², n²v², 2n²(u² + v²)` (three times); the conic `2(u² + v²) = w²` has `q + 1` points, at most 4
  with `uv = 0`, none with `w = 0`. For `q | m − n`: `n²(u² + v²)` (twice), `4n²(u ∓ v)²`, `4n²(u² + v²)`; the conic
  `u² + v² = w²` has at most 4 points with `u = ±v`. Symmetric for `n`, `m + n`.
- `q ≡ 1 (mod 4)`, from the rows of 2.3 (necessity: at a primitive point one of `a_±` is a unit, and the components
  that are unit multiples of it give the conditions; sufficiency: M1-X with `r = 4`, `q ≥ 29`):

  | `q` divides | four classes | five classes: in addition |
  |---|---|---|
  | `m` | `χ(dLdU) = 1` | `χ(dLd4) = c2` |
  | `n` | `χ(dLdU) = 1` | `χ(dLd4) = 1` |
  | `m − n` | `χ(d0d8) = 1` | `χ(d0d4) = c2` |
  | `m + n` | `χ(d0d8) = 1` | `χ(d0d4) = 1` |
  | `S` | `χ(d0d8) = χ(dLdU) = c2` | odd valuation: **`q ≡ 1 (mod 8)` and `χ(d_j)` the same for all five `j`**; even valuation: not treated |

  At `q | S` (four classes; `m ≡ ιn`): `γ0^± ≡ ±ιn(u ± v)`, `γ8^± ≡ ±n(u ± v)`, `γL^+ ≡ −2n(1 + ι)v`, `γU^- ≡ 2n(1 − ι)v`,
  `γL^- ≡ 2n(1 + ι)u`, `γU^+ ≡ 2n(ι − 1)u`: the pairs `{0, 8}` and `{L, U}` each have quotient `ι` up to squares.
  At `q | S`, five classes, odd valuation `e`: `γ4^-` has content `q^e`, so `u ≡ ιv` is forced; there
  `γ0^+/γ0^- ≡ ι`, so `c2 = 1`, and all nine unit components are `nv(1 ± ι)` times squares.
- For `τ5^±` of `(4, 3)` this is the table of M1-C5 (checked case by case in `ck_small.py`: the two never differ).
  The asymmetries `m` against `n` and `m − n` against `m + n` are real: for the tuple `(7, 1, 1, 2; 1)` of `(7, 1)` the
  fifth form adds `q ≡ 1 (mod 8)` at `q | m − n` and nothing at `q | m + n`.
- A consequence for the ratio (proved, elementary; not searched in the repository or the literature, no claim that
  it is new): if a prime `q ≡ 5 (mod 8)` divides
  `S` to an odd power, the five norms have no `q`-adic point (`F4 = 2S(u² + v²)` forces `u ≡ ±ιv`, and then
  `F0 ≡ −2n²v²` is a non-residue). So `T5 = ∅` for such ratios, whatever the tuple.

Tested (`ck_pseudo.txt` (ii-a)): base `(4, 3)`, both points: 2 × 1,654 (five) and 2 × 1,655 (four) cases; base
`(12, 5)`: 2 × 927 and 2 × 929; base `(7, 1)`: 2 × 882 and 2 × 884; bad primes from 47 to 3000 of 1,000 ratios; no
disagreement. Six more bases (`ck_pseudo_more.txt`: `(15, 8)`, `(21, 20)`, `(120, 119)`, `(17, 7)`, `(23, 7)`,
`(41, 1)`, 599 ratios): 1,790 five-class and 1,791 four-class cases, no disagreement. Small primes
(`ck_small.txt`): 9,728 cases, `11 ≤ q ≤ 199`, valuations 1, 2, 3: the only disagreements are the 8 cases `13 ‖ S`,
four classes (the rule for `S`, four classes, is proved for `q ≥ 29` only).

## 4. The numerical attack

The local test (`ck_lib.py`): exact recursion on discs of `ℙ¹(ℤ_p)` for each scaling class of the vector, in
`ℤ_p × ℤ_p`, `ℤ_p[i]` or `ℤ_2[i]`; it returns an integer witness. Cross-checks (`ck_selftest.txt`): against a naive
enumeration of all primitive vectors modulo `p^K` with a list of all squares of `ℤ[i]/p^K` (59,264 (ratio, tuple)
cases at `p = 2, 3, 5, 7, 11, 13, 17`: every naive witness is found by the recursion; 715 soluble tuples, of which
144 are deeper than the naive precision); every one of the 715 witnesses passes a third criterion that uses `ℚ_p`
only (`x + iy` is a square iff `N = r²` and `(x ± r)/2` is a square). What this does not establish: that the
recursion never misses a deep witness; for that the evidence is the agreement with the closed forms (both answers
occur) and with the note's density tables.

### 4.1 Pseudo-instances (`ck_pseudo.py`, `.txt`)

`N = 8ΦD0∏_{p ≤ 43} p` (34 to 45 digits), family A `(m0 + Nk : n0)`, `k = 1..200`, and family B
`(m0 + N(300 + 7k) : n0 + Nk)` (so that `n` gets bad primes too), bases `(4, 3)` (square type, points `(1, ±1)`),
`(12, 5)` (square type), `(7, 1)` (twice-square type, points `(0, 1), (1, 0)`): 2,000 (ratio, tuple) pairs, every
prime `≤ 3000`. None of the ratios is degenerate.
- (i) primes `≤ 43` and primes of `D0Φ`: 30,800 cases, all soluble with five forms. **M1-N: no exception.**
- (ii) other bad primes `≤ 3000`: closed forms, section 3: 6,926 five-class and 6,936 four-class cases, 0
  disagreements. Lemma M1-B (one-sided: `q ≡ 1 (mod 8)`, all entries squares): four classes 774 of 774 soluble
  (`q ≥ 29`); five classes 156 of 156 in the proved range `q ≥ 1361` and 618 of 618 below it.
- (iii) good primes `≤ 3000` (the proof claims nothing there): 820,764 cases; five classes fail in 10.9, 11.6, 11.0 per
  cent of the cases for the three bases, four classes in 4.1, 4.1, 4.2 per cent; no ratio passes all good primes
  `≤ 3000` (least number of failing good primes for one ratio: 31 for five classes, 7 for four). For `(4, 3)` the pass
  rates at single primes agree with the note's `f4, f5` within sampling error (400 ratios per prime). This is what the
  density model predicts for a pseudo-instance with `P = 43`: the congruence to the base ratio helps only at the
  primes dividing `N`.
- The two degenerate points of one base give identical counts everywhere (as LL-S says for `(4, 3)`).
- Six more bases, one point each, 599 ratios (`ck_pseudo_more.txt`): M1-N 9,185 of 9,185; closed forms as in section
  3; M1-B 195 of 195 (four classes), 41 of 41 in the proved range and 154 of 154 below it (five classes); no ratio
  passes all good primes `≤ 3000`.

### 4.2 True prime values of the six polynomials (`ck_family.py`, `.txt`)

A `k` with all six `f_i(k)` prime is out of reach here (a rough estimate of mine: one `k` in about `10⁸` for `P = 43`). One polynomial at a time: for 6
(base, point) pairs (bases `(4, 3)`, `(12, 5)`, `(7, 1)`, `(17, 7)`) and each `i`, the first three `k` with `f_i(k)` a
(probable) prime, 34 to 191 digits: 108 primes. At each: every entry of `τ0` is a square modulo the prime (108 of
108), and the tuple is locally soluble there with five forms: a unit witness modulo the prime for `i ≠ 4`, the
point `u = ιv + qw` of the proof for `i = 4`, certified with the third criterion (108 of 108).

### 4.3 The windows (`ck_window.py`, `.txt`): spot checks only

Just above each window, no failure: (a) the three primes `≡ 3 (mod 4)` from 9619 (9619, 9623, 9631), every good
residue (28,864 residues), five forms; (b) the three primes `≡ 1 (mod 4)` above 67,583, 300 random good residues
each, four forms; (c) the two primes `≡ 1 (mod 4)` above 2,370,560, 40 random good residues each, five forms. This
is a sanity check of the set-up (a wrong genus or a reducible cover could show here), not a test of the bounds:
the bounds are Weil's theorem. Below the windows: the largest prime `≡ 3 (mod 4)` below 3000 with a failing good
residue is 151 (four forms) and 607 (five forms) (`ck_density.txt`), as the repository's lists say.

### 4.4 The density tables and the tail (`ck_density.py`, `ck_tail.py`)

My own table of `τ^+` and `τ5^+` over all `p + 1` residues at the 187 primes `11 ≤ p ≤ 1153`: the twelve printed
values of `f4, f5` agree to the four printed decimals, and the products are `1.5515·10⁻¹⁴` and `1.1384·10⁻²⁷`, the
note's numbers to all printed digits. This is the strongest single check of the note's five-class machinery (and
of my test): two independent programs agree at every residue class of 187 primes, or the products would differ.
The tail above 1153: the table in CK-4. At primes `≡ 3 (mod 4)` no good residue fails above 151 (four forms) and
607 (five forms), up to 3000.

### 4.5 The survivor of M1-S1 (`ck_survivor.py`, `.txt`)

`(376037264, 192464677)`: the printed factorisations multiply back. Exact test at all 6,935 primes below 70,000
(this covers the four-class window 67,583): four classes fail at the good prime 1949 and at no other prime below
70,000; `τ^+` and `τ^-` never differ. Bad primes above: 125221 fails (exact; `≡ 5 mod 8`, `(7/q) = −1`), 660281
passes (exact), unit witnesses found at the five larger ones. The statement is reproduced. (Five classes: fail at
5, 29, 53 and 43 good primes.)

## 5. Errors of the reviewer during the work (so that the agreement is not over-read)

1. First version of `ck_lib.py`: projective normalisation of `(u, v)` (CK-7). It produced 8 disagreements with
   the closed forms in 84 cases on the first 12 ratios (18 lines of output, counting the table and M1-B as well);
   all disappeared after the scaling classes were added. The self-test was then extended to compare whole sets of
   soluble tuples, with the same scaling in the naive enumeration.
2. `ck_octic.py` parts 4 and 5: my ratios for "kind `S`, valuation 1" had valuation 2 (first an endless loop, then
   "0 of 3"); corrected. A brute-force square root modulo a 16-digit prime in the third criterion was replaced by
   Tonelli–Shanks.

## 6. Not checked

- Weil's bound itself and the connectedness of complete intersections are used as theorems. Hypothesis H is open.
- No `k` with all six `f_i(k)` prime was found or sought; no true instance of M1-H (ii) exists in this review. The
  good primes between 3000 and the windows were only sampled.
- Base ratios other than the nine of `ck_pseudo.py` and `ck_pseudo_more.py`. `P` was 43 in every test.
- M1-C5 / CK-C: five classes at even `v_q(S)`; entries divisible by `q`; the primes 3, 5, 7; the octic primes for
  tuples other than `τ5^±` (two-sided). 2-adic statements are tested, not proved, here.
- M1-A beyond its first example (CK-8), M1-R, the sieve of M1-S1 (only its exact stage), M1-D beyond its inputs,
  M1-Q, sections 7.2, 7.3, 8, 9 of the note; the dictionary between the four forms and the magic square (last
  clause of M1-7). Nothing in Lean. No prior-art search was made for this review; nothing here is claimed new.
- My local test is cross-checked three ways on 59,264 cases but is not proved complete; nobody has read it.
