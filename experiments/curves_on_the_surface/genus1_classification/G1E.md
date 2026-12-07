Written with Claude (an AI model) for this project (agent g1e). Run 20 research agent, 2-3 December 2026 (UTC).
Nothing here changes a census count. Nothing was sent anywhere. Status words follow the repository's tiers.
**Current status (release 0.8.5, `LEDGER.md` section "Genus 1, the classification", the authority):** Theorem G1E,
G1E-12, Lemma LC and the written proof chain below are **tier C**: a written proof whose computational steps are exact
scripts, checked by the separate AI reviews REFG1E and REV25-A; no person has read it. The 1977-line run
(`RUN_1977.md`) and its passage from lines to curves stay tier D. This file was first written at tier D, before the
reviews (sec. 14-16 record the history); the tier labels below are the current ones.

# G1E: the curves of geometric genus at most 1 on V~ (the rank locus over the generic line of a pencil)

## 0. Result

**Theorem G1E (tier C).** Let `k` be an algebraically closed field of characteristic 0 (for example `C` or `Qbar`)
and `C` an irreducible curve of geometric genus `g <= 1` on the minimal resolution `V~` (over `k`) of the surface `V`
of 3x3 magic squares of squares. Then the image of `C` in the plane is a point or one of the
13 special lines (the nine cell lines, `alpha = 0`, `beta = 0`, `alpha = beta`, `alpha = -beta`). Consequently:
if `g = 1`, `C` is one of the 16 curves over the centre line `E = 0`; if `g = 0`, `C` is one of the 256 exceptional
curves or one of the 128 conics over `alpha = 0`, `beta = 0`.

The proof uses **no degree bound** (neither G1-B nor Miyaoka's Remark G): it is route (a) of the brief, the rank
locus over the generic line of a pencil, made exact by Newton-polygon lower bounds (sec. 3) and one computation
modulo a prime (an upper bound, which needs no lifting). The per-line certificate (deliverable 1) is the same
argument for one rational line; 1977 such lines with G1-B give a second, independent passage from lines to curves
(`RUN_1977.md`), not needed for the theorem.

| id | statement | tier | rests on |
|---|---|---|---|
| G1E-LC | for every rational line `L` tested (in general position), `Z` over `L` lies over the 12 affine special points of `L` | C (the rule; each run on a line is a computation) | `line_cert.py`; Lemmas R, E, S (sec. 3) |
| G1E-GL | the same for the generic line of the pencil through `O = (2, 5)` over `K = Q(c)` | C | `generic_cert.py` (exact local data at > deg-bound specialisations + one mod-p gcd); Lemmas R, E, S, D |
| G1E-V | an irreducible plane curve whose tangent lift lies in `Z` is one of the 13 special lines | C | G1E-GL, sec. 5.4 |
| G1E | Theorem above | C | P1 (regularity: criterion `h1/H1.md` §1.1; three programs in this repository, a fourth by REV25-A), P2 (G1Z-1), G1E-V, P5 (`special_lines.py`; proved without the M3-12 paper in `h1/H1.md` §2) |
| G1E-12 | (by-product) every rational curve on `V~` is exceptional or one of the 128 conics: a second proof of M3-12's classification by a different route for the reduction to the 13 special lines (independent of the M3-12 paper since H1: P5 and the conics are proved in `h1/H1.md` §2) | C | the same chain with `g = 0` |

What a person must read is listed in the dependency table, sec. 8.

### 0.1 For the reviewer: the argument in ten lines, and where to attack

1. (P1) Nine explicit integer tensors `eta_1..eta_9` (round 17, `new24_exact.json`) are regular symmetric
   24-differentials on `V~` (criterion proved in `h1/H1.md` §1.1, Prop. 1.2; checked by three programs in this
   repository and a fourth by REV25-A).
2. (P2, sec. 6) For a curve `C` of genus `<= 1` with plane image `Gamma`, `eta_i|_C = c_i theta^24`; hence along the
   tangent lift of `Gamma` the `3 x 9` matrix `(N; N_x + uN_y; N_u)` has rank `<= 2`. Call that rank locus `Z`.
3. Restrict to a line `L` of the plane: three integer combinations `M_0, M_1, M_2` of the `3x3` minors are
   polynomials in `(x, u)`; every point of `Z` over `L` is a common zero, so its `x` is a common root of
   `R_01 = Res_u(M_0, M_1)` and `R_02 = Res_u(M_0, M_2)`. (The three combinations are *necessary* equations for
   `Z` over `L`, not a set of equations that cuts it out; the proof uses only that every point of `Z` is a zero.)
4. (sec. 3, Lemmas R, E) At each of the 13 special points of `L` the order of `R_0j` is bounded BELOW by
   `71 (contents) + sum over fibre points of 2 covol(Newton polygon)`, from the EXACT supports of `M_j` there.
5. (Lemma S) The degree of `gcd(R_01, R_02)` over `Q` is bounded ABOVE by the gcd degree modulo a prime.
6. If the lower bounds sum to the upper bound, `gcd(R_01, R_02)` is exactly the product of the special factors:
   `Z` has nothing over `L` off the special points (sec. 4: true on 14 rational lines).
7. (sec. 5, route (a)) Do 4-6 for the generic line `L_c` of the pencil through `O = (2, 5)`, `c` an indeterminate:
   the upper bound by specialising `c -> -2` and reducing mod `p`; the lower bounds because every relevant local
   Taylor coefficient is a polynomial in `c` of degree `<= 538` (Lemma D) and vanishes at `> 538` integer values of
   `c` (544 exact computations): both sides are 27184.
8. (sec. 5.4) A curve `Gamma` other than a special line meets the generic line at a non-special point (the slope `c`
   is transcendental over a field of definition of `Gamma`, and `O` is not special); its lift would give a non-special common root. So `Gamma` is special.
9. (P5, sec. 7) Over the 13 special lines only the centre line carries genus 1 (16 curves) and only `alpha = 0`,
   `beta = 0` carry genus 0 (128 conics).
10. No degree bound for the curves is used anywhere.

Where to attack (in our judgement, in decreasing order of risk): (i) Lemma D (sec. 5.2) and its use: the degree
bounds 234/305/467/538 and the claim that specialisation commutes with the local expansions; (ii) the exact-support
code (`g1e_lib.shift_x`, `support_at`, `support_curve_inf`, `newton_e`; `generic_cert.local_data`, `in_region`);
(iii) Lemma R's hypotheses in each application (contents removed, a point of the fibre not a zero of `Mhat_0`);
(iv) the formal-degree treatment of `u = infinity` and of the point at infinity of `L`; (v) P1 (cited here; since then its criterion is proved in `h1/H1.md` §1.1 and it is computed by three programs
and by REV25-A's fourth); (vi) P5 (since then proved in `h1/H1.md` §2; the paper's Lemma `lem:genera` is not used). Independent checks already made: a second program in
Sage/Singular/PARI (sec. 9) on one line and on the largest specialisation; a symbolic-in-`c` computation modulo a
62-bit prime (sec. 5.6) that confirms the generic supports directly at the points done so far.

## 1. Set-up

Plane `P^2 = {(E : alpha : beta)}`, cell forms `l_(i,j) = E + i alpha + j beta`. Chart of round 17:
`x = (E - alpha)/beta`, `y = (E + alpha)/beta`; there the cell lines are `x = 0, +-1`, `y = 0, +-1`,
`x + y = 0, +-2` (the centre line `E = 0` is `x + y = 0`), `alpha = 0` is `x = y`, `alpha = beta` is `y = x + 2`,
`alpha = -beta` is `y = x - 2`, and `beta = 0` is the line at infinity. These 13 lines are the **special lines**.

Tensors: the 9 integer tensors `pp_1, ..., pp_9` of `new24_exact.json` (Klein eigenspace `(+,+)`, degree 24):
`eta_i = N_i(x, y, u) dx^24 / D^12`, `N_i = sum_k A_k u^(24-k)`, `A_k = W_k Q_k`, `D = X Y ((x+y)^3 - 4(x+y))`,
`X = x^3 - x`, `Y = y^3 - y`, `u = dy/dx`. Rows `N`, `a = N_x + u N_y`, `b = N_u` (vectors of length 9).
`Z = {rank (N; a; b) <= 2}` in `P(T)` (the projectivised tangent bundle; the direction `u = infinity` through the
formal `u`-degree, G1Z-1). Minors: for fixed integer 9x3 matrices `C_0, C_1, C_2` (entries in `[-9, 9]`,
`random.Random(20261202)`), `M_j = det((N; a; b) C_j)`, a combination of 3x3 minors (Cauchy-Binet), of formal
degree 233 in `x` and 71 in `u` on a line (the `u^72` coefficient vanishes identically: rows 1 and 3 of the top
coefficients are proportional). On a line `L: y = c1 x + c0`: `R_0j(x) = Res_u^(71,71)(M_0, M_j)`, formal degree
`2*71*233 = 33086`; `R_0j^h(x, z)` its homogenisation.

Special points of `L`: its 12 intersections with the affine special lines (exact rationals) and its point at
infinity (on `beta = 0`). `L` is in **general position** if its slope is not `0, +-1` (not parallel to a special
line) and the 12 affine special points are distinct (`L` passes through no point common to two special lines).

## 2. The chain (proof of Theorem G1E)

- **P1 (regularity).** The 9 tensors are symmetric 24-differentials regular on `V~`. The criterion is proved in
  `h1/H1.md` §1.1 (`V~` is the normalisation of the blow-up of `P^2` at the 8 triple points in `k(V)`, Lemma 1.1; a
  tensor is regular iff `e ord_Delta(c_K) + (e - 1) K >= 0` at the 18 divisor classes, `e = 2` except at the line at
  infinity, Prop. 1.2). Three programs in this repository check it on the nine tensors: round 17's
  `ts_new24_exact.py` (PARI, 26 charts, 650 conditions per tensor, criterion G1X-1; perturbed control fails), G1C's
  `r17check/check_more.py` (own code and own criterion, exact over Q, Hartogs at the 12 double points; re-run by
  REFG1B with identical output) and H1's `h1/p1/` (two chart sets, controls); REV25-A computed it a fourth way (value
  0 at all 18 classes for all nine tensors; its program is `independent/rv_p1.py`, added at integration). REF17's `ref17_span.py`: these
  are exactly the 9 tensors whose reductions round 17 used. [History: the first draft of this file cited P1 without
  re-checking it.]
- **P2 (G1Z-1, sec. 6).** If `C` has geometric genus `<= 1` and its image `Gamma` is a curve, the tangent lift of
  `Gamma` lies in `Z`.
- **G1E-V (sec. 5).** Then `Gamma` is a special line.
- **P5 (sec. 7).** The components of `V~` over the 13 special lines have genera: corner cells 17, edge cells 5,
  centre 1 (16 components), `alpha = 0`, `beta = 0`: 0 (64 each), `alpha = +-beta`: 5. Curves with image a point are
  the exceptional curves, rational.
- So a curve of genus 1 is one of the 16 over the centre line, and a curve of genus 0 is exceptional or one of the
  128 conics.

## 3. Three lemmas used for every elimination

**Direction of the inequalities (read this first).** The certificate is a squeeze. Lemmas R and E give a LOWER bound
on the order of each resultant at each special point, in characteristic 0, from exact local supports. Lemma S gives an
UPPER bound on the degree of the gcd of the homogenised resultants over `Q` (or `Q(c)`), from one gcd computed modulo
a prime after specialisation. Nothing computed modulo `p` is lifted, and no lower bound is computed modulo `p`. When
the sum of the lower bounds equals the upper bound, the gcd has no factor outside the special points.

**Lemma R (resultant = sum of local lengths).** Let `k` be a field of characteristic 0, `A = k[e]_(e)` (a DVR),
and `F, G in A[u]` of formal degree `n` (read as binary forms of degree `n` in `(u : w)`), with `Res_n(F, G) != 0`
and `F` not divisible by `e`. Then `ord_e Res_n(F, G) = sum_P l(O_P / (F, G))`, the sum over the points `P` of
`P^1(kbar)` above `e = 0` (only finitely many terms are non-zero), `O_P` the local ring at `P` of the surface
`Spec A x P^1` (after base change to `kbar`). Moreover, if `F = e^f Fhat`, `G = e^g Ghat` with `Fhat` not divisible by
`e`, then `ord_e Res_n(F, G) = n(f + g) + ord_e Res_n(Fhat, Ghat)`.
*Proof.* The last statement: `Res_n` is homogeneous of degree `n` in the coefficients of each argument. For the
first: `F(0, .)` is a non-zero binary form, so it has finitely many zeros; `k` is infinite, so some `u_1 in P^1(k)`
is not a zero of `F(0, .)`. A change of the fibre coordinate by an element of `PGL_2(k)` taking `u_1` to infinity
multiplies `Res_n(F, G)` by a non-zero constant (`det^(n^2)` up to sign) and does not change local lengths; after it
the leading coefficient `f_n` of `F` is a unit of `A` and no common zero lies at infinity. Then `B = A[u]/(F)` is a
free `A`-module of rank `n`, `Res_n(F, G) = f_n^n N_{B/A}(G)` (the norm is the determinant of multiplication by `G`
on `B`; this is the product formula `Res = f_n^n prod G(roots of F)`), and multiplication by `G` is injective
(`Res != 0`). For an injective endomorphism of a free module of finite rank over a DVR, the order of its determinant
is the length of its cokernel, here `B/GB = A[u]/(F, G)`, a `k`-vector space of finite dimension supported at the
finitely many closed points above `e = 0`; its dimension is the sum of the dimensions of its localisations
`O_P/(F, G)`. Over `kbar` a closed point with residue field of degree `r` becomes `r` points with the same local
length, which gives the sum over `P^1(kbar)`. []
(This is the classical relation between resultants and intersection multiplicities, here with several points on one
fibre; the proof above is self-contained.) In the applications `F = Mhat_0` (content removed, so not divisible by
`e`) and `G = M_j` resp. `Mhat_j`; the lower bound sums Lemma E over a set of DISTINCT `k`-rational points of the
fibre (the centres), dropping the other terms, which are `>= 0`.

**Lemma E (length >= monomial multiplicity).** Let `O = k[e, t]_(e, t)` (or its completion), `F, G in O` with
`l(O/(F, G)) < infinity`, and let `J` be a monomial ideal containing `F` and `G` (e.g. the one generated by the
monomials of `F` and of `G`, or by all monomials of a convex region containing their supports). If `J` is
`m`-primary, `l(O/(F, G)) >= 2 covol(Gamma_+(J))`, where `Gamma_+(J)` is the Newton polyhedron (convex hull of the
exponents plus the positive quadrant) and `covol` the area of its complement in the quadrant.
*Proof.* `F, G` is a system of parameters of `O`, so `l(O/(F, G)) >= e((F, G))` (Matsumura, *Commutative ring
theory*, Thm 14.10; only this inequality is used; H1.md sec. 3, (E'), proves it inline, with no multiplicity theory). `(F, G) ⊂ J` gives `e((F, G)) >= e(J)`. Every monomial of
an element of `J^n` has its exponent in `n Gamma_+(J)` (convexity), so `l(O/J^n)` is at least the number of lattice
points of the quadrant outside `n Gamma_+`, which is `n^2 covol + O(n)`; hence `e(J) = lim 2 l(O/J^n)/n^2 >= 2 covol`.
[] (In fact `e(J) = 2 covol` (Teissier); the inequality is all that is used. If the Newton polygon of `J`
does not meet both axes the code uses the trivial bound 0.) Check: Singular (vdim of the local
standard basis of two random combinations of the generators) gives `2 covol` for the four ideals that occur
(2113, 1105, 2922, 291; report, entry after 01:12 UTC). Lemma E also holds over any field and after any automorphism of `O`
(local coordinates `e = x - s`, `t = u - u0`, `t = 1/u`, or `t = u - l0 - l1 xi`).

**Lemma S (specialisation bounds the gcd).** Let `D` be a UFD (`Z` or `Z[c]`), `F_1, F_2 in D[x, z]` binary forms,
`G` their gcd over `Frac(D)`, taken primitive in `D[x, z]`, and `phi: D -> F_p` a ring map with `phi(F_1) != 0`.
Then `deg G <= deg gcd(phi(F_1), phi(F_2))`.
*Proof.* Gauss's lemma: `G` divides `F_i` in `D[x, z]`, `F_i = G H_i`. `phi(F_1) = phi(G) phi(H_1) != 0`, so
`phi(G)` is a non-zero form of degree `deg G` dividing both `phi(F_i)`. []

**Consequence (how a certificate closes).** Let `lambda_j(s)` be lower bounds for `ord_s R_0j^h` at the special
points `s` (affine and infinity), obtained from Lemmas R and E with exact supports, and `D_p` the degree of the
homogeneous gcd of `R_01^h, R_02^h` modulo `p`. The gcd `G` over the base field has
`sum_s min(lambda_1(s), lambda_2(s)) <= sum_s ord_s G <= deg G <= D_p`. If the two ends are equal, `G` is the
product of the special factors: `R_01` and `R_02` have no common root outside the special points. Every point of `Z`
over the affine part of `L` is a common zero of `M_0, M_1, M_2` (with `u = infinity` read in the formal degree), so
its `x`-coordinate is a common root of `R_01, R_02`.

## 4. The per-line certificate (deliverable 1): `line_cert.py`

### 4.1 Statement (Lemma LC) and procedure

**Lemma LC.** Let `L: y = c1 x + c0` (`c1, c0` integers) be in general position. If `line_cert.py c1 c0` prints
`VERDICT: CERTIFIED`, then every point of `Z` over the affine part of `L` lies over one of the 12 affine special
points of `L` (over `Qbar`, directions `u in P^1` included).

Procedure (all exact over `Z` except (4)):
1. `rows_on_line`: `A_k`, `dA_k/dx`, `dA_k/dy` restricted to `L` (fmpz_poly); rows `N, a, b`; minors `M_0, M_1, M_2`
   as fmpz_mpoly in `(x, u)` (about 1 s; coefficients of about 210 digits for small `c1, c0`).
2. At each special point `s` (12 affine, plus infinity with `xi = 1/x` and the `x`-degree homogenised to 233), the
   exact power `c_j` of `(x - s)` (resp. `xi`) dividing `M_j`, and at each **fibre centre** the exact support of
   `Mhat_j = M_j / (x - s)^(c_j)` in local coordinates `(e, t)`; the bound
   `lambda_j(s) = 71 (c_0 + c_j) + sum_centres 2 covol(conv(supp Mhat_0 u supp Mhat_j) + R_+^2)` (Lemmas R, E).
   Centres (fixed by the geometry, sec. 4.2): `x = c`: `u = infinity`; `y = c`: `u = 0`; `x + y = c`: `u = -1` (and
   `u = 1` on the centre line); `alpha = 0`: `u = 1`, `u = -1`; `alpha = +-beta`: `u = 1` and the direction from the
   point to the centre `(1, -1)` resp. `(-1, 1)` of the reflection `tau`, `tau'`; infinity: `t = u - c1 - c0 xi`.
3. Modulo `p = 67108763`: `R_01`, `R_02` by evaluation at `x = 0..33086` (numpy Horner), univariate resultants of
   formal degree 71 (flint; degree drops handled by the identity
   `Res_(n,n)(F, G) = (-1)^k g_n^k Res_(n-k, n)(F, G)`), Lagrange interpolation (subproduct tree), checked against
   direct resultants at 3 random further points; the homogeneous gcd degree `D_p = deg gcd + min(33086 - deg R_0j)`.
   (Identical to flint's own bivariate resultant on `y = 7x + 3`, which takes 80 s per resultant.)
4. Verdict CERTIFIED iff `sum_s min(lambda_1(s), lambda_2(s)) = D_p` (Consequence of sec. 3; Lemma S with `D = Z`).

### 4.2 What the bounds are (line `y = 7x + 3`; the same numbers on every line tested)

| special point | content `c_j` | centre(s) | Newton chain of `Mhat_j` (vertices `(e-exp, t-exp)`) | `2 covol` | bound = `142 c + sum` | mod-p order |
|---|---|---|---|---|---|---|
| `x = 0`, `y = 0`, `x+y = +-2` (corner cells) | 12 | cell direction | (0,47) (23,1) (24,0) | 1105 | 2809 | 2809 |
| `x = +-1`, `y = +-1` (edge cells) | 3 | cell direction | (0,65) (32,1) (33,0) | 2113 | 2539 | 2539 |
| `x + y = 0` (centre) | 3 | `u = -1`; `u = 1` | (0,66) (1,63) (29,7) (36,0); (0,1) (1,0) | 2138; 1 | 2565 | 2565 |
| `alpha = 0` | 0 | `u = 1` (tangent lift, `N = 0`); `u = -1` (`K_sigma`) | (0,19) (1,16) (17,0); (0,2) (2,0) | 291; 4 | 295 | 295 |
| `alpha = beta`, `alpha = -beta` | 0 | `u = 1`; direction to the centre of `tau`, `tau'` | (0,1) (1,0); (0,2) (2,0) | 1; 4 | 5 | 5 |
| infinity | 0 | `t = u - c1 - c0 xi` | (0,55) (2,52) (52,2) (56,0) | 2922 | 2922 | 2922 |

Sum `4*2809 + 4*2539 + 2565 + 295 + 5 + 5 + 2922 = 27184 = D_p`. The chains have the shape the geometry predicts:
on a cell line the coefficient of `t^i` (`t` the direction coordinate transverse to the cell direction) has order
about `i/2` in `e` (the double cover `f = w^2`, `t = 2 w v` of the local branch, cf. round 17's G1Z-2); at the fixed
curves of the reflections (`K_sigma`, `K_tau`, `K_tau'`, and `K_(sigma nu)` on the centre line) the rank is 1 and the
minors lie in `m^2` (bound 4); the tangent lifts of `alpha = +-beta` give 1; the base locus over `alpha = 0` gives
291. At infinity the naive centre `u = c1` gives only 2918 (one edge degenerate); the adapted coordinate
`t = u - c1 - c0 xi` (the directions through `(0, 0)`, i.e. the fixed curve `K_nu` of `nu: beta -> -beta`, whose axis
is the line at infinity) gives 2922. The **exact** supports are computed over `Z` (a support computed modulo a prime
could be too small and give a bound that is too large; that is why the exact computation is needed).

### 4.3 Runs and run time

- `y = 7x + 3`: CERTIFIED; exact part 10 s, mod-p resultants 18 s, total 33 s (`certs/test_7_3.json`).
- Pencil through `O = (2, 5)`, first 10 slopes `-2, -3, -5, 7, -7, -8, 9, -9, 10, -10` (final code): all
  CERTIFIED, 20-24 s per line (`certs_pencil_test/`; `collect_pencil.py 10 certs_pencil_test --expect-sha`: ALL 10
  LINES CERTIFIED, one sha triple equal to the files on disk).
- `c = 994` (`y = 994x - 1983`, the last line of the 1977 list): CERTIFIED, 27.5 s (exact 11.4 s, mod p 11.5 s).
  Other primes and other `C_j`: `c = -993` with `p = 67108859`, seed 7; `c = -2` with `p = 50331653`, seed 11:
  CERTIFIED, the same multiplicities (`certs/extra_lines.txt`).
- In all: 14 rational lines certified, every one with the pattern
  `(2809^4, 2539^4, 2565, 295, 5, 5; 2922)`, sum 27184.

### 4.4 Controls (kill tests) -- `controls/`

| control | expected | outcome |
|---|---|---|
| `--drop alpha=0` (treat a known curve's point as non-special) | FAIL with the deficit at that point | FAIL, 26889 < 27184 (deficit 295 = the mod-p order at `alpha = 0`) |
| `--drop x+y=0` (the centre line, the 16 genus-1 curves) | FAIL | FAIL, deficit 2565 |
| `--perturb` (one coefficient of `pp_2` changed by 1) | FAIL | FAIL, 22957 < 23244 |
| `L` = cell line `y = -x` (forced) | the slice lies in `Z` | FAIL: a minor combination vanishes identically |
| `L` = `alpha = 0` itself, `y = x` (forced) | tangent lift in `Z` | FAIL: resultant identically 0 |
| `y = 3x` through the triple point `(0, 0)`; `y = -x + 1` parallel to a cell pencil (forced) | refused by the general-position check; bounds do not close | refused; forced: FAIL (28074 < 28154; 28006 < 28110) |
| planted conic `y = x^2 + 5` (fake tensors `c_i Q + g^2 G_i + g h H_i + h^2 K_i`, rank <= 1 on its lift; `controls_planted.py`) | FAIL, non-special roots at `L` meet conic | FAIL; the non-special part of the mod-p gcd is exactly the two points of the conic on `L` (multiplicity 9 each) |
| null (same fake tensors without planting) | no non-special root | CERTIFIED with gcd degree 0 |

What would falsify Lemma LC on a line: a non-special factor in the mod-p gcd (the JSON field
`nonspecial_factors_modp`), or a lower bound exceeding `D_p` (verdict ERROR; would indicate a bug). Neither occurred.

## 5. Route (a): the generic line of the pencil, no degree bound (headline)

### 5.1 Statement

Pencil through `O = (2, 5)` (`(E : alpha : beta) = (7 : 3 : 2)`, on no special line):
`L_c : y = c (x - 2) + 5`, `c` an indeterminate, `K = Q(c)`. Same tensors and the same integer matrices `C_j` as
`line_cert.py`. `M_j in Z[c][x, u]`, `R_0j^h in Z[c][x, z]`.

**Lemma GL.** Over `K`, the gcd `G` of `R_01^h` and `R_02^h` is
`const * prod_s (x - s(c) z)^(mu_s) * z^(mu_inf)`, the product over the 12 affine special points `s(c)` of `L_c`
(rational functions of `c` of degree <= 1); `sum mu = 27184`.

*Proof.* Write `M_j = M_j(x, u; c) in Z[c][x, u]` for the three combinations of minors on `L_c` (formal degrees 233
in `x`, 71 in `u`), `R_0j = Res_u^(71,71)(M_0, M_j) in Z[c][x]`, `R_0j^h` its homogenisation of degree 33086.
(i) *Upper bound.* Specialising `c -> -2` gives the minors of the line `y = -2x + 9` (restriction commutes with the
specialisation; the same `C_j`), and reducing modulo `p = 67108763` gives `R_0j^h(x, z; -2) mod p`, computed exactly by
`generic_cert.py modp -2` (= `line_cert.modp_part`): non-zero, homogeneous gcd degree `D_p = 27184`. By Lemma S
(`D = Z[c]`, `phi: c -> -2`, then mod `p`), `deg G <= 27184`. In particular `R_0j != 0`. [0.9.0: every one of the 1977
line certificates gives the same upper bound at its own slope: sec. 17, G-a.]
(ii) *Lower bounds.* For each of the 13 special points `s(c)` (12 affine, rational in `c`; and `z = 0` [the order at `z = 0`: sec. 17, G-d]) and each
fibre centre listed in sec. 4.1 (rational functions of `c`, pairwise distinct as such [computed in sec. 17, G-c]), sec. 5.2-5.3 establish, over
`K`: the content of `M_j` at `s(c)` is exactly `cont_j` (the reference value), and the support of
`Mhat_j = M_j/(x - s(c))^(cont_j)` at each centre lies in the reference region `{(a, b) on or above chain_j}`. Then
Lemma R (with `F = Mhat_0`, not divisible by `x - s(c)`; `R_0j != 0` by (i)) and Lemma E (with `J` the monomial
ideal of the convex hull of the two reference regions, `m`-primary because the chains meet both axes) give
`ord_{s(c)} R_0j^h >= 71 (cont_0 + cont_j) + sum_centres 2 covol`, i.e. the numbers of the table in sec. 5.3.
(iii) The bounds sum to 27184 = the upper bound; by the Consequence of sec. 3, `G` is the product of the special
factors with these multiplicities. []

### 5.2 Lemma D (degree in `c` of the local data)

The polynomials `A_k` have total degree <= 78 (and `y`-degree <= 64; checked on the data). On `L_c`,
`y = c(x - 2) + 5` has degree 1 in `c`, so every entry of the rows `N, a, b` (coefficient of a power of `u`) is in
`Z[c][x]` with `c`-degree <= 78 (in fact <= 64, the `y`-degree of the `A_k`, so the minors have `c`-degree
<= 192; the larger bounds below are used and are valid a fortiori), and every `u`-coefficient `m_i(x; c) = sum_a m_(i,a)(c) x^a` of a minor combination
has `deg m_(i,a) <= 234`, `a <= 233`.
- At a special point `x = s(c) = P(c)/Q(c)` (`P, Q` of degree <= 1; `Q = 1, c, 1 + c, 1 - c, c - 1` for
  `x = const`, `y = k`, `x + y = k`, `alpha = 0`, `alpha = +-beta`) the coefficient of `e^m u^i` of
  `M(s + e, u)` times `Q^233` is `sum_a binom(a, m) m_(i,a) P^(a-m) Q^(233-a+m)`: degree <= 234 + 233 = 467 (<= 234
  if `s` is constant).
- A constant fibre centre (`u = 0, +-1, infinity`) does not change the degree. A centre `u0 = R(c)/S(c)` of degree 1
  (the directions to the centres of `tau`, `tau'`: `u0 = (5c - 6)/(c - 2)` resp. `(c + 4)/(8 - 3c)`) multiplies by
  `S^71` and adds <= 71: 538.
- At infinity, `xi^233 M(1/xi, u)` has coefficients `m_(i, 233-m)` (degree <= 234), and the substitution
  `u = c + (5 - 2c) xi + t` adds <= 71: 305 [why: sec. 17, G-e].

So, with `deg_bound = 234` (`x = 0, +-1`), 467 (`y = k`, `x + y = k`, `alpha = 0`), 538 (`alpha = +-beta`), 305
(infinity), every local Taylor coefficient of every `M_j` at every centre, cleared of its denominator
(a power of `Q(c) S(c)`), is a polynomial in `c` of degree <= `deg_bound`. If it vanishes at `deg_bound + 1` distinct
integers `c*` with `Q(c*) S(c*) != 0`, it vanishes identically. At a specialisation the local expansion of the
specialised minors is the specialisation of the generic one (up to the non-zero factor `Q(c*)^233 S(c*)^71` and
non-zero rescalings of `e`, `t`, which do not change supports). Hence: **if at `deg_bound + 1` good slopes the exact
support of `M_j` at a point/centre lies in the region `{a >= cont_j, (a - cont_j, b) on or above chain_j}` of a
reference slope, the generic support lies in that region**; and since the content `cont_j` is attained at the
reference slope, the generic content is exactly `cont_j`. The generic lower bound is then the reference bound.

### 5.3 The computation (`generic_cert.py`)

Reference slope: `c = -2`, whose data (contents and chains of all three minors) are exactly the table of
sec. 4.2. `spec`: for the good slopes of the pencil list in order (`RUN_1977.md` sec. 1; all in general position, so all the
denominators above are non-zero), the exact local data (content and Newton chain of each `Mhat_j` at each centre)
at every special point whose `deg_bound + 6` exceeds the slope's index. `check`: per special point, the reference is
the first slope; every other slope's chains must lie in the reference region [a test of the chains' vertices,
which is enough: sec. 17, G-b]; the number of slopes must exceed
`deg_bound`. `modp`: the homogeneous gcd degree at `c* = -2`.

**Result (2 Dec 2026, 02:17 UTC; `gen_check.txt`, `gen_modp.txt`, data `gen_spec/`).** 544 slopes computed
(the first 544 good slopes of the pencil list, `|c| <= 277`). At every special point the exact local data of all
three minors at every centre are **identical** at every specialisation computed, and the counts exceed the degree
bounds:

| special point | specialisations (need > `deg_bound`) | contents | generic lower bounds `(R_01, R_02)` |
|---|---|---|---|
| `x = 0` | 240 (234) | 12 | 2809, 2809 |
| `x = +-1` | 240 (234) | 3 | 2539, 2539 |
| `y = 0`; `x + y = +-2` | 473 (467) | 12 | 2809, 2809 |
| `y = +-1` | 473 (467) | 3 | 2539, 2539 |
| `x + y = 0` | 473 (467) | 3 | 2565, 2565 |
| `alpha = 0` | 473 (467) | 0 | 295, 295 |
| `alpha = +-beta` | 544 (538) | 0 | 5, 5 |
| infinity | 311 (305) | 0 | 2922, 2922 |

Sum of the generic lower bounds: **27184**. Upper bound at `c* = -2` modulo `p = 67108763`: `deg R_01 = deg R_02 =
30164`, homogeneous gcd degree **`D_p = 27184`**. Equal: Lemma GL holds. Run time: about 75 minutes of CPU for the
specialisations (3-25 s each, growing with `|c|`), 25 s for the mod-p step.

### 5.4 From the generic line to curves (G1E-V)

Let `k` be an algebraically closed field of characteristic 0 and `Gamma` an irreducible plane curve over `k`, not a
special line, whose tangent lift `Gamma^` lies in `Z`. Lemma GL also holds over `k(c)`: the gcd over `Q(c)` of two
polynomials with coefficients in `Q(c)` is their gcd over `k(c)` (Euclid's algorithm stays in `Q(c)`), and the
special points `s(c)` are the same. Over `Kbar = k(c)bar`, `L_c` meets `Gamma` (Bezout). A point
`P in L_c ∩ Gamma` is not special: if `P = O`, O is on no special line; if `P != O` lay on a special line `l`, then
`P in Gamma ∩ l`, a finite set of points with coordinates in `k` (`Gamma != l`), and the slope `c` of the line `OP`
would be in `k` (or infinite) -- but `c` is transcendental over `k`. So `P` is affine (the line at infinity is special) and non-special. `Gamma^` has a point `(P, u_P)`
over `P` (G1Z-1, last sentence: `Gamma^ -> Gamma` is surjective, also on `Kbar`-points after base change), and it
lies in `Z`; so `M_0, M_1, M_2` vanish at `(x(P), u_P)` (each `M_j` is, by Cauchy-Binet, an integer combination of the
`3x3` minors, which vanish on `Z`; `u_P = infinity` in the formal degree), and `x(P)` is a common root of `R_01, R_02` over `Kbar`, i.e. a
root of `G`. By Lemma GL, `x(P) = s(c)` for a special point `s(c)` of `L_c`: `P` is special. Contradiction. So
`Gamma` is a special line. []

With P2 (sec. 6): the image of every curve of geometric genus <= 1 on `V~` is a point or a special line; with P5
(sec. 7) this is Theorem G1E.

### 5.5 The three routes of the brief, assessed

| route | what it proves | given what | cost here | status |
|---|---|---|---|---|
| (a) generic line over `Q(c)` | Lemma GL, hence G1E-V, with no degree bound | P1, P2, Lemmas R, E, S, D | one mod-p line (25 s) + exact local data at 544 slopes (about 75 CPU-minutes) | **done** (sec. 5.3) |
| (b) the plane rank locus `R(x, y)` | the same, by factoring a plane curve | P1, P2 and an elimination | the bivariate resultant has degree up to 33086 (about `5.5*10^8` coefficients) even modulo `p`; with the special factors divided out the spurious part is still of degree about 5900 per line, i.e. a plane curve of degree about 5900 (about `1.7*10^7` coefficients) to be factored over `Q` | not attempted (infeasible in 7 GB shared; not needed after (a)) |
| (c) evaluation/interpolation of `R` with an a-priori degree bound | the same | P1, P2, a degree bound for `R` in the line parameter (33086) | about 33087 lines, each needing an exact characteristic-0 statement -- or, modulo `p`, (b) | not needed; route (a) uses the idea of (c) only for the small local data (degree <= 538 in `c` instead of 33086 for `R`) |

### 5.6 Reproduction, manifest, and a symbolic cross-check of Lemma D

[0.9.0: In this repository use the commands of this folder's README.md, "How to rerun" (through `g1e_run.py`); the commands
below are the author's, as run.]

Commands (in `<workspace>/g1e`, `PY=<workspace>/flintenv/bin/python3`, `ulimit -v 3000000`):

| step | command | time here | output |
|---|---|---|---|
| exact local data at the slopes | `$PY generic_cert.py spec 600 gen_spec` (restartable; computes only what the degree bounds need) | about 75 CPU-min | `gen_spec/spec_c<c>.json` (544 files) |
| check and generic bounds | `$PY generic_cert.py check 600 gen_spec` | 5 s | `gen_check.txt` |
| upper bound | `$PY generic_cert.py modp -2 gen_modp` | 25 s | `gen_modp.txt`, `gen_modp/modp_c-2.json` |
| one rational line | `$PY line_cert.py 7 3` | 30 s | verdict CERTIFIED |
| P5 | `python3 -I special_lines.py` | 1 s | `special_lines.txt` |
| second program | `python3 p6_sage.py 7 3` (Sage/passagemath Python) | 9 min | `p6_7_3_exact.log`, `p6_7_3_modp.log` |
| symbolic check (evidence) | `./sym_driver.sh` (checkpointed, one point per process) | 15-30 min per point and minor | `sym/`, `symbolic_check_0_part*.log` |

`MANIFEST.txt` lists the sha256 of every script and of the concatenated `gen_spec` data; the tensor file is
`new24_exact.json` (sha256 `5f7b4a7c...ff0639f5`).

**Symbolic cross-check (evidence, not part of the proof; `symbolic_check.py`).** The minors of the generic line are
computed with `c` a variable, modulo the prime `q = 2^62 - 57`, as polynomials in `F_q[x, c, u]` (`M_0`: 2,110,049
terms, degrees `(233, 189, 71)`: the actual `c`-degree 189 is below Lemma D's bound 234), and at each special point
the generic local expansion (with `s(c)` and the centres as rational functions of `c`, denominators cleared) is
formed directly; the check is that no coefficient (a polynomial in `c`) lies outside the reference region and that
the content is attained. Results so far, minor `M_0`: `x = 0, +-1`, `y = 0, +-1`, `x + y = 0` (both centres),
`x + y = +-2`: **no coefficient outside the region, contents attained** (remaining points and minors: see the
report). This confirms, independently of the degree bound, the conclusion of Lemma D at those points (modulo `q`).

## 6. P2: G1Z-1, re-derived

**Lemma (G1Z-1).** Let `eta_1, ..., eta_9` be symmetric 24-differentials regular on `V~`,
`eta_i = N_i(x, y, u) dx^24 / D^12` in the chart (`u = dy/dx`). Let `C` in `V~` be an irreducible curve of geometric
genus `g <= 1` whose plane image `Gamma` is a curve other than the nine cell lines and the line at infinity, and let
`Gamma^` in `P(T)` be its tangent lift (the closure of the points `(P, T_P Gamma)`, `P` a smooth affine point of
`Gamma`). Then `Gamma^` lies in `Z`, and in `{N = 0}` if `g = 0`. Every point of `Gamma` lies under a point of `Gamma^`.

*Proof.* Let `nu: C~ -> V~` be the normalisation. A regular symmetric differential pulls back to a regular section
of `omega_{C~}^(24)`. If `g = 0` that bundle has negative degree, so `nu^* eta_i = 0`; if `g = 1` it is trivial, so
`nu^* eta_i = c_i theta^24` with `theta` a nowhere-zero regular 1-form and constants `c_i`. Let `U` in `C~` be the
dense open set of points mapping to smooth affine points of `Gamma` off the cell lines at which `C~ -> Gamma` is
unramified (characteristic 0), and `t` a local parameter there. Pulling back `dx = x' dt`, `dy = y' dt`:
`nu^* eta_i = N_i(x(t), y(t), y'/x') x'^24 D^(-12) dt^24` where `x' != 0`. Hence
`N_i(x(t), y(t), u(t)) = c_i lambda(t)` with the single function `lambda = D^12 (theta/dt)^24 / x'^24`, non-zero on
`U`. Differentiating, `x' a_i + u' b_i = c_i lambda'` (chain rule: `d/dt N_i = x' (N_{i,x} + u N_{i,y}) + u' N_{i,u}`).
If `c != 0`: `x' a + u' b = (lambda'/lambda) N` with `x' != 0`, so `a` lies in the span of `N` and `b`: rank `<= 2`.
If `c = 0` (in particular if `g = 0`): `N = 0`. So the points `(x(t), y(t), u(t))`, `t in U`, `x'(t) != 0`, are in
`Z`; if `x` is not constant on `Gamma` they are dense in `Gamma^`, and `Z` is closed. If `x` is constant on `Gamma`
(a line `x = x0`), use `y` as parameter and the chart `w = 1/u`: `N = u^24 N~(x, y, w)`, `a = u^25 (N~_y + w N~_x)`,
`b = 24 u^23 N~ - u^22 N~_w`, so for any three columns `det(N, a, b) = -u^71 det(N~, a~, N~_w)`, and the same argument
gives `rank (N~; a~; N~_w) <= 2` at `w = 0`: the coefficient of `u^71` of every minor vanishes there, i.e. the
minors, read as forms of degree 71 in `(u : 1)`, vanish at `u = infinity`. Finally `Gamma^ -> Gamma` is proper with
dense image, hence onto. []

This is round 17's G1Z-1 (CONTRACTED_LOCUS.md sec. 1), checked line by line by REF17. Hypotheses used: regularity
(P1); characteristic 0; nothing about `omega_4` or about the degree of `Gamma`. Remark: the rank condition is only
necessary; the elimination needs nothing more.

## 7. P5: the curves over the 13 special lines

`special_lines.py` (exact, F_2 linear algebra; output `special_lines.txt`) computes, for each special line, the
number `b` of branch points on it and the rank `r` of its parity vectors. The genus formula is Proposition 2.2 of
`h1/H1.md`, proved there from first principles (Kummer algebras over `k(P^1)`, Riemann-Hurwitz): for a rational plane
curve with parity vectors `v_P`, `pi^{-1}(Gamma)` has `2^(8-r)` components of genus `1 + 2^(r-2)(b-4)`; for a cell
line the eight other forms and `2^(7-r)` components. The 64 + 64 genus-0 components are the conics `C_eps` of
`h1/H1.md` §2.4. The M3-12 paper's Lemma `lem:genera` and table give the same numbers; they are a consistency check
and are not used. The table is recounted by H1's `p5_genera.py`, REFG1E's `p5.py` and REV25-A's own count (`independent/rv_p5.py`).

| special line | cell line | `b` | `r` | components | genus |
|---|---|---|---|---|---|
| corner cells `l_(+-1,0)`, `l_(0,+-1)` (`x = 0`, `y = 0`, `x + y = +-2`) | yes | 6 | 5 | 4 | 17 |
| edge cells `l_(+-1,+-1)` (`x = +-1`, `y = +-1`) | yes | 5 | 4 | 8 | 5 |
| centre `l_(0,0)` (`E = 0`, `x + y = 0`) | yes | 4 | 3 | 16 | **1** |
| `alpha = 0`, `beta = 0` | no | 3 | 2 | 64 each | 0 |
| `alpha = beta`, `alpha = -beta` | no | 5 | 4 | 16 each | 5 |

(Corner/edge naming as in the paper's table; the tensor chart's types A and B.) Agreement: the paper's Proposition
`prop:table` (cell lines, `alpha = 0`, `beta = 0`), round 17's G1Z-6 counts (`s` = 6, 5, 4, 3, 5 special points;
genera 17, 5, 1, 0, 5), G1C sec. 10.4 item 4, and M3-16/M3-17. Controls: a line through one double point gives
`b = 8`, `r = 7`, genus 129 (G1C sec. 4: "129 (point on two)"); a general line (`E + 2 alpha + 7 beta = 0`) gives
`b = 9`, `r = 8`, one component of genus 321. Curves of `V~` with image a point are the 256
exceptional curves (smooth rational). A curve `C` with image a special line `l` is a component of the strict
transform of `pi^{-1}(l)`, so its genus is in the table. Hence: genus 1 only over the centre line (16 curves); genus 0
only over `alpha = 0`, `beta = 0` (128 conics) or exceptional.

## 8. Dependency table

| step | statement | method | script | second program | tier | what a person must read |
|---|---|---|---|---|---|---|
| P1 | the 9 tensors `pp_1..pp_9` are regular on `V~` | criterion proved (`h1/H1.md` Prop. 1.2) + exact chart checks over Q | round 17 `ts_new24_exact.py` (PARI, 26 charts, criterion G1X-1) | G1C `r17check/check_more.py` (own criterion; re-run by REFG1B); H1 `h1/p1/`; REV25-A (`independent/rv_p1.py`) | C (the criterion); the chart checks are computations by three programs | `h1/H1.md` §1.1 (the criterion) |
| P2 | G1Z-1: tangent lifts of genus <= 1 curves lie in `Z` | written proof | -- | REF17 (line by line); sec. 6 here | C | sec. 6 (one page) |
| Lemmas R, E, S | resultant = sum of local lengths; length >= `2 covol`; specialisation bounds the gcd | written proofs, standard algebra | -- | Singular check of `e(J) = 2 covol` on the four ideals | C (standard facts; H1 sec. 3 writes them out) | sec. 3 |
| P3 / G1E-LC | per line: `Z` over `L` lies over the special points | exact local supports + mod-p homogeneous gcd | `line_cert.py`, `g1e_lib.py` | `p6_sage.py` (Sage/Singular/PARI, sec. 9); REF17's `ref17_line.py` (mod-p part, random lines) | C (the rule); each run is a computation | sec. 4.1, and the code of the exact supports (`shift_x`, `support_at`, `support_curve_inf`, `newton_e`) |
| G1E-GL | the same over `Q(c)`, pencil through `(2, 5)` | exact local data at > deg-bound specialisations (Lemma D) + one mod-p gcd | `generic_cert.py` | `p6_sage.py` at `c = 277` (all 13 points); `symbolic_check.py` (generic in `c`, modulo `q`; evidence); H1 `simple_check.py`; REV25-A (all 544 slopes and the `c = -2` gcd by a bivariate resultant; `independent/rv_batch.py`, `independent/rv_modp.py`) | C | sec. 5.1-5.3 (Lemma D: the degree bounds 234/305/467/538 and the commutation of specialisation with local expansion) |
| G1E-V | only special lines have their tangent lift in `Z` | written | -- | -- | C | sec. 5.4 |
| P5 | genera over the 13 special lines | F_2 algebra + Riemann-Hurwitz | `special_lines.py` | H1 `p5_genera.py`, `p5_singular.py`; REFG1E `p5.py`; REV25-A `independent/rv_p5.py`; the paper's `prop:table` and round 17's G1Z-6 (consistency only) | C | `h1/H1.md` §2.2–2.4 (the paper's Lemma `lem:genera` is no longer used) |
| not used | G1-B, Miyaoka's Remark G, G1-Q4/Q5/E/S, G1Z-6/7, the two unlifted tensors, the 1977-line run (tier D, a secondary route that needs G1-B), the M3-12 paper | | | | | |

Tiers are those of `LEDGER.md` (release 0.8.5). A written step is tier C; the output of running a check on a finite
list (of charts, lines or specialisations) is a computation, which the written step uses.


## 9. P6: second implementation

`p6_sage.py` (Sage/passagemath 10.8 with Singular and PARI; shares no code with `g1e_lib.py`/`line_cert.py`, only
the tensor file and the seeded convention for `C_j`): rows and minors by Sage polynomial arithmetic; exact local
expansions by PARI (`substvec`, after the reversal `u -> 1/t` resp. `x -> 1/xi` done on the exponents); `e(J)` by
Singular as the local length (`vdim` of a standard basis in the local ordering `ds`) of two random combinations of
the minimal monomials of the supports -- a different algorithm from the covolume formula; the mod-p resultants and
gcd by Singular.

Results on `y = 7x + 3` (`p6_7_3_exact.log`, `p6_7_3_modp.log`):
- the exact minors agree with `g1e_lib`'s (values at `(x, u) = (3/7, 11/13)`, three rational numbers of about 450
  digits, identical);
- the 13 lower bounds are identical to `line_cert.py`'s (2809, 2809, 2539 x 4, 2565, 2809 x 2, 295, 5, 5, 2922),
  sum 27184 (5 minutes). The `e(J)` check runs over `GF(32003)` (over Q with large random coefficients Singular's
  local standard basis did not finish a point in 25 minutes): a length of two combinations in `J` is `>= e(J)` and
  equal for general ones, so agreement with `2 covol` confirms the covolume code; the rigorous bound is Lemma E;
- modulo `p` (Singular's bivariate resultant over `GF(67108763)`, 3.5 min): `deg R_01 = deg R_02 = 30164`, affine
  gcd degree 24262, homogeneous `D_p = 27184`: the second implementation also says CERTIFIED.

On the route-(a) specialisation `c = 277` (`y = 277x - 549`, the largest slope used, `p6_277.log`, 12 min): the 13
lower bounds of `p6_sage.py` are again identical (sum 27184); this confirms the exact local data of `generic_cert.py`
at that slope by a second program (there `gen_spec/` holds only `alpha = +-beta`; P6 covers all 13 points).

Also independent: flint's own bivariate resultant (`nmod_mpoly.resultant`, a different algorithm from
`g1e_lib.resultants_modp`) gives the identical `R_01`, `R_02` on `y = 7x + 3`; and REF17's `ref17_line.py` (own
elimination from the exact tensors, random `C_j` modulo `p`) found the same multiplicity table on its own lines
(REF17 log, 1 Dec 06:21-06:24 UTC).

## 10. Kill tests and what would falsify the claims

| claim | falsifier | tried |
|---|---|---|
| Lemma LC on a line | a non-special factor of the mod-p gcd; lower bounds > `D_p` | 14 lines certified, none; controls sec. 4.4 show both failure modes are detected (planted conic; drop/perturb) |
| exact supports | a support computed modulo a prime instead of over Z (too small) | supports are over Z; the mpoly and the univariate code agree on all points of two lines (c = -2 all minors at infinity; 4 points of y = 7x + 3) |
| Lemma E's `e(J) = 2 covol` (only `>=` used) | Singular's local length of random combinations differing from `2 covol` | four ideals: equal |
| Lemma GL | a specialisation whose support leaves the reference region | 544 slopes: none (all identical) |
| Lemma D | an entry of the rows of `c`-degree > 78; a generic local coefficient outside the region | the data: total degree of `A_k` <= 78 (`y`-degree <= 64); the generic minor `M_0` has `c`-degree 189 <= 234; symbolic check modulo `q` at the points done: no coefficient outside |
| visibility | (written argument) | -- |
| P5 | a special line other than `E = 0` carrying genus 1 | `special_lines.py`; agrees with the paper's table and with round 17 |
| the whole theorem | a curve of genus 1 not over the centre line | none known; the low-degree searches of G1C (degrees 4, 5 exact) and round 17's random lines agree |

## 11. Prior art

**Ancestry of the method (added after REFG1E, S2; abstracts and the thesis read through a page reader on 2 Dec
2026, 19:50 UTC).** Symmetric differentials constrain curves of low genus since Bogomolov (1977). Vojta (2000,
"Diagonal quadratic forms and Hilbert's tenth problem", the surfaces of Buchi's problem) found ALL curves of genus 0
or 1 on those surfaces by this route (as described in Garcia-Fritz's arXiv:1610.05340 and her thesis). Garcia-Fritz
(thesis, Queen's University 2015, "Curves of low genus on surfaces and applications to Diophantine problems";
arXiv:1610.05340, "Quadratic sequences of powers and Mohanty's conjecture") generalised Vojta's method and found,
unconditionally, all curves of genus 0 or 1 on certain surfaces of general type; for the surface of perfect cuboids
her thesis proves partial results (every curve of genus 0 or 1 meets at least two singular points; degree bounds in
terms of the genus). Garcia-Fritz-Urzua (arXiv:1804.07671, "Families of explicit quasi-hyperbolic and hyperbolic
surfaces") extend the method to singular surfaces such as the surface of cuboids and produce explicit
(quasi-)hyperbolic families.
How G1E relates. Vojta's method, as sketched in the thesis (sec. 3.1-3.3), uses ONE twisted symmetric differential
`omega` chosen so that every curve of genus <= 1 is `omega`-integral (the pull-back of `omega` to its normalisation
VANISHES, forced by a negative-degree argument), and then solves the differential equation `omega = 0`, with a local
analysis bounding the number of solution branches through a point by a discriminant. G1E's tensors are regular
(untwisted), and on a genus-1 curve they do NOT vanish: they restrict to constant multiples `c_i theta^24`. The
condition used is that NINE such tensors restrict proportionally with constant ratios (G1Z-1: rank <= 2 of
`(N; N_x + uN_y; N_u)`), a condition on the projectivised tangent bundle `P(T)` (closer to Bogomolov's original
setting on `P(Omega)` than to Vojta's work on the surface). The classification step is also different: instead of
solving a differential equation, G1E proves exactly, by Newton-polygon lower bounds and one modular upper bound for a
gcd of resultants, that the rank locus over the generic line of a pencil lies over the 13 special points; no
degree bound and no analysis of solution branches is used. So the family of methods (symmetric differentials ->
an algebraic differential condition on curves of genus <= 1 -> a list) is prior art and G1E is an instance of it;
G1Z-1 is a criterion of this kind with nine tensors at once.

Searched once (2 Dec 2026): web search for classifications of genus-1 curves on this surface; Auel-Singer
arXiv:2609.09351 read through a page reader (lists the 128 conics and the 16 genus-1 curves, Prop. 3.3, 3.6; cites
Bruin-Thomas-Varilly-Alvarado's finiteness; no classification, no symmetric differentials). The M3-12 paper v3, sec. 1,
records BTVA (no list; the surface is out of range of their resultant-locus method) and the MagicNumbers archive (no
genus-1 classification; a companion record called it "NO-GO" for want of an explicit differential certificate).
G1C sec. 5 (Miyaoka, Langer, BTVA, Auel-Singer, Randell). Bremner and Clark were not searched separately beyond
this. **Not found in the sources searched:** a proof that the 16 curves over the centre line are the only curves
of genus 1 on `V~`; the per-line or generic-line certificate by Newton-polygon lower bounds for the resultants of a
rank locus. Agent G1P (parallel) searches prior art more thoroughly.

## 12. Not done

- P7: no person has read anything here. The places to read: sec. 3 (Lemmas R, E, S), sec. 5.2 (Lemma D), sec. 5.4,
  sec. 6, and the exact-support code.
- The 1977-line run (`RUN_1977.md`): only 10 + 4 lines run here; it is a cross-check, not needed for the theorem.
- The symbolic cross-check (sec. 5.6) is complete only for the points listed there (evidence in any case).
- P6 covers one line (`y = 7x + 3`, exact part and mod p) and one specialisation (`c = 277`, exact part), not the
  whole spec run (about 12 min per slope with the second program).
- Regularity (P1) was cited, not re-checked here (since then: `h1/H1.md` §1 and REV25-A).
- No Lean.

## 13. Files (`<workspace>/g1e/`)

`g1e_lib.py` (library), `line_cert.py` (deliverable 1), `controls_planted.py`, `run_pencil.py`, `collect_pencil.py`,
`lines_1977.txt`, `RUN_1977.md`, `generic_cert.py` (route (a)), `special_lines.py` (+ `.txt`), `p6_sage.py`,
`symbolic_check.py`, `sym_driver.sh`, `MANIFEST.txt`, outputs `certs/`, `certs_pencil_test/`, `controls/`, `gen_spec/` (one JSON per specialisation), logs.

## 14. Changes after REFG1E (2 Dec 2026, from 19:45 UTC)

The hostile review REFG1E (`reports/refg1e.md`, Final 19:36 UTC) found no FATAL and no MUST; verdict "holds with
gaps" at tier D (given P1). Its findings are applied here, one commit each; the meaning of the other sections is
unchanged. REFG1E also reproduced route (a) end to end with its own code and its own matrices `C_j` (544
specialisations; 27184 = 27184) and certified five lines with its own code.

- S1 (field of definition). Theorem G1E now names the field: any algebraically closed `k` of characteristic 0
  (e.g. `C`); sec. 0.1 item 8 and sec. 5.4 rewritten with REFG1E's text: Lemma GL holds over `k(c)` because the gcd of
  polynomials over `Q(c)` does not change under the field extension `k(c)/Q(c)`, and `c` is transcendental over `k`.
- S2 (prior art of the method). Sec. 11 now cites Bogomolov (1977), Vojta (2000), Garcia-Fritz (thesis 2015;
  arXiv:1610.05340) and Garcia-Fritz-Urzua (arXiv:1804.07671), read through a page reader (abstracts; the thesis's
  sec. 3 on Vojta's method), and says how G1E differs (regular tensors that do not vanish on genus-1 curves, nine at
  once, a rank condition on `P(T)`; exact certification over the generic line instead of solving a differential
  equation; no degree bound). "Not found in the sources searched" kept for the classification and for the
  certificate.
- N1 (Lemma D). Sec. 5.2 notes the sharper bound: `c`-degree of the entries <= 64 (the `y`-degree of the `A_k`), so
  the minors have `c`-degree <= 192 (the symbolic check finds 189 for `M_0`); the bounds used stay valid.
- N2 (Lemma E). The citation now states the fact used (length = multiplicity for a system of parameters of a
  Cohen-Macaulay local ring) and leaves the exact theorem numbers in Matsumura to a person.
- N4 (sec. 0 table, G1E-12). The by-product on rational curves is described as a different route for the reduction
  to the 13 special lines only; it still uses the paper's Lemma `lem:genera` and the identification of the 128 genus-0
  components as conics.
- N3 (`special_lines.py`). The control formerly labelled "a general line" (`E + 2 alpha + 5 beta = 0`) is relabelled
  "a line through one double point" (b = 8, genus 129), and a general line `E + 2 alpha + 7 beta = 0` is added
  (b = 9, r = 8, one component, genus 321, as REFG1E's own count). The 13 special-line rows are unchanged.

## 15. Changes in release 0.8.5 (the integrator I25, 4 Dec 2026)

Two edits, both nits of H1 (`h1/H1.md` sec. 0); nothing else in this file was changed, and no statement changes.
- Sec. 5.6: the abbreviation of the tensor file's sha256 read "`5f7b4a7c...f639f5`"; the file's sha256 ends in
  `...ff0639f5` (`MANIFEST.txt` has the full value), so it now reads "`5f7b4a7c...ff0639f5`" (H1's nit (a)).
- Sec. 3, proof of Lemma E: the first sentence stated the equality `l(O/(F, G)) = e((F, G))` (true, `O` being
  regular, with a citation left for a person to check) where only the inequality is used; it now states the
  inequality with Matsumura's Thm 14.10 and points to H1's self-contained proof (E') (H1's nit (b) and its sec. 3).
The paths in sec. 5.6 and sec. 13 are those of the machine g1e worked on; in the repository the scripts run through
`g1e_run.py` (`README.md`).

## 16. Changes after REV25-A (release 0.8.5)

The separate review REV25-A found the chain P1 -> G1Z-1 -> Lemmas R, E, S, D -> GL -> sec. 5.4 -> P5 to hold, with H1's proofs of P1's criterion and of P5 (`h1/H1.md` §1.1, §2) in place of the cited checks and of the M3-12 paper. Sections 0, 0.1, 2, 7, 8 and 12 now point to them (seven bracketed or replaced phrases); no statement changes. The M3-12 paper is not used.
[Final review of 081e699: the tier labels, the title and the P1 and P5 narratives above were brought up to date (sec. 0, 0.1, 2, 3, 7, 8); no statement or proof step changed.]
[I25: in this repository Theorem G1E, G1E-12 and Lemma LC are tier C since REV25-A (`LEDGER.md`, section "Genus 1, the classification"); the words "tier D" in this file are the author's, written before the reviews. The report cited in sec. 14 as `reports/refg1e.md` is `reviews/review_refg1e.md` in this repository, and REV25-A's is `reviews/review_rev25a.md`; REV25-A's programs and outputs are in `independent/` (added at integration, after the final review of `081e699`).]

## 17. Five steps spelled out (release 0.9.0)

Written by DOCS (an AI model, release 0.9.0) from the referee report of the final review of `081e699` (its section 2,
items G-a to G-e, and section 3, O1 to O3; the report is outside this repository). Text only:
no statement, proof step, program or output changes. The referee found the chain sound and asked for these lines to
be written into the proof.

- **G-a. The 1977 line certificates also give Lemma GL's upper side.** Lemma S holds at every specialisation `c*` of
  the pencil at which `phi(R_01) != 0`, not only at `c* = -2`. Each certificate of `run_1977/` is a line `y = c*(x - 2) + 5`
  of the pencil, with the same `C_j` (seed 20261202) and the same prime, and reports a homogeneous gcd degree
  `D_p = 27184` (`run_1977/README.md`). So each of the 1977 is an instance of the bound `deg G <= 27184` of
  sec. 5.1 (i). This makes the upper side robust against an error in the data of a single slope, not against an
  error in the shared code. This use of the 1977-line run needs neither G1-B nor Remark G; the run stays tier D, and
  G1E does not depend on it.
- **G-b. The vertex test is enough.** The stored local data are Newton chains, and `generic_cert.in_region` tests the
  vertices of each chain (and the content) against the reference region `{a >= cont_j, (a - cont_j, b) on or above
  chain_j}`. The region is convex and closed upward (it is a convex polygon plus the positive quadrant). The support
  of `Mhat_j` lies in the convex hull of the vertices of its Newton chain plus the positive quadrant. So if every vertex
  lies in the region, so does the whole support.
- **G-c. The fibre centres are pairwise distinct.** The constant centres `u = 0, +-1, infinity` are distinct. The two
  centres of degree 1 in `c` meet `u = 1` only at `c = 1`: at `alpha = beta`, `(5c - 6)/(c - 2) = 1` iff `4c = 4`; at
  `alpha = -beta`, `(c + 4)/(8 - 3c) = 1` iff `4c = 4`. Over `K = Q(c)`, where `c` is an indeterminate, they are
  therefore distinct from `u = 1`, and the same holds for the 12 affine special points `s(c)` as elements of `K`. At
  a specialisation, `line_cert.general_position` refuses any line on which two special points or two centres coincide,
  and refuses the slopes `0, +-1` of the special lines; every slope of `lines_1977.txt` (so all 544 specialisations of
  sec. 5.3) passes it. Distinct centres matter because Lemma E sums local lengths over the points of a fibre: a
  repeated centre would count a point twice.
- **G-d. The order at infinity.** The resultant is homogeneous of degree 71 in the coefficients of each argument. So
  `Res_u(xi^233 M_0(1/xi, u), xi^233 M_j(1/xi, u)) = xi^(2*71*233) R_0j(1/xi) = R_0j^h(1, xi)`, with the formal degree
  `33086 = 2*71*233`. Hence `ord_(z=0) R_0j^h` is the `xi`-order of the resultant of the reversed polynomials, and
  Lemmas R and E bound it exactly as at an affine point.
- **G-e. Lemma D at infinity.** The substitution `u = c + (5 - 2c) xi + t` mixes powers of `xi`. Each coefficient of
  `(c + (5 - 2c) xi + t)^i`, as a polynomial in `c`, has degree at most `i <= 71`. So the `c`-degree of a local
  coefficient at infinity grows by at most 71: from 234 to 305.

Wording (O1 to O3 of the same report; applied in `README.md`, `LEDGER.md`, `CITATION.cff` and `h1/H1.md` where the
old wording occurs):
- Lemma GL is a statement about the *generic* line of the pencil. What follows from it is that the plane image of the
  rank locus `Z` contains no curve other than the 13 special lines; `Z` may still have fibres over finitely many
  non-special points.
- "Rational curves" in this file means curves of geometric genus 0 (not curves defined over `Q`).
- G1E-12 is a second proof of M3-12's classification by a different reduction. It is not independent of M3-12 in
  every sense: the space of nine tensors contains `omega_4^6` (`h1/H1.md` sec. 1.3), and M3-12's route is `omega_4`'s
  web.
- The 13 special lines meet a line of the pencil in 12 affine points and in the point at infinity, which lies on the
  line at infinity `beta = 0`; so "13 special lines" and "12 affine special points plus infinity" count the same thing.
