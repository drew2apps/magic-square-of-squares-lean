# X7 report

> Integrator's note (I16c, run 16): X7's log, unchanged. Review z49 (an AI agent): holds, tier D; Lemma X7-M8 is round 13's 7G-M-1 (its 20 closures are not new in run 16); beyond the round-12 list the claim "all exponents" rests on round 10's sign-pattern assignment, not rechecked (see `X7_SIDE_MOD8.md` §0).

Written by an AI model (X7), not read by a person.

Started: Sun Nov 29 01:35:57 UTC 2026

## Progress
- 01:36 read briefs; starting background reading.
- 01:45 Local solubility of U(x,y) = mu W^4 (W in Q_l(i)) for (K,m) = (5,4), (6,5), e1 = +1: mu = +3 has local
  points everywhere (trivial points); mu = -3 has no 2-adic point (also none at l = 5, 13, 29, ...). `x7/x7_local.py`.
- 01:47 Found a 4-line 2-adic argument: for X, Y of odd norm, U(X) = (1 + e1 + e3) Xbar^{4K} (mod 8) and
  Y^{4L} = 1 (mod (1+i)^7), so **mu = 1 + e1 + e3 (mod 8)**. For cos-sin (e1 = +1) with mu = +-3: e3 = -1 impossible,
  e3 = +1 forces mu = +3. Checking now (exact script, mapping to sign patterns of the residual list).
- 01:52 `x7/x7_mod8.py` / `x7_mod8.txt`: Lemma X7-M8 checked ((A) exhaustive mod 16, (B) sympy for 480 families
  K <= 16, (C) 1488 random tests). Applied to the round-12 residual (k, l <= 6): of the 40 open side sign patterns,
  the 20 with e3 = -1 are closed (all primes, all exponents of the other prime); the 20 with e3 = +1 remain, now
  with mu = +3 exactly. No whole support closes (each support keeps its e3 = +1 pattern). p^5 q: pattern (1,-1,-1)
  closed, (1,-1,1) open with mu = +3.
- 01:52 Now: quotient genera of the curve for the remaining twist (+3, e3 = +1), via fixed-point counts.
- 01:55 `x7/x7_quotients.py` / `.txt`: the visible automorphism group G (order 64) of the curve for the remaining
  twist (mu = +3, e3 = +1); genus of C'/H for all 137 subgroups H by the Lefschetz/Riemann-Hurwitz count: (5,4):
  genus 0 or >= 4 (smallest over Q: 4, 5, 5, 5 = route 2's curves; over Q(i): two of genus 4, two of genus 5);
  (6,5): 0 or >= 5. No elliptic or genus-2 quotient by G.
- 01:56 Conductor message received (Lean preference, Lean-plan sections, hard stop 08:00 UTC). No Lean toolchain or
  Mathlib is installed in this sandbox (`~/.elan/toolchains` empty, no network), so Lean will be a written plan with
  a draft statement, not compiled.
- 02:00 Corollary X7-M8b (in `x7_mod8.py` (F)): for the 20 remaining patterns (e3 = +1, mu = +3) the prime with
  exponent K (p for sigma-side, q for pi-side) is = 1 (mod 8), hence = 1 (mod 24) with Theorem HgSide.
  `x7_simple.py`: the Q(i)-quotients y^2 = h(w)/3, (w^2+4)h(w)/3 (genus 4, 5; resp. 5, 6) have irreducible
  Frobenius polynomials at 12-13 split primes: simple over Q(i). `x7_update_residual.py` writes
  `x7/residual_k6_l6_x7.txt` (86 supports, 20 side patterns closed, 20 left). Writing `x7/X7_SIDE_MOD8.md`.
(Timestamps above corrected at 02:00 from `date -u`; the earlier ones were estimates.)
- 02:05 Note written: `x7/X7_SIDE_MOD8.md` (lemma, proof, corollaries, closures table, local solubility, quotient
  genera, Lean plan, prior-art search, files). Input `mu = +-3^j` made explicit: Res(P, P*) = 3 for both families and
  both e3 (asserted in `x7_mod8.py` (D)); HgSide(b) is still needed (it excludes mu = +1, which the congruence alone
  would allow for e3 = -1). Prior art: uwe-schwarz d35c18f text search + one web search, nothing of this kind.
- Next: rank lower bound from known points on the genus-4 quotient y^2 = D(c) (is Chabauty even possible there?).
- 02:10 `x7_rank_lower.py`: from the known points, rank J(Q) >= 3 for y^2 = D(c) ((5,4), genus 4; uses the relation
  (theta^2 - 1) = square * rational in L); >= 2 for 2(1-c)D; >= 0 for 2(1+c)D (points only at c = +-1, infinity).
  Observation: with c = x/2, D(x/2) = V_K^2 + V_K V_m + 1 (V_n(x) = 2 T_n(x/2), monic integral), so
  y^2 = 2(1+c)D is the monic odd-degree model y^2 = (x+2) Dt(x), genus 5 ((5,4)) / 6 ((6,5)). Every configuration
  gives a point on it with c = Re(X^4)/p^2 != +-1. If its Jacobian has rank 0 and its rational points are only
  c = +-1, infinity, the whole family closes for all L. Risky attempt: implementing a 2-descent (odd degree,
  Schaefer/Stoll) in PARI, with controls against ellrank. GRH-conditional unless bnfcertify finishes.
- 02:30 `x7_descent.py`: odd-degree 2-descent (Schaefer/Stoll) in PARI. Controls: 13 elliptic curves agree with
  `ellrank` (Sel bound = R in all 13); 571a1 gives dim Sel = 2 = 2-rank of Sha (ellrank s = 2); genus-2 sanity runs.
  On the target y^2 = (x+2)Dt(x) ((5,4)) the 2-adic local image is the hard part (target dim 7: J(Q_2)[2] has
  dim 2, g = 5); sampling reached 5, then 6 with the 2-torsion images; running with wider sampling.
  Field facts: Q[x]/Dt = Q(a), a^10 - a + 1 (polredbest), class number 1, totally complex; disc(F) =
  -29*4127*80317 (odd, squarefree). (6,5): Q(a), a^12 - a + 1, disc = 5*89*19395030961.
- 03:09 DESCENT RESULTS (`x7_descent_run.txt`, bnfcertify = 1 on every field, so no GRH): rank J(Q) <= 1 for
  y^2 = (x+2)Dt(x) ((5,4), genus 5); <= 3 for y^2 = 2(1-c)D ((5,4)); <= 2 for (x+2)Dt(x) ((6,5), genus 6); <= 3 for
  2(1-c)D ((6,5)). Local images reached their theoretical dimensions at every prime; 40-500 extra samples per prime
  stayed inside. Next: is [(2,6) - oo] torsion? (torsion bound), then Chabauty for rank <= 1 < g = 5.
- 03:11 `x7_torsion.py`: gcd #J(F_l) = 4 for both curves; 4*[(2,6) - oo] != 0, so (2,6) has infinite order:
  rank J(Q) = 1 exactly for y^2 = (x+2)Dt(x) ((5,4)), and 1 or 2 for (6,5). Point counts: for (5,4), C(F_5) has
  exactly 4 points = the reductions of oo, (-2,0), (2,+-6): Chabauty-Coleman at p = 5 with one annihilating
  differential per disk would give C(Q) = {oo, (-2,0), (2,+-6)}. Attempting it.
- 03:13 Plan for (5,4): Chabauty at p = 3 instead of 5 (at 5 the needed multiple is 473*(P+T), too big):
  C(F_3) = {oo, (1,0), (2,0)}; (2,6), (2,-6) lie in the disk of the 3-adic Weierstrass point (rho, 0), rho = 2
  mod 3, so int_oo^{(2,6)} = int_{(rho,0)}^{(2,6)} (2-torsion integrates to 0) is a tiny integral in y. Per disk:
  Strassmann on the odd series lambda(y) = y mu(y^2) with s = 9 sigma. Writing `x7_chabauty.py`.
- 03:16 **`x7_chabauty.py` (p = 3): Strassmann bounds N = 0 (disk of oo), N = 0 (disk of W = (-2,0)), N = 1 (disk
  of (rho,0), the zero s = y^2 = 36 being P+-). With rank J(Q) = 1 this gives C(Q) = {oo, (-2,0), (2,+-6)} for
  y^2 = (x+2)Dt(x), i.e. y^2 = 2(1+c)D(c). A configuration of the family (K,m) = (5,4), e1 = e3 = +1 (any mu, any L)
  gives a point with c = Re(X^4)/p^2 != +-1, so this family would be EMPTY; with X7-M8 (e3 = -1) all 8 supports
  with (K,m) = (5,4) in the k,l <= 6 list would close, p^5 q included.** NOT YET CLAIMED: independent checks
  running (rank via a second rational divisor, precision, seeds, shifted model).
- 03:19 Checks: descent repeated with seeds 2, 3 and shifted models F(x+1), F(x+3), F(x-4): same Selmer dims
  (`x7_descent_check.txt`). `x7_chabauty_check.py`: the 3-adic integrals over the Mumford representatives of
  2P, 3P, 4P, 5P, 7P, 3P+T, -6P+T (exact Cantor) equal n*v to 3^55 - 3^118 (`x7_chabauty_check.txt`); the
  Strassmann coefficients are known to absolute precision >= 3^117 (valuations 0..19).
- 03:22 Controls against undercounting: three curves built with many rational points (genus 2, 2, 3) have
  descent bound >= the rank lower bound from their points (4/4, 4/4, 7/6). `x7_closure_54.py`: the map
  configuration -> C+ is the exact identity p^22 (xC+2) Dt(xC) = 4 A^2 U Ubar (sympy), and xC = +-2 only when
  N(X) is not an odd prime. So: **family (5,4), e1 = e3 = +1 empty for all primes and all exponents (2-descent +
  Chabauty at 3, tier D); with X7-M8 all 8 supports with (K,m) = (5,4) of the k,l <= 6 list close, among them
  p^5 q and p q^5.** Next: (6,5) (C+ has rank 1 or 2; p = 3 leaves two disks (0,+-1) without a base point).
(Timestamps after 02:00 corrected at 03:26 from `date -u`.)
- 03:26 Note updated (`X7_SIDE_MOD8.md` §§0, 4a, 4b); `x7_descent_controls.py` / `.txt` collects the controls;
  `residual_k6_l6_x7.txt`: 78 of 86 supports open; none with k + l <= 6; for k + l = 7: (6,1), (1,6) (family (6,5))
  and the two 2b supports.
- 03:40 (6,5): <D2, P, T> has index 2 in J(F_3) (order 512 of 1024) and misses [(0,+-1) - oo]. If rank J(Q) = 1, then
  delta(G) = span(delta P, delta T) and [J(Q) : <D2,P,T>] is odd, so the two problem disks at 3 contain no rational
  point (MW sieve at 3), and the (5,4)-style Chabauty would finish. Rank is 1 or 2: searching for a rational divisor
  whose descent image is the third Selmer class.
- 03:39 (6,5) rank test (`x7_rank65.py`): log P and log D2 (D2 = (x^2+x-1, x+2), via 128 D2 + P + T in the kernel
  of reduction at 3; points of the disks (0,+-1) come in involution pairs and are integrated from (0, sqrt 10))
  have 2x2 minors of valuation 2-4, i.e. independent; but the cross-checks on 256 D2 and 128 D2 + 3P + T agree
  only to 3^28 at precision 3^120 (2P, 3P+T to 3^117). Rerunning at 3^240 to see whether this is precision loss.
  Note: delta(P) = delta(T) in Sel (theta^2 - 4 is a square in L), so P - T = 2E1 for a rational E1 (not found).
- 03:43 At 3^240 the D2 cross-checks agree to 3^46 (was 3^28 at 3^120): precision loss, not an error. So
  log P, log D2 are independent: **rank J(Q) = 2 for the (6,5) curve** (descent bound 2). Chabauty with r = 2 < 6
  is possible at 3 if int_oo^{(0, sqrt 10)} can be computed (disk (0,1); disk (0,2) by the involution).
- 03:50 512*[(0, sqrt 10) - oo] over Q(sqrt 10) computed by Cantor in 150 s (coefficients ~3*10^5 chars); the class
  of (0,1) mod 3 has order 512 in J(F_3) and every element of its coset mod red(H) too, so 512 is needed.
  Writing `x7_chabauty65.py`: logs of P, D2, base integral I0 = int_oo^{(0, sqrt 10)}, cross-check with a second
  base point (3, sqrt F(3)), then Strassmann in the five disks at 3.
- 04:05 512[Q0 - oo] has its support in one 3-adic factor of degree 6 reducing to (x^3+2x+1)^2: involution pairs
  over F_27. Generalising the integration: for a point R with unit y, integrate from the Teichmueller centre
  Z = (tau(x_R), Y0), Y0^2 = F(tau(x_R)), Y0 = y_R mod 3, in the algebra Q_3[x]/h; the constants int_oo^Z cancel in
  involution pairs (checked: residues of x square, charpoly of y even mod 3).
- 04:23 (6,5) Chabauty run (`x7_chabauty65.py`) after fixes (precision lost to close roots of h: ~60 digits per
  conjugate left; series root replaced by a binomial expansion; charpoly variable). Waiting for I0, its
  cross-check with (-3, sqrt(-64079)), and the five Strassmann bounds.
- 04:42 I0 = int_oo^{(0, sqrt 10)} obtained (valuations 1, precision 3^115). All its coordinates have valuation 1, so
  for the disk (0,1) the differential must also vanish at (0,1) mod 3 to get Strassmann N = 0; the script now
  searches Ann for such a c. Cross-check base point (-3, sqrt(-64079)) running (512 multiple over its field).
- 04:57 (6,5) run finished: disks oo, W: N = 0; disk (rho,0): N = 1 (P+-); disk (0,1) with a c vanishing at (0,1)
  mod 3: N = 0. BUT the cross-check of the base integral FAILED (I0(Q0') - I0(Q0) - tiny has valuations 1-2), so
  I0 (or I0') is wrong: the extension-pair integration is suspect. (6,5) NOT decided; debugging.
- 13:42 Resumed after the server stop at about 05:09 (conductor message; new hard stop 17:00). Round 13's
  `seven_goal_modular/` (7G-M-1) reportedly has the same mod-8 fact; to be cross-referenced. Resuming the
  (6,5) base-integral debugging.
- 13:54 BUG FOUND in the pair integration (`integral2`): the series in t = x - tau(x) was built as a PARI series
  whose coefficients are POLMODs in x; x has the highest variable priority, so PARI silently treated t as a
  constant inside the POLMOD. Rewritten with explicit coefficient lists (Taylor coefficients of F at tau(x) and the
  recurrence for G^(-1/2)). Test: integral(R + T) - integral(R) now vanishes to 3^37 (old code: valuations 1-2).
  The (5,4) proof does not use this code (only integral(), whose series have p-adic number coefficients).
  Rerunning x7_chabauty65.py (cached multiples).
- 13:56 **(6,5) rerun with the corrected pair integration (`x7_chabauty65.txt`): cross-check of the base integral
  now holds to 3^91 (I0(Q0') - I0(Q0) - tiny); Strassmann N = 0 (oo), 0 (W), 1 (rho, = P+-), 0 (disk (0,1), with a
  c in Ann vanishing at (0,1) mod 3 and c.I0 of valuation 1), disk (0,2) by the involution. With rank 2
  (descent <= 2, x7_rank65: logs of P, D2 independent): C(Q) = {oo, (-2,0), (2,+-6)} for y^2 = (x+2)Dt6(x).**
  Next: identities (I1), (I2) for (6,5), updated residual list, write-up.
- 14:01 (6,5) rerun with the R + T check inside the script: same result; outputs reproducible (`cmp`):
  x7_chabauty65, x7_mod8, x7_update_residual. Note `x7/X7_SIDE_MOD8.md` updated (§§0, 4b, 5, 7, 8).

## Final

Written by an AI model (X7), not read by a person. Tier D throughout (written proofs + scripts run here; nothing
reviewed). No census count changes. No priority claimed.

**Bottom line.** All 20 side supports with twist ±3 left open by round 12 (k, l <= 6) are closed for all primes and all
exponents of the other prime: 20 sign patterns (e3 = -1) by a 2-adic congruence, 20 (e3 = +1) by 2-descent and
Chabauty at 3 on the genus-5 / genus-6 quotient y^2 = 2(1+c)D(c). The round-12 residual drops from 86 to 66 supports
(27 interior, 39 of shape 2b); none with k + l <= 6; for k + l = 7 only the two 2b supports. `x7/residual_k6_l6_x7.txt`.

Closures:
1. **Lemma X7-M8** (written proof, `x7_mod8.py`): in the side identity U(X) = mu Y^{4L} (X, Y odd norm),
   mu = 1 + e1 + e3 (mod 8). With HgSide(b),(c) (mu = +-3^j, j odd; Res(P,P*) = 3 checked) and HgT: e3 = -1 is
   impossible, e3 = +1 forces mu = +3; and then N(X) = 1 (mod 8). Same statement as round 13's 7G-M-1 (found
   independently).
2. **Theorem X7-C54** (family (K,m) = (5,4), e1 = e3 = +1, any mu, any L): every configuration gives a rational point
   (xC, ...) on C+: y^2 = (x+2)Dt5(x) with xC != +-2 (identities (I1), (I2), sympy). C+(Q) = {oo, (-2,0), (2,+-6)}:
   rank J = 1 (2-descent <= 1 with bnfcertify; (2,6) of infinite order, torsion bound 4), Chabauty at 3 with
   Strassmann N = 0, 0, 1 in the three disks. Closes the 8 supports with (K,m) = (5,4): p^5 q, p q^5, p^5 q^2, ...
3. **Theorem X7-C65** (family (6,5)): C+: y^2 = (x+2)Dt6(x), genus 6; rank J = 2 (descent <= 2; P and
   D2 = (x^2+x-1, x+2) have independent 3-adic logs); Chabauty at 3 with five disks (N = 0, 0, 1, 0, and the
   involution image); base integral of the disk (0,1) from 512[(0, sqrt 10) - oo] over Q(sqrt 10), checked by R + T
   (3^37) and a second base point (3^91). Closes the 12 supports with (K,m) = (6,5): p^6 q, p q^6, ...

Dead ends (with reasons): no elliptic or genus-2 quotient exists (all 137 subgroups of the visible automorphism group of
order 64 give genus 0 or >= 4 / >= 5; the Q(i)-quotients of genus 4-6 have simple Jacobians), so the brief's route
(rank-0 elliptic quotient, RankZeroGen) does not exist here; local methods cannot decide e3 = +1 (trivial points);
factorisation over Q(i, 3^{1/4}) and the pinch method give no bounded equation; y^2 = D(c) has rank >= 3.

Bug found and fixed: the first version of the pair integration (only used for (6,5)) mixed a PARI series variable
with POLMODs in x; caught by the base-point cross-check (valuations 1-2), fixed, checks now pass. The (5,4) proof
never used that code.

Lean plan (note §5): X7-M8 is congruences and ring identities only (decide over residues mod 8,
sub_dvd_pow_sub_pow, the identity U - (1+e1+e3) Xbar^{4K} = (X^2 - Xbar^2) Q); its hypothesis mu = +-3 is tier C.
For X7-C54 / X7-C65: (I1), (I2) and the deduction are ring identities; the curve statement C+(Q) = {4 points}
would enter as a named hypothesis (like LemmaD); no Lean infrastructure exists for hyperelliptic descent or p-adic
integration (RankZeroGen is for y^2 = x(x-e2)(x-e3) only). No Lean toolchain in this sandbox: nothing compiled.

What must be trusted: PARI 2.17.4; my descent / Cantor / Chabauty code (controls: 13 curves vs ellrank, a Sha
example, many-point curves of genus 2-3, seeds, shifted models, integration of nP, nP+T, R+T, two base points);
round-10/11 inputs (Lemma X, HgSide, HgT); standard theory (descent, Coleman integration, Strassmann).

Files: `/home/claude/conductor/x7/` (note `X7_SIDE_MOD8.md`, scripts `x7_*.py` with `.txt` outputs, caches
`cache_R512_*.txt`). Nothing in int16 was edited; nothing pushed or posted.
