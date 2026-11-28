# Report z21

Written by an AI model (z21), not read by a person.

Started: Sat Nov 28 05:08:38 UTC 2026

Scope: long-running session checkpoints 1 and 2, items r12a, r12c, roadmap-i/i8 tier A, i1_negative.py (not r12e).

## Item 1: experiments/r12a (local step brute force)

### 1a. My own implementation, written from the prose before reading local_bf.py (05:20-05:35 UTC)

`z21/my_local.py` (about 200 lines; Python integers and sympy `factorint`/`primerange` only). Written from
GAUSS_DESCENT.md s1 (forms, D_j), LAST_PAIR.md s12 (four rational forms, unit scaling) and s14 (R1-R5) before I
opened local_bf.py, tuple_descent.py or indep_class.py. Method differs from local_bf (no enumeration of pairs mod p^N):
disc refinement on the two charts (t,1), t in Z_p, and (1,w), w in pZ_p, times the unit representatives of
Z_p*/Z_p*^2 ({1, non-residue}; {1,3,5,7} at 2). A disc t0 + p^k Z_p is recorded only when
 - every place has a constant class on it (odd p: v(value at centre) < k + v(derivative), per component at split p,
   min of coordinates at inert p; p = 2: v_pi(value) + 5 <= v_pi(derivative) + 2k), the recorded pattern is then
   exactly the pattern of every point of the disc; or
 - (split p only) exactly one component c is not constant: then its zero t* lies in the disc, c = a(t - t*) runs over
   a p^k Z_p \ {0}, i.e. all four classes of Q_p*/Q_p*^2, while every other place is constant; the disc's pattern set
   is exactly "the fixed classes x all four for c".
 Otherwise the disc is cut into p. At p = 2 and inert p no form vanishes on P^1(Q_p) (a zero would be a common zero of
 l and its conjugate, so the resultant would vanish), so the refinement terminates; at split p it terminates once the
 zeros of the components are separated. So each W_p is exact (sound and not too large) by construction.

Result (`z21/my_five.txt`, `z21/my_four.txt`; 5.9 s and 4.7 s for all nine ratios):
- **five classes**: at all nine ratios the change points are identical to `local_bf_five.txt` (e.g. (861,620)
  2:8192 3:2048 5:1024 7:512 13:64 17:32 29:8 31:6 37:2; (440,279) ... 17:4 41:2) and the two survivors are the
  same Gaussian integers, equal to the degenerate tuples.
- **four classes**: identical change points to `local_bf_four.txt` at all nine (last change 61, 61, 41, 53, 41, 41,
  53, 37, 41) and identical survivors.
- **|W_p| per prime**: identical to every number in `local_bf_selftest.txt` that I compared ((195,28), (609,200),
  (861,620), both systems, p = 2, 3, 5, 7, 11, 13, 17, 29), e.g. (609,200) five 64, 5, 100, 6, 8, 92, 94, 104.
  Since |W_p| is labelling-independent, this is a per-prime check of the allowed set's size, not only of the end result.
- Shared with local_bf: the specification (the forms of GAUSS_DESCENT s1, the sets D_j, "survive at every p <= 200
  and every prime of 2mn(m^2-n^2)S"). Not shared: code, the exponent argument, the enumeration. Both written by AI
  models.

### 1b. Reading local_bf.py (after 1a)

Imports: sys, os, math, itertools, numpy, sympy only; no repository module, no table read; it writes only with
`--write`. local_bf_compare.py imports local_bf and tuple_descent (for the coefficient check) and runs
tuple_descent.py and indep_class.py as `python3 -I` subprocesses. Independence: holds (no shared code or tables; the
shared part is the specification, the forms of GAUSS_DESCENT s1 and the sets D_j).

Each part checked against the prose and my own derivation:
- forms (local_bf.py:82-87): the five of GAUSS_DESCENT s1 (gammaL's v-coefficient -i(m - in), gammaU's i(m - in)); four
  = alpha0, alpha8, (1+i)gammaL, (1+i)gammaU. Holds.
- D_j (94-114): as the Lemma; D_4 includes Gaussian primes above odd-exponent primes of S (empty at the nine). Holds.
- class test (190-241) and lemma 'sq' (47-50, 194-214): sound for every N (a true point of class c passes c). I checked
  the lemma's three cases and the loop's handling of n <= 0 and n = 1. Holds.
- exponent (268-287), exactness:
  - p = 2: v_pi(l(u,v)) <= v_pi(R) - v_pi(content) from the two resultant identities with (u,v) primitive; with
    2N >= w + 5 a value x = pi^w eta passes class c only if x/(e pi^k y^2) = 1 mod pi^(2N-w), 2N - w >= 5, a square:
    unique class. N >= 4 covers the global classes (v_pi <= 2 in D_j). Exact. Holds.
  - inert p: v_p(l) <= v_p(R) < N, so every value is nonzero mod p^N and its class is fixed (R3). Exact. Holds.
  - split p: two component forms both = 0 mod p^N at a primitive pair would give p^N | their resultant, impossible for
    N = c_p + 1, so at most one wildcard per point. A component that is 0 mod p^N has a unit chart coefficient
    (the component forms are primitive, asserted at 281: if p divides the coefficient of t the constant term is a unit
    and the component is never 0 mod p), so on the residue disc it runs over all of p^N Z_p (all four classes) while
    the others are constant: the wildcard is exact. Holds. (I first suspected a gap when the t-coefficient is divisible
    by p, e.g. alpha0 at p = 5 | n = 200 for (609,200); primitivity closes it.)
  - At p = 2 and inert p a wildcard can only arise from v >= N, which the bound excludes, but `codes` does not assert
    it: [nit] local_bf.py:262, add `assert self.kind == 'split' or not (cnt == len(out)).any()` so that "exact" is
    checked, not only argued.
- unit scaling: every primitive pair is lam*(t,1) (v a unit) or lam*(1,w) (p | v, u a unit); lam = r mu^2 with r in
  {1, g} (odd p) or {1,3,5,7} (p = 2, which is Z_2*/Z_2*^2); the forms are linear, so class(l(lam P)) = class(r l(P)).
  Complete. Holds (and --selftest compares it with a literal enumeration of every primitive pair at 64 (ratio, system,
  prime) cases).
- disc partition for p^N > 5*10^7 (297-316): a disc of level k < N is kept when every place has valuation < k at its
  centre; then c(t) = c(t0) + a p^k x has the class of c(t0) (R1). Correct. **But it is used only at 521^3, 641^3,
  1061^3** (the S-primes of (440,279)/(719,161), (609,200)/(809,409), (861,620)), and the self-test compares it with the
  full list only at primes with p^N <= 5*10^7, i.e. never where it is used. This does not matter for the result: the
  last change is at 61 or below in every case, after which the survivors are the two degenerate tuples, which are
  global points and so survive every sound test; a prime > 61 cannot change the end result except by removing a
  degenerate tuple, which stops the run (local_bf.py:383). My implementation (exact by a separate argument) covers
  those primes too and agrees. [nit] REPORT_R12A.md "The self-test checks this partition ..." should say that it is
  checked only where it is not needed.
- overflow: int64 products are bounded by q^2 < 2^62 (asserted at 367). Holds.
- iota: 8 Newton steps from precision p (2^8 >= N), checked (175). Holds.

What the end result actually rests on: soundness at the primes up to the last change (61 for four, 41 for five), the
sets D_j (shared specification, GAUSS_DESCENT s1 Lemma, half by hand) and the positive control.

### 1c. Runs (PARI 2.17.4 / Python 3.13 here; two at a time, machine load 4-6 from other agents)

| command | here | committed output |
|---|---|---|
| `python3 -I experiments/r12a/local_bf.py --selftest` | 151 s | `# matches` |
| `python3 -I experiments/r12a/local_bf.py four` | 136 s | `# matches` |
| `python3 -I experiments/r12a/local_bf.py five` | 245 s | `# matches` |
| `python3 -I experiments/r12a/local_bf_compare.py` | 275 s | `# matches` (runs tuple_descent.py and indep_class.py) |
| `--mutation` | not run (time; my own implementation covers the same point, see 1d) | |

### 1d. Verdict on item 1

**Holds.** At all nine ratios, in both systems, exactly the two degenerate tuples survive the primes <= 200 and the
primes of 2mn(m^2-n^2)S; local_bf.py agrees with tuple_descent (four, survivors only, after the class map) and with
indep_class (five, count after every prime), and a fourth implementation (mine, a different method) gives the same
change points, survivors and per-prime |W_p|. Exactness of each prime's set: holds (argument checked above; for
split p it needs the primitivity of the component forms, which is asserted). Unit scaling: complete. Class map:
holds (tuple_descent's GL = i conj((1+i) gammaL); i = 2 mod K*^2 since 2 = -i(1+i)^2 and -1 = i^2, so dL -> sqf(2 dL);
F8 = conj(alpha8), same rational class; checked coefficientwise by the script and by me on the degenerate tuples).
Gaps (none changes the result):
- [nit] the per-prime count comparison is for the five-class system only; the four-class comparison with
  tuple_descent is of the end result (the note says this correctly; REPORT_R12A.md says it correctly).
- [nit] the disc partition is self-tested only where it is not used (see 1b); irrelevant to the end result.
- [nit] local_bf.py:262 no assertion that wildcards occur only at split p.
- What none of the four implementations checks: the sets D_j (the Lemma of GAUSS_DESCENT s1; half by hand) and the
  common specification; all four are by AI models.
- "computed (exact)" is the right tier for the enumeration; the step as a whole is "computed (exact), four
  implementations of one specification, resting on the Lemma (half by hand)".

Replacement text for SECOND_DESCENT_CHAIN.md step 3, "*Not used:* a brute force ... not counted here." (replace the
whole paragraph's first two sentences):

> *A fourth implementation, by exhaustion* (`experiments/r12a/local_bf.py`, round 12; written from the prose of this
> step, `LAST_PAIR.md` §§12, 14 and `GAUSS_DESCENT.md` §1 before its author read the other programs; no code shared):
> every primitive pair modulo `p^N` (with a disc partition where `p^N > 5·10⁷`, at 521³, 641³, 1061³ only, all
> beyond the last change), at an exponent `N` for which each prime's allowed set is exact; both systems, all nine
> ratios: exactly the two degenerate tuples, the same count as `indep_class.py` after every prime (five classes), and
> the same survivors as `tuple_descent.py` (four classes, after a class map checked on the coefficients)
> **[exact script, one more; reviewed by a separate AI agent, z21, with a fifth implementation by disc refinement
> (`referee_z21/my_local.py`), which agrees prime by prime]**. The earlier, unfinished `tuple_bruteforce.py` run on
> the nine ratios is superseded by it.

and in "What a reader has to check", item 1, replace "a brute force was started but its output is not committed" by
"a brute force by exhaustion (`experiments/r12a/`) agrees with them, and a review's fifth implementation agrees prime
by prime; all are by AI models and share the sets `D_j`".

LEDGER row text (new row, tier "computed (exact)", not counted):

> | **The local step of the second descent by exhaustion** (round 12; not released; the long-running AI session,
> `experiments/r12a/`; reviewed by a separate AI agent, z21: holds, and its own disc-refinement implementation
> agrees prime by prime): at the nine open ratios, both systems (four rational classes, five Gaussian), the primitive
> pairs modulo `p^N` at every `p ≤ 200` and every prime of `2mn(m² − n²)(m² + n²)` leave exactly the two degenerate
> tuples, as `tuple_descent.py` and `indep_class.py` say; the exponent makes each prime's allowed set exact. Shares
> with them the sets `D_j` (the Lemma of `GAUSS_DESCENT.md` §1, half by hand) | `experiments/r12a/REPORT_R12A.md` |
> `research` (selftest, four, five, compare) |

CI lines (times here, load 4-6, two jobs at once):
```
python3 -I experiments/r12a/local_bf.py --selftest      # 151 s
python3 -I experiments/r12a/local_bf.py four            # 136 s
python3 -I experiments/r12a/local_bf.py five            # 245 s
python3 -I experiments/r12a/local_bf_compare.py         # 275 s
python3 -I experiments/referee_z21/my_local.py five 195,28 223,167 440,279 609,200 627,364 719,161 809,409 861,620 991,263   # 6 s (if the conductor takes it)
```

## Item 2: experiments/r12c ((18313,120)/(18433,18193))

Claim restated: on E+ of (18313,120) (= dm_pari's Sig+; minimal model EM of close_18313_exact.py, identical to the
t11_lib CURVES row, checked), (i) rank <= 1 IF Fisher's Lemma 2.2 and Theta'_3 hold as t11 implements them
(Theta'_3(2, 4300728497) = -1 from two level-3 lifts, y = 2 (V pair over Q(sqrt 2)) and y = sqfree(2 b0) (U pair),
which agree; rank_indep's exact bound 3 before); (ii) rank >= 1 (exact height enclosure, lo > 0); (iii) given rank 1,
G generates E+(Q)/tors (hhat >= 1/50 for every point of infinite order, index <= 18, G saturated at every p <= 18),
and the Demjanenko-Manin list (a <= 52, 108 candidate x) has no non-degenerate t. Hence (18313,120) and partner have
no solution, conditional on (i). Both ratios lie in the 484 classes (p = 257, 439, mine), so nothing changes at tier A.

Runs here (PARI 2.17.4, CI's version; the bundle used 2.19.1 and 2.17.2):
| command | here | output |
|---|---|---|
| `python3 -I experiments/r12c/close_18313_exact.py` | 42 s | `# matches` |
| `python3 -I experiments/r12c/close_18313_exact.py --negative` | 115 s | `# matches` (2G, 3G, 5G refused at saturation; off-curve refused) |
| `python3 -I experiments/r12c/t11_theta.py "Sig+(18313,120)"` | 125 s | `# matches` |
| `python3 -I experiments/r12c/t11_theta.py --negative` (patched t11) | 16 s | `# matches` (9 of 9) |

Exact steps, each checked (`z21/my_18313.py`, PARI and floats as guides only):
- model: E+ -> EM by x = x' + r, u = 1, r = -25157805421710684971511073 = (-1 - a2)/3 (checked by hand); PARI's
  ellminimalmodel(EM) = EM. Holds.
- lower height 1/50: the 17 bad primes are prime (sympy isprime, deterministic below 2^64; the largest is
  1.1*10^17); Kodaira types (PARI elllocalred): I_10* at 2 (c = 4), I_2/I_4/I_6 elsewhere, so m = lcm(12, 2, 4, 6) =
  12, as the script says; B_inf = log+|j|/4 + 0 + log 2 + 1.946 = 5.83921 (float), m^2/50 + B_inf = 8.7192,
  exp = 6119.4, so X0 = 6119; my own search of x = a/e^2, |a|, e^2 <= 6119 on EM: no point (and no 2-torsion
  there). As a numerical test of the quoted CPS bound, h(x(12kG)) - hhat(12kG) for k = 1..5 is between -3.72 and
  0.71, below 5.84. Holds (the CPS bound itself is quoted, as in exact_last_pair, not re-derived by me).
- heights: PARI ellheight(G) = 6.604071, inside [6.595559, 6.612273]; Bhi and Uhi of sigma_exact.check are twice
  Silverman 1990 Thm 1.1 in its mu(E) form (-(1/24)h(j) - mu - 0.973 <= hhat - h/2 <= mu + 1.07), which I re-derived.
  Holds.
- index: k^2/50 <= hhat(G) <= 6.612273 gives k <= 18 (19^2/50 = 7.22 > hi, 18^2/50 = 6.48 < hi): K = 18. Holds.
  **[nit] close_18313_exact.py:16 and its output line (3) say "K >= sqrt(hi / LAM)" / "(sqrt(hi/LAM) <= K)": false
  as written (sqrt(330.61) = 18.18 > 18).** Replace by "K = floor(sqrt(hi/LAM)) (no k > K has k^2 LAM <= hi)".
- saturation at 2, 3, 5, 7, 11, 13, 17: the test of sigma_exact.check is correct (odd p: q with p || #E(F_q), the
  torsion is Z/2 so (N/p)T = O; p = 2: two primes q with 2 || #E(F_q) giving both values excludes G = 2H and
  G = 2H + T). PARI's ellsaturation(G, 100) returns G (cross-check). Holds.
- DM bound: z0 = -2, so h(g(x)) <= h(x) + log(|A| + 4) is right for g(x) = -Ax/(-4x + A); Xb = (151.544 + 122.292 +
  60.292)/6.595559 = 50.66, amax = int(Xb) + 2 = 52 (only (Xb + 1)/2 is needed). Holds.
- [nit] close_18313_exact.py:83 prints "CPS bound Binf < 5.8392" for an upper bound 5.839214...: rounded down
  under "<". Print `'%.4f' % (float(Binf) + 5e-5)` or say "Binf = 5.8392...".
- PARI ellrank on EM: [1, 1], s = 2 (consistent with rank 1; a finder, not used).

What I could not check: Theta'_3 itself (Fisher's construction as t11 implements it); I only re-ran it. The two lifts
are different level-3 coverings and different conic pairs, and the global products agree (-1) while the local terms
differ (41, 73, 110533 against 110533), so they are not copies of one computation; both rest on the same code.

Verdict: **holds**, with the status as claimed: "conditional on Fisher's Lemma 2.2 / Theta'_3 as t11 implements them;
the generator's saturation, the lower height and the Demjanenko-Manin list exact, resting on the quoted bounds of
Silverman (1990) and Cremona-Prickett-Siksek (2006)". The second clause should be added to NOTES_R12C.md "Status" (it
says "everything else here is computed (exact)", which hides two quoted theorems). Exact replacement:

> **Status: conditional on Fisher's Lemma 2.2 / Θ'₃ as t11 implements them; the rest is computed (exact), resting on
> the quoted height bounds of Silverman (1990, Thm 1.1) and Cremona–Prickett–Siksek (2006, Thms 2 and 15).**

The patch (`t11_r12.patch`):
- applies cleanly to a copy of experiments/conductor-t11 (`patch -p0`, dry run and real) and reproduces r12c's
  t11_lib.py, t11_theta.py, t11_hints.json, explore/explore_models.py byte for byte;
- the path fix is right: from experiments/conductor-t11/explore, `'..','..'` is experiments/, so the old code put
  experiments/experiments/census-wide etc. on sys.path and `import sd_pari` failed; `'..','..','..'` is the root;
- it changes no committed output of conductor-t11: each t11_theta_*.txt depends on its own curve only, t11_negative
  uses fixed labels (r12c's t11_theta.py --negative, i.e. the patched code, prints `# matches` against the negative
  file, which is identical in both folders); the committed per-curve outputs are identical in both folders;
- side effects: `t11_theta.py` with no argument now also runs Sig+(18313,120), and in conductor-t11 there is no
  t11_theta_Sigp_18313_120.txt (the patch excludes it with -x), so that run is silently not compared: **[fix] copy
  t11_theta_Sigp_18313_120.txt (and close_18313_exact.py and its two outputs) with the patch**; `explore/explore_rank.py`
  with no argument would rewrite explore_rank_all.json with one more entry, in the current directory (a finder, not CI).
- [fix] experiments/r12c/NOTES.md:3-4 is a damaged copy of conductor-t11/NOTES.md:3 ("Nothing here changes the Not
  reviewed by a separate agent; ... lower them).\ncensus or any row's status."). Restore conductor-t11's line 3.
- [nit, pre-existing, not in the bundle] experiments/census-wide/sd_pari.py:9 puts an absolute
  /tmp/claude-0/-home-user/.../scratchpad/repo/scripts/gauss_descent on sys.path (it does not exist here; if it did,
  `import scan` at line 138 would load code from it). It is imported by t11_lib.

LEDGER text (replace in the row "Roadmap I, parts 1–2", the clause "conditional on a rank being 1 for the first two,"):

> conditional, for the first two, on rank 1 of `E+` of (18313,120), which since round 12 rests on Fisher's Lemma 2.2
> and Θ'₃ as t11 implements them (Θ'₃(2, 4300728497) = −1 from two lifts that agree; `experiments/r12c/`), with the
> generator's saturation (every prime ≤ 18, index bound 18 from ĥ ≥ 1/50) and the heights exact
> (`close_18313_exact.py`; reviewed by a separate AI agent, z21: holds);

and "each also conditional on PARI's saturation at primes ≤ 1000 and floating-point heights" then applies to
(20056,19825) only.

CI lines (times here, PARI 2.17.4):
```
python3 -I experiments/r12c/close_18313_exact.py               # 42 s
python3 -I experiments/r12c/close_18313_exact.py --negative    # 115 s
python3 -I experiments/r12c/t11_theta.py "Sig+(18313,120)"     # 125 s
python3 -I experiments/r12c/t11_theta.py --negative            # 16 s
```

## Item 3: experiments/roadmap-i/i8 (tier-A order and merge)

- **The 387** (`z21/my_tierA.py`, my own parse of modp_classes.txt, my own trial-division test for a prime = 5 mod 8
  to an odd power, partner (m+n):(m-n) halved when both odd): 387 of the 3,876 lines kept, the same lines in the
  same order as i8_tierA.txt (diff empty); 387 distinct ratios; per label 59, 3, 208, 117. Holds. The column
  "passes itself but its partner does not" is 0 throughout, as it must be (m^2+n^2 and the partner's have the same
  odd part, and the classes are partner-invariant); a reader may find the column puzzling: [nit] say so in i8_tierA.py.
- **Per distinct case**: 186 of the 387 ratios come in 93 partner pairs, so the 387 are 294 cases up to the partner
  map (1,636 of the 4,284 tuples are on such pairs). The two rank-0 exclusions, (16569,367) by E_08 and (8468,8101)
  by E_LU, are one partner pair. [fix] i8_tierA_summary.txt / the note: add "(294 classes under the partner map; the
  two rank-0 ratios are partners)".
- **The merge, recomputed from i8_tierA_done.jsonl** (my script, not i8_checkpoint): 387 records, the 387 tier-A
  ratios exactly; 4,284 tuples, 4,284 distinct (ratio, tau); verdicts pairing 4,282, neither 2, nothing else;
  386 ratios fully pairing-killed; per curve 08:2938 0L:4157 0U:4157 8L:4157 8U:4157 LU:2266; killed only on mixed
  curves 584; killed_by, pairs and verdict mutually consistent in every record (0 mismatches); the tuple sets equal
  i2_residual.jsonl's at all 387 ratios, with the same killing primes (0 of 4,284 differ); rank0 records only at
  (16569,367) (08) and (8468,8101) (LU), bound 8 = torsion 8, complete, t in {0, +-1, inf}. All numbers of
  i8_tierA_summary.txt and of the CP2 note's B section hold. i8_tierA_merge.py itself cannot be rerun (it reads the
  session's worker files): agreed, not a CI line.
- **(58391,4960) passes tier A** (no class among the 484 for it or for its partner (63351,53431); m^2 + n^2 =
  3434110481 is prime and = 1 mod 8). Holds.
- **Its pairing tests rerun** (`z21/i8rerun/rerun_58391.py`: i8_pairct.analyse on I2's record, PARI 2.17.4, 55 s):
  check_record passes, and the record is identical to the merge record (2 tuples pairing-killed on 0L, 0U, 8L, 8U;
  2 "neither", 08 to 8U "kernel", LU "image"). Holds.
- **Its residual set, independently** (`z21/my_58391.py`, my exact local sets, four classes, class map dL -> sqf(2dL)
  to tuple_descent's conventions): the bad primes (t10's definition, the three largest, 3434110481 and two of 18
  digits, skipped because my enumeration is linear in p, which can only enlarge the set) leave exactly I2's four
  tuples; 29 removes the two with kill 29; **37 removes all four**. So the two "neither" tuples are removed by the
  local four-class test at the good prime 37: the ratio is excluded by the descent itself (computed, exact; I2, and
  my reimplementation), and the pairing simply does not reproduce that removal. [fix] The CP2 note's "It is closed
  (conditional, rank 1) by E and Sig- ..." reads as if that were the closure; it is a second route.
- **The Demjanenko-Manin route for (58391,4960)**: neither_log.txt's line has no committed record (neither/ holds
  dm/epm/ri files for (18313,120) and (20056,19825) only, and no script in the bundle writes neither_log.txt). I
  reran experiments/census2000/dm_pari.py on it (36 s; `z21/dm58391/out.jsonl`): closed on E (rank [1,1], amax 28,
  115 candidates), Sig- ([1,1], amax 57), D1 and Sig+ of (63351,53431) ([1,1]); E-partner, Sig--partner, D1, Sig+
  have rank bounds [1,3] or [2,2] ("rank not 1"). So the log line reproduces. Its status is that of dm_pari: rank 1
  from PARI's ellrank, the generator "saturated at primes <= 1000 (conditional)" by PARI, floating-point heights; the
  note says only "conditional, rank 1". [fix] commit dm_58391_4960.jsonl (and its producer) and say the conditions.

Replacement for the CP2 note, B, second bullet group (and for any LEDGER text drawn from it):

> - The one "neither" ratio is **(58391,4960)**: two tuples that the pairing leaves (08 to 8U "kernel", LU "image").
>   The four-class local test removes them at the good prime 37 (I2's residual; a review's separate implementation
>   agrees), so the ratio is excluded by the descent; the pairing does not account for that removal. A second route,
>   conditional on rank 1 by PARI's ellrank, PARI's saturation at primes ≤ 1000 and floating-point heights:
>   Demjanenko–Manin on E and Sig− of (58391,4960) and on D1 and Sig+ of its partner (63351,53431)
>   (`dm_pari.py`; record to be committed). It is the only tier-A line in `neither/neither_log.txt` (6 lines in all).
> - The 387 tier-A ratios are 294 cases up to the partner map. Two of them, the partners (16569,367) and (8468,8101),
>   are also excluded by a pair curve of rank 0 (E_08, E_LU) on its own.

Verdict item 3: **holds with gaps** (counts all hold; the gaps are the missing DM record for the one tier-A "neither"
ratio, the unstated conditions of that route, and the framing that hides that the ratio is already excluded by the
good prime 37).

CI: none new (the merge needs the worker files). Possible: `python3 -I experiments/roadmap-i/i8/i8_tierA.py`
(prints `# matches`; about 100 s here, mostly 3,876 factorisations by sympy) — I did not run it in place; my
recount reproduces its output.

## Item 4: experiments/roadmap-i/i1/i1_negative.py

The only change from main is `sys.path.insert(0, HERE)` (line 12), HERE the script's own folder. Under
`python3 -I` it prints `# matches` (5 s; also from cwd /tmp, 6 s): the forged survivor (308,185) refused, the forged
table at p = 5 for (7,1) refused, the phantom (204724,97893) not emptied. i1_hunt.py's import runs only argument-free
setup (its main is guarded; it writes only with --write). **Holds.**
CI line: `python3 -I experiments/roadmap-i/i1/i1_negative.py   # 5 s`

## Further checks (05:35-05:45 UTC)

- `python3 -I experiments/r12a/local_bf.py --mutation`: 159 s, `# matches` (46 of 76 unscaled sets smaller than the
  literal ones; no end result changes at the nine). Holds.
- `python3 -I experiments/roadmap-i/i8/i8_tierA.py`: 2 s, `# matches`.
- **Per-prime allowed sets compared as sets** (`z21/cmp_sets.py`): local_bf's `allowed_set` (codes) against my
  `allowed` (labels) through a label-to-code bijection (built from sampled values at 2 and inert p, from the formula
  with the two iotas matched at split p, and checked against sampled values there). First run, primes <= 70 and the
  bad primes with p^N <= 5*10^7: (609,200) and (440,279), both systems, 21 and 20 primes each: **equal at every
  prime**. All nine ratios at primes <= 200: running, see below.
- **DM candidates of (18313,120) re-enumerated** (`z21/my_dm18313.py`): aG + eps T for a <= 52 with PARI's group
  law (exact rationals), the special X and the roots of x(P + T) = g(x(P)) by PARI's nfroots, z = z0 + A/X,
  t + 1/t = z, my own test of F0, F8, L, U: 107 candidate X (108 with the point at infinity, z = z0, as the script
  counts it), no t with the four corners square, degenerate or not (t = 0, +-1 are not solutions here: S and S/2 are
  not squares). Holds.
- **Per-prime sets, all nine ratios** (`z21/cmp_sets_nine.txt`, 388 s): both systems, every prime <= 200 and every
  bad prime (47 or 48 per ratio and system): local_bf's allowed set equals mine as a set at every prime compared.
  Skipped only the disc-partition primes 521^3, 641^3, 1061^3 (local_bf's literal range ends at 5*10^7); there my
  full descent (1a) runs them, and they are beyond the last change.
- (18313,120): PARI's ellisomat gives an isogeny class of 2 curves, both with torsion Z/2, so "no curve of the class
  has full rational 2-torsion" (NOTES_R12C.md) holds.
- [fix] NOTES_R12C.md, "All three "neither" ratios of I8 lie in the 484 residue classes ... This closure adds nothing
  to the census." is stale after checkpoint 2. Replace by: "The three "neither" ratios of I8's lines 1–360 (run 11),
  (18313,120), (18433,18193), (20056,19825), lie in the 484 residue classes (at 257, 439 and at 47, 263), so they are
  already excluded at tier A, and this closure adds nothing to the census. Of the six ratios in
  `neither/neither_log.txt` at checkpoint 2, one, (58391,4960), passes tier A; it is excluded by the four-class
  descent at the good prime 37."
- [nit] i8_tierA_summary.txt line 3 "ratio excluded by a rank-0 pair curve 0" next to line 9 "ratios that a pair
  curve of rank 0 excludes on its own ...: 2" reads as a contradiction; the first counts tuple verdicts (the pairing
  verdict takes precedence), the second ratios. Say so.

## Final

Written by an AI model (z21), not read by a person. 05:45 UTC.

| item | verdict |
|---|---|
| 1. r12a local step, nine ratios, both systems | **holds** (four implementations now agree prime by prime; gaps are nits) |
| 2. r12c (18313,120)/(18433,18193) | **holds**, status "conditional on Fisher's Lemma 2.2 / Θ'₃ as t11 implements them", plus quoted Silverman and CPS bounds; two wording errors (K, B_inf), NOTES.md damaged, one stale sentence |
| 3. I8 tier A and merge | **holds with gaps**: every count recomputed; (58391,4960) is excluded by the good prime 37 already; its DM record is not committed and its conditions are not stated |
| 4. i1_negative.py | **holds** (`# matches` under -I, 5 s) |

Not checked: Θ'₃ itself (only re-run); the CPS theorem (quoted, numerically consistent); the sets D_j (shared
specification); i8_tierA_merge.py (needs the worker files); local_bf's disc partition against a literal list at
521^3, 641^3, 1061^3 (both infeasible and irrelevant to the end result).

My scripts and outputs: /home/claude/conductor/z21/ (my_local.py, my_five.txt, my_four.txt, cmp_sets.py,
cmp_sets_nine.txt, my_18313.py/.txt, my_dm18313.py, my_tierA.py, my_tierA_kept.txt, my_58391.py,
i8rerun/rerun_58391.*, dm58391/out.jsonl, times_z21.txt).
