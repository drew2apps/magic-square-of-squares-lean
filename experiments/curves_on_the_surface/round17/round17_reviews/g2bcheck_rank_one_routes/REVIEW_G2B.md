Written by an AI model, not read by a person.

# REVIEW_G2B: hostile review of `round17_rank_one_routes` (RANK_ONE_ROUTES.md, G2B-0 to G2B-6)

**Verdict: NOT BROKEN, with 9 corrections** (0 errors affecting a theorem; 1 error not affecting a theorem;
3 gaps, 2 of them closed here; 5 wording). Sub-agent g2bcheck, round 17, 30 November 2026. I did not see how the
work was produced. Everything below was redone with my own code (`check_*.py`, no import from the folder under
review; PARI through cypari2, sympy). "Confirmed" means: recomputed by me and equal.

## What I re-derived and could not break

- **Maps and curves (check_identities.py, 27 of 27 identities).** For V/W, E+ (E- by symmetry) and D: both maps
  land on the same Weierstrass equation (the same curve, not a twist and not an isogenous curve); the relations
  `X' = (m^2/n^2) X`, `X X' = c^2`, `X + X' = A` hold; the 2-descent classes are `(2,2,1)`, `(2,1,2)` for V,
  trivial for W, `alpha = S^2 F0`, `S^2 F8/t^2` for E+, `alpha ~ F0F4`, `F8F4` for D. The E+- quadratic factor has
  discriminant `-64 m^2 n^6 (m^2-n^2)^2 < 0`: exactly one rational point of order 2.
- **Logic of G2B-1 (V), the "empty list".** Redone by hand. Under (H1) the Kummer map is injective on the 8
  classes of `<G> + V[2]`, so `phi1 = aG` and `phi2 = a'G + T0` exactly, `a, a'` odd, no further torsion
  ambiguity. `|a| = 1` gives `2n^2 t^2 = 2n^2`; `|a'| = 1` gives `X(phi2) = X(G+T0) = 2m^2`; `|a| = |a'|` gives
  `phi2 = +-phi1 + T0`, `X^2 = 4n^4`; all force `t^2 = 1`. Distinct odd `|a|, |a'| >= 3` need
  `|a^2 - a'^2| >= 16`. So with `K_V < 16` strictly there is nothing to compute. **I found no hole.** The
  equal-multiples case does force a degenerate point, as claimed.
- **Logic of G2B-2, 3, 4.** W: both images are in `2W(Q) = <2G_W> + <T0>` under (H1) (the analogue of "odd" is
  "even, with only `T0` as torsion ambiguity", and it is proved, torsion `Z/4 x Z/2` included). E+-: kernel of
  `alpha` on `<R> + <T>` is `<2R> = <Q0>` under (H1'); no torsion ambiguity. D: kernel is `<G_D>`; no parity
  constraint, hence the longer list. Height comparison terms are right for each relation:
  `h((m^2/n^2)X) <= h(X) + 2 log max(m,n)`, `h(c^2/X) <= h(X) + 2 log c`, `h(A - X) <= h(X) + log(|A|+1) <= h(X) + log 2|A|`.
- **Lists (check_lists.py).** From the thresholds: V 0, W 1 (`{1,2}`), E+- 13, D 13 unordered pairs. Confirmed.
- **Polynomials over Q(T) (check_lists.py, 157 s).** W: all 8 combinations of order and of the translates
  `eps, eps'` by `T0` (the note reduces them to 4 polynomials); E+, E-: 13 each; D: 13. All 47 numerators are
  non-zero; the degrees equal the note's (36, 36; 24..492; 16..720); rational roots: none, except `T = 0, +-1`
  for D (3,1), (5,3) (as the note says) and for two W cases in my normalisation (finding 7). Independent
  certificate: after removing `T, T-1, T+1`, each of the 47 has no root modulo some prime `p <= 19`.
- **Normalisation and constants (check_misc.py (c)).** 864 points `jG + torsion`, `j <= 12`, 5 routes, 6 ratios:
  0 violations of `-U <= h(X) - hhat <= B`; worst use of the margin 56 %. A factor-2 error in the normalisation of
  the canonical height would show at `j = 12`; it does not. `G2B_routes.BU` is the general-model form of
  Silverman's bound (with the `b2` term), on the model on which `X` and the relations live (not the minimal one).
- **25+ ratios (check_ratios.py; 26 pairs x 5 routes = 130 rows).** Upper rank bounds, root numbers, torsion,
  `hhat(section)` (to 1e-6), `K` (to 1e-3): **130 of 130 agree** with `K_*.jsonl`. No section is divisible modulo
  torsion by a prime `<= 47` other than the expected 2 for E+-. Lower bounds: see finding 1.
- **Coverage (check_counts.py, on their data).** Rank bound 1: 1,014 / 1,021 / 747 / 753 / 699 for `r <= 120`
  (1,019 / 1,025 / 750 / 755 / 701 with the 11 extra pairs); applicable = the same sets; union 2,380 of 2,930;
  `K` ranges as stated; the 11 pairs and the 4 pairs route by route as in section 5 (9 of 11, 3 of 4). Confirmed.
- **Generic ranks (check_gt.py).** The Gusic-Tadic criterion holds at V (7,4), W (6,1), E+ (6,1), E- (7,4),
  D (7,6), E_mix (7,6) and (12,1) (my own factorisation and subset test); PARI's upper bounds there are 1, 1, 1,
  1, 1, 3, 3. Theorems 1.1 (full 2-torsion) and 1.3 (one point of order 2) of arXiv:1409.7189 say what the note
  quotes (ar5iv page read by me, first 100,000 characters only).
- **G2B-0 (check_frob.py, check_frob2.py).** At 4 ratios, 10 primes each: 1,040 traces of `hyperellcharpoly`
  equal my naive point counts; elliptic dimension `<= 29`; per quotient the bound is 2 for `084, 08L, 08U, 0LU,
  8LU, 4LU`, 0 for `04L, 04U, 84L, 84U, 084LU`, 1 for `084L, 084U, 04LU, 84LU`, 3 for `08LU`, and the same over
  primes split in `Q(i)`, `Q(sqrt 2)`, `Q(sqrt -2)`. At (12,5) and (17,7), 25 primes 503..659: multiplicity bounds
  2 (V), 2 (W), 2 (`E_a`), 2 (partner `E_a`), 2 (E+), 2 (E-), 2 (D), 4 (`E_mix`), 1 (`E_08`), 1 (`E_LU`): the
  table's values for the 10 classes I tested.
- **(90,17).** Root numbers of V, W, E+, E-, D, `E_a` (both types), `E_mix`: all +1 (check_misc.py (b)). Confirmed.
- **V and W at every ratio.** `G` (resp. `G_W`) is outside `2E(Q) + torsion`: the class argument is right. Torsion
  over the 737 pairs with `r <= 60`: `Z/2 x Z/2` for V and `Z/4 x Z/2` for W in every case.

## Findings

1. **Error not affecting a theorem (reproducibility; G2B_K.py, G2B_ranks.py, data files, section 5).** PARI's
   lower bound `lo` of `ellrank` depends on the random state. Evidence: (i) E+ at (61,54) gives `[0,2]` or `[2,2]`
   over 6 seeds (check_gt.py (b)); (ii) their own files `K_left.jsonl` and `K_2_120_*.jsonl` disagree in `[lo, hi]`
   at **12** (pair, route) rows of their overlap (check_counts.py); (iii) my run differs from theirs in `lo` at
   **14 of 130** rows. All upper bounds agree. So the docstrings' "Deterministic" is false for `lo`, and the bounds
   printed in section 5 for (90,17) (`E+ [2,4]`, `E- [2,2]`, `D [0,2]`), (61,54), (349,116) and in
   `G2B_coverage.txt` part C are run-dependent (the session's rule 3 forbids printing such facts). No theorem and
   no count of "applicable" uses `lo` (I checked: on every row with `hi = 1`, `lo = 1`). *Fix:* call `setrand` with
   a fixed seed before each `ellrank`, or store only `hi` and the root number; in the text quote upper bounds only.
2. **Gap, closed here (G2B-5, "generic rank of `E_mix` exactly 3").** The upper bound is taken on the model
   `y^2 = x(x - 2(C^2-AB))(x - 2(C^2+AB))`, the three sections live on `Jac(y^2 = F0 L)`, and the note links the
   two only by "same isogeny class" at three ratios. I checked that the two curves are **isomorphic over Q(T)**
   (`c4, c6` test, check_misc.py (a)), and that `F0 L` is a square in `Q(T)` at `t = +-1, m/n, (m+n)/(m-n)`.
   With this the statement stands as "proved given Gusic-Tadic Theorem 1.1 and PARI's `ellrank` upper bound at
   (7,6)". *Fix:* add the isomorphism over `Q(T)` to `G2B_generic.py` and to the statement's dependencies.
3. **Gap, closed here (proof of G2B-4, step 3).** The cases `a = 0` and `a' = 0` are not treated. They are
   impossible: `phi_i = O` means `x = -1`, i.e. `t^2 = -1`. One line to add. (The 13 pairs with `a' = 1` are
   redundant with the direct argument; harmless.)
4. **Gap (G2B-0, method of the upper bounds).** "13 good primes each" does not by itself bound a multiplicity:
   with the 10 smallest good primes I get bounds of 3 to 6 for classes of multiplicity 2 (few possible traces,
   forced 2-torsion congruences; check_frob.txt), and even single primes near 600 show up to 10. The table is
   sound only because (a) the per-quotient elliptic dimension is pinned by a prime with no small factor and
   (b) the classes among the 29 explicit curves are separated (their `ellisomat`). *Fix:* state (a) and (b) as
   the method; say "computed at 8 ratios" wherever the exact multiplicity (not the proved lower bound) is used.
5. **Wording ("closed", "left"; section 5).** "At these 2,645 pairs the ratio is closed without the class step",
   "2 of 2,930 are left", "1 is left" rest on PARI's rank bound and on saturation tested at primes `<= 19` only
   (and for `E_a` on round 16's table). The first paragraph and section 6 say this correctly ("applies";
   "reached, not closed"); section 5 should use the same words: "has a candidate rank-one route". Certified
   closures claimed: route V at 8 pairs (and (56,5)); I did not re-verify those certificates (see below).
6. **Wording (table reading 2, "proved from the table").** The table's exact multiplicities and the statement
   about `Q(i)`, `Q(sqrt 2)`, `Q(sqrt -2)` are computed at 8 ratios. "The quadratic fields give nothing new" is
   therefore "proved given the table at the ratio in question", not "proved".
7. **Wording (G2B-2, "no rational root at all").** This depends on how denominators are cleared. Writing the two
   mixed cases as `n^2 m^2 n^2 / X_4 - m^2 X_2` (and the mirror), the numerators have degree 42 and the roots
   `T = 0, +-1`. They are bad fibres, so the theorem is unaffected. *Fix:* "no rational root off `T = 0, +-1`",
   and say that the four polynomials cover all 8 combinations of order and `T0`-translates (they do).
8. **Wording, in the note's favour (G2B-2, "given that the 2-power torsion is `Z/4 x Z/2` (computed per
   ratio)").** This is provable at every twice-square ratio: a point of order 8 needs `T4` or `T4 + T1` in
   `2W(Q)`; the class of `T4` is `(mn, m(m+n), n(m+n))`, trivial only if `m, n, m+n` are squares, which with
   `m^2 + n^2 = 2k^2` is the same quartic the note already quotes; `T4 + T1` has abscissa `-mn < 0`. With Mazur's
   list the torsion is exactly `Z/4 x Z/2`, so "rank `W >= 1` at every twice-square ratio" needs no computation.
   For V the note's argument is complete once one adds that points of odd order lie in `2V(Q)`.
9. **Wording (dependencies).** G2B-1..4 are "proved given Silverman 1990, Theorem 1.1" and nobody in this chain
   opened that paper (the note says so; neither did I: a web search returned no text). The formula used agrees
   with my recollection of the general-model statement and with 864 numerical tests. Every "generic rank exactly"
   statement and every coverage count rests on PARI's `ellrank` upper bound; the note says so in each place I
   looked, and (321,64) is correctly labelled "given PARI's rank bound".

## Per-ratio hypotheses, as I read them (all are in the statements)

V: (H1) `V(Q) = <G> + V[2]` (rank 1, no 3-torsion, `G` saturated), (H2) `K_V < 16`. W: (H1) with
`<T4> + <(-m^2,0)>`, (H2) `K_W < 5`. E+-: (H1) `E(Q) = <R> + <T>`, `2R = Q0`; (H1') three non-squares; (H2)
`K_B < 20`. D: (H1) `E(Q) = <G_D> + <T1>`; (H1') `alpha(T1)` a non-square; (H2) `K_D < 20`. Full saturation is a
real hypothesis: if the section were `N` times a generator the lists would change.

## Not checked

The exact certificates of `G2B_demo.py` (repository routines `rank_second.py`, `lam_exact`, `saturation`): not
re-verified, so "closed with an exact certificate" at 8 pairs is taken on trust. `G2B_listcheck.py`'s 32,778
tests. The `E_a` counts (1,559; 2,645; 2,761), the pair-curve counts of G2B-6 (1,286) and `ranks_pc_*.jsonl`.
The other 6 of the 16 classes of G2B-0 (`D2T`, `D1a-c`, E+- of the other type) and the twist statement.
`UNIFORM_RANK.md` Lemmas B, D (used for (H1')). The fitted asymptotics of `K`. Silverman 1990, Serre, Demjanenko,
Manin: not opened. Gusic-Tadic: only the first part of the ar5iv page. The Demjanenko-Manin statement for
`E_mix` (the note itself marks it as an obstacle). Nothing in Lean. Time box: 90 minutes.

## Files (all in this folder)

`check_identities.py/.txt` (sympy, 2 s), `check_lists.py/.txt` (157 s), `check_ratios.py/.txt` (takes the data
directory as argument; ends `# DIFFERS` because of finding 1), `check_counts.py/.txt` (data directory as
argument), `check_gt.py/.txt`, `check_misc.py/.txt`, `check_frob.py/.txt` (small primes: shows finding 4),
`check_frob2.py/.txt` (25 primes above 500).
