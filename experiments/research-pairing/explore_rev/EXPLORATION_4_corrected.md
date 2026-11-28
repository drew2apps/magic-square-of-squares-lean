Written by an AI model, not read by a person.

# Exploration 4: the pairing on all 937 ratios, the surviving shape, root numbers (2026-11-27), corrected after reviews z15, z14, z16

Tier D. Corrected copy of `../explore4/EXPLORATION_4_2026-11-27.md`. Sections 1 to 4 and 6 were reviewed by the AI
reviewer z15 (`reviews/review_z15.md`), section 5 by z14 (`reviews/review_z14.md`); the context paragraph below is
from z16 (`reviews/review_z16.md`). Not read by a person. Nothing here is proved unless a line says so. No counts
change. Nothing was published. Scripts and outputs: `../explore4/`. Every change is listed in `CHANGES.md` and
marked "[z15]", "[z14]" or "[z16]" here.

**Context [z16, z15].** The 937 ratios of this note are ratios of the **four-form system** (`F0, F8, L, U` squares;
the centre `F4` is not used). They are not candidates for a magic square of squares in general: 866 of the 937 are
excluded at tier A (844 lie in the 484 residue classes of the census's first stage, 318 have a prime `≡ 5 (mod 8)`
to an odd power in `m² + n²`), and that includes all five ratios with a surviving tuple below. On the other 71
every residual tuple is killed by the pairing (decided by the repository's own pairing code at all 71, z15). So
nothing in this note touches an open case of the magic square for `m ≤ 15000`; it is about the four-form system.

## 1. The pairing run on every ratio the bad primes leave open (m <= 15000)

Population: the repo's lists of non-degenerate ratios that keep a class after the first stage of the four-form
class descent ([z16] the "class-keeping" ratios of `COMPLETE.md` §7, built from all coprime ratios; this is not the
census's stage 1):
997 with m <= 5000 and 8,739 with 5000 < m <= 15000 (9,736 in all).

| stage | m <= 5000 | 5000 < m <= 15000 | all |
|---|---|---|---|
| ratios | 997 | 8,739 | 9,736 |
| bad primes alone leave no tuple (repo lists) | 896 | 7,903 | 8,799 |
| bad primes leave tuples | 101 | 836 | 937 |
| ... and every tuple is killed by the pairing on a pair curve | 100 | 832 | 932 |
| ... a tuple survives all six pair curves | 1 | 4 | 5 |

`pipeline.py` takes the residual tuples from the repo's own code (`tuple_descent.magic`, `exact_local.allowed_at`,
`exact_local.join`) and applies the general Cassels pairing (`cassels.py`, `sel.py` of exploration 3) on the six
pair curves. The pilot had run 201 of these 937 ratios.

Checks:
- On the pilot's 201 ratios: 1,766 tuples, 10,596 (tuple, curve) decisions. Mine and the pilot's agree on all:
  8,930 killed by both, 1,666 killed by neither.
- All 6,904 residual tuples map into Sel^2 of all six curves (0 outside).
- Killed per curve: E_08 4,580; E_LU 3,122; each mixed curve 6,587. Killed on E_08 or on E_LU (at least): 5,864
  of 6,904. ([z15] The first version said "alone", which reads as "only there".)
- [z15] Recomputed: the residual sets with the repository's code alone are identical at 937 of 937 ratios (6,904
  tuples). The repository's own pairing code (`t10_pairct`) was rerun at 174 ratios, 172 outside the pilot: 7,980
  (tuple, curve) decisions, 0 disagreements with this note (4,931 distinct (ratio, curve, class); 1,541 with the
  four mixed models merged).

The five ratios with a surviving tuple (`surv.txt`):

| ratio | m^2+n^2 | surviving tuples | rank bound E_08 / E_LU (Sel^2 minus pairing; PARI agrees) | repo's kill |
|---|---|---|---|---|
| (3320,2303) | 2621 * 6229 | (2,1,1,635399), (2,1,1270798,2) | <=1 / 0 | good prime 29 |
| (5623,1017) | 2 * 2621 * 6229 | (2,1270798,1,2), (635399,1,1,2) | 0 / <=1 | (partner) |
| (9113,3200) | 17 * 5487457 | (1,2,511,1759), (1,2,3518,1022) | <=2 / <=1 | good prime 37 |
| (12313,5913) | 2 * 17 * 5487457 | (1022,3518,2,1), (1759,511,2,1) | <=1 / <=2 | good prime 37 |
| (14903,9696) | 5^2 * 12644473 | (1,2,10414,49198), (1,2,24599,5207) | <=2 / 0 | good prime 37 |

The first two are the pilot's exceptions. The other three are new; the pilot had not sampled them.
(9113,3200) and (12313,5913) are partners under (m,n) -> (m+n, m-n). The partner of (14903,9696) is
(24599,5207), outside the range. The census already closes all five with good primes; this run only asks
whether the pairing can replace the good primes.

[z15] In the table, the first version gave "good primes 17, 29" for (3320,2303); 17 is in the ratio's kill set but
kills neither survivor, the least killing prime is 29 for both.

[z15] **Rank 0 of a pair curve (replaces the first version's note).** "A pair curve of rank 0" describes three of
the five ratios for certain (given the repository's pairing code), and possibly all five:
- (3320,2303): `E_LU` has bound 0; (5623,1017): `E_08` has bound 0 (the pilot's mechanism; torsion `ℤ/4 × ℤ/2`).
- (14903,9696): `E_LU` has `dim Sel² = 6` and pairing rank 4, so rank 0 (PARI: [0, 0]); its torsion is
  `ℤ/4 × ℤ/2`, so the curve `y² = F_L·F_U` has exactly the 8 obvious points over `t ∈ {0, ±1, ∞}`, where `F_0(±1) = C`
  and `F_L(0) = 2C` are not squares (`C = 5²·12644473`). So this ratio has no four-form point by rank 0 of `E_LU`.
- (9113,3200) and (12313,5913): the curve that carries the non-torsion ghost class (`E_08`, resp. `E_LU`) has root
  number +1 and bound 2, so rank 0 or 2, **not decided** (PARI's `ellrank` at effort 3 to 5 finds no point); the
  other curve has root number −1 and bound 1. The first version's "neither `E_08` nor `E_LU` has rank 0" is not
  established.
The ghost shape of section 2 also fits all five; it is not the only description.

## 2. The shape of a surviving tuple (an observation on this data)

For a tuple (d0,d8,dL,dU) put a = sqf(mn d0 d8) (its class on E_08 is (1,a,a)) and
b = sqf((m^2-n^2) dL dU) (its class on E_LU, after the 4-torsion shift, is (1,b,b)).

Tested (`analyse2.py`, 6,904 tuples at 937 ratios): all 10 surviving tuples have
(a,b) = (sqf(2mn), 1) (shape S1, 6 tuples) or (a,b) = (1, sqf(2(m^2-n^2))) (shape S2, 4 tuples); no tuple of
another shape survives in this data.

[z15] **How much evidence this is: a real but weak regularity (p about 0.07 to 0.2), seen in 3 independent
instances.**
- The 10 tuples sit in 5 symmetric pairs at 5 ratios, and the two partner pairs share their curves, so there are
  3 independent instances.
- At 4 of the 5 ratios the residual set has exactly 2 tuples, both of ghost shape (228 ratios have such a set):
  any survivor there has the shape whatever the pairing does. At (14903,9696) all 8 residual tuples have
  `a = sqf(2mn)`; the 4 with `b = 24599` are killed on `E_LU`, which has rank 0, and 2 of the 4 of shape S1 survive
  the mixed curve. So at every survivor ratio the shape is forced before the mixed curve acts.
- The only real test is at the level of ratios: tuples survive `E_08` and `E_LU` at 217 ratios, only ghost tuples
  at 119, only others at 88, both at 10. All 5 survivor ratios are in the first group. If survival were
  independent of shape the chance would be `(129/217)^5 = 0.07`, or `(129/217)^3 = 0.21` counting partners once.
- At tuple level: 10 of 486 ghost tuples and 0 of 554 other tuples that reach the mixed curve survive; because of
  the pairing-up above this overstates the evidence.
- Half of the shape is automatic for one curve: `a = 1` is the trivial class on `E_08` and `b = 1` a torsion class
  on `E_LU`, never killed there (0 of 6,904).

These are exactly the E_08 and E_LU classes of the degenerate solutions (`ghost.py`, 13 degenerate ratios; [z15]
derived by hand, and checked on all 910 degenerate ratios with m <= 3000: 1,068 solutions of shape S1, 752 of S2):
at a square-type ratio the solutions t = +1, -1 have (a,b) = (sqf(2mn), 1); at a twice-square-type ratio the
solutions t = 0, infinity have (a,b) = (1, sqf(2(m^2-n^2))). On E_08 the class (1,2mn,2mn) is the class of the
rational 4-torsion point times (C,1,C), C = m^2+n^2; it is a torsion class exactly when C is a square.

So a surviving tuple is a "ghost" of a degenerate solution: it has the E_08 and E_LU classes that a degenerate
solution would have, at a ratio where m^2+n^2 is not a square or twice a square. The (dL,dU) split is not
always the degenerate one (at (9113,3200) a factor 7 sits on the other side), so the mixed-curve classes differ.
[z15] "Ghost" is a name for the coincidence of the `E_08` and `E_LU` classes only. The same non-degenerate splits
occur at the pilot's degenerate controls (12,5), (17,7), (627,364), (991,263), each with 2 extra tuples of ghost
shape; the 10 survivors are the non-degenerate analogue of that.

Counts: 2,042 residual tuples at 499 ratios have the ghost shape; 2,032 are killed (1,556 on E_08 or E_LU,
476 only on mixed curves; see `analyse2.txt`), 10 survive.

What this means for (R) ((R): four-form solutions exist only at degenerate ratios). [z15] Three corrections to
the first version of this paragraph.
- It said the survivors are "the classes of the degenerate solutions themselves". Only their `E_08` and `E_LU`
  classes coincide with those; the mixed-curve classes differ, and at these ratios there is no degenerate
  solution.
- **At (3320,2303) and (5623,1017) the survivors' classes are classes of rational points on both `E_08` and
  `E_LU`** (z15: a point of infinite order of `E_08` at (3320,2303), found by PARI at effort 4 to 5 and checked on
  the curve, height 39.75; the class `(1, 19505)` is in the span of it and the torsion; carried to `E_LU` of the
  partner). So there they are not "ghosts", and no descent of any level on those two curves can remove them.
- It said a proof of "a tuple with trivial pairing on all six curves has the ghost shape" would "reduce stage 2 to
  one explicit class per ratio". There are two shapes, so up to two classes (one on `E_08`, one on `E_LU`); the
  ghost-shaped tuples at a ratio number 2 to 32, with different mixed classes; and the explicit class can be the
  class of a rational point, so the reduction would not by itself decide anything.
The observation is tested on 937 ratios (with the weight stated above), not proved, and there is no proof route.
By the context paragraph at the top it concerns the four-form system only.

## 3. The bad-prime laws are not linear (a negative result)

I had proposed to write the bad-prime laws as linear conditions. Tested (`analyse2.py`): the residual set of a
ratio is a coset of an F_2-subspace at 682 of 929 ratios (8 larger sets not tested) and is **not** a coset at 247.
[z15] Exact test on all 937: coset at 682, not a coset at 255 (the 8 untested sets are all non-cosets); 189 of the
255 fail already because the size is not a power of 2.
Sizes 6, 10, 12, 14, 18 occur (and 20, 22, 24, 28, 30, 34, 36, 40, ...). Reason: the local image of the genus-5
curve in the tuple group is a set, not a subgroup ([z15] confirmed at the odd bad primes: 4,514 of 13,003
non-trivial local sets are not cosets; `p = 2` not tested). Linearity holds only after mapping to a pair curve
(Sel^2 is a group). So the full-tuple stage cannot be a single matrix computation; on a pair curve the pairing is
bilinear ([z15] but the kill test is a pairing against Sel^2, not a linear condition on tuples). Every residual
set has even size ([z15] 876 of the 937 sets are invariant under a translation, 61 are not; the note gives no
reason for the evenness).

Failure rate asked for by the panel, on these lists: after bad primes 101/997 = 10.1% and 836/8,739 = 9.6%;
after bad primes and the six pairings 1/997 = 0.10% and 4/8,739 = 0.046%.

## 4. Root numbers: no correlation seen in the samples; they are the parity of dim Sel^2

`rootno.py`, `rootno2.py`. The root numbers (w(E_08), w(E_LU)) take each of the four sign patterns about a
quarter of the time in every population tested: class-keeping ratios m <= 5000 (997), a sample of 2,500 with
5000 < m <= 15000, 2,500 random ratios, 2,500 random ratios with a 2-adic point, and the 937 ratios with residual
tuples (230 / 216 / 242 / 249). w(E_mix) is +1 at 493 and -1 at 444 of the 937 (1.6 standard deviations).
Having residual tuples does not select a parity in these samples.
[z15] Three corrections. (i) The first version ended "Parity gives no handle on (R)"; the data cannot carry that:
there are 5 survivor ratios, so nothing can be tested about survivors. (ii) The root number is
`(−1)^(dim Sel² − 2)` at all 937 × 6 curves (the 2-Selmer parity theorem), so it carries no information beyond the
dimensions the pipeline already has. (iii) On the complete lists instead of samples there is a small, statistically
visible departure from a quarter each: `χ²(3) = 8.50` on all 9,736 (p about 0.04) and 10.93 on the 8,799 without
residual tuples (p about 0.012), an excess of the pattern `(w_08, w_LU) = (−, +)` (2,550 of 9,736 against 2,434
expected). All counts of `rootno.txt`, `rootno2.txt` reproduce.

## 5. Mixed curves: class constants, and the first step of a proof of the Redei form

Class constants (`kappa.py`, all 6,776 pilot lines, 1,694 per curve name; [z14] the four names are one curve, and
the unit of evidence is the (ratio, curve name) block: 784 blocks of 196 ratios; outside the pilot z14 found the
same constants on 80 of 80 blocks of 20 ratios; tested, not proved): the class of a tuple on a mixed curve is
(2, kappa d_j d_k) at (e1,e2), with kappa = sqf(mn(m^2-n^2)) for 0L and 8U and 2 sqf(mn(m^2-n^2)) for 0U and 8L.

Lemma (proved; one line of algebra, checked by `tangent_norm.py`). On the conic u1^2 - d u3^2 = c T^2 with a
point Q = (q1,q3,qT), the tangent form L(P) = q1 u1 - d q3 u3 - c qT T satisfies, for P on the conic,

    L(P) = - N( qT (u1 + sqrt(d) u3) - T (q1 + sqrt(d) q3) ) / (2 qT T),     N = norm from Q(sqrt d).

Consequence (given Cassels' theorem and the product formula; the constant -2 qT drops out): for classes
a = (1,d,d), b = (1,beta,beta) on E_mix,

    <a,b> = prod_v ( N(w_{2,v}) N(w_{3,v}), beta )_v ,

where w_{2,v}, w_{3,v} are the differences "local point minus global point" on the two norm conics
u1^2 - d u3^2 = 2 R+ and u1^2 - d u2^2 = 2 R-. The product (u1 + sqrt(d) u3)(u1 + sqrt(d) u2) has norm 4W,
W = R+ R-. [z14] The lemma and this consequence are correct (given Cassels' formula). The first version went on:
"This is the shape of the Redei symbol [d, W, beta]", and the form of exploration 3 "would then follow from Redei
reciprocity". That step does not exist yet: `w_{2,v}`, `w_{3,v}` are local elements (values at a local point), so
no product formula collapses the right side; one needs every local factor, at the places above 2, infinity, d,
beta, AB and the primes of the conic points, and Stevenhagen's paper states no product formula of this kind.
Not done: all of that; the minimal-ramification condition; classes with first component not 1 (which is every
tuple class: first component 2).

## 6. What I did not do

- The point search on the 4-coverings for (627,364).
- Sel^2 as a full matrix for classes with b_r not 1.
- The pairing on the three genus-3 quotient curves E1, E2, E3 at the five ghost ratios (the class map from tuples
  to those curves is not worked out). This is the natural next test: does any quotient kill a ghost tuple?
- A 4-descent on E_08 at the ghost ratios. [z15] Pointless at (3320,2303) and (5623,1017) (the classes are classes
  of rational points); useful only at the three ratios whose ghost-carrying curve has root number +1 and bound 2,
  and only if that rank is 0.
- [z15] Also not done in the first version: a rerun of the repository's own pairing code outside the pilot (done by
  z15, section 1); a test of the survivors' classes against rational points (done by z15, section 2); the rank-0
  mechanism at (14903,9696) (section 1); timings (z15: the repository's `t10_pairct` takes a median of 15 s of CPU
  per ratio, the session's `cassels.py` 0.1 to 0.3 s).

## Files in explore4.tgz

pipeline.py, analyse.py, analyse2.py, surv.py, ghost.py, kappa.py, rootno.py, rootno2.py, tangent_norm.py,
their .txt outputs, out_997.jsonl, out_15000_0.jsonl, out_15000_1.jsonl, survivors.json, and copies of cassels.py,
sel.py, and the three ratio lists used as input (g2_*.txt, copied from the repo's stage-2 lists).
pipeline.py needs the repo (MSS_REPO); analyse.py needs the pilot files for the comparison.
