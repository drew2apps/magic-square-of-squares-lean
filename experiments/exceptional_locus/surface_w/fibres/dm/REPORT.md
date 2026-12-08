> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `moon_dm.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 72358b86da42f1cd…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Moonshot DM: Demjanenko–Manin on the 14 bad fibres of W

Written with Claude (an AI model), 8 December 2026 (00:14–01:30 UTC). **Tier D, conditional on the corner law**
(`next/moonshot/NOTE.md`, `NOTE2.md`). No person has read this. Nothing sent or pushed. Nothing under
`<workspace>/int32` was edited (its scripts are imported read-only). Working folder
`<workspace>/next/moonshot/dm/`.

## Verdict

- **All 14 bad fibres are closed**: every rational point of F_τ has x = t1/t2 ∈ {0, ∞} (degenerate). So, with the 23
  of `NOTE2.md`, all 37 fibres with 0 < s < r ≤ 13 have only degenerate points. This is conditional on the corner
  law and on the inputs listed in §3.
  - **13 fibres** are closed by Demjanenko–Manin with **two** maps to one elliptic curve of rank 1. This is the exact
    form of the repository's `experiments/census/ea_dm/`, with `X(φ1 P)·X(φ2 P) = c²`; one route uses the linear
    relation `X1 + X2 = k`. The two maps come from the automorphisms x ↦ 1/x and x ↦ −x.
  - **(13,10)** is closed by rank 0 of E12 (y² = C1·C2). NOTE2's bound was [0,2]. Here the input is L(E,1) ≠ 0:
    PARI gives L(E,1) ≈ 3.04946, and the repository already certified L(E,1) > 0 exactly for this isogeny class.
  - The rank-3 four-map route through E13 was **not** needed.
- **This is not new territory: each of these fibres is a census ratio the repository already closed.** F_τ is exactly
  the repository's G1 five-form system at the *twice-square* edge ratio
  `m : n = |s1+s2| : |s1−s2|`, with `m² + n² = 2(r²+s²)²` (identities below, §0). The 14 bad fibres are the census
  ratios (23,7), (41,1), (127,97), (137,7), (119,79), (151,31), (161,73), (233,119), (241,199), (263,73), (287,241),
  (289,23), (313,103) and (329,191). All 14 are closed in the census (`docs/CENSUS_TABLE.md`).
  - So `NOTE2.md`'s fibre-by-fibre programme on W is, for m ≤ 1000, the twice-square part of the existing census.
  - This run is a second route to 13 of them, with its own scripts. Several of its curves are census curves under
    other names, by their defining forms:
    - H12's E′ is `E_a` of `ea_dm`, its twist by 2S = 4(r²+s²)², a square;
    - Euc/Euq are the two quotients of y² = F0·F8·GL;
    - E1 is 2-isogenous to y² = F0·G4, presumably the census `E04`.
  - What W adds is only that a magic square needs **two** such ratios, one from τ and one from σ.
- What each closure rests on:
  - **12 of the 13 DM closures** have a closing curve whose rank 1 comes from two programs: PARI `ellrank` and one of
    the repository's own exact descents. These are the complete 2-descent with the Cassels–Tate pairing, or the exact
    2-isogeny descent with second descent.
  - **(11,2)** rests on PARI's `ellrank` upper bound alone. The census closed its ratio (161,73) another way, by DM
    on `D1`.
  - **Every generator is proved to generate**, exactly, without PARI: saturation at 2 and at every odd prime ≤ 97,
    and an index bound from the repository's `lam_exact` method.
  - Heights, torsion and listings are exact.
- **Uniformity.** The genus-2 quotient `H12: y² = C1·C2·Wt` of every fibre **is a member of the Kulesz–Matera–Schost
  family** `y² = x⁶ + t x⁴ + t x² + 1`, at `t = λ² + 1 + λ⁻²` with `λ = (s1+s2)/(s1−s2)`. So a KMS-type uniform
  bound is within reach on the sub-family where that curve has rank 1. KMS's own uniform theorem without a generator
  condition assumes Lang's height conjecture. Our sub-family breaks KMS's other hypothesis: their section is always
  twice a point here. Nothing unconditional over all fibres is within reach, because the ranks vary (§6).

## 0. The fibre F_τ is the census G1 system at a twice-square ratio

Put `A = s1 + s2`, `B = s1 − s2`, `N = s1² + s2² = (r²+s²)²`, `M = s1² − s2² = AB`, and take the census ratio
`(m, n) = (B, A)`, so `S = m² + n² = 2N = 2(r²+s²)²`. The census forms (`docs/FOUR_POINTS.md` §1) are
`F0 = m² + n²t²`, `F8 = n² + m²t²`, `G4 = 2S(t²+1)`, `GL = G4 − 8mnt` and `GU = G4 + 8mnt`. At t = x they become

    F0 = C1,  F8 = C2,  G4 = 4(r²+s²)²·Wt,  GL = 4·C4,  GU = 4·C3

(identities in ℤ[r, s, t], `check_census_id.py`, sympy: OK). As a consistency check, the
conductor of E12 at (13,10), 1213008866160, equals the census conductor of `w*f0*f8` at (329,191).
The constant factors are squares, so F_τ is the census fibre at the ratio, up to order and sign: (max(|A|,|B|), min(|A|,|B|)). A, B are odd and coprime, because gcd(r,s) = 1 and r − s
is odd. Under this map the census's degenerate t ∈ {0, ±1} become W's {0, ∞}, since t = ±1 fails F0 when S is twice
a square. The repository already treats this family as "the 127 twice-square ratios with m ≤ 1000"
(`MagicSquareOfSquares/TwoDescentCertificates.lean`, `docs/UNIFORM_RANK.md`).

## 1. The two-map curves

On F_τ the deck group (ℤ/2)⁵ (signs of √C1, …, √Wt) and the Klein group V = {x, −x, 1/x, −1/x} act. Pairs of
quotients swapped by V give two maps to one curve. In every case the second map is the first one composed with
x ↦ 1/x or x ↦ −x, so `T2 = 1/T1`. The routes are listed below. The script for each route: E1, E3 and H12 are in
`dm_fibre.py`, whose `routes.py` holds the maps. Epc, Epq and Euc, Euq are in `wdm2.py`, maps in `routes2.py`.
Euw (and Epw) are in `wdm3.py`.

| route | source curve (a quotient of F_τ) | elliptic curve, model | relation |
|---|---|---|---|
| E1 | D1: C1·Wt, C2·Wt squares (genus 3, J ~ E1w² × E12) | Y² = X(X+A²)(X+B²), A = s1+s2, B = s1−s2 (2-isogenous to E1w), X = A²x² | X1X2 = A⁴ |
| E3 | D3: C3·Wt, C4·Wt squares | Y² = X(X+2s1²)(X+2s2²) (isogenous to E3w), X = 2s1²z², x = (z−1)/(z+1) | X1X2 = 4s1⁴ |
| H12 | y² = C1C2Wt (genus 2, J ~ E′²) | Y² = (X+A²B²)(X+A⁴)(X+B⁴), X = A²B²x² | X1X2 = A⁴B⁴ |
| Epc / Epq | y² = C1C3C4 and y² = C2C3C4 (genus 2 each) | y² = R(T) and w² = T·R(T), R(T) = (A²T+B²)(N²(T+1)²−4M²T), T = x² | X1X2 = c² |
| Euc / Euq | y² = C1C2C3 and y² = C1C2C4 | the same in u = (x−1)/(x+1), U = u² (x ↦ −x is u ↦ 1/u) | X1X2 = c² |
| Euw | y² = C1C2C3Wt, C1C2C4Wt (genus 3 each) | y² = 2(U+1)R_u(U), U = −1 + 1/S, X = kS | X1 + X2 = k |

(N = s1² + s2², M = s1² − s2².) The ranks of all of these on the 14 fibres are in `ranks_h.json`, `ranks2.json`,
`ranks3.json` and `mw.json`.

**The argument (as in `ea_dm`).** Take φ1 P = aG + T1 and φ2 P = a′G + T2. Silverman's bounds B, U on the integral
model give |(a² − a′²)·ĥ(G)| ≤ B + U + 2 log c (or + log(|k|+1)). So |a| ≠ |a′| gives max(|a|, |a′|) ≤ amax, and the
points aG + T, a ≤ amax, are listed. The case |a| = |a′| gives X(Q)·X(Q+T) = c² (or X(Q) + X(Q+T) = k) for a torsion
point T. For each T this is a polynomial in X; its rational roots are found exactly. The code refuses a polynomial
that is identically 0, since that would mean φ2 = ±φ1 + T. Every candidate X gives x through t = ±√(X/c) or ±√(c/X).
The five forms are then tested exactly.

## 2. Per-fibre table

| fibre | closing routes in this run (curve: amax, rank source) | verdict | census ratio and its closure (`docs/CENSUS_TABLE.md`) |
|---|---|---|---|
| (4,1) | E1: amax 8, exact 2-descent+CT (isogenous curve); E3: amax 7, exact 2-descent+CT; Epc: amax 31, exact 2-isogeny descent; Epq: amax 27, exact 2-isogeny descent; Euw: amax 8, PARI ellrank only | only degenerate points (x = 0, inf) | (23,7): DM, `E04` |
| (5,2) | E3: amax 7, exact 2-descent+CT; H12: amax 23, exact 2-descent+CT; Euw: amax 8, exact 2-isogeny descent | only degenerate points (x = 0, inf) | (41,1): DM, `E04` of (21,20) |
| (8,7) | E1: amax 7, PARI ellrank only; E3: amax 6, exact 2-descent+CT; Epq: amax 28, PARI ellrank only; Euw: amax 8, PARI ellrank only | only degenerate points (x = 0, inf) | (127,97): rank 0, L(E,1) ≠ 0 (`w*f0*f8`) |
| (9,4) | H12: amax 24, exact 2-descent+CT | only degenerate points (x = 0, inf) | (137,7): DM, curves of `F0·F8·GL` of (72,65) |
| (10,1) | Epq: amax 29, exact 2-isogeny descent; Euw: amax 8, exact 2-isogeny descent | only degenerate points (x = 0, inf) | (119,79): DM, `D1` |
| (10,3) | H12: amax 25, exact 2-descent+CT; Epc: amax 30, exact 2-isogeny descent; Epq: amax 28, exact 2-isogeny descent | only degenerate points (x = 0, inf) | (151,31): DM, curves of `F0·F8·GL` of (91,60) |
| (11,2) | Euw: amax 8, PARI ellrank only | only degenerate points (x = 0, inf) | (161,73): DM, `D1` |
| (11,8) | E1: amax 7, exact 2-descent+CT (isogenous curve); E3: amax 7, exact 2-descent+CT; H12: amax 26, exact 2-descent+CT; Epq: amax 29, PARI ellrank only | only degenerate points (x = 0, inf) | (233,119): DM, `E04` |
| (11,10) | E1: amax 7, exact 2-descent+CT (isogenous curve); E3: amax 6, exact 2-descent+CT; H12: amax 26, exact 2-descent+CT; Epc: amax 30, PARI ellrank only | only degenerate points (x = 0, inf) | (241,199): DM, `E04` |
| (12,7) | E1: amax 8, exact 2-descent+CT (isogenous curve); E3: amax 7, exact 2-descent+CT | only degenerate points (x = 0, inf) | (263,73): rank 0 (an elliptic quotient) |
| (12,11) | E1: amax 7, exact 2-descent+CT (isogenous curve) | only degenerate points (x = 0, inf) | (287,241): DM, `E04` |
| (13,6) | E3: amax 7, exact 2-descent+CT; H12: amax 24, exact 2-descent+CT; Epc: amax 30, PARI ellrank only | only degenerate points (x = 0, inf) | (289,23): DM, `E04` of (156,133) |
| (13,8) | E3: amax 7, exact 2-descent+CT; Euw: amax 8, PARI ellrank only | only degenerate points (x = 0, inf) | (313,103): rank 0 (an elliptic quotient) |
| (13,10) | E12 (y² = C1·C2, one map): analytic rank 0 (PARI `ellanalyticrank`, L(E,1) ≈ 3.04946; same isogeny class, conductor 1213008866160, as the census curve whose L(E,1) > 0 the repository certified exactly); its 8 rational points have x ∈ {0, ±1, ∞} | only degenerate points (x = 0, inf); rank 0 rests on L(E,1) ≠ 0 | (329,191): rank 0, L(E,1) ≠ 0 (`w*f0*f8`) |

"amax" is the largest multiple of G listed. "rank source" names the second program beside PARI's `ellrank [1,1]`,
which holds for every closing curve. "exact 2-descent+CT" is `rank_exact_routes.py` / `rank_exact_e1.py`, calling the
repository's `rank_second.py`. "exact 2-isogeny descent" is `rank_isog.py`, calling the repository's `rank_indep.py`.
No listing found a non-degenerate point of F_τ. Every listing found the degenerate points x = 0, ∞.

## 3. What a closure rests on

1. **The corner law** (all of W; `NOTE.md`).
2. **Rank 1 of the closing curve.**
   - PARI 2.17.4 `ellrank` gives [1,1] on every closing curve.
   - A second, exact program agrees on at least one closing curve of 12 fibres. For E3 and H12 this is the complete
     2-descent with the Cassels–Tate pairing, which quotes Cassels 1998 and Skorobogatov 6.2 as the repository does.
     For E1 it is the same descent on a curve of the isogeny class with torsion ℤ/2 × ℤ/2; the rank is an isogeny
     invariant. For Epc, Epq and Euw it is the 2-isogeny descent with second descent.
   - **(11,2)**: PARI only. Its one rank-1 route, Euw, gets the bound 3 from `rank_indep.py`.
3. **G generates E(ℚ)/tors** (`generator.py`, exact, all 35 route curves: "ALL GENERATORS CONFIRMED").
   - Saturation at 2:
     - full 2-torsion: the Kummer map, exact square classes, with G − T ∉ 2E(ℚ) for every torsion point T;
     - one 2-torsion point: `exact_last_pair.saturation` at l = 2.
   - Saturation at every odd l ≤ 97, by reduction mod good primes.
   - Index bound: every point of infinite order has ĥ ≥ ĥ(G)_hi/100². This is `lam_exact` on a minimal model, with
     rational torsion points excluded from the box. The one point found in a box, x = −96 on the minimal models of
     E1 and E3 at (4,1), is checked to have ĥ ≥ m²·need. It quotes Cremona–Prickett–Siksek 2006 (Theorems 2 and 15)
     and Silverman 1990, as the repository does.
   - PARI's `ellsaturation` (all primes ≤ 1000) only proposed G.
4. **Heights.** ĥ(G) is enclosed exactly: doublings plus Silverman's two-sided bounds, `ea_dm.enclose`.
5. **Torsion.** The PARI points are checked on the curve, closed under addition, and their count equals the gcd of
   #E(F_q) over the good primes 17 ≤ q < 1000 (exact).
6. **The maps.**
   - For E1, E3 and H12: exact polynomial identities (sympy, `dm_fibre.check_identities`).
   - For Ep, Eu and Euw: the identities are tested exactly at 30 random rational points per curve. The polynomials
     have bounded degree, so this is a check, not a written proof.
   - Every listed point with X = c·t² (or c/t²) is checked to lie over a point of the right quartic: 28 to 32 lift
     checks per E1 run, 12 to 16 per E3 run.

## 4. Checks (`dm_controls.py`, `planted_h12.py`)

- **Forged generator 3G** at E1 (4,1), H12 (9,4), Epq (10,1) and Euw (11,2): refused by the saturation step at
  l = 3 (4 of 4).
- **Curves of rank 2** given to the three engines (E1 (5,2), Epc (5,2), Euw (9,4)): refused by the rank step (3 of 3).
- **Degenerate points found.** x = 0 and ∞ are found by every listing (all 35 runs).
- **Non-degenerate points of a source curve found, then rejected.** x = ±1 lie on D1, since C1·Wt(±1) = C2·Wt(±1)
  = 4(r²+s²)². All 6 E1 listings find them, so the listing does reach points with both maps defined. The five-form
  test rejects them, since C1(1) = 2(r²+s²)² is not a square.
- **Planted twists.** These checks are weak.
  - E1 (4,1) at d = 481, t0 = 3 and E3 (4,1) at d = 2410, t0 = 2: the twist has rank 1, and the listing finds
    X1 = d·c·t0², the planted image under φ1. X2 is not a point there, as expected, since only one quartic is
    twisted into having the point.
  - For H12, where one twist carries the planted point through both maps, no t0 of height ≤ 8 gave a rank-1 twist at
    (5,2), (9,4), (10,3), (11,8) or (13,6) (`planted_h12.log`, `planted_h12_more.log`). This is probably
    structural: a planted t0 gives the two points φ1(t0) and φ2(t0), and for independent maps these are typically
    independent, so the twist has rank ≥ 2.
  - So **no planted non-degenerate point has been found by a two-map listing** in a proved rank-1 setting. The same
    gap is recorded for `ea_dm` in the repository. x = ±1 on D1 is the substitute: genuine non-degenerate points of
    the source curve, found through both maps at proved rank 1.

## 5. Independence of the maps (task 2)

Every pair, and the four maps to E13, are independent modulo constants in Hom(J(F_τ), E). The deck group of
F_τ → ℙ¹ is (ℤ/2)⁵, generated by ε_i: √C_i ↦ −√C_i. A map through the quotient for a set S of forms satisfies
φ∘ε_i = −φ + const for i ∈ S and φ∘ε_i = φ for i ∉ S. The reason is that y ↦ −y on a genus-1 curve with a fixed point
is P ↦ −P + const. Two maps with different sets S ≠ S′ are therefore independent: compose a relation
nφ + n′φ′ = const with an ε_i in S Δ S′ and add.

- E13's four maps have sets {1,3}, {1,4}, {2,3} and {2,4}. These are four distinct characters, so the maps are
  independent, and rank E13 ≤ 3 is enough in principle.
- The pairs of E1, E3, Epc/Epq, Euc/Euq and Euw have sets {1,w}/{2,w}, {3,w}/{4,w}, {1,3,4}/{2,3,4},
  {1,2,3}/{1,2,4} and {1,2,3,w}/{1,2,4,w}.
- H12 is a single genus-2 curve, so the argument there uses σ: x ↦ −x instead. φ1∘σ = φ1 but φ2∘σ = −φ2, so
  J(H12) ~ E′² and the two maps are independent.

The engines also check the weaker property they use: for every torsion point T, the polynomial of X(Q)·X(Q+T) = c²
(or X(Q) + X(Q+T) = k) is not identically 0, which would mean φ2 = ±φ1 + T. The refusal never triggered in the 35
runs. **No dependent pair was found.**

## 6. Uniformity (task 3)

**The reference exists.** L. Kulesz, G. Matera, É. Schost, "Uniform bounds on the number of rational points of a
family of curves of genus 2", J. Number Theory 108 (2004) 241–267, doi:10.1016/j.jnt.2004.05.013. Seen on the
authors' PDF and on MaRDI; MaRDI lists the date as 2005.

KMS study `C_t: y² = x⁶ + t x⁴ + t x² + 1`. Its two maps `(x², y)` and `(1/x², y/x³)` go to
`E_t: y² = x³ + t x² + t x + 1`. E_t has rank 1 over ℚ(T), with section (0,1). The uniform bound comes from height
estimates in terms of h(t), applied to each specialization. Their exact description of C_t(ℚ) needs E_t(ℚ) of rank 1
with (0,1) generating the free part. Their Theorem 4 drops the generator condition, but assumes Lang's conjecture.
(Summary of the PDF, not checked line by line.)

**Our H12 is that family.** This is an exact identity, checked with sympy. The repository already cites KMS and the Cassels–Flynn normal form
y² = x⁶ + αx⁴ + βx² + 1 (`history/docs/PRIOR_ART_2026-12.md`). What is added here is only that H12, which is
`E_a`'s genus-2 curve at a twice-square ratio, is the KMS member at this t:

    C1·C2·Wt = A²B² x⁶ + (A⁴+A²B²+B⁴) x⁴ + (A⁴+A²B²+B⁴) x² + A²B²,

so `(y/AB)² = x⁶ + t x⁴ + t x² + 1` with `t = λ² + 1 + λ⁻²`, `λ = A/B = (s1+s2)/(s1−s2)`. Our E′ is KMS's E_t. It is
also the curve `y² = x³ + bx² + abx + a³` of Stoll's appendix to Checcoli–Veneziano–Viada (arXiv:1602.04097), with
a = A²B² and b = A⁴ + A²B² + B⁴.

Two facts from this run bear on KMS's hypotheses.

1. **The KMS section is the image of the degenerate points.** x = 0 gives (0, A³B³). On our sub-family it is always
   twice a point modulo torsion: the three values x − e_i at it are λ², λ⁻² and 1, all squares. The computation
   agrees: ĥ(section)/ĥ(G) = 4.000 in all six H12 closures (`section.py`). So KMS's Theorem 3 hypothesis, that (0,1)
   generates, **fails on every fibre**. Their method still runs with G, the half of the section.
2. **The same pattern holds on the other routes.**
   - E3 and Euw: the degenerate points give exactly ±G.
   - Epc and Epq: the section is 2G.
   - E1: the section is torsion.
   - amax is nearly flat in τ: 6 to 8 for E1, E3 and Euw, and 23 to 31 for H12 and Ep. This is the KMS mechanism:
     both the bound B + U + 2 log c and ĥ(G_τ) grow linearly in h(τ).

**What is within reach, and what is not.**
- *Within reach (not done here).* Follow KMS's explicit Lemmas 3–5 for E′ over ℚ(λ). Then list aG + T for a up to a
  uniform amax over ℚ(λ), and solve "X/c is a square" as curves in λ. Together these would prove, conditional on the
  corner law: for every τ with rank E′_τ(ℚ) = 1 and G_τ generating (the latter checkable per τ), F_τ has only
  degenerate points, except for τ on an explicit thin set. The same works with E3w, Euw and the others.
  Unconditionally on Lang, there is no uniform bound without the generator hypothesis. Conditional on Lang's
  conjecture B, KMS Theorem 4 gives #C_t(ℚ) ≤ N uniformly when rank E_t = 1. Since F_τ → H12 has degree 16, that
  would give #F_τ(ℚ) ≤ 16N on the rank-1 sub-family (my inference, not checked against their statement).
- *Not within reach.*
  - A statement over all fibres. The ranks vary: 14 of 37 fibres are bad, and (13,10) has no two-map curve of
    proven rank 1 (it closes only through a rank-0 curve).
  - A uniform bound in terms of the rank alone already exists and is not new: Dimitrov–Gao–Habegger (Ann. of Math.
    2021; also the pencil paper arXiv:1904.07268) give #C(ℚ) ≤ c(g)^{1+rank}. Applied to H12 (rank J = 2·rank E′),
    it bounds #F_τ(ℚ) by 16·c^{1+2 rank E′}. That is not uniform, since the rank is unbounded in the family as far
    as anyone knows.

## 7. What stays open (task 4)

**No bad fibre with r ≤ 13 stays open.** (13,10) is the one fibre not closed by two-map DM. Its two-map curves:

| curve | rank |
|---|---|
| E3, H12, Epq, Euc, Euq, Euw | 2 |
| E1 | 3 |
| Epc | in [1,3] |

For Epc the root number is −1, PARI with effort 12 still gives [1,3], and the repository's exact 2-isogeny descent
gives ≤ 3 (`iso1310.py`, `rank_isog_1310.py`). Its conductor, about 1.1·10³², puts an analytic rank out of reach.

It is closed instead by the one-map curve E12: y² = C1·C2, of rank 0.
- NOTE2's [0,2] upper bound becomes 0 through L(E,1) ≠ 0. PARI's `ellanalyticrank` gives analytic rank 0 with
  L(E,1) ≈ 3.04946 (`e12_lvalue.py`), and Kolyvagin with modularity then gives rank 0.
- The repository certified L(E,1) > 0 exactly for the same isogeny class: conductor 1213008866160, census curve
  `w*f0*f8` of (329,191), by an exact chain of two 2-isogenies from the certified curve of (260,69)
  (`scripts/census/g1_full/census_lvalue_exact.txt`, line 18).
- Its 8 rational points (count = torsion order 8) have x ∈ {0, ±1, ∞}, and x = ±1 fail the five forms.

The same route also closes (8,7) (E12), (12,7) and (13,8) (E34), PARI's numerical L only; those three are closed
anyway.

**Weak spots, in order.**
1. (11,2) rests on PARI's rank bound alone for this route. The census closes its ratio by `D1`.
2. (13,10) rests on L(E,1) ≠ 0: numerical in this run, exact in the repository's certificate.
3. The planted two-map control is missing (§4).
4. The maps of the Ep, Eu and Euw routes are checked at random points, not proved as identities.

The rank-3 four-map DM on E13 was not needed and was not implemented.

## 8. Scripts and outputs (all in `next/moonshot/dm/`)

| file | role |
|---|---|
| `routes.py`, `routes2.py` | the curves and maps |
| `ranks_h.py`, `ranks2.py`, `ranks3.py` | rank surveys (`*.json`) |
| `mw.py` | PARI rank, generator and torsion for E1, E3, H12 (`mw.json`) |
| `dm_fibre.py` | engine with X1X2 = c² for E1, E3, H12 (`dm_fibre.json`); the sympy identities |
| `wdm2.py` | Epc, Epq, Euc, Euq (`wdm2.json`) |
| `wdm3.py` | Euw and Epw, linear relation (`wdm3.json`) |
| `rank_exact_routes.py`, `rank_exact_e1.py`, `rank_isog.py` | the second rank programs (`*.json`) |
| `generator.py` (with `index_bound.py`) | exact proof that G generates (`generator.log`) |
| `dm_controls.py` (`dm_controls.txt`), `planted_h12.py` (`planted_h12*.log`) | the checks of §4 |
| `section.py` | the degenerate section as a multiple of G |
| `iso1310.py`, `lrank1310.py`, `rank_isog_1310.py`, `epc1310_effort.txt` | (13,10), two-map curves |
| `check_census_id.py` | the identities of §0 |
| `e12_lvalue.py` (`e12_lvalue.json`), `er_rank0.py` | rank-0 routes: E12/E34 by L(E,1) ≠ 0; E_R (= C1C2·C3C4 in x²) ranks |
| `summary.py` | the table of §2 (`summary_table.md`) |

Run with `python3 -I <script>` from that folder. Each run takes seconds; `dm_controls.py` takes about 3 minutes.
Sage at `/usr/local/bin/sage` does not start in this container ("sage-run: not found"), so it was not used.

## 9. Literature (with links; all checked to exist)

- L. Kulesz, G. Matera, É. Schost, *Uniform bounds on the number of rational points of a family of curves of genus 2*,
  J. Number Theory 108 (2004) 241–267, doi:10.1016/j.jnt.2004.05.013.
  PDF: https://cs.uwaterloo.ca/~eschost/publications/KuMaSc03.pdf ; https://portal.mardi4nfdi.de/wiki/Item:Q1773332
- P. Gaudry, L. Kulesz, G. Matera, É. Schost, *Uniform bounds for the number of rational points of families of curves
  of genus 2* (workshop version): https://cs.uwaterloo.ca/~eschost/publications/Wait3.pdf
- S. Checcoli, F. Veneziano, E. Viada, *The explicit Mordell conjecture for families of curves*, with an appendix by
  M. Stoll (the family y² = ax⁶ + bx⁴ + bx² + a): https://arxiv.org/abs/1602.04097
- M. Girard, L. Kulesz, *Computation of sets of rational points of genus-3 curves via the Dem'janenko–Manin method*,
  LMS J. Comput. Math. 8 (2005) 267–300:
  https://www.cambridge.org/core/journals/lms-journal-of-computation-and-mathematics/article/computation-of-sets-of-rational-points-of-genus3-curves-via-the-demjanenkomanin-method/9C0415EF619474507379844F76E6DF84
- V. Dimitrov, Z. Gao, P. Habegger, *Uniform bound for the number of rational points on a pencil of curves*:
  https://arxiv.org/abs/1904.07268 (bound in terms of the family and the rank).
- *Rational points on a family of genus 3 hyperelliptic curves* (Demjanenko–Manin on an even octic family):
  https://arxiv.org/abs/2510.17791. Only its abstract was read.

- Also cited in the repository and not re-checked here: L. Kulesz, J. Number Theory 76 (1999) 130–146
  (Demjanenko–Manin on families of genus 2 and 3).

**Novelty.** None is claimed.
- The method is classical, and the repository's `ea_dm` already does exactly this for the census curve
  y² = F0·F8·F4.
- The 14 fibres are census ratios already closed (§0).
- The identification of H12 with the KMS family is a two-line computation, recorded because it is what a uniform
  version would build on.
- The identification "W's fibre over τ = the census fibre at the twice-square ratio (|s1+s2|, |s1−s2|)" may be
  implicit in the repository's twice-square work; that was not checked beyond the greps above.
