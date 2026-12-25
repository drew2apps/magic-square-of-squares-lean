> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `wildB.md` of the research of 22–23 December 2026 (cross-field ideas; a closed-form parity map), copied from the research reports folder (sha256 a0a2d984e18a85b1…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

# wildB: wild, cross-field ideas for "no 3×3 magic square of nine distinct squares"

Written with Claude (an AI model). Research agent WILDB, 23 December 2026 (UTC). **Tier D throughout**: AI-written
arguments and computations; nothing here has been read by a person. Work folder `<workspace>/next/wildB/`;
everything else only read; nothing sent or pushed.

## SUMMARY (final, 05:50 UTC)

1. **Fourteen wild ideas tested; one strong survivor.** The idea table below gives each idea with its kill test:
   9 killed (Gaussian/quadratic-field analogues, char-p supersingularity, étale covers/orbifold pencils,
   Chabauty–Kim/δ-geometry, ball quotients/Bogomolov, Fermat's four-squares-in-AP, Hamiltonian/sum-of-squares/
   Ax–Kochen, uniform Mordell–Lang, lattice-point additive combinatorics), 1 a heuristic only (expected count), 1
   conditional and untested numerically (relative Zilber–Pink), 1 untested (Long's exceptional equations: only the
   abstract was reachable, and it is conditional on an effective Vojta statement), 2 survived (forced parity laws).
2. **The survivor: an exact parity map of the degenerate class cover of W (machine-guided invariant discovery).**
   F₂ linear algebra on BACKWARDS' root numbers, then F₂ regression on arithmetic features, found closed forms for
   the ℚ(i)-root numbers of all the non-CM factors. With m = #{q ≡ 3 (4) prime, q | rs(r² − s²)} and
   n = #{q ≡ 3 (4) prime, q | ab}:
   w(M4a/ℚ(i)) = −(−1)^m, w(M6/ℚ(i)) = (−1)^m, w(M4c/ℚ(i)) = (−1)^n, w(M4e/ℚ(i)) = sign(b)(−1)^n,
   w(M4b/ℚ(i)) = −(−1)^{m+n}, with no exception on 737 + 600 + 180 fibres; similar closed forms for all 18
   conjugate-pair classes, which predicted 2,610/2,610 root numbers on 145 fresh fibres. Hence the law
   **(R6) w(M4a/ℚ(i))·w(M6/ℚ(i)) = −1 for every τ**, tested with a 1-second-per-fibre falsifier on more than
   2,000 further random fibres up to r ≈ 10⁵ without a violation (totals in the log below).
3. **Why it holds, and how far it is proved (argued here, tier D).** M6 is M4a with one root replaced by its complex
   conjugate (same constant up to squares). Split primes cancel (both curves are base changes of ℚ-curves).
   At inert primes, multiplicative reduction occurs exactly at q | rs(r² − s²), for both curves (split over F_{q²}:
   −1 each); everything else gives +1. At 1 + i a symbolic computation of c₄, c₆, Δ gives w_{1+i}(M6) = −1 for every
   τ and w_{1+i}(M4a) = +1 when 4 | rs. **One gap is left: M4a at 2 when rs ≡ 2 (mod 4)** (potentially good, wild
   reduction). It is a finite residue-class computation; the data give +1 throughout.
4. **What it buys, and what it does not.** If (R6) is proved, no fibre of the degenerate class is parity-blocked: some
   ℚ-twist of M4a (when m is even) or of M6 (when m is odd) has root number −1. With the Dokchitsers' p-parity
   theorem this gives odd 2^∞-Selmer rank for that quadruple on every fibre. This removes the falsifier BACKWARDS
   named for route B2. It gives **no rank statement**: on 2 of BACKWARDS' 143 fibres (13 + 12i, 18 + 13i) every
   root-number −1 member has rank ≥ μ + 1. So it is not progress on non-existence by itself. No source states these
   laws (one web search: the constant-root-number phenomenon is known, after Washington, Cassels–Schinzel and
   Desjardins arXiv:2011.02386, Helfgott; repository grep: none).
5. **The heuristic, calibrated.** An independent-cell model predicts 1.48 primitive seven-square squares (two full
   lines through the centre and two more cells) with centre root ≤ 6·10⁴; there is exactly one, Bremner's (z = 425).
   For nine squares it predicts about 10⁻³ in all and about 10⁻⁴⁰ beyond Long's bound 2·10¹⁵. No local factor kills
   the count; the decay is archimedean. Believed, not proved: the statement is true "for size reasons". This argues
   against further congruence routes and for height-theoretic work at the wall.
6. **Recommendation** (end of file): one direction, the proof of the parity map, with a 1-second falsifier. A
   second slot is offered only weakly.

Running log:
- 04:45 UTC start. Read backwards.md, SURFACE_W.md, README, the round-16 "wild lane" (MOONSHOT_WILD.md: W-1..W-8
  already killed Frey curves, abc, sign quotients, descent maps (Kobayashi–Ochiai), S-units (Theorem S), the
  polynomial analogue over ℂ (partly), orthogonal matrices, mass formula, Pila–Wilkie, Brauer–Manin on V).
  Those are not re-proposed here.
- 05:04 UTC, first kill tests done (details in the idea table below, filled in as it goes):
  - **Survivor (strong): forced parity laws on the degenerate class cover ("machine-guided invariant discovery").**
    F₂ linear algebra on the 16 root-number signs of BACKWARDS' census (8 factor curves × 2 ℚ-twists, 737 fibres,
    `roots_r60.jsonl`) finds, besides three trivial ones, three non-trivial laws holding on all 737 fibres:
    **(R6) w(M4a⁺)w(M4a⁻)w(M6⁺)w(M6⁻) = −1**, (R5) w(M4a⁺)w(M4a⁻)w(M4c⁺)w(M4c⁻)w(M4b⁺)w(M4b⁻) = +1,
    (R4) w(Ef)w(M4c⁺)w(M4c⁻)w(M4e⁺)w(M4e⁻) = +1; each factor's ℚ(i)-root number varies (≈50/50), so the laws are
    not trivial. Mechanism on 6 fibres: at every odd prime the local root numbers cancel within the relation; the
    whole sign sits at p = 2 (R6: −1 at 2, +1 at ∞). Consequence if (R6) holds for every τ: **no fibre is
    parity-blocked** (some twist of M4a or M6 always has root number −1), which removes the falsifier BACKWARDS named
    for its route B2. Extension to r ≤ 90 running.
  - Killed: Gaussian and quadratic-field analogues (no solution over ℤ[i], centre root |γ₀| ≤ 45√2, nor for rational
    plane points over ℚ(√d), d = 2,3,5,6,7 (z ≤ 3000), −1,−2,−3,−7 (z ≤ 1500)): no contrast with ℚ at small height.
    Char p: V mod p is not supersingular (p = 7, 11, 19, 23, 31: (#V(F_{p²}) − 1 − p⁴)/p² not an integer), so no
    Shioda-type unirationality and no char-p counter-analogue.

## The idea table (kill tests; ≤ 10 minutes each; status as of 05:08 UTC)

Status words: **killed** (the test failed it), **survived** (the test passed it), **untested** (reason given).
"Duplicate" = already in the repository (round 16 wild lane W-1..W-8, `sunit_theorem/`, seven-squares work).

| # | Idea (field) | What it would prove | Kill test | Result |
|---|---|---|---|---|
| X1 | **Forced parity laws** (machine-guided invariant discovery) on the root numbers of the class-cover factors of W's degenerate class | every fibre `F_τ` has a factor with the parity needed for Demjanenko–Manin (no parity-blocked τ) | F₂-kernel of the 737 × 16 sign matrix of BACKWARDS' census (+ congruence features of r, s) | **survived**: (R4), (R5), (R6) (summary); 0 violations on 14 random fibres with 86 ≤ r ≤ 382 so far |
| X2 | The same engine on the 36 multiplicity-1 twists (BACKWARDS' route B6) | a forced rank-0 candidate on every fibre | F₂-kernel, 186 fibres (r ≤ 30), 53 columns (36 + 16 + const) | **survived, weaker**: 24 relations, every one with product +1 except (R6); odd-weight ones force a w = +1 twist only conditionally (e.g. if w(Ef) = −1, one of `1.2.1b±, 1.2.2b±` has w = +1); empirically every fibre (186/186) has a w = +1 non-CM pair twist |
| X3 | Other rings: ℤ[i], ℚ(√d) (where do solutions appear, which invariant blocks ℚ?) | a contrast pointing at the obstruction | exhaustive small searches (`twist.c`, `gauss2.py`) | **killed**: none over ℤ[i] (centre root ‖γ₀‖ ≤ 45√2, all 3-APs via divisors of 2γ₀²), none for rational plane points over ℚ(√d), d = 2,3,5,6,7 (z ≤ 3000) and d = −1,−2,−3,−7 (z ≤ 1500, \|a\| ≤ 30z²): no contrast |
| X4 | Characteristic p / F_q(t) analogue (Shioda unirationality of supersingular surfaces) | that the function-field analogue fails in char p, so a proof must be char-0 | is V mod p supersingular for p ≡ 3 (4)? exact counts of V(F_{p²}) (`fpcount.c`) | **killed**: (#V(F_{p²}) − 1 − p⁴)/p² is not an integer for p = 7, 11, 19, 23, 31, so not supersingular |
| X5 | Étale covers / hyperbolic fibrations + Faltings (Corvaja–Zannier style); orbifold pencils of the 9-line arrangement | V(ℚ) on finitely many curves | π₁, q, orbifold pencils | **killed**: π₁(Ṽ) = 1 (nodal complete intersection; already noted in the repository), q = 0 (W-3a); pencils of lines through a triple point give the spherical orbifold ℙ¹(2,2,2); conic pencils have ≤ 3 double members |
| X6 | Chabauty–Kim / Buium δ-geometry on V itself | non-density by p-adic analytic or jet methods | needs non-trivial unipotent π₁ or q > 0 | **killed** (π₁ = 1, q = 0) |
| X7 | Ball-quotient / Shimura uniformisation (Ullmo-type non-density); Bogomolov's bounded-genus theorem | non-density, or boundedness of curves of each genus | Chern numbers of Ṽ | **killed**: K_Ṽ = π*(3H/2) on the blow-up of ℙ² in the 8 triple points, so c₁² = 256·9/4 = 576, c₂ = 768 (Noether: 12χ = 1344, χ = 112 ✓), c₁²/c₂ = 3/4 ≠ 3, and c₁² < c₂ |
| X8 | Fermat's "no four squares in AP" via the 2-D progression picture (the nine cells are e + xa + yb, x, y ∈ {−1,0,1}) | a family of excluded ratios a : b | which coprime a : b put a 4-term AP inside {xa + yb} | **killed**: only a : b ∈ {3, 3/2, 4, 4/3} (p < 60) |
| X9 | Probabilistic expected count (round 16 skipped it, W-7) | which local factor kills the count | model: a, b, a ± b ∈ A(z) independently, A(z) ⊂ 24ℤ ∩ (0, z²), \|A(z)\| = (∏(2e_p+1) − 1)/2 | **survived as a heuristic only**: expected total 3.18·10⁻⁴ (z ≤ 10⁷; 99% from z ≤ 1000); tail beyond z = 10⁶ ≈ 5·10⁻¹³, beyond Long's 2·10¹⁵ ≈ 10⁻⁴⁰ by the z⁻³ decay. No local factor kills it (24 \| a raises it); the decay is archimedean. Proves nothing |
| X10 | Physics Hamiltonian / sum-of-squares certificate / Ax–Kochen transfer | a certificate of infeasibility over some field | is there a field of characteristic 0 or p with no non-degenerate point? | **killed**: V(ℝ), V(ℚ_p), V(F_p) all have non-degenerate points (counts above), so no field-level certificate exists |
| X11 | Uniform Mordell–Lang (Dimitrov–Gao–Habegger; Gao–Ge–Kühne) on the fibres | a uniform bound for #F_τ(ℚ) on rank-generic fibres | does it ever give zero non-degenerate points? | **killed** as a route: a count ≤ c^{1+ρ}, never "only the 8 degenerate points" |
| X12 | Relative Zilber–Pink in the abelian scheme over the τ-line, with the degenerate points as sections | uniform-in-τ Demjanenko–Manin on every fibre where a factor of multiplicity μ ≥ 3 has rank μ − 1 | dimension count: image of the surface F (dim 2) against subgroups of codim μ | **survived as a conditional framework, untested numerically**: unlikely iff μ ≥ 3 (expected dim 2 − μ); μ = 2 factors are typical; Zilber–Pink for surfaces in abelian schemes is open (Gao–Habegger's relative Manin–Mumford covers torsion only) |
| X13 | Additive combinatorics of lattice points on circles (D(z) = {Im γ² : N(γ) = z²}; Bombieri–Bourgain energy) | rigidity: D(z) has no 3-AP with difference in D(z) | Schur triples / 3-APs in A(z), z ≤ 2000 (`twist.c` PARTIAL) | **killed as a duplicate**: none even for three lines through the centre (z ≤ 2000), which is the repository's seven-squares/hourglass territory |
| X14 | Exhaustive structural search on the exceptional equations of Long's Theorem 1.1 (hexagon:2612.01455) | a finite list of curve/surface equations to close | read the statement | **untested**: only the abstract was reachable; it describes a conditional algorithm (an effective Vojta statement plus Carlson's curve classification) with no output equation known, so even a complete search would be conditional |
| — | Arithmetic dynamics, o-minimality/Pila–Wilkie, S-units, Frey curves, mass formula | — | — | duplicates of round 16 W-4, W-8c, W-5, W-1, W-8b; not re-proposed |


## Deep experiment 1 (X1): forced parity laws on the degenerate class cover (04:55–05:12 UTC)

Data: BACKWARDS' root numbers (`roots_r60.jsonl`, all 737 primitive τ = r + si, r − s odd, r ≤ 60); new here: local
root numbers of the six curves M4a, M6, M4c, M4b, M4e (both ℚ-twists ±d) and Ef on all 131 primitive fibres with
r ≤ 25 (`loc2.py` → `loc2_r25.jsonl`), on 14 2-adically extreme fibres (r or s = 2^k, k ≤ 8; r = 2^k + 1, s = 2^k;
`loc2_2adic.jsonl`) and global root numbers on a random sample with 61 ≤ r ≤ 400 (`rootsample.py` →
`roots_sample.jsonl`, 25 fibres so far, r up to 382). The ℚ-models and twists are BACKWARDS' (`ranks.py`, trace
matching at split primes, so the two ℚ-forms of each ℚ(i)-curve are the twists by ±d).

1. **The laws (computed).** On every fibre tested (737 + 131 + 14 + 25 overlapping sets; 0 violations):
   (R6) w(M4a⁺)w(M4a⁻)w(M6⁺)w(M6⁻) = −1; (R5) w(M4a⁺)w(M4a⁻)w(M4c⁺)w(M4c⁻)w(M4b⁺)w(M4b⁻) = +1;
   (R4) w(Ef)w(M4c⁺)w(M4c⁻)w(M4e⁺)w(M4e⁻) = +1. Since w(E⁺)w(E⁻) = w(E/ℚ(i)), (R6) reads
   **w(M4a/ℚ(i))·w(M6/ℚ(i)) = −1**, while each of the two varies (371 : 366 on the 737 fibres). The F₂-kernel of the
   737 × 16 sign matrix has dimension 6; with r, s mod 2, 4, 8, 16, 3, 5 as extra columns nothing new appears.
   On the 36 multiplicity-1 twists (186 fibres) all relations have product +1 apart from (R6) itself, and none of
   odd weight lies among the 28 non-CM twists: **no forced rank-0 candidate** for route B6.
2. **Where the sign comes from (computed on 145 fibres).** Per prime, the product of local root numbers within each
   law is +1 at every odd prime and constant at 2: the products of the local root numbers at 2 of the two ℚ-twists
   are constant on every fibre tested, M4a: −1, M6: +1, M4c: +1, M4b: −1, M4e: +1, and w₂(Ef) = −1, including the
   2-adically extreme fibres (the ℚ(i)-local root number at 1 + i is minus that product, since χ₂(−1) = −1 for the
   character of ℚ(i)/ℚ: so w_{1+i}(M4a/ℚ(i)) = +1, w_{1+i}(M6/ℚ(i)) = −1). At split p the two twists agree
   (−1 is a square in ℚ_p), so each curve contributes +1; at inert p the patterns seen are: all four additive with
   exponent 2 and w = −1, or multiplicative in matched pairs (M4a⁺/M4a⁻ opposite and M6⁺/M6⁻ opposite). So
   (R6) ⟺ [constant 2-adic terms] + [M4a and M6 have the same odd inert local root number over ℚ(i)].
3. **Mechanism (argued, not proved).** All these curves are Jacobians of y² = (product of linear forms in X with
   ℚ(i)-rational roots), so over ℚ(i) they all have full rational 2-torsion and their root numbers are products of
   local terms in the root differences; M4a (roots of Z1Z2Z3Z4) and M6 (Z1Z2Z3Z̄3) share three roots, so the terms
   should telescope to ones involving Z4 against Z̄3 only. This is the Cassels–Schinzel / Washington phenomenon
   (constant root number in a family; Desjardins, arXiv:2011.02386; Helfgott's degeneracy condition), here for an
   abelian surface over ℚ(i) in a two-parameter family. No source found that states these laws (one web search;
   repository grep for root-number relations: none).
4. **Consequence (if (R6) is proved for all τ).** No fibre of the degenerate class is *parity-blocked*: some ℚ-twist
   of M4a (μ = 2) or of M6 (μ = 4 or 2) always has root number −1, so by the p-parity theorem
   (Dokchitser–Dokchitser, over ℚ) the product M4a⁺ × M4a⁻ × M6⁺ × M6⁻ has odd 2^∞-Selmer rank for every τ. This
   removes the falsifier that BACKWARDS named for route B2 (one parity-blocked τ would kill B2 on this cover) and
   makes B2's bad set "fibres where every odd factor has rank ≥ μ + 1", density 0 under the minimalist conjecture,
   rather than a positive-density set. **It does not give the rank statement B2 needs**, so it is not progress on
   non-existence by itself.

## Deep experiment 2 (X9): is the probabilistic count trustworthy? Calibration on near misses (05:12–05:18 UTC)

Model (independent cells): a cell value x > 0 is a square with probability S(x mod 24)/(2√x), S(c) = #{k mod 24 :
k² ≡ c}; lines through the centre with difference w are full iff w ∈ A(z). Calibration (`calibp.c`): for every
centre root z ≤ Z, every unordered pair {u, v} ⊂ A(z) with gcd(z, p_u, p_v) = 1 (primitive; without this, multiples
of one solution inflate the counts ×3–7), and each of the 4 inequivalent ways two full lines sit in the square
(two diagonals; row + column; diagonal + row/column, two orientations), count the squares among the 4 other cells.

| z ≤ | extra squares: 1 (six squares) obs / pred | 2 (seven squares) obs / pred | 3 obs / pred | 4 (nine squares) obs / pred | third full line (seven squares) obs / pred |
|---|---|---|---|---|---|
| 3,000 | 129 / 65.9 | 1 / 1.41 | 0 / 0.046 | 0 / 0.0014 | 0 / 0.54 |
| 20,000 | 371 / 136 | 1 / 1.47 | 0 / 0.046 | 0 / 0.0014 | 0 / 0.56 |
| 60,000 | 653 / 191 | 1 / 1.48 | 0 / 0.046 | 0 / 0.0014 | 0 / 0.56 |

The single seven-square observation is Bremner's square (z = 425: full lines 289²–425²–527² and 565²–425²–205²,
extra cells 373², 23²), matching the prediction 1.48 (the model's total over all z converges to about 1.5; the
literature reports only this one, e.g. arXiv:1610.03430 §9.3). At six squares the observed count is 2–3.4 times the
prediction and grows faster: parametric families (curves of genus ≤ 1 on the six-cell variety). G1E says V has no
such curves outside the degenerate locus, so the nine-cell prediction should be at least as reliable as the
seven-cell one. **Result:** expected number of primitive nine-square solutions ≈ 10⁻³ in all (z ≤ 6·10⁴ carries
almost all of it; the line-correlated model of X9 gives 3.2·10⁻⁴), and ≈ 10⁻⁴⁰ beyond Long's centre-root bound
2·10¹⁵ (z⁻³ decay). No local factor kills the count: the 2- and 3-adic factor (24 | every difference, S = 8) raises
it; the smallness is archimedean. Reading (believed, not proved): the problem is true "for size reasons", so a proof
must be global (height or Faltings-type, the wall), not a local or congruence obstruction; this is also why every
congruence route in the repository (census, qiq filter) can only exclude ratios, never all of them.
- 05:19 UTC. Rank check of the forced candidate (BACKWARDS' ranks, 143 fibres r ≤ 26): some root-number −1 twist of
  M4a or M6 has proved rank exactly μ − 1 on 98 fibres (84 via M4a, μ = 2; 40 via M6 μ = 4; 31 via M6 μ = 2),
  43 undetermined at effort 1, and on **2 fibres (13 + 12i, 18 + 13i) every odd member has rank ≥ μ + 1**. So the
  parity law guarantees a candidate but the M4a/M6 pair alone is not a route on every fibre (the other factors are
  needed there, as BACKWARDS found).
- Structure behind (R6) (derived from BACKWARDS' `forms`, elementary): with roots ρ1,2 = ∓s1/s2 ∈ ℚ, ρ3 = ib/a,
  ρ4 = −ia/b (a = r² + 2rs − s², b = r² − 2rs − s², s1 = r² − s², s2 = 2rs), M4a is the Jacobian of
  y² = c(X − ρ1)(X − ρ2)(X − ρ3)(X − ρ4) and **M6 is the same curve with ρ4 replaced by ρ̄4** (ρ3b = ρ̄4), with the
  same constant up to squares (L3b(1) = conj L4(1), and L4(1)/conj L4(1) = (L4(1)/2N)²). Conjugation fixes inert
  primes, so at an inert p every root difference of M6 has the valuation of the corresponding one of M4a except
  ρ3 − ρ4 = 2iN²/(ab) (a unit at inert p, as N = r² + s²) against ρ3 − ρ̄4 = −4i·s1s2/(ab) (divisible exactly by
  the inert primes of rs(r² − s²)). So (R6) is "replacing one root by its conjugate flips the root number over
  ℚ(i)", and a proof reduces to casework at the inert primes of rs(r² − s²) and a 2-adic computation.
- 05:29 UTC. **A fast falsifier for (R6)** (`fastR6.py`, about 1 s per fibre): the ℚ(i)-curves are written directly as
  y² = (x − e1)(x − e2)(x − e3) with e1 = c(ρ1ρ2 + ρ3ρ4), e2 = c(ρ1ρ3 + ρ2ρ4), e3 = c(ρ1ρ4 + ρ2ρ3) and PARI's global
  root number over ℚ(i) is taken; it reproduces BACKWARDS' w(M4a/ℚ(i)), w(M6/ℚ(i)) on all 737 fibres r ≤ 60
  (0 mismatches). Random tests running (2,000 fibres 61 ≤ r ≤ 3000; 300 fibres 3001 ≤ r ≤ 10⁵); 0 violations so
  far (see the final summary for totals). (R6) also holds on 13 fibres of the second degenerate class (X0 = −1), and
  **fails** (signs vary) when the pieces are normalised at X0 = 2 or 3, as the mechanism predicts: the constants of
  M4a and M6 differ by N(L4(X0)) = 2(a² + b²X0²), a square exactly when X0 = ±1. So the law is a property of the two
  degenerate classes, not of every class.
- **Closed form for (R4)** (F₂ regression on 600 random fibres, 95 arithmetic features): w(M4c/ℚ(i))·w(M4e/ℚ(i)) =
  (−1)^{[2 | r] + Σ_{q ≡ 7 (8)} v_q(b)} = sign(ab) (600/600), i.e. (R4) says w(M4c/ℚ(i))w(M4e/ℚ(i)) = w(E_e0),
  matching BACKWARDS' w(E_e0) = sign(ab). The individual root numbers w(M4a/ℚ(i)), w(M6/ℚ(i)), w(M4c/ℚ(i)),
  w(M4b/ℚ(i)) are **not** in the span of 191 features (valuation parities of r, s, r ± s, a, b at primes by class
  mod 8, residues of r, s mod 16, Jacobi symbols among these); only the products in the laws are.
- μ ≥ 3 factors (for X12): on BACKWARDS' 143 fibres the dominant twist of M6 (μ = 4) has proved rank exactly 3 on
  40, undetermined on 37, other on 66; M4b^(2) (μ = 4) rank exactly 3 on 49 (rank 4: 49; 5: 17; 6: 5; rest
  undetermined). So a Zilber–Pink-type uniform closure through μ ≥ 3 factors would cover at most about half the
  fibres even granting the conjecture.
- 05:31 UTC. **Closed forms (computed; the main finding of this agent).** Let m(τ) = #{primes q ≡ 3 (mod 4) with
  q | rs(r² − s²)} and n(τ) = #{primes q ≡ 3 (mod 4) with q | ab} (a = r² + 2rs − s² > 0, b = r² − 2rs − s²). Then
  on all 737 fibres r ≤ 60 (BACKWARDS' data), on 600 random fibres r ≤ 400 and (for the first two) on 180 2-adically
  extreme fibres (r or s = 2^k, k ≤ 12, r ≤ 4103), with no exception:

      w(M4a/ℚ(i)) = −(−1)^m,   w(M6/ℚ(i)) = (−1)^m,   w(M4c/ℚ(i)) = (−1)^n,
      w(M4e/ℚ(i)) = sign(b)·(−1)^n,   w(M4b/ℚ(i)) = −(−1)^{m+n}   (and +1 for En, Ef, M4d).

  (R4), (R5), (R6) are immediate from these. Found by F₂ regression with distinct-prime-count features (the
  valuation-parity features of the first try could not express them). Consequence: **if m(τ) is even the root-number
  −1 member is a ℚ-twist of M4a (μ = 2); if m(τ) is odd it is a ℚ-twist of M6.** Note 3 | rs(r² − s²) always, so
  m ≥ 1.
- **Proof outline for the closed forms (argued; each step checkable).** (i) Each curve is the base change of a
  ℚ-curve (BACKWARDS' trace matching), so the two places over a split p contribute equal local root numbers (product
  +1), and the complex place contributes −1. (ii) At an inert q: on 618 inert-prime instances (loc2 data) M4a and
  M6 are both multiplicative (conductor exponent 1) when q | s1s2 = 2rs(r² − s²) (q = 3 included) and both additive
  with exponent 2 when q ∤ s1s2 (these q divide ab); over ℚ(i)_q every multiplicative reduction of a base-changed
  curve is split (−c₆ ∈ ℚ_q is a square in F_{q²}), giving −1, and additive potentially good or potentially
  multiplicative reduction gives (−1 | F_{q²}) = +1; the valuations of the root differences (e2 − e3 = c(ρ1 − ρ2)(ρ3 −
  ρ4) etc.) decide the type and are equal for M4a and M6 except ρ3 − ρ4 = 2iN²/(ab) against ρ3 − ρ̄4 = −4i·s1s2/(ab).
  (iii) At 1 + i: w_{1+i}(M4a/ℚ(i)) = +1, w_{1+i}(M6/ℚ(i)) = −1 for every τ (data above); this is the one step that
  needs a real computation (Tate's algorithm over ℚ₂(i) in residue classes of τ, with a stabilisation argument for
  large v₂(r) or v₂(s)). Then w(M4a/ℚ(i)) = (−1)·(+1)·(−1)^m and w(M6/ℚ(i)) = (−1)(−1)(−1)^m.
- 05:44 UTC. **The 2-adic step, mostly settled by a symbolic computation** (`sym3.py`, sympy over ℚ(i); τ = r + si,
  N = r² + s², q₁..q₄ the four Gaussian quartics in the discriminant, all 2-adic units since r − s is odd):
  M4a: c₄ = 4P₁₆/(τ⁸a²b²), c₆ = −8·Q·Q̄/(τ¹²ab), Δ = −16r²s²(r² − s²)²(r − is)⁴∏q_k²/(τ²⁰a⁶b⁶), so
  v₂(j) = 2 − 2v₂(rs); M6: c₄ = −4P′₁₆/(N⁴a²b²), c₆ = 8i·R·R̄/(N⁴a²b²), Δ = 256r⁴s⁴(r² − s²)⁴∏q_k²/(N¹²a⁶b⁶),
  so v₂(j) = −2 − 4v₂(rs) < 0 always. P₁₆, P′₁₆ ≡ 1 (mod 32) and N(R) ≡ 1 (mod 16) because one of r, s is even.
  For potentially multiplicative reduction the local root number over ℚ₂(i) is −1 exactly when γ = −c₄/c₆ is a
  square there (Tate curve; and +1 otherwise, since −1 is a square in ℚ₂(i)). M6: −8i = (1 + i)⁶, so
  γ ≡ P′₁₆·N(R) is a square: **w_{1+i}(M6/ℚ(i)) = −1 for every τ** (argued here). M4a when 4 | rs: γ ≡ 2 × (odd
  rational) is not a square in ℚ₂(i): **w_{1+i}(M4a/ℚ(i)) = +1** (argued here). **Left open: M4a when rs ≡ 2
  (mod 4)**, where j is a 2-adic unit (potentially good, wild at 2); v(Δ) is bounded there, so the local root
  number is locally constant in (r, s) and a finite residue-class computation should settle it; the data (all
  fibres with rs ≡ 2 (mod 4) among the 737 + 600 + 180) give +1 throughout.
- **So (R6) is reduced to one finite 2-adic check** (with the inert-prime lemma of step (ii), which is a valuation
  count: inert q | s1s2 gives multiplicative reduction for both M4a and M6 because ρ1 ≡ ρ2 (q | s1, or both at ∞
  for q | s2) and, for M6, also ρ3 ≡ ρ̄4; inert q | ab moves ρ3 or ρ4 to 0 or ∞ alone and twists by a ramified
  character, giving additive or good reduction, local root number +1 over F_{q²}; the numerators of the other root
  differences, N⁴ ± 2s1s2ab and the like, are Gaussian norms prime to every inert q).
- Closed forms for the 18 conjugate-pair classes (BACKWARDS' 36 multiplicity-1 twists; `cf_pairs.py`): every
  w(P/ℚ(i)) is ± a product of (−1)^{#(primes ≡ 3 (4) dividing X)} over a subset of X ∈ {r, s, r + s, r − s, a, b},
  times sign(b) and the indicators 2 | r, 4 | r, 4 | s (fitted on 186 fibres r ≤ 30; **predicted 2,610 of 2,610
  ℚ(i)-root numbers correctly on 145 fresh fibres 31 ≤ r ≤ 40**). Four parity patterns (r odd, s ≡ 2 (mod 4),
  b > 0, and particular parities) make every w(P/ℚ(i)) = +1, so ℚ(i)-level parity does not by itself force a
  rank-0 candidate for route B6 (it would need the ℚ-twists separately).

## Ranked recommendation (at most two directions)

**1. Prove the parity map of the degenerate class cover (strongly recommended; small, nearly done).**
Statement to prove: for every primitive τ = r + si with r − s odd, w(M4a/ℚ(i)) = −(−1)^m and w(M6/ℚ(i)) = (−1)^m,
hence (R6). Extend to M4c, M4e, M4b (and the 18 pair classes) if cheap. Plan: (i) base change, so split primes
cancel; (ii) the inert-prime valuation lemma (q | s1s2 gives multiplicative reduction for both curves, q | ab gives
additive or good, and the rest are coprime Gaussian norms); (iii) at 1 + i, the potentially multiplicative cases
are done here through γ = −c₄/c₆. What remains is M4a with rs ≡ 2 (mod 4): find a local-constancy modulus
(v(Δ) = 12 is bounded there) and check the residue classes. Payoff: a theorem that no τ is parity-blocked on the
class cover. With BACKWARDS' zero-slack law, route B2 then fails only on fibres with a rank jump of 2. That fixes the
shape of route B2's bad set, but does not prove non-existence.
**Fastest falsifier:** `fastR6.py rand R0 R1 n seed` (global root numbers over ℚ(i) of the explicit models, about
1 s per fibre, no trace matching). A single τ with product +1 kills (R6), and with it the mechanism. Run it on
τ with large v₂(rs), and with many inert primes in rs(r² − s²)ab, before writing any proof.

**2. (Weak; only if a second agent is free.) Uniform 2-descent for E_n and E_e0 along prime patterns.** All factors
have full 2-torsion over ℚ(i), and the parity map shows that everything is governed by the primes of r, s, r ± s,
a, b. A Monsky-matrix computation of Sel₂(E_n) and Sel₂(E_e0) in these terms could produce explicit infinite
families of τ with rank exactly 1. Theorem 108-ρ and BACKWARDS' B1 ("Theorem 108-f") then close the degenerate class
on those families, uniformly. This is BACKWARDS' B1 with a new way of choosing the fibres, not a new route. It
cannot reach non-existence alone (other classes, the twisted surfaces W_k).
**Fastest falsifier:** in a candidate pattern (for example r, s, r ± s, a, b all prime with fixed residues mod 8),
compute 2-Selmer ranks on about 50 fibres. If a positive fraction has excess Selmer rank, the pattern is not
uniform.

Not recommended: X12 (Zilber–Pink framework; conjectural, and μ ≥ 3 candidates exist on at most about half the
fibres), X9 (a heuristic proves nothing), and every killed idea.

## Files (all in `<workspace>/next/wildB/`)

`f2rel.py`, `f2gen.py` (F₂ relation finder); `fastR6.py` (fast falsifier; `X0=-1` env for the second class);
`loc2.py`, `loc2l.py` and `loc2_*.jsonl` (local root numbers over ℚ); `cf_data.json`, `cfsolve.py`, `cf2.py`,
`cf_pairs.py` (closed forms and validation); `pairroots.py`, `pair_r30.jsonl`, `pair_r40.jsonl`;
`sym3.py`, `sym3.out` (symbolic c₄, c₆, Δ); `fast2adic.py`, `f2a_ext.jsonl`; `twist.c`, `gauss2.py` (other rings);
`fpcount.c` (point counts over F_q); `heur.py`, `calibp.c` (heuristic and calibration). BACKWARDS' folder was only
read (its `ranks.py`, `qmodels.py`, `mult.py` are imported).

## Final test totals (05:55 UTC)

- (R6) by `fastR6.py`: 2,000 random primitive fibres with 61 ≤ r ≤ 3000 (seed 1), **0 violations**; 50 random fibres with
  3001 ≤ r ≤ 10⁵ (seed 2; stopped for time after 50), **0 violations**; plus the 737 (BACKWARDS, all three laws),
  131 + 14 + 10 (local data, all three laws), 39 random with 61 ≤ r ≤ 396 (all three laws), 180 2-adically extreme
  (closed forms), and 13 on the second degenerate class X0 = −1. The ℚ(i)-models in `fastR6.py` reproduce BACKWARDS'
  w(M4a/ℚ(i)), w(M6/ℚ(i)) on all 737 fibres.
- Background jobs were stopped at the end; nothing is left running.
