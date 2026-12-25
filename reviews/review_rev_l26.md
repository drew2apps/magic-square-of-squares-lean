> Integrator's note (INT095, agent PACK3, 24 December 2026; written with Claude, an AI model): the report of the separate hostile AI review REV_L26 (not peer review), copied from `<workspace>/rev_l26/rev_l26.md` (sha256 959cea055c9c2fdbb3979c09a708e887edd708f4e6894379ec535a856cfc4b9f), unedited except that machine paths are replaced by `<workspace>/`. It judged LAST26's `last26.md` (Lemmas R, E, V, B, C, S and the 26 certificates of `l26_certificates_26.json`). Where its findings went: It found no error and asked for no change. Its section 5(b) (the symmetry reduction, argued in prose and computed on all images) is cited in `THREE_PRIMES_SQUAREFREE.md` section 2.4; its Lemma R as a polynomial identity in all 156 cases is cited in section 6. Its main programs are in [checks/rev_l26/](checks/rev_l26/README.md); the rest of its record (logs, outputs and further scripts) is not in the repository. The folder it bears on: `experiments/centre_primes/nine_three_primes_squarefree/`.

Written with Claude (an AI model)

# REV_L26: hostile review of LAST26 (the last 26 pattern orbits, three primes)

Agent REV_L26, research program of Drew Carlson. Work done 2026-12-24, 16:45 to 17:00 UTC. Nothing was pushed, published or sent. No novelty is claimed: U. Schwarz's public notes (August 2026, unrefereed) already prove the three-prime case another way. This review only checks LAST26's route. All code here is my own. I read the prose of last26.md, not its code. The one exception is a single run of its standalone checker at the end, for comparison.

## BOTTOM LINE (2026-12-24 17:00 UTC)

- **I found no error.** I re-derived Lemma R, the eliminations, the size inequalities, the 24 cycle closures, Lemma S and its finite check with independent code. Every claim of LAST26 about the 26 representatives reproduced. I found no counterexample, and no gap that affects the conclusion.
- Lemma R(a), (b): **HOLDS.** It is proved again here as a polynomial identity in x_1, y_1, ..., y_3 for all 156 (orbit, row, relation) cases. The deduction from it is checked by hand.
- Elimination identities: **HOLDS, 52 of 52.** Each identity holds over Z with my own F_1, F_2, and A, B are integral (D = 1, no negative exponents). Each g equals the monic generator of my own Groebner elimination ideal and divides my own resultant.
- Size inequality (Lemmas V, B): **HOLDS.**
- The 24 cycle closures: **HOLDS, 24 of 24.** I recomputed the inequalities from (g, level) and enumerated the finite parts myself. Only orbits 6, 13, 14, 15, 19 and 20 have candidates, (5,13) and (5,17), and both fail. A direct scan of all pairs of primes 1 mod 4 below 3000 finds 0 pairs.
- Substitution Lemma S: **HOLDS.** Every step was re-derived. The finite check was rerun with my own code: 17,292 pairs for each of (2,1) and (1,2), 0 pass. Note that the check is empty because (B) alone never holds in that range, while (B) modulo pi_i alone holds on 14 pairs.
- Coverage: **HOLDS** for units, the sign of n4, composite M0 and the symmetries. The symmetry step is proved, and my own closure was also rerun on every image: 4,992 matrices, of which 4,608 close by cycle, namely all images of the 24. The 384 images of orbits 1 and 5 are covered by the symmetry proof.
- Brute force: **no solution.** I tested E1 and E2 exactly for the 26 matrices, all ordered triples of distinct primes 1 mod 4 below 3000 and all conjugate choices: 1,926,244,320 evaluations, with E1 = 0 occurring 0 times and E2 = 0 occurring 0 times. Separately, I computed C(M) by brute force for every M <= 600,000 whose 1-mod-4 part is pqr: 15,079 values with any M0, 4,712 of them with M0 = 1. No pair with n1 + n2 in C(M) and no four steps. The model's 13 values match C(M) for all 4,712 values with M0 = 1.
- **What I would sign:** see section 7. It is conditional on PATTERN's enumeration of the 356 orbits and its 202 closures, Proposition Q's 74 and the half relation's 54. I did not re-check any of these.

## 1. Lemma R (`rv1_lemmaR.py`, `rv1_lemmaR.log`, `rv5_equiv.py`, `rv5b_plant.py`, `rv8_controls.py`)

**Own derivation, done before comparing with the author.** Write 2i·n_a = w_a − conj(w_a), and at row j write w_a = b_j(e_a)·W_a, where W_a is the product over the other two rows.
- If e_a = −1, then w_a = c_j^4·W_a and conj(w_a) = pi_j^4·conj(W_a).
- If e_a = +1, then w_a = pi_j^4·W_a and conj(w_a) = c_j^4·conj(W_a).

Collecting the coefficient of c_j^4 gives

    2i·E_r = c_j^4·Phi − pi_j^4·conj(Phi)  (+ λ_c·p_j^2·(W_c − conj W_c) if column c of r has a zero in row j),
    Phi = Σ_{e_a=−1} λ_a·W_a − Σ_{e_a=+1} λ_a·conj(W_a) = Σ (−λ_a e_a)·V_a,  with V_a = W_a (e = −1), conj(W_a) (e = +1).

Because b(−κ) = conj b(κ), we have V_a = b_{i1}(−e K[i1][a])·b_{i2}(−e K[i2][a]). This is the author's definition term by term: the same signs (−λe), the same conjugations, and the power 4. Now suppose E_r = 0 and row j has no zero in r.
- R = c_j^4·Phi equals pi_j^4·conj(Phi) = conj(R), so R is a rational integer.
- pi_j^4 divides R, and by conjugation so does c_j^4. These are coprime, so p_j^4 divides R in Z.
- Hence Phi = (R/p_j^4)·pi_j^4 with a rational integer cofactor.
- With a zero in column c, the extra term is divisible by p_j^2, which gives pi_j^2 | Phi.

The local form follows: Phi = Q^2·F(u_{i1}, u_{i2}), with exponents −e·K. This is the author's Lemma R and its local form. I found no discrepancy in signs, exponents or levels.

**Checks.**
- (a) I verified the identity as a **polynomial identity** in the six integer variables (expanded with sympy) for all 26 × 3 × 2 = 156 cases: 156 of 156. This covers every Gaussian integer, not only primes. Control: a single sign flip in Phi makes the identity fail.
- (b) Term-by-term comparison of my F with the F_1, F_2 in the certificate: equal (exact polynomials after the normalising monomial) in all 52 relations used, which covers all 26 matrices and every class.
- (c) Equivalence (p_j^4 | E) ⇔ (pi_j^4 | Phi) ⇔ (F(u) ≡ 0 mod pi_j^4). The other two blocks were arbitrary Gaussian integers, not primes: 147,200 random samples (p_j = 5, 13, 4 conjugate choices, every row without a zero, both relations), 0 mismatches. Random hits are rare (2).
- (d) Planted exact instances. I chose square residues (X, Y) modulo p^4 with F = 0, lifted them to Gaussian integers z_i with (z_i/conj z_i)^2 ≡ X, Y modulo pi_j^4, and computed E and Phi exactly. Result: 53 instances (p = 5, 13, 17); p^4 | E in 53 and pi_j^4 | Phi in 53, with 0 mismatches. The first version of this test gave 0 of 53, because my residue map used −x/y as a square root of −1 modulo p^4 rather than its Hensel lift. That was my bug, it is fixed, and the log shown is the corrected run.

## 2. Elimination (`rv2_elim.py`, `rv2_elim.log`, `rv2_elim.json`)

For each of the 52 relations (26 orbits × 2) I took my own F_1, F_2 at the named row and checked four things:
- The certificate's X^a·Y^b·g = A·F_1 + B·F_2 holds as a polynomial identity: **52 of 52.**
- A and B have integer coefficients and non-negative exponents, with a, b >= 0 and D = 1: 52 of 52.
- g equals the generator of the elimination ideal of (F_1, F_2, 1 − T·X·Y) from my own lex Groebner basis: 52 of 52.
- g divides my own resultant over Q: 52 of 52.

The level of each relation is min(e_1, e_2) from my own level rule, and it equals the certificate's level in 52 of 52. The degrees are 1, 2, 3 or 4, as claimed. Control: changing g by +1 makes the orbit-7 identity fail.

## 3. Size inequality and the 24 cycles (`rv3_cycles.py`, `rv3_cycles.log`)

**Lemma V, re-derived.** G = c_i^{2d}·g(u_i) = Σ γ_k·pi_i^{2k}·c_i^{2(d−k)}, and pi_j^e divides G because c_i is a unit at pi_j (p_i ≠ p_j). Each term has |γ_k|·p_i^d, so |G| <= S·p_i^d. Hence p_j^e <= |G|^2, that is p_j^{e/2} <= S·p_i^d.

**Why G ≠ 0.** G ≡ γ_0·c_i^{2d} modulo pi_i^2. So G = 0 would force p_i^2 | γ_0, which is impossible since every g has |γ_0|, |γ_d| <= 2 and p_i^2 >= 25. The root structure says the same thing. My factorisation gives every g irreducible over Q, except X^2 − 1 = (X − 1)(X + 1). u_i has degree 2 over Q, with minimal polynomial p_i^2·X^2 − 2Re(pi_i^4)·X + p_i^2, is not real and is not a root of unity. So u_i is never a root of g.

**Lemma B, re-derived.**
- (i) uses that the factor pairs (x, y) and (x − y, x + y) are coprime.
- (ii) uses that the factors f_± are odd and coprime.

Tested on all ordered pairs of Gaussian primes with norms below 3000: 156 instances with u^2 = 1, 20 with u^2 = −1, and 0 violations. "u^2 ≡ 1 ⇒ u ≡ ±1 mod pi_j^2": 156 instances, 0 violations.

**Cycles.** I derived the inequalities myself from (g, level), using Lemma B for X^2 ± 1 at level 2 and Lemma V otherwise. They equal the certificate's in 24 of 24, and the row and variable roles are consistent in 24 of 24. Then I applied Lemma C with exact integers and enumerated every candidate pair of distinct primes 1 mod 4:
- In 18 cycles the bound gives p <= 1 or 2, so there is no candidate.
- In orbits 6, 13, 14, 15, 19 and 20 the bound is p <= 10. The candidates are (5,13) and (5,17), and both fail the first inequality (625 > 338, 578).

As an independent scan without Lemma C, no pair of primes 1 mod 4 below 3000 satisfies both inequalities of any of the 24 cycles. **24 of 24 closures hold.**

## 4. Lemma S (`rv4_subst.py`, `rv4_subst.log`, `rv8_controls.log`)

I re-derived each step:
- (1) G_B ≠ 0 because the two terms have different moduli. |G_B| <= 3p_j^2 and p_i <= 3p_j^2.
- (2) From (A) and Lemma B(ii), N(c) <= 18.
- (3), (4) The step-4 identity c^2·conj(c)^2·(pi_i^4 + c_i^4) = conj(c)^2·G_B^2 + c^2·conj(G_B)^2 is exact algebra, and the reduction modulo pi_j^4 is correct.
- (5) pi_j^2 | H.
- (6) H ≠ 0, |H| <= 5·18 = 90, so p_j <= 90.

The hypotheses match the certificates:
- Orbit 1: (A) is row 2 in u_3, (B) is row 3 in u_2, with (α, β) = (2, 1).
- Orbit 5: (A) is row 1 in u_3, (B) is row 3 in u_1, with (1, 2).
- Both relations are at level 2, which I confirmed by my own elimination (section 2).

**Finite check, own code.** For each (α, β): 17,292 pairs (the same count as the author), with (A) alone 16, (B) alone 0 and both 0. A scan beyond the bound (90 < p_j <= 100) also finds 0. Control: (B) modulo pi_i only holds on 14 pairs, so the test does see (B) when it is weakened. **HOLDS.**

## 5. Coverage

- (a) **Units.** n_a = Im(α_a^2) with α_a = unit·M0·∏ pi^{1+k}·c^{1−k}, and unit^2 = ±1. So each step is ±M0^2·Im(w_k). Since Im(w_{−k}) = −Im(w_k), the sign is absorbed by negating column a of K (pattern/pat.py line 6 says the same). No unit is lost, provided PATTERN enumerated K with all column signs. That enumeration is inherited.
- (a') **The sign of n4.** If n1 < n2, then E2 holds with column 4 negated, which is another K, so the same remark applies.
- (c) **Composite M0.** 2^f contributes (1+i)^{2f}, which is a unit times 2^f, and primes 3 mod 4 are inert. So M0 is a rational factor and E1, E2 scale by M0^2. Brute force over 15,079 values of M with M0 ≠ 1 allowed found nothing (section 6).
- (b) **Symmetries (proof).** PATTERN's orbit group (pat.py `orbit`; squeeze4.md section 1) consists of row sign flips, row permutations and the two column moves.
  - A row flip replaces pi_j by c_j, another Gaussian prime above p_j.
  - A row permutation relabels the primes.
  - s1 (k2, k1, k3, −k4) turns a solution (n2, n1, n3, −n4) of K' into n1 + n2 = n3, n1 − n2 = n4 for K.
  - s2 (k1, −k2, k4, k3) exchanges E1 and E2.

  So an image has a solution if and only if the representative has one, with the same primes. **Computed as well:** my own generic closure, built from my own F, my own Groebner basis, the inequalities and Lemma C, was run on all distinct images (192 per orbit, 4,992 in all; `rv7_images.log`). Every image of the 24 closes (4,608 of 4,608). The 2 × 192 images of orbits 1 and 5 stay open under cycles, as their representatives do, and are covered by the proof above.
- I checked that the 26 matrices equal REV_HALF's file, are contained in REV_SQ's 80, which are contained in PATTERN's 356 (`rv9_all356.log`). I did not re-derive the 80 or the 26.

## 6. Brute force (`rv6_brute.c`, `rv6_brute_3000.log`, `rv6_cm.c`, `rv6_cm_600000.log`, `rv6_dict.py`, `rv6_dict.log`)

- **The 26 matrices:** 211 primes 1 mod 4 below 3000, all ordered triples of distinct primes, 8 conjugate choices, exact __int128 arithmetic: 1,926,244,320 evaluations. E1 = 0 occurs 0 times, E2 = 0 occurs 0 times, and there are no solutions.
- **Calibration:** I computed C(M) from the definition for all M <= 600,000 whose 1-mod-4 part is a product of three distinct primes to the first power (15,079 values, any M0).
  - |C(M)| = 13 for all 4,712 values with M0 = 1.
  - The model's 13 values |Im ∏ b_j(k_j)| equal C(M) for 4,712 of 4,712.
  - No pair n1 ≠ n2 has n1 + n2 in C(M), so there are no four steps. This agrees with what is known.

## 7. Verdicts and the statement I would sign

| item | verdict |
|---|---|
| Lemma R(a), (b) and the local form | HOLDS (polynomial identity, 156 of 156; deduction checked by hand) |
| Elimination identities | HOLDS, 52 of 52 (integral, generator = g) |
| Size inequality (Lemmas V, B) | HOLDS |
| 24 cycle closures | HOLDS, 24 of 24 |
| Substitution Lemma S (orbits 1, 5) | HOLDS |
| Finite checks (cycles; 2 × 17,292 pairs) | HOLDS (reproduced with own code) |
| Coverage (units, sign of n4, M0, symmetries) | HOLDS (proof; plus 4,992 images computed) |

**Statement.** Let M = M0·p·q·r with p, q, r distinct primes 1 mod 4 and M0 having no prime factor 1 mod 4. No 3x3 magic square of nine distinct squares has centre M^2.

What the statement rests on:
- **Checked here:** the closure of the 26 orbits of `rq_half_survivors_26.json` and the symmetry and unit reduction.
- **Inherited, not re-checked:**
  - PATTERN's model;
  - PATTERN's enumeration into 356 rank-3 orbits plus 28 of rank 2, and its 202 closures;
  - Proposition Q's 74 closures;
  - the half relation's 54 closures;
  - the claim that the 26 are exactly what remains.

The statement covers three distinct primes each to the first power, and nothing else. Schwarz's notes already state it.

## Not done

- I did not re-check the inherited steps listed in section 7. The run of my simple cycle test on all 356 orbits (`rv9_all356.log`) is a consistency run only: on the half relation's 54 it closes 34, because I used only the generic Lemma V at level 2, not REV_SQ's Lemma Z'. The per-class status in pattern/m3_table.json, as I read it, does not split as 202/154, and I did not pursue this.
- I did not re-implement REV_HALF's Lemma N* as a second check on orbits 1 and 5 (section 4 checks Lemma S directly).
- I did not test Lemma R on real level-4 data: none exists in range, as the author also notes. The identity in section 1 is a full proof in its place.
- The author's standalone checker was run once at the end: 26 of 26 verified, which agrees with this review.

## Files (<workspace>/rev_l26/)

rv1_lemmaR.py/.log, rv1_F.json (Lemma R identity, own F); rv2_elim.py/.log/.json (identities, Groebner, resultants); rv3_cycles.py/.log (inequalities, Lemma C); rv4_subst.py/.log (Lemma S, Lemma B tests); rv5_equiv.py/.log, rv5b_plant.py/.log (equivalence, planted); rv6_brute.c, rv6_K26.txt, rv6_brute_3000.log, rv6_cm.c, rv6_cm_600000.log, rv6_cm_600000_pqr.txt, rv6_dict.py/.log (brute force and calibration); rv7_images.py/.log (all images); rv8_controls.py/.log (mutation controls); rv9_all356.py/.log (consistency only).
