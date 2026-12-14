> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report of review_closure, the separate hostile AI review (8 December 2026) of the conditional closure of the moon-shot note and the tower (corner law + fibre law ⇒ only degenerate squares), copied from the conductor's reports folder (`reports/review_closure.md`; sha256 2ed3f881703d30f3…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/closure/](checks/closure/README.md). Its finding 4 is applied in `experiments/exceptional_locus/surface_w/reduction/NOTE.md`; its findings 1–3 shape the rows "The surface W" and "The Fermat closure, a remark (surface W)" of `LEDGER.md` (finding 1 then superseded by rev010_B FATAL 1, which incorporates it); findings 5–6 are cited in the docs page. Its `sel.py` is also the descent module of the twist census (`corner_law/twist/sel_review.py`), so it is not an independent check of that census. Its verdicts are an AI review's, not a person's.

# Hostile review of the conditional closure (corner law + fibre law => only degenerate magic squares of squares)

Written with Claude (an AI model). Reviewer's own code in `<workspace>/next/push/review/`. Nothing sent or
pushed. Findings are appended as the review proceeds; the verdict is at the end of the file (and repeated in the
hand-off). Times UTC, 8 December 2026.

## Log
- 00:57 start. Read NOTE.md, NOTE2.md, moon_tower.md, moon_dm.md, the Lean statement
  `IsMSS.ratio_norm_sq_or_two_sq_of_le_1000` (hypotheses: coprime n < m <= 1000, h + f != 0, b != d).
- 01:06 (a) `a_identities.py` (own code): on 3,507 random edge pairs alpha=(1+i)a', beta=(1+i)b' with
  N(a')=N(b')=e^2 (nine values of e, 93 pairs with a zero sum skipped): b' / gcd = unit * conj(a' / gcd) always; the
  law at (z2+z4):(z8+z6) <=> N(g) in {1,2}Q*^2; the law at (z2+z4):(z8-z6) <=> N(rho) in {1,2}Q*^2; **the two laws
  agree on every pair (3507/3507)**; all 729 pairs satisfying the law have the W form alpha = c(1+i)u(tau sigma)^2,
  beta = c(1+i)u'(tau conj sigma)^2, e = c N(tau)N(sigma). On 2,998 random (tau, sigma, u, u') the square built is
  magic, its four corners are exactly {N(Z1),...,N(Z4)}, and Z1(tau,sigma) = Z3(sigma,tau). Symbolic:
  2(w+X)(X+iY) = (w+X+iY)^2 mod w^2 = X^2+Y^2; 2 = -i(1+i)^2. No tau has tau^2 on a diagonal (|a|,|b| <= 60).
  0 failures.
- 01:12 (a, continued) Consequence of the check above, proved in one line: with alpha' = g rho, beta' = g u conj(rho),
  N(g) N(rho) = e^2, so N(g) and N(rho) have the same square class; the law at (z2+z4):(z8+z6) is "N(g) in {1,2}Q*^2"
  (because rho + u' conj(rho) is a rational integer times 1 or 1+i for every unit u'), the law at (z2+z4):(z8-z6) is
  "N(rho) in {1,2}Q*^2". **The two laws are equivalent.** The reduction (1) needs the corner law at ONE edge ratio of
  the square (either one, e.g. the Lean ratio (b+d):(h+f) alone), not two. NOTE.md's two characterisations are each
  correct (they are equivalent statements), so nothing there is false; it is redundant. The authors' `check2.py`
  only generates beta' = g conj(rho) (unit u = 1); my check draws all pairs of norm e^2, so all units are covered.
  I found no "K=0 argument" in the sources; none is needed: e^2 = N(alpha)/2 is fixed by the edges, and
  e = c N(tau) N(sigma) held on all 729 pairs.
- 01:13 (d) `sel.py` (own code: p-adic discs, my own constancy bounds, class of w+X taken with the sign of larger
  absolute value, simple-zero rule, closure under a common unit; candidates squarefree positive divisors of
  rad(2 det_j); primes: 2, primes of s1, s2, s1+-s2, all pairwise-resultant primes <= 5000, ALL primes < 200).
  Validation: `brute_local.py` (PARI p-adic square roots on random p-adic points, no disc code) on 28 (tau, p) cases
  including p = 2, class primes, resultant primes, good primes: sampled image = disc image in all 28 (0 sampled classes
  missing, 0 disc classes unsampled). `plant.py`: 64 rational points with t1 t2 != 0 on nine 2- and 3-form subsystems
  of 12 fibres (58 with a non-degenerate class tuple): 0 missing from the subsystem Selmer sets.
  Result `run_fibres.py` -> `res_R13_G200.json`: all 37 fibres with r <= 13 (including (4,1), (5,2), (8,7), (9,4),
  (12,5), (4,3)): Selmer set = the two degenerate tuples, no prime dropped, candidate counts 512 ... 524,288;
  **identical to the authors' `sel_R13_G200.json` on all 37 (sets and candidate counts)**. Laws A and B hold on every
  surviving tuple.
- 01:15 (d, continued) `run_fibres.py` on r = 14..30 (149 fibres) -> `res_14_30_G200.json`: Selmer set = degenerate on
  all 149, **identical to the authors' `selbig_14_30_G200.json` on all 149**. `res_extra_G200.json`: 28 more (a seeded
  random 25 with 31 <= r <= 80, and (70,29), (35,12), (40,9)): all degenerate. `forged.py`: 240 forged tuples on 8
  fibres (a degenerate tuple twisted by a class prime in d1 and d2 together, which keeps law A; in d1 alone, which
  breaks it; the same for d3, d4 and law B; and all five times 2): all 240 refused, by 2, 5, 7, 13, 17, 23, 29, 31, 37,
  41, 191, 199, 239. Symmetries: tau = 1+3i = (1+i)(2+i), 4+2i, 2-i, 3+5i = (1+i)(4+i), -1+4i, 6+9i give the same
  verdict as their reduced forms.
- 01:17 (e) `e_ident.py` (sympy): both identifications are polynomial identities: at ratio s2:s1 with (u,v) = (t1+t2,
  t1-t2): C3 = F0, C4 = F8, 4C1 = GU, 4C2 = GL, G4 = 4N(tau)^2 Wt (tower); at ratio (s1-s2):(s1+s2) with (u,v) = (t1,t2):
  C1 = F0, C2 = F8, 4C4 = GL, 4C3 = GU, G4 = 4N(tau)^2 Wt (DM). The two ratios are partners ((m+n):(m-n), the
  repository's `G1.partner_forms`), so the two findings are the same fact. The four forms C1..C4 alone (no Wt) force
  laws A and B on 37/37 fibres (my code), as the tower's `sublaws2.txt` says.
- 01:19 `ratios.py`: at a point of W (u = u' = 1) the two edge ratios of the square are (s1-s2):(s1+s2), twice-square
  type, and t1:t2, square type; the four corners are, up to one common factor, those of G1_FULL_SYSTEM.md "A primitive
  square" with (m,n) = (s1-s2, s1+s2), (m',n') = (t1,t2). 1,953 random cases, 0 failures.
- 01:20 `uniform.py` (which primes force the PRODUCT laws, r <= 13): with p = 2 alone, A 0/37, B 1/37; with 2 and the
  primes of s1, s2, s1+-s2: A 17/37, B 35/37; adding the primes of N(tau): A 31/37, B 37/37; all bad primes <= 5000:
  A 36/37; (13,10) needs good primes for law A. On r = 14..22 (partial, see the end) (16,9) has B not forced by
  2 + class primes + primes of N(tau).

## Findings (written 01:25-01:40)

### 1. FATAL (to claim (4) as worded; the mathematics is right): the closure is circular as stated
Claim (3) is "every rational point of F_tau satisfies A(tau) and B(tau)" for every non-special tau. This is
**equivalent** to the conclusion on W, not weaker:
- (W only special => (3)). Let tau be non-special and (t1:t2) a rational point of F_tau. Wt = t1^2+t2^2 is a square,
  so t1 + i t2 is in Q* Q(i)*^2 (if it is in i Q(i)*^2 = 2 Q(i)*^2 take sigma = (1+i)delta), so there is a Gaussian
  sigma with sigma^2 = c(t1 + i t2) and (tau, sigma) is a rational point of W. If every rational point of W has tau or
  sigma special, sigma is special, so t1 t2 = 0, and the two degenerate points satisfy A and B.
- ((3) => W only special) is the closure itself.
So "(corner law) + (3) => only degenerate squares" is NOTE.md's reduction "(corner law) => every square lies on W"
with the open problem on W put back in as a hypothesis. The closure has real content only for a hypothesis about
LOCAL data, which is what was computed:

  (3') For every non-special tau, every tuple of the fake 2-Selmer set of the descent on F_tau (five forms, or
  C1..C4 alone) has d1 d2 = |s1^2 - s2^2| and d3 d4 = 1 modulo Q*^2.

(3') implies (3) (a rational point's tuple lies in the Selmer set; Z_j = 2 d_j = i d_j in Q(i)*/Q(i)*^2), and then the
swap and Fermat give the conclusion. (3') is strictly stronger than (3), is not implied by any known conjecture
(Stoll's conjecture says some finite descent cuts out the rational points, not this first one for every tau), and is
not uniform (finding 6). Replacement text for the tower verdict, third bullet, from "**But it is not needed:**":

> **But it is not needed:** the fibre computation gives two product laws on the fake 2-Selmer set of F_tau,
> A(tau): d1 d2 = |s1^2 - s2^2| and B(tau): d3 d4 = 1 modulo squares, hence Z1 Z2 in |s1^2 - s2^2| Q(i)*^2 and
> Z3 Z4 in Q(i)*^2 at every rational point. Since tau <-> sigma swaps Z1 <-> Z3, Z2 <-> Z4, A(tau) and B(sigma)
> force |s1^2 - s2^2| to be a rational square, and with s1^2 + s2^2 = N(tau)^2 Fermat's theorem makes tau special.
> **So, conditionally on (i) the corner law and (ii') "for every non-special tau the fake 2-Selmer set of F_tau
> satisfies A and B", the 3x3 magic square of squares has only degenerate solutions.** (ii') is computed, not proved,
> and is not uniform. Stated for rational points instead of Selmer sets, (ii) would be equivalent to "every rational
> point of W lies over a special tau or sigma", so (i) + (ii) would only restate the reduction of NOTE.md. In a finite
> range the closure excludes only pairs (tau, sigma) with BOTH fibres computed, which NOTE.md's search (r, p <= 300)
> and the Demjanenko-Manin closures of `moon_dm.md` (every sigma, r <= 13) already exclude.

### 2. MUST: in a finite range the closure adds no exclusion
Known Sel(F_tau) = degenerate for tau in a finite set T excludes only W-points with tau AND sigma in T (up to the
symmetries). NOTE.md's search already excludes every (tau, sigma) with 0 <= s <= r <= 300, 0 <= q <= p <= 300, and
`moon_dm.md` closes F_tau for every sigma when r <= 13. The closure is a statement about a hypothetical uniform law;
it should not be presented as a result in any range.

### 3. MUST: claims (1) and (2), and the "two ratios" idea, are already in the repository; cite them
- `docs/G1_FULL_SYSTEM.md`, "A primitive square" (Lean `IsMSS.primitive_factorization`): b = s(mm'+nn'),
  d = s(mm'-nn'), f = s(nm'+mn'), h = s(nm'-mn'), (m^2+n^2)(m'^2+n'^2) = 2e^2, corners a^2 = n^2m'^2+m^2n'^2,
  i^2 = m^2m'^2+n^2n'^2, c^2, g^2 = e^2 -+ 2mnm'n', "a primitive square is the same thing as a pair of ratios for which
  these five numbers are squares". With (m,n) = (s1-s2, s1+s2) and (m',n') = (t1,t2) these are exactly C1..C4 and the
  centre (`ratios.py`, 1,953 cases).
- Lean `IsMSS.centre_two_ratios`, `IsMSS.two_mul_norms_isSquare`, `IsMSS.norms_parity`: 2(m^2+n^2)(m'^2+n'^2) is a
  square, exactly one of the two numbers is even. Hence the corner law at one ratio is the corner law at the other
  (finding 4), and W is the case c = 1 that G1_FULL_SYSTEM.md already isolates ("both ratios are of the exceptional
  type ... The argument does not exclude this case").
- The swap tau <-> sigma is the repository's partner/rotation ((m+n):(m-n), Lean `G1.partner_forms`,
  `G1.fullSquares_partner`; GLOSSARY "partner"). What is new relative to the repository is the Gaussian form, the
  fibration of W over tau, and the Fermat closing step.

### 4. SHOULD: the corner law is needed at ONE ratio, not two (NOTE.md, "Reduction")
N(g) N(rho) = e^2, so the two conditions coincide (3,507/3,507 pairs; it is `two_mul_norms_isSquare`). Replacement for
NOTE.md lines 19-26 ("Reduction ... So if the corner law holds for both ratios, then, after scaling,"):

> **Reduction.** Write alpha' = h rho, beta' = h u conj(rho) with h = gcd(alpha', beta') and u a unit (rho and
> conj(rho) are coprime because N(alpha') = N(beta')). The law at (z2+z4):(z8+z6) says N(h) is a square or twice a
> square, the law at (z2+z4):(z8-z6) says the same of N(rho); since N(h) N(rho) = e^2 these are the same condition
> (in the repository: `IsMSS.two_mul_norms_isSquare`), and it holds exactly when rho is a unit times a Gaussian square
> and h is a rational integer times a unit times a Gaussian square. Checked on 20,000 random pairs (`check2.py`, unit
> u = 1 only) and on 3,507 pairs of equal square norm with all units (`review/a_identities.py`). So if the corner law
> holds for one edge ratio of the square, then, after scaling,

### 5. SHOULD: one wrong sentence in the tower's late finding
"a magic square of squares has two edge ratios of degenerate type (corner law), with m^2+n^2 = N(tau)^2 and
N(sigma)^2": in one arrangement the two ratios (b+d):(h+f), (b+d):(f-h) are (s1-s2):(s1+s2), with m^2+n^2 =
2N(tau)^2, and t1:t2, with N(sigma)^2; exactly one of the two numbers is even (`IsMSS.norms_parity`). Replacement:

> In the original language: in one arrangement a magic square of squares on W has the edge ratios
> (s1-s2):(s1+s2) (m^2+n^2 = 2N(tau)^2) and t1:t2 (m^2+n^2 = N(sigma)^2); the rotated arrangement has their partners
> s1:s2 (N(tau)^2) and (t1-t2):(t1+t2) (2N(sigma)^2). If the four-class descent at the tau-ratio gives d1 d2 =
> |s1^2 - s2^2| and at the sigma-ratio d3 d4 = 1 (on the corner forms of the other fibration), then |s1^2 - s2^2| is
> a square and s1^4 - s2^4 = +-square contradicts Fermat unless the square is degenerate.

### 6. SHOULD: law A is the non-uniform part
`uniform.py`: law B is forced by 2, the primes of s1, s2, s1+-s2 and of N(tau) on 37/37 fibres r <= 13 (but not on
(16,9)); law A needs pairwise-resultant primes on 6 of 37 and good primes on (13,10). Any attempt at (3') should be
aimed at A; COMPLETE.md section 7, test 6 (the four-class descent is not a law at the bad primes) is the same
phenomenon on the census side.

### 7. Checked and correct (no change needed)
- (a) Reduction, all units u, u', non-primitive scalings, e odd and even; corners = {N(Z1..Z4)} for all unit choices;
  every square the law allows is on W (729/729 constructed). No "K = 0" argument is needed: e^2 = N(alpha)/2.
- (b) 2(w+X)(X+iY) = (w+X+iY)^2 on w^2 = X^2+Y^2; 2 = -i(1+i)^2, so 2 = i and -1 = 1 in Q(i)*/Q(i)*^2;
  Z_j = 2 d_j = i d_j; degenerate tuples (2|s1+s2|, 2|s1-s2|, 2, 2, 2) at (1,0) and (|s1-s2|, |s1+s2|, 2, 2, 1) at
  (0,1); both satisfy A and B; both are W-points (sigma = 1 and sigma = 1+i); the laws use products only, invariant
  under (t1,t2) -> c(t1,t2). The normalisation "t1, t2 primitive integers, w_j > 0, 2w_j when w_j + X_j = 0" is
  implicit in the tower; it is consistent.
- (c) Q(i)*^2 meets Q* in +-Q*^2 ((a+bi)^2 rational forces ab = 0); Z1 Z2 != 0 for non-special tau; Fermat
  x^4 - y^4 = z^2 applies to both signs (swap s1, s2); special tau <=> s1 s2 = 0 (s1^2 = s2^2 is impossible:
  2 s1^2 = N(tau)^2); special fibres give exactly the squares with 3 or 1 distinct entries.
- (f) No evasion: a W-point with tau or sigma special has two corners equal to the centre; any repeated entry on W
  forces u = 0, v = 0, u = +-v, u = +-2v or v = +-2u (Lean parametrisation), and the last four give five or seven squares
  in arithmetic progression, impossible; so "degenerate" on W is exactly "tau or sigma special". A square off W
  violates the corner law; the Lean hypotheses h+f != 0, f-h != 0, b != d hold for distinct entries; n < m is WLOG
  (anti-diagonal reflection gives the reciprocal ratio, signs of roots are free).
- (d) My independent descent agrees with the authors' on all 186 fibres they published (37 + 149).
- (e) Both identifications hold and are consistent (partners). Laws A and B are implied for every tau with
  max(|s1|,|s2|) <= 5000 by LAST_PAIR.md section 12 (four-class descent at the 1,523 degenerate-type ratios to 5000
  leaves exactly the degenerate tuples), if that program is right (not re-run here); nothing in the repository
  contradicts them. My reading of the class bookkeeping (not checked against `tuple_descent.py`): with the repository's
  forms, P0 = i conj(Z1)-type, PL = 2 conj(Z4), PU = 2i Z3, so the first-descent class is d = 2 d1 d2 d3 d4 =
  2|s1^2 - s2^2| = 2mn at the twice-square ratio: even, as Theorem F requires.

### 8. Prior art (g)
- Nothing found that combines two edge ratios with Fermat's right-triangle theorem for magic squares of squares
  (web: arXiv, MathPages kmath417/kmath511, Wikipedia; repository: `history/docs/PRIOR_ART_2026-12.md` line 198 says
  the pairing statement m^2+n^2 in {sq, 2 sq} was not found; `docs/NOVELTY.md`). Absence of evidence only.
- Overlaps to cite: the repository itself (finding 3); O. M. Cain, arXiv:1908.03236, section 4, the case K = Z[i]
  (three Gaussian alpha, beta, gamma of equal norm for the three lines of the hourglass; a sufficient condition and a
  search method, no Fermat argument); MathPages kmath417 builds squares from X, Y, A, B through "the two ways of
  multiplying" (X^2+Y^2)(A^2+B^2), which is the tau*sigma / tau*conj(sigma) structure of W; its formulas are images
  that I could not read, so whether it already has W's parametrisation is open.

## Tallies (01:33)
- Fibres computed with my own descent: 248 distinct tau (all 37 with r <= 13; all 149 with 14 <= r <= 30; 25 seeded
  random with 31 <= r <= 80; the Pell-type (29,12), (70,29), (169,70), (408,169) with |s1 - s2| = 1; 14 tau with
  259 >= r >= 247 chosen for the most prime factors, up to 2^31 candidate tuples; 22 of 30 seeded random with
  100 <= r <= 400 when this was written, the run `run_big.log` was still going). Every one: Selmer set = the two
  degenerate tuples, no prime dropped, laws A and B hold. Agreement with the authors on all 186 fibres they published.
- Product laws on r <= 22 (102 fibres): B is forced by the bad primes <= 5000 on 102/102, A on 97/102; good primes
  < 200 are needed for A on 5 of 102 ((13,10) and four with 14 <= r <= 22).

## Verdict
**Holds with gaps.** Every identity in (1), (2), (4) is correct (own code, symbolic and on thousands of random cases),
the class bookkeeping of (b) is correct, Q(i)*^2 meets Q* in +-Q*^2, the Fermat step is correct in both signs, the
special tau are exactly s1 s2 = 0 and their fibres are exactly the 3-or-1-entry squares, and no non-degenerate square
evades the argument. My independent Selmer computation reproduces the authors' fibre results exactly and extends them
to 248 fibres. But:
1. FATAL to the wording: hypothesis (3) in its points form is equivalent to "W has only degenerate points", so
   "(corner law + fibre law) => only degenerate" restates NOTE.md's reduction. Only the Selmer form (3') is a genuine
   hypothesis; it is computed, unproved and not uniform (law A needs good primes for some tau).
2. MUST: no exclusion in any finite range beyond what NOTE.md's search and moon_dm.md already give.
3. MUST: (1), (2) and the swap are in the repository already (G1_FULL_SYSTEM.md, `IsMSS.primitive_factorization`,
   `IsMSS.centre_two_ratios`, `G1.partner_forms`); cite them.
4. SHOULD: the corner law at one ratio suffices; one wrong sentence in the tower's late finding; aim any proof at law A.

## Scripts (all `<workspace>/next/push/review/`, written by the reviewer, run with `python3 -I`)
`a_identities.py` (reduction, corners, swap, symbolic identities), `sel.py` (descent: local images by p-adic discs,
Selmer set), `run_fibres.py` and `sel2.py` (runs; `sel2.py` builds candidates coordinate by coordinate with pruning),
`brute_local.py` (PARI sampling of local images), `plant.py` (planted points on subsystems), `forged.py` (forged
tuples, symmetries), `e_ident.py` (both census identifications, four-form laws), `ratios.py` (edge ratios of W-points
against G1_FULL_SYSTEM.md), `uniform.py` (which primes force A and B). Outputs: `res_R13_G200.json`,
`res_14_30_G200.json`, `res_extra_G200.json`, `res_stress.json`, `res_big.json`, `run_*.log`, `uniform_14_22.log`.
Authors' outputs were read only to compare (`tower/sel_R13_G200.json`, `tower/selbig_14_30_G200.json`).
- 01:35 run_big stopped by the reviewer after 22 of 34 fibres (all Selmer = degenerate); res_big.json holds them.
