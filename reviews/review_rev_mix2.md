Written with Claude (an AI model) for this project (integrator's note by PACKW, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_mix2: integrator's note

**Source.** `rev_mix2/rev_mix2.md` (sha256 `ee60d0b7aef8a08663c1db8fca3c13e2299b68e4a2f599513c7fef184e0b2224`, 7284 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** MIX2's fine-class census and its program `fc3` (the program of censuses 2 and 3): the logic (candidate set, digit 0, sign and unit for `k > 1`, both signs of `s`, the swap), `W_k` for `r <= 300`, W for `r <= 88`.

**Applied, and where.** Its verdicts (logic holds; W "barely examined", `r <= 88`; `W_k` holds for `r <= 300` and with gaps for the full range, resting on a normalisation lemma it did not check; positive control with gaps, as no pair with exactly three squares exists in range): `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §§2, 3, 5.

**Not applied, and why.** Nothing.

**Programs.** `reviews/checks/rev_mix2/`: `core.h` (its tables and `Sigma_l(T)`; REV_B9 reuses it), `rev.c` (its census), `ctl.c` (its positive controls). An authorship line added to each.

---

<!-- report: rev_mix2.md -->

Written with Claude (an AI model)

# REV_MIX2: hostile review of MIX2's fine-class census

AI-run review, about 11 minutes; nothing checked by a person; nothing sent or published. Own code only
(`core.h`, `rev.c`, `ctl.c`; no table or program of the author was used or read). Exact integer arithmetic, gcc -O3.
The author's reports were read as data.

## Verdicts

| Item | Verdict | Evidence |
|---|---|---|
| Claim 1, sub-range r <= 150 (all three k), r <= 300 (all three k), l <= 797 | HOLDS | 0 surviving classes; superset candidate set; see B |
| Claim 1, full range r <= 10^4 and the bound M > k * 10^16 | HOLDS WITH GAPS | not re-run beyond r = 300; rests on the normalisation lemma (even norm case) that I did not check |
| Claim 2 (W, r <= 8000) | HOLDS WITH GAPS (barely examined) | one cut-off run, r <= 88, l < 1000: one survivor per listed fibre, all with d3 = d4 = 1 |
| A(i) candidate set | HOLDS | proved below |
| A(ii) digit 0 | HOLDS | rule derived; 0 failures on real data |
| A(iii) sign/unit for k > 1 | HOLDS (weaker than the truth, safe) | S above both primes of k, free at each l |
| A(iv) both signs of s | HOLDS | algebra + identical counts for conj(pi) |
| A(v) swap gives the bound on sigma0 | HOLDS | exact identity (Z1, Z2) <-> (Z3, Z4) |
| C positive control | HOLDS WITH GAPS | no true class rejected; but no pair with exactly three squares exists in range |
| D mutation | HOLDS | counts change under both mutations |

## A. Logic

(i) With s1 odd, s2 even, T primitive: a, b are odd and coprime; gcd(t1, t2) = 1. So g1 = gcd(a t1, b t2) =
gcd(a, t2) gcd(b, t1) and g2 = gcd(a, t1) gcd(b, t2), and g1, g2 are coprime. Hence d1, d2 are coprime products of
primes of ab: "each prime of ab to d1, to d2 or to neither" is exactly the full candidate set. Same for g3 =
gcd(A, s2) gcd(B, s1), g4 = gcd(A, s1) gcd(B, s2) (A, B odd, coprime). The extra restriction of d3, d4 to primes
= +-1 (mod 8): if q | gcd(A, s2) then Z1 = Z2 = s1 t1 (1 - i) mod q, and Z1 = d1 * square with q not dividing d1
forces 2 to be a square mod q (norm argument for q = 3 mod 4). Sound at a full rational point. My runs in B did
NOT use it (every odd prime of s1 s2 allowed) and still found nothing. On real data: 0 of 90 class primes were not
+-1 (mod 8). The structure Z_j / g_j = +-(square) needs odd real part, even imaginary part (unit +-1, not +-i);
0 failures in my samples.
GAP: T with both coordinates odd (tau0 of even norm) is reduced by "GEN's normalisation lemma"; not checked.

(ii) Z_j = +- d_j m^2 zeta^2. l | d_j forces Z_j = 0 mod l (digit 0). Otherwise each non-zero residue above l has
symbol (d_j / l); zero at one prime: the other decides; zero at both with l not dividing d_j: either sign. My code
implements exactly this and reproduces the author's survivor counts to the unit (see B), so the author's code
does the same. Skipping l in the mask stage only weakens.

(iii) S is taken over pi sigma^2 and conj(pi) sigma^2, every sigma mod l, independently at each l. -1 is a square
mod l, so the unit +-1 is invisible; pi must have odd real part (then the unit is never +-i; i is a non-square
above l = 5 mod 8). The "sign (d/l)" is the choice of the prime above k for S; leaving it free at each l is a
superset of the truth, so "no class survives" is safe. Forcing S above pi only (mutation 2) removes survivors.

(iv) (T, S) -> (conj T, conj S) sends Z1 -> conj Z2, Z3 -> conj Z4. My explicit runs with conj(pi) give the same
counts and the same DEADAT lists for all three k.

(v) Exchanging T and S sends (Z1, Z2) to (Z3, Z4) exactly, and the tables allow the partner above either prime,
so a point with sigma0 in range would give a surviving class on an enumerated fibre. The step to M uses
M = k N(tau0) N(sigma0) as defined in the brief.

## B. Independent reproduction (`rev.c`; logs `B_r150_L797.log`, `B_compare.log`)

Candidates: every prime of ab for d1/d2; every odd prime of s1 s2 for d3/d4 (superset of the author's).

| k | r <= | fibres | pass emptiness | (d1, d2) admissible | surviving classes, l <= 797 |
|---|---|---|---|---|---|
| 617 | 150 | 9,165 | 177 | 0 | 0 (same with conj(pi)) |
| 2857 | 150 | 9,165 | 2,155 | 2 | 0 (same with conj(pi)) |
| 5233 | 150 | 9,165 | 297 | 0 | 0 (same with conj(pi)) |
| 617 | 300 | 36,563 | 641 | 0 | 0 |
| 2857 | 300 | 36,563 | 8,539 | 6 | 0 |
| 5233 | 300 | 36,563 | 1,235 | 0 | 0 |

Fibres listed with a survivor: none. Fibre count 36,563 matches the author's.
Small-l counts with the author's candidate set (my code against the author's printed numbers):

| | mine | author |
|---|---|---|
| r <= 300, l <= 61: 617 / 2857 / 5233 | 77 / 1,435 / 68 | 77 / 1,435 / 68 |
| r <= 300, l <= 101 | 0 / 14 / 1 | 0 / 14 / 1 |
| r in [150, 151], l < 30 | 104 / 1,876 / 16 | 104 / 1,876 / 16 |

Death primes for k = 617 (17, 73, 89, 193, ...) agree with the author's list.

## C. Positive control (`ctl.c`; `C_gen3.log`, `C_wk617.log`)

General primitive pairs, s1, t1 odd in [1, 59], s2, t2 even in [-60, 60]: 2,175,625 pairs; square norms:
0: 2,144,908; 1: 27,512; 2: 3,160; 3: 0; 4: 45. There is NO pair with exactly three squares in range. The 45
with all four are degenerate (T = 1 or S = 1 with the other a square, e.g. T = 1, S = 3 + 4i, class (1, 1, 7, 1)).
On these 45: structure failures 0; digit checks 12,060 (24 zero digits), failures 0; true class in Sigma_l(T)
(S over all classes mod l) at all 67 primes l <= 797: 3,015 of 3,015.
W_617-shaped pairs (tau0 r <= 16, sigma0 r <= 60, both primes for S): 327,450 pairs, 20 with one square norm:
digit checks 1,320 (4 zero digits), 0 failures; true digit in the W_k tables (other coordinates left free):
1,320 of 1,320. No true class was rejected anywhere.
Not completed: the same test on the 3,160 + 27,512 partial pairs (timed out; `C_gen2.log` is empty). A first version of that run
printed 8,697 "SIGMAFAIL" lines; that was my test's error (it demanded the non-square coordinates be consistent
too), not the sieve's; that log is kept as `C_gen1_jointSigma_partial.log` and contains 0 digit failures.

## D. Mutation (`D_mut.log`), r <= 300, l <= 61, author's candidate set

| | k = 617 | k = 2857 |
|---|---|---|
| baseline | 77 | 1,435 |
| digit-0 rule dropped (l dividing d_j is a wildcard) | 627 | 13,458 |
| S above pi only | 12 | 183 |

At l <= 797, r <= 150 the result stays 0 under both mutations for k = 617 and 2857 (the mutations show only at small l).

## Claim 2 (W), cut-off run `W_r120_L997.log`
k = 1, l < 1000, superset candidates, both signs of s; stopped by a 45 s limit at r = 89: 3,248 complete
survivor lines, each on a different fibre, all with d3 = d4 = 1. Not verified: that every fibre has one, that
d1 = core|a|, d2 = core|b|, and anything beyond r = 88.

## Not checked
- r > 300 for Claim 1 (the author's 40.5 million fibres per k); the author's programs themselves.
- GEN's normalisation lemma (even-norm tau0 / both coordinates odd), Theorem S as stated in the notes, and the
  definition of M.
- Claim 2 beyond the cut-off run above; nothing for r up to 8,000.
- Positive control on partial pairs (one or two squares) for general T, S with free coordinates.
- No pair with three square norms exists in the range searched, so the control rests on degenerate
  four-square pairs and on single-square W_617 pairs.

