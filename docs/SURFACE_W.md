Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026 and its four separate AI reviews. Not checked by a person.

# The surface W: magic squares of squares whose edge ratios obey the corner law (release 0.10.0; tier D)

## 0. Status

Everything on this page is **tier D** (`LEDGER.md`, section "The surface W", 14 rows; not counted). **No census count
changes** (425 listed, 425 closed, 0 open; 293 with Lean, 132 on computations only); no Lean file, earlier statement,
certificate or pinned file changes. The written proofs here are AI-written; the separate AI reviews (review_closure,
review_r3c, rev010_A, rev010_B; [reviews/](../reviews/README.md)) are not peer review, and their verdicts are given with
each result. Status words: "computed" (a computation, with what it rests on), "conditional" or "given …" (a statement
resting on an unproved hypothesis or on quoted theorems), never "proved" for this material. Much of it was already in
the repository under other names; that comes first in each section. The code and reports are in
[experiments/exceptional_locus/surface_w/](../experiments/exceptional_locus/surface_w/README.md). Labels carry the
suffix "(surface W)" ([RESULTS_INDEX.md](RESULTS_INDEX.md), "Names that collide"). Replacement texts of the reviews are
quoted word for word, marked "[review finding, applied by INT010]".

Notation: `τ² = s1 + i·s2`, `σ² = t1 + i·t2`; `N = N(τ)`; `a = s1 + s2`, `b = s1 − s2`; `Z1 = s1σ² + s2σ̄²`,
`Z2 = s1σ² − s2σ̄²`, `Z3 = t1τ² + t2τ̄²`, `Z4 = t1τ² − t2τ̄²`; a tuple `(d1, …, d5)` of the fake 2-Selmer set of a fibre
has classes `e = d1d2` and `f = d3d4`.

## 1. W in Gaussian form (row "The surface W (surface W)")

**Already in the repository.** `docs/G1_FULL_SYSTEM.md`, "A primitive square" and "The two ratios together" (Lean
`IsMSS.primitive_factorization`, `IsMSS.two_mul_norms_isSquare`, `IsMSS.centre_two_ratios`, `IsMSS.norms_parity`;
tier A): a primitive square is a pair of ratios with five numbers squares, and the two ratios have a common odd
squarefree part `c`; the case `c = 1` ("both ratios of the exceptional type") is the one that argument does not exclude.
That case is W. The corner law at one edge ratio is the law at the other (`two_mul_norms_isSquare`). The swap
`τ ↔ σ` (`Z1 ↔ Z3`, `Z2 ↔ Z4`) is the partner/rotation (`G1.partner_forms`, `G1.fullSquares_partner`). As a set, W is
the exceptional family that the long-runner's L2′ search covered to ratio height `10⁷`.

**New to this repository (`docs/NOVELTY.md` SW-01; no novelty claimed): the Gaussian form.** [review_closure finding 4, applied by INT010, in `surface_w/reduction/NOTE.md`:] if the
corner law holds for one edge ratio of the square, then, after scaling, `z2 + i·z8 = (1 + i)u(τσ)²`,
`z4 + i·z6 = (1 + i)u′(τσ̄)²`, `z5 = N(τ)N(σ)`, every condition but the four corners holds, and the corners are
`N(Z1), …, N(Z4)`; with `A = 4 arg τ`, `B = 4 arg σ` they are `e²(1 ± sin A cos B)` and `e²(1 ± cos A sin B)`
(the angle form). That W is a `(ℤ/2)⁴` cover of `ℙ¹ × ℙ¹` branched along curves of bidegree (8, 8) is stated, not proved.
Checked: 20,000 random pairs (unit 1), 3,507 pairs with all units and 729 squares built (review_closure); CI
`check_surface_w.py identities`.

## 2. The corner law (rows "The corner law as one condition; Lemmas L1 and L2", "The twisted surfaces `W_k`, Lemma P")

One condition: `[(z2+z4)² + (z8+z6)²]·[(z2+z4)² + (z8−z6)²] = 8e²(z2+z4)²`, so the law is "`(2e+z2+z8)(2e+z4+z6)` a
square or twice a square" (the equivalence of the two ratios is Lean, tier A). Lemma L1: at a split prime dividing `N(ρ)`
to an odd power the corners are `2e²` times `p`-adic squares, so `p ≡ 5 (mod 8)` is impossible (already part of
`IsMSS.edge_norm`) and at `p ≡ 1 (mod 8)` the corners say nothing; `docs/COMPLETE.md` §7 already names `p ≡ 1 (mod 8)` as
the open case. Lemma L2 and the family `T = (p, 1, 1, 1)` indicate (L2 is a sketch) that the four-circle descent on V cannot
prove the corner law; this is the surface version of the repository's M1-U / LG-H negative results.

The twisted surfaces: the corner law holds for every square iff `W_k(ℚ) = ∅` for every admissible squarefree `k > 1`
(`τ² ↦ πτ²`, `σ² ↦ πσ²`, `N(π) = k`); `W_k` has no degenerate points; Lemma P limits the primes where a fibre can fail
to be locally soluble. The admissible `k` are the `c` of `G1_FULL_SYSTEM.md` at 7, 31, 47. [rev010_B SHOULD 6, applied by
INT010:] At 17 there is no condition on k: Lean's mod-17 clause applies only when 17 does not divide m^2 + n^2, and
17-adic squares with a non-residue corner class have 17^2 | m^2 + n^2 (push_corner). For (k/17) = -1 (e.g. k = 5233) every
point of W_k has 17 | m^2 + n^2. [rev010_B SHOULD 5, applied by INT010:] W_k is locally soluble at every place for the k
of push_corner's family; for k = 1513 and 2753 at 2, infinity and every prime <= 10^4 (rev010_B, explicit fibres), beyond
that by the Weil bound (sketch). Computed: empty fake 2-Selmer set on 100% of the 62,513 fibres computed (on W no fibre
can close by descent alone, because of the degenerate points). [rev010_B MUST 4, applied by INT010:] this census is not
evidence for a uniform law. "Open: whether every fibre of every admissible W_k has empty fake Selmer set. The M4-H
mechanism (family-shaped tau congruent to a fibre whose partial Selmer set is non-empty, with prime values by Hypothesis
H) is expected to produce non-empty Selmer sets under H; not computed." CI: `check_surface_w.py twist_local`.

## 3. The fibres `F_τ` and laws A, B (rows "The fibres `F_τ`", "Proposition L and laws A, B")

**Already in the repository.** `F_τ` is the census five-form system at the twice-square ratio `|s1 − s2| : |s1 + s2|`
and, without the centre form `Wt`, the corner-law curve of `COMPLETE.md` §7 at the square-type ratio `s2 : s1` (the two
ratios are partners); the genus-49 curve and its Jacobian are the repository's; the pair classes refine Theorem C's
`D = 2ef`; laws A and B at `d0·d8` are XF-8's local laws (`EXCEPTIONAL_FAMILY.md` §11); `LAST_PAIR.md` §12 and M4-D have
the same tuples on the census side.

**New to this repository (SW-02, SW-03).** The 37 fibres with `r ≤ 13` have only the points `t1t2 = 0` (computed; 13 of them by Demjanenko–Manin and `13 + 10i` by rank 0 of `E12`; these 14 are census ratios already closed). Proposition L (local lemmas at the bad primes) and the gcd form of laws A
(`e = core|ab|`) and B (`f = 1`); computed on 202,861 fibres with `r ≤ 1000`. Not uniform: 8–11 % of fibres need good
primes, and if Schinzel's Hypothesis H holds law A fails on the fake Selmer set of infinitely many fibres (round 16's M4-H, given M4-H's unreviewed inputs; rev010_B SHOULD 10), so no local or first-descent argument can prove it.

## 4. Class filters (rows "Theorem 1(d)", "Theorem T and Corollary F", "Theorem E1234")

Theorem 1(d) (surface W): a `ℚ(i)`-point of `D_d: d·y² = s1²U⁴ − s2²V⁴` with `UV ≠ 0` gives a point of infinite order on
`E_{dm}`, `m = s1s2`; so if `core(dm)` is not congruent, the class `e = d` occurs at no non-degenerate point (Najman's
method; the torsion input is Najman, arXiv:1005.0558 = Math. J. Okayama Univ. 53 (2011), tier E; rev010_B: holds).
Theorems A′-1, A′-2 (surface W) are push2_aprime's Theorems 1, 2. CI: `check_surface_w.py ap`.

[rev010_B MUST 2, applied by INT010:] "**Theorem T (surface W) is X8's step C read on the f-class.** F_tau is E(a, b) of
`exceptional_rank/X8_REPORT.md` up to the twist by -1; for the class f = 1, X8's R3 (tier C/D) already excludes
non-degenerate sigma when F_tau^(1) OR F_tau^(-1) has rank 0. Theorem T assumes both; what it adds is the reading of Z1 Z2
as a curve in the other variable, the Q(i)-torsion bookkeeping, and a complete argument for the twisted classes d != 1
under the both-twists hypothesis (X8's log line 02:56 asserts the either-twist form for d != 1 without solving the extra
torsion equation). **Corollary F** is a weaker form of the tier-C route XF-8 + R3 + XF-1/XF-4: with "either twist" for
f = 1 it would close 431 of the 737 fibres with r <= 60 instead of 78. Its census, 1,889 of 18,281 fibres with r <= 300,
counts fibres closed by the "both twists" criterion; it is not a property of W." [X8, step C uniform is tier C in `LEDGER.md`; REF010 N1] Theorem T's twisted case is stated for
`g > 0` squarefree, `g ≠ 1` (rev010_B SHOULD 7). [rev010_B MUST 3, applied by INT010:] "Rank-0 inputs: PARI 2.17.4
`ellrank` upper bound 0, using PARI's Cassels-Tate pairing whenever dim Sel_2 = 4. On 50 random closed fibres an
independent full 2-descent, L(E,1) != 0 (conductor < 2e12) or a Q-isogenous curve with 2-Selmer bound 0 certifies both
twists on 28; on 22 the input is PARI's pairing alone. On the 23 closed fibres with K_B != {1} every twist F^(+-d),
d != 1, has dim Sel_2 >= 4, so those closures rest on the pairing (one, 15 + 2i, is also certified by L-values)."

Theorem E1234 (surface W): with `G: y² = x(x² + 2a²b²x + N⁸ − 4m²a²b²)`, rank 0 of `G^(±2ef)` and the torsion condition
exclude the pair `(e, f)`; it is blind on `(1, 1)` (computed).

## 5. The degenerate class (rows "R3c, Theorem 108 and Theorem 108-ρ", "Lemmas AC-A..AC-C", "Rank two")

**Already in the repository (the method).** Round 16's M2-U (Demjanenko–Manin on `E_a`, uniform in the ratio, explicit
`K < 48`), `ea_dm` and `FOUR_POINTS.md`; here the curve is `E_n` over `ℚ(i)`.

R3c (surface W): on a rank-1 fibre with `E_n(ℚ(i)) = ℤ[i]G + E[2]`, `C0* < (5/2)h(G)` leaves only the 8 degenerate points
(review_r3c: holds with gaps). Propositions NA-1..3 (surface W) bound the non-archimedean terms (rev010_A: hold, given the
quoted theorems S1–S4: Silverman, Thuillier, Baker–Payne–Rabinoff, ABBR, Chan; tier-E rows in `LEDGER.md`, their
numbering checked through secondary sources, not the books). Theorem 108 (surface W): on the 108 rank-1 fibres with
`r ≤ 40` the degenerate class is exactly the 8 degenerate points, given the quoted theorems, the certified archimedean
sups (ball arithmetic in AI-written code) and PARI's ranks and generators. [rev010_A MUST-3, applied by INT010:]
"Theorem 108-rho (surface W) applies to every primitive tau with rho* in [0.06, 0.891125] (infinitely many tau) that
satisfies the per-fibre hypotheses rank E_n(Q) = 1 and S(Q(i)) = Z[i] G + E[2]; whether infinitely many tau satisfy
them is not known." Its step `ρ ↔ 1/ρ` is Lemma S (rev010_A MUST-2, written out in `harden/THEOREM_108.md`). SHOULD-1:
the local decomposition is used for `y` outside the 16 points of `supp Z_c` (degenerate pairs over `t⁴ = 1`, all over
`ℚ(i)`); a non-degenerate real point is never one of them. SHOULD-2: the certifier is AI-written and reviewed only by AI
cross-checks (an independent evaluator agreeing to 1e-16 / 2.5e-14; 4000 containment checks, 0 misses; re-runs on other
subdivisions: 11 fibres, 46 `ρ`-cuts including [0.85, 0.891125]). SHOULD-3: the loosest interval, [0.8795, 0.881], passes
the threshold 11.42 with the `c = 1` bound 10.873 (margin 0.55); on finer cuts the bound is 1.46 (rev010_A's re-run).
CI: `check_surface_w.py fibre108` (the archimedean input on `2 + i` only).

[rev010_A SHOULD-4, applied by INT010:] "467 of the 575 classes (those with rho* in [0.06, 0.891125]) are closed given
Theorem 108-rho's certified archimedean bound and Propositions NA-1..3 (the tested boxes contain the certified boxes;
`reviews/checks/rev010a/allclass_U.py`); the other 108 remain closed modulo C0*." (467 = 466 of the 574 boxed classes with `rho*` in the interval, `reviews/checks/rev010a/allclass_U_out.txt`, plus the hunted class (1047+644i, 17); REF010 M3) Lemmas AC-A..AC-C (surface W): `Ψ_c` is
the same for every class, and `2φ_d(P) = ψ_d(R̃(P))`. Rank two: the identity `4(Ψ1 + iΨi) = μ̄·γᵀMγ` and a census
conditional on the `C0*` estimate; no finiteness statement (no archimedean box at rank two).

## 6. Searches (row "Searches of W")

The box `0 ≤ s ≤ r ≤ 300`, `0 ≤ q ≤ p ≤ 300` (2,065,702,500 pairs) and Census A (`max(r, p) ≤ 1600`) found no
non-degenerate point; both lie inside L2′'s box (ratio height `10⁷`) (the edge ratios of a W point have coordinates at most `2·max(r, p)² ≤ 5.12·10⁶`; checked by REF010, not by a review), so they re-check old ground. The lattice Censuses B
and C (Mordell–Weil lattices, 1,085 fibre-class boxes; the degenerate class on 108 + 62 fibres) are the new searches.

## 7. Negative results (rows "The Fermat closure, a remark", "Negative results")

[rev010_B FATAL 1, applied by INT010:]

> **Fermat closure (remark, tier D; not a route).** If the corner law holds and (3') for every non-special tau every
> tuple of the fake 2-Selmer set of F_tau has d1 d2 = |s1^2 - s2^2| and d3 d4 = 1 modulo squares, then every 3x3 magic
> square of squares is degenerate (swap tau <-> sigma, then x^4 - y^4 = z^2). **(3') is false if Schinzel's Hypothesis H
> holds:** in its coordinates, (d0, d8, dL, dU; d4) = (2d3, d4, d2, d1; 2d5), the witnesses of round 16's M4-H
> (`moonshot_m4_m5_scouting/SCOUTING_M4.md` section 2) are (7,1,1,1,1) and (2,14,1,1,2), which keep law B and break law A
> on the fibres tau = (s+1) + is of M4-H's family (four forms: proved given H, Proposition N and LG-1, 4, 5, 6, none
> reviewed; five forms: M4-H^5, an outline). Stated for rational points instead of Selmer sets, (3') is equivalent to
> the conclusion (review_closure, finding 1). So laws A and B, if true, are not consequences of the first 2-descent on
> single fibres.

In a finite range the implication excludes nothing that the searches and the fibre closures do not already exclude
(review_closure MUST 2). The other negative results, each recorded so that the route is not tried again: Conjecture J is
false ([rev010_B SHOULD 8, applied by INT010:] "Conjecture J (the joint bad-prime test, without the law at 5 and without
good primes, excludes pairs with g, g' both non-trivial) is false: (10+7i, 468+379i) passes all 30 symbols. The pair is
not a near-solution: the law at 5 and good primes kill it."); the level-2 law `N(σ) ∈ □ ∪ 2□` is not forced; the level-2
descent on `V_T` is unobstructed for `p = 5233, 3761, 12377, 27409`; the Cassels–Tate route on `E12`, `E34` cannot prove
laws A, B (at least 9 % of the residual classes come from rational points; for law A, M4-H supersedes it); the
six-quotient filter H is not established (`E′_1234` blind on `(1, 1)`, the rest blocked by systematic `Ш[2]` over
`ℚ(i)`); H3 is dead; at rank two there is no archimedean box.

## 8. Open

Whether every rational point of W is degenerate (equivalently, with the corner law, whether a magic square of nine
distinct squares exists: not decided here). The corner law for all ratios (Lean to `m ≤ 1000`, computed to 15,000).
Laws A and B for all fibres (expected false under Hypothesis H, section 7). Whether infinitely many `τ` satisfy the
hypotheses of Theorem 108-ρ; the ends `ρ* → 0`, `ρ* → 1`; a uniform archimedean bound (review_r3c MUST 2).

## 9. Prior art searched (absence of evidence only; `NOVELTY.md` §2.19)

O. M. Cain, arXiv:1908.03236 (§4, the case `ℤ[i]`; a search method, no Fermat argument); MathPages kmath417 (its
formulas are images that were not read, so whether it already has W's parametrisation is open); Auel–Singer
arXiv:2609.09351 (congruent numbers, Prop. 3.4, through `history/docs/PRIOR_ART_2026-12.md`); Najman arXiv:1005.1528,
1005.0558; Kulesz (JNT 1999) and Kulesz–Matera–Schost (Demjanenko–Manin families); Wang, Wang–Zhang (already DES-31);
Evertse–Schlickewei–Schmidt (2002), Amoroso–Viada (2009) for the S-unit write-up (`surface_w/sunit/`, a second
write-up of Theorem S, NSQ-08, tier C; no row); Tunnell (congruent numbers).
