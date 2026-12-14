> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push4_allclass.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 44dc2da35c443a0a…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right. rev010_A SHOULD-4 replaces "575 rank-1 classes closed modulo C0*": 467 of the 575 are closed given Theorem 108-ρ's certified bound and Propositions NA-1..3, the other 108 modulo `C0*` (applied in `LEDGER.md`). This report calls the lemmas A, B, C; here they are AC-A..AC-C (surface W).

# push4_allclass: the Demjanenko-Manin box for every class of Q-rank one

Written with Claude (an AI model). Tier D: nothing here has been read by a person. "Proved" = a written argument
below (unrefereed); "computed" = machine output (PARI 2.17.4 via cypari2). No novelty claimed (prior-art search at the
end). Nothing sent, pushed or committed. Work folder `<workspace>/next/push4/allclass/`. Times UTC, 8 Dec 2026.

## VERDICT (final, 14:31 UTC)
**H holds, in a sharper form; the kill test passed; every rank-one class with a known generator is closed modulo
C0* by a small exact check. Not a sieve: boxes have at most 224 candidates (median 16).**
1. **(H-a) PROVED (Tier D, short) as an identity of functions, not only of bounds.** Base-point-free,
   Psi_c^(d)(P1, P2) = (1/4)<Rtilde(P1), [c]Rtilde(P2)> = (1/2)<phi_d(P1), [c]phi_d(P2)>_{E_{dm}} (Lemma A), and
   the twist (U:V:y) -> (U:V: sqrt(d/d') y) carries Psi^(d) to Psi^(d') exactly (Lemma B); Psi_c descends to the
   same function on the genus-3 curve H for every d. So sup |Psi_c^(d)| = C0(c; tau) for every class d: whatever
   is proved, certified or estimated for the degenerate class holds with the same number for all classes.
   *Computed (kill test):* at 13 independent informative points over fields of degree 8-16 on 2+i, 4+i, 8+3i, 8Psi_c^(d)
   is identical (to 60 digits) for d in {ab, e0, d1, d2}, agrees with review_r3c's independent base-point values, and
   stays inside the estimated C0 (|8Psi_1| up to 0.995 x 4h(G) at one orbit; nothing exceeds it). (4-5 independent points
   per fibre; the brief asked for 5: the cubic/quadratic points fall into only 3 value-orbits per fibre.)
2. **(H-b) PROVED in Q-rank one, with a factor-2 correction to the brief.** Rtilde(P) and phi_d(P) are NOT torsion
   translates: 2phi_d(P) = psi_d(Rtilde(P)) for the 2-isogeny psi_d: Pic^0(D_d) -> E_{dm}, so hhat(phi_d(P)) =
   hhat(Rtilde)/2. At a real point of a class with rank E_{core(dm)}(Q) = 1: |Psi_1 + iPsi_i| = hhat(phi_d(P))/2
   exactly, hence **hhat(phi_d(P)) <= 2 C0*(tau)** (= the brief's hhat(Rtilde) <= 4 C0*; the brief's
   "hhat(phi_d(P)) <= 4 C0*" is true but twice too generous). Checked with equality at 24 degenerate real points
   (2+i, 4+i, 8+3i). Rank one is used only to make E(Q(i)) tensor R a complex line; in rank >= 2 the form
   (1/2) gamma^T M gamma is isotropic and no box follows.
3. **(H-c) applied (computed; conditional on an upper bound for C0*, which is an ESTIMATE):** all **563** both-odd
   rank-1 classes of push3_cong's survivors that have a generator are **closed modulo C0***: 16,144 candidate points
   tested exactly (box taken with the brief's larger bound 3.72 h(G), and with certified-archimedean C0* on the 108
   fibres), **0 non-degenerate circle points**; the 12 degenerate classes show exactly their 4 degenerate images. With
   the sharp bound 2C0*, 356 of the 563 boxes contain no lattice point at all. The closures are robust: with
   push3_search's lattice census they survive any C0* <= 1.45e4 h(G_e0), so ANY explicit bound for C0* would make
   them theorems. Of the 30 both-odd violation survivors, **16 lines (8 of 15 pairs) are closed** (classes
   (572+133i, 191), (611+434i, 569) and, after an effort-5 generator hunt, (1047+644i, 17)); the other 14 lines have
   no generator on either side. Plus 11 non-both-odd rank-1 classes, also closed (575 classes in all, 0 exceptions).
4. **Consequence (step 4), conditional:** a non-degenerate W-point needs, on each side, a class of Q-rank >= 2 or a
   rank-one class with a point of height <= 2 C0* on the circle |X0| = n0 s1/s2. On push3_cong's both-odd survivors
   (all 221,859 lines classified, no sampling) this removes **160,702 lines = 72.4% (80,528 of 111,290 unordered
   pairs)** modulo C0*; on all 344,637 survivor lines, 214,046 (62.1%). Left among both-odd lines: 55,758 with
   generator-less rank-1 classes on both sides, 5,270 with such a class on one side and rank 3 / [1,3] on the
   other, 129 with rank 3 / [1,3] on both.
5. **Open:** (c) the 1,098 generator-less rank-1 both-odd classes (1,099 minus the one recovered here): no certificate. Evidence only: 0 of 150 random
   ones (and 0 of the 15 violation ones) have a non-torsion point on a 2-cover up to naive height 1e5, a search that
   finds 10 of 12 known generators with hhat <= 55 (but missed one of 18.2); a sigma-search on D_d loses log n0 in the
   height-difference bound; Heegner is out of reach. A 2Q-based sigma-box route is sketched (section 3c), not done.
   Everything is conditional on C0*(tau): estimated (sampling + a Berkovich sketch for odd p, nothing at p = 2),
   archimedean part certified only on 108 fibres; prompt_2's hardening upgrades every closure here automatically
   (Lemma B: same constant for every class).
6. Prior art: DM in rank one for families with factors y^2 = x^3 + a^2 x is Kulesz (JNT 1999) and successors;
   twist-invariance of heights is standard. No prior art found for the specific statement in a short search; no
   novelty claimed.

## 1. The argument (proved here, Tier D: an AI-written proof, unrefereed)
Notation of the brief. For a squarefree integer d: D_d: d y^2 = s1^2 U^4 - s2^2 V^4, x = V/U, iota(U:V:y) = (U:V:-y)
=: P', phi_d(U:V:y) = (d s1^2 U^2/V^2, d^2 s1^2 y U/V^3) in E_{dm} (push3_cong Lemma 1, a morphism over Q of degree
2), [i](X, Y) = (-X, iY) on E_N (the normalised CM: [i]^* dX/Y = i dX/Y). Y_d := {(P1, P2) in D_d x D_d :
x(P1) x(P2) = 1}. <A, B> = (hhat(A+B) - hhat(A) - hhat(B))/2, hhat = PARI's normalisation over Q
(lim h(x(2^k P))/4^k, absolute; over nfinit(L) PARI returns [L:Q] times this, and all numbers below are divided by
[L:Q]). J_d := Pic^0(D_d); Rtilde(P) := [P - P'] in J_d.

**Lemma A (base-point-free form of Psi).** Let psi_d: J_d -> E_{dm} be the homomorphism induced by phi_d
(phi_d(P) = psi_d([P - P0]) + phi_d(P0) for any P0). Then (i) phi_d o iota = -phi_d; (ii) 2 phi_d(P) =
psi_d(Rtilde(P)); (iii) deg psi_d = deg phi_d = 2, hence **hhat(phi_d(P)) = hhat(Rtilde(P))/2**; (iv) for
(P1, P2) in Y_d(Qbar) and c in {1, i}:
    Psi_c^(d)(P1, P2) := (1/4) <Rtilde(P1), [c] Rtilde(P2)>_{J_d} = (1/2) <phi_d(P1), [c] phi_d(P2)>_{E_{dm}}.
For d = e0 this is R3c's Psi_c: with a base point, R_j = AJ(P_j), P + P' is a fibre of x, so R(P) + R(P') = kappa
and Rtilde = 2R - kappa, i.e. (1/4)<Rtilde1, c Rtilde2> = <R1 - kappa/2, c(R2 - kappa/2)>.
*Proof.* (i) is the formula (y -> -y flips the second coordinate). (ii) psi_d([P - P']) = phi_d(P) - phi_d(P') =
2 phi_d(P) by (i). (iii) phi_d = translate o psi_d o AJ and AJ is an isomorphism. hhat(psi A) = deg(psi) hhat(A).
(iv) Normalised CM commutes with every isogeny between curves with CM by Z[i] (compare the action on invariant
differentials), so <Rtilde1, c Rtilde2> = (1/2)<psi Rtilde1, c psi Rtilde2> = (1/2)<2Q1, c 2Q2> = 2<Q1, cQ2>,
Q_j = phi_d(P_j). QED. *Computed check:* at the review's informative cubic point on 2+i (field of degree 12) the
right-hand side gives 8Psi_1 = -4.278363253513, 8Psi_i = +0.671164580740, identical to review_r3c's values from
cm1's base-point definition (Washington map, kappa, chi-sum): two independent code paths agree to 1e-12.

**Correction to the brief.** Rtilde(P) and phi_d(P) live on 2-isogenous curves (J_d ~ y^2 = x^3 + 4d^2m^2 x, and
E_{dm}); they are not torsion translates of each other. The exact relation is (ii), so the R3c bound
hhat(Rtilde) <= 4 C0* reads **hhat(phi_d(P)) <= 2 C0*(tau)**. The brief's hhat(phi_d(P)) <= 4 C0* is true but twice
too generous; every box below is run with the LARGER (brief) bound, and counts for the sharp one are also given.

**Lemma B (twist invariance = H-a, with equality of functions).** For squarefree d, d' put delta = sqrt(d/d') in
Qbar, f: D_d -> D_{d'}, (U:V:y) -> (U:V: delta y), g: E_{dm} -> E_{d'm}, (X, Y) -> (delta^-2 X, delta^-3 Y). Then f
is an isomorphism preserving x and commuting with iota, so (f, f) maps Y_d(Qbar) bijectively onto Y_{d'}(Qbar);
g o phi_d = phi_{d'} o f (direct substitution); g is an isomorphism of Weierstrass curves of the form
(u^2 X, u^3 Y), so it commutes with [i] and preserves hhat. Hence
    **Psi_c^(d') o (f, f) = Psi_c^(d)   on Y_d(Qbar),   so   sup_{Y_d(Qbar)} |Psi_c^(d)| = C0(c; tau) for every d.**
Moreover Psi_c is invariant under (y1, y2) -> (-y1, -y2) (both Rtilde change sign), so Psi_c^(d) descends to the
genus-3 curve H: w^2 = (s1^2 - s2^2 t^4)(s1^2 t^4 - s2^2), w = d y1 y2 t^2, and **it is the same function on H(Qbar)
for every d**. The local decomposition (heights.md E0/F8, the certified archimedean sups) transfers verbatim: f and g
are isomorphisms over every C_v, local Neron functions change by constants under g, and those cancel in the
chi-sum (sum chi = 0). QED. So (H-a) needs no estimate beyond R3c's own: every bound proved or estimated for C0 on
the degenerate class holds, with the same number, for every class d.

**Lemma C (real points in Q-rank one = H-b).** Let n0 = core(dm) and rank E_{n0}(Q) = 1, P0 a generator of
E_{dm}(Q) mod torsion. Let sigma in Q(i)^* have class d on F_tau, i.e. P = (sigma : conj sigma : gamma) in
D_d(Q(i)); then y = (P, conj P) is in Y_d (x(P) = conj(sigma)/sigma, x(conj P) = sigma/conj(sigma)) and Q := phi_d(P) has
phi_d(conj P) = conj Q (phi_d is over Q). E(Q(i)) tensor Q = Q(i) P0 (push3_cong Lemma 4: rank over Q(i) is 2;
conj o [i] = [-i] o conj, so [i]P0 spans the (-1)-eigenspace of conj, orthogonal to P0 since <,> is Galois
invariant). So Q = gamma P0 (mod torsion), gamma in Q(i), conj Q = conj(gamma) P0, <alpha P0, beta P0> =
Re(alpha conj beta) hhat(P0), and
    Psi_c = (1/2) Re(conj(c) gamma^2) hhat(P0),   Psi_1 + i Psi_i = (1/2) gamma^2 hhat(P0),
    **|Psi_1 + i Psi_i| = hhat(Q)/2,  hence  hhat(phi_d(P)) <= 2 C0*(tau),  C0* = sqrt(C0(1)^2 + C0(i)^2).**
Equivalently hhat(Rtilde(P)) <= 4 C0* on J_d (the brief's base-point-free form). Rank one is used ONLY to make
E(Q(i)) tensor R a complex line, on which the Hermitian form is N(gamma) hhat(P0). In rank r >= 2,
Q = sum gamma_j P_j and Psi_1 + i Psi_i = (1/2) gamma^T M gamma (M the real Gram matrix of E(Q)): a complex
quadratic form with isotropic directions gamma1/gamma2 = (-m12 +- i sqrt(det M))/m11, so |Psi| small does not bound
hhat(Q) = gamma^* M gamma; the argument breaks exactly there (prompt_3's subject). For d = e0 this is R3c(b):
Q = 2 beta G-type points, hhat(phi(P)) = 2 N(beta) h(G) (checked at the 8 degenerate points, section 2).

**Corollary (H-c).** If rank E_{n0}(Q) = 1, the real points of class d on F_tau are among the points
Q = gamma B + T of E_{n0}(Q(i)) (B = P0 or, if E(Q(i))/tors = (1+i)^-1 Z[i] P0, a point B with (1+i)B = P0 + T0;
gamma in Z[i] \ {0}, T in E[2]) with N(gamma) hhat(B) <= 2 C0*(tau) and |X0(Q)| = n0 s1/s2 (X0 on the model
E_{n0}; push3_search). gamma = 0 is excluded by Theorem 1(d). This is a finite, exact check; if hhat(B) > 2 C0*,
the class is empty on F_tau. All of it is conditional on an upper bound for C0*(tau) (estimated, not proved:
heights.md, review_r3c findings 1-3; archimedean part certified on 108 fibres, push3_certify).

## 2. Kill test (step 2): computed, passed
Own code `killtest.gp` (+ `kill_run.py`, `kill_quad.py`, `deg83.py`; logs `kill_run.log`, `kill_quad.log`,
`deg83.log`, `kill_quad.json`). Test points: points of H over cubic (resp. quadratic) extensions of Q(i), cut out by
w - p(t) through 5 (resp. 6) of the 12 Q(i)-points of H, lifted to Y_d over fields L of degree 12 (resp. 8);
8 Psi_c^(d) = 2(hhat(Q1 + [c]Q2) - hhat(Q1) - hhat(Q2)), Q_j = phi_d(P_j) on E_{dm}, heights by PARI over nfinit(L)
divided by [L:Q], realprecision 60. Classes d1, d2 with D_d(Q(i)) non-empty (`classes_small.log`).

| tau | d tested | point | 8Psi_1 | 8Psi_i | spread over d | estimate 4h(G), 4log(s1+s2) |
|---|---|---|---|---|---|---|
| 2+i | -7 (ab), 7 (e0), 2, 13 | cubic orbit A | -4.278363253513 | +0.671164580740 | 0 | 6.646, 7.784 |
| 2+i | same | cubic orbit B | -6.476212846471 | -1.243552851642 | 0 | |
| 2+i | same | quadratic | 0 (Galois) | -0.704362709897 | 4e-76 | |
| 4+i | 161 (= ab = e0), 11, 221 | cubic A | -7.501586436405 | +0.670383049913 | 0 | 11.659, 12.542 |
| 4+i | same | cubic B | -11.309729091915 | -1.186649195956 | 0 | |
| 4+i | same | quadratic | 0 (Galois) | -0.746324176689 | 1e-75 | |
| 8+3i | 721 (= ab = e0), 574, 2881 | cubic A | -11.438092347571 | +0.670681705789 | 0 | 17.274, 18.539 |
| 8+3i | same | cubic B | -17.192025723548 | -1.286766739435 | 0 | |
| 8+3i | same | quadratic | 0 (Galois) | -0.695662123497 | 6e-76 | |
| 2+i | 7, 13 | degree 4 over Q(i), lam = 1 ([L:Q] = 16) | -3.115160825687 | 0 (Galois) | 0 | |
| 2+i | 7, 13 | degree 4 over Q(i), lam = 2+i ([L:Q] = 16) | -3.115960418243 | 0 (Galois) | 0 | |
| 4+i | 161, 11 | degree 4 over Q(i), lam = 2+i | -5.503456648175 | 0 (Galois) | 0 | |
| 8+3i | 721, 574 | degree 4 over Q(i), lam = 2+i | -8.524902364975 | 0 (Galois) | 0 | |

- **H-a passes**: identical values for every d at every point (as Lemma B predicts exactly). The 2+i and 4+i values
  of orbit A and of the quadratic point equal review_r3c's independent values (computed from cm1's base-point
  definition, `review_r3c/global_*.log`), so Lemma A's formula is cross-checked against R3c's definition.
- Caveat on "5 points per fibre": the 40 cubic and 4 quadratic points per fibre fall into only 2 + 1 value-orbits
  (automorphisms of H permute them). Points of degree 4 over Q(i) (`kill_deg16.py`: p through the Q(i)-points over
  t = 0, 1, -1, oo with a free coefficient lam; residual quartic irreducible; fields of degree 16) add one orbit per
  fibre (two on 2+i), informative for c = 1 only. Total: 13 independent informative points (4-5 per fibre), 6 of
  them informative for both c; the 2+2 splittings of the residual quartic (`kill_more.py`) only gave Psi = 0 points.
- All values inside the estimated C0: |8 Psi_1| / 4h(G) = 0.64, 0.97 (2+i), 0.64, 0.97 (4+i), 0.66, 0.995 (8+3i);
  |8 Psi_i| <= 1.29 << 4 log(s1+s2). Orbit B comes close to the estimated sup 4h(G) (attained at the degenerate
  points), so the estimate C0(1) = h(G)/2 is nearly tight there and nothing exceeds it.
- **H-b at the degenerate real points (24 points, 2+i, 4+i, 8+3i):** (Psi_1, Psi_i) = (+-h(G)/2, 0) and
  |Psi_1 + iPsi_i| = hhat(phi_e0(P))/2 = h(G)/2 to 1e-10; hhat(phi_e0(P)) = h(G) = hhat(P_tri)/4 exactly
  (base-point-free form hhat(Rtilde) = 2h(G) = 4|Psi_1 + iPsi_i|).
- Kill criteria: Psi^(d) != Psi^(e0) at an informative point: NOT triggered. H-b failing at degenerate points: NOT
  triggered. Boxes with > 10^4 candidates on most classes: NOT triggered (max 224, median 16, section 3).

## 3. Application (step 3)
**(b) All both-odd rank-1 classes with a generator (563 classes), computed.** `box_known.py`, `run_ab.py`,
`summarize_ab.py`, `idx_check.py`; output `box_known.jsonl`, table `allclass_table.md`. Class list: every
(fibre, class) in a both-odd pair of push3_cong's survivors (`dangerous_cong.json`, 1,721 classes), with
ellrank [1,1] and an ellrank point in push3_search's `mw_results.jsonl` (563; every both-odd class that push3_search
"searched" is of this kind, since odd root number excludes rank 2). Box: all Q = gamma B + T with gamma in
Z[i] \ {0}, T in E[2], N(gamma) hhat(B) <= max(3.72 h(G_e0), 2 C0*_est, and 4 C0*_cert on the 108 certified
fibres), where B = P0 or its (1+i)-half (34 classes, index exactly 2 checked by `idx_check.py`). Exact test over Q(i):
N(X0(Q)) = (n0 s1/s2)^2, then the class condition and degeneracy (X0 s2/(n0 s1) = +-1).
- Result: **0 non-degenerate circle points in any box; all 563 classes closed modulo C0*.** The 12 degenerate
  classes (g = core|ab|) show exactly the 4 degenerate images (positive control: 2+i, 5+4i, 11+8i, ...).
- Sizes: 16,144 candidates in all, max 224 per class, median 16 (brief bound); with the sharp bound 2 C0*_est the
  box has NO lattice point on 356 of 563 classes (generator taller than 2 C0*), and at most 80 candidates.
- Certificates: generator from ellrank + ellsaturation(200) (push3_search); index at primes > 200 excluded by the
  BST/Chan bound k^2 <= hhat(P0)/((1/4) log n0 - (1/2) log 2) (k <= 4 on all 563); (1+i)-saturation by
  ellisdivisible over Q(i); exact box by own code. Independently, push3_search's lattice census (K = 300 / 700,
  a box containing every DM box here) had already found no non-degenerate circle point on these classes.
- **Robustness to C0*:** push3_search's lattice boxes (K = 100/300/700) contain the disc N(gamma) <= K^2, and found
  no non-degenerate circle point; so each of the 563 closures survives ANY bound C0* <= (1/2) K^2 hhat(P0), which is
  >= 1.45e4 h(G_e0) on every class (min at (572+133i, 191), K = 100; median 1.7e5 h(G)). Any explicit C0*, however
  crude (e.g. from generic height-difference constants plus an explicit eta), would therefore turn all 563 closures
  into theorems (given push3_search's census and the 2-descent/saturation inputs), as cm1 noted for the degenerate
  class on 108 fibres.
- On the 108 certified fibres (11 of these classes): the boxes with the certified-archimedean C0* were also run
  (same result). There the closure rests on the certified archimedean sup plus the non-archimedean SKETCH (odd p)
  and the p = 2 assumption (push3_certify verdict 3).

**(a) The 30 both-odd violation survivors** (`viol30.py` -> `viol30.json`; 30 lines = 15 unordered pairs).
Only two classes there have a known generator: (572+133i, 191), hhat(P0) = 37.25 against 2 C0*_est = 18.30 and
3.72 h(G) = 47.75 (box: units only, 16 candidates, none on the circle; empty with the sharp bound), and
(611+434i, 569), hhat(P0) = 52.48 against 18.95 and 49.56 (box EMPTY even with the brief's bound). Both closed modulo
C0*. Generator hunt on the other 16 rank-[1,1] classes there (`gen_hunt.py`, ellrank effort 5, alarm 75 s;
`gen_hunt_viol.log`, `gen_hunt_viol.jsonl`, boxes in `gen_hunt_box.jsonl`): (1047+644i, 17) has a generator of
height 67.31 (found in 0.6 s; push3_search's effort-2 run had missed it; ht_ratio_out.txt had it too), which
exceeds 3.72 h(G) = 53.24: box empty, closed. 14 others: no point within the time limit, 1 timeout.
**Result for (a): 16 of the 30 lines (8 of the 15 unordered pairs) have a side closed modulo C0*.** The other 14
lines have only generator-less rank-1 classes (or bounds [1,3]) on both sides.

**(c) Rank-1 classes without a generator (1,099 both-odd classes): open.** The box is empty iff hhat(B) > 2 C0*,
i.e. hhat(P0) > 2 C0* (index 1) or > 4 C0* (index 2), about 1.5-3 h(G) ~ 20-40 for r ~ 1000. Certificates tried:
- Generator hunts (computed): ellrank effort 5 on the 16 violation classes: 1 generator found ((1047+644i, 17),
  closed); on 5 random generator-less classes: none (run stopped for the next item). 2-cover search (ell2cover +
  hyperellratpoints, exhaustive to naive height 1e5 on PARI's cover models, `cover_hunt.py`): 0 of the 15
  violation classes, **0 of 150 random generator-less both-odd classes** (`cover_hunt_sample.jsonl`). Calibration
  (`cover_calib.py`): the same search finds the known generator for 10 of 12 classes with hhat(P0) between 1.7 and
  55, but misses one with hhat 18.2, so this is evidence (generators of these classes are tall, boxes likely empty),
  not a certificate. push3_search had already recovered 38 of 411 at effort 5.
- Search on D_d itself (sigma-search): an explicit height-difference bound loses log n0 (Chan Lemma 2.3 /
  Silverman 1990: |hhat - h| < log n0 + 4.6 on E_{n0}); the sigma-box it implies is N(sigma) <= exp(2C0* + 4.5 +
  log(s2/s1)) only for sigma coprime to n0 s1 s2, and up to exp(... + log n0 ...) in general: ~1e10..1e30 points,
  not feasible. A 2-covering search via the full 2-descent quartics needs |u|,|v| <~ exp(hhat/4) times conic
  constants of size n0^(1/4): also infeasible here. Heegner points: conductor 32 n0^2 ~ 1e20+, out of reach.
- Proved lower bounds for hhat(P0) (BST/Chan: (1/4) log n0 - (1/2) log 2 ~ 6-8) are 3-6 times too weak.
So (c) needs either generators (4-/8-descent, e.g. Magma) or a sharper local analysis of the height difference on
the circle |X0| = n0 s1/s2. *A route (sketch, not done):* work with 2Q instead of Q = phi_d(sigma). By hand,
X(2Q) = (A / (2 N(sigma) gamma))^2 on E_{dm}, with A = s1^2 sigma^4 + s2^2 conj(sigma)^4 and Z1 Z2 = d gamma^2
(checked at sigma = 1 on 2+i: X(2Q) = -625/4 both ways). 2Q lies in the identity component at every prime (the
component groups of E_{n0} are killed by 2), so as in Chan's (2.3) the non-archimedean part of hhat(2Q) - h(X(2Q))
should vanish and the archimedean part is O(1) + log^+(dm/|X(2Q)|), with |X(2Q)| of size d s1^2 on the circle.
That would give hhat(Q) >= log N(sigma) + O(log s1 s2) (gcd(A, gamma) | 2 for sigma coprime to 2 s1 s2), i.e. a
sigma-box N(sigma) <= exp(2 C0* + O(log s1 s2)): feasible for r <~ 100, not for r ~ 1000. Not derived carefully,
not run. Heuristically (BSD: roughly hhat(P0) ~ sqrt(n0) L'(E,1)/(Tamagawa numbers x #Sha), typically far above 2 C0*) the
boxes are empty, but that is not a certificate.

## 4. Consequence (step 4)
**Statement (conditional; Tier D).** Let (tau, sigma) be a non-degenerate rational point of W, with class g on
F_tau and g' on F_sigma, n1 = core(g m(tau)), n2 = core(g' m(sigma)). Assume (i) Theorem R3c(a) (proved modulo
standard height theory) and an upper bound C0*(x) for x = tau, sigma (an ESTIMATE: C0* <= 0.93 h(G_e0(x)); certified
only in its archimedean part on 108 fibres). Then on each side x in {tau, sigma}, with n = n1 resp. n2:
rank E_n(Q) >= 1 (Theorem 1(d)), and **if rank E_n(Q) = 1, then E_n(Q(i)) has a non-torsion point Q (namely
phi_g(sigma) resp. phi_g'(tau)) with hhat(Q) <= 2 C0*(x) and |X0(Q)| = n s1(x)/s2(x).** Equivalently: each side
needs a class of Q-rank >= 2 (>= 3 under the parity conjecture when the root number is -1) or a rank-one class with
a point of height <= 2 C0* on the circle.
**Counts** (`count_pairs.py` -> `count_pairs_final.log`; `run_all.py` -> `run_all.log`): among push3_cong's
both-odd survivors (221,859 lines, both orientations; 111,290 unordered pairs; r, p <= 1000 plus the V1500
violations), **160,702 lines (72.4%; 80,528 unordered pairs) have a side closed modulo C0*** (53,580 lines on both
sides). Left: 55,758 lines with rank-1-without-generator classes on both sides; 5,270 with such a class on one side
and rank 3 / [1,3] on the other; 129 with rank 3 / [1,3] on both sides. Over all 344,637 survivor lines (both-odd or
not; the 11 further rank-1 classes with generators boxed in `box_other.jsonl`, all closed): 214,046 lines (62.1%)
have a side closed. Not a sample: every line was classified.

## 5. Lemma for a paper draft (one paragraph; Tier D, unrefereed)
**Lemma (all classes, Q-rank one).** Let tau = r + is be primitive, s1 = r^2 - s^2, s2 = 2rs, m = s1 s2, and for a
squarefree integer d let D_d: d y^2 = s1^2 U^4 - s2^2 V^4 and phi_d: D_d -> E_{dm}: Y^2 = X^3 - (dm)^2 X,
(U:V:y) -> (d s1^2 U^2/V^2, d^2 s1^2 y U/V^3). On Y_d = {(P1, P2) in D_d^2 : (V/U)(P1) (V/U)(P2) = 1} put
Psi_c^(d)(P1, P2) = (1/2) <phi_d(P1), [c] phi_d(P2)> (c in {1, i}, [i](X, Y) = (-X, iY), <,> the Neron-Tate
pairing, normalised by lim h(x(nP))/n^2). (a) Psi_c^(d) is the pull-back of one function on the genus-3 curve
H: w^2 = (s1^2 - s2^2 t^4)(s1^2 t^4 - s2^2), the same for every d; in particular
C0(c; tau) := sup_{Y_d(Qbar)} |Psi_c^(d)| does not depend on d, and for d = core|s1^2 - s2^2| it is the constant
of Theorem R3c. (b) If sigma in Q(i)^* has Z1 Z2 = s1^2 sigma^4 - s2^2 conj(sigma)^4 in d Q(i)^{*2}, say
= d gamma^2, and rank E_{core(dm)}(Q) = 1, then Q := phi_d(sigma : conj sigma : gamma) in E_{dm}(Q(i)) satisfies
hhat(Q) = 2 |Psi_1^(d) + i Psi_i^(d)| at (P, conj P), hence hhat(Q) <= 2 sqrt(C0(1; tau)^2 + C0(i; tau)^2), and
|X(Q)| = |d| s1^2. *Proof:* (a) twisting y by sqrt(d/d') commutes with phi (up to the isomorphism
(X, Y) -> (u^2 X, u^3 Y), u^2 = d'/d, which commutes with [i] and preserves hhat) and leaves w = d y1 y2 t^2
unchanged; (b) E_{dm}(Q(i)) tensor Q = Q(i) P0 with P0 rational, conj acts by gamma -> conj(gamma), and
<alpha P0, beta P0> = Re(alpha conj(beta)) hhat(P0), so Psi_1 + i Psi_i = (1/2) gamma^2 hhat(P0).
(Base-point form: for Rtilde(P) = [P - P'] in Pic^0(D_d), 2 phi_d(P) = psi_d(Rtilde(P)) with psi_d the 2-isogeny
induced by phi_d, so hhat(Rtilde) = 2 hhat(phi_d(P)) and Psi_c^(d) = (1/4)<Rtilde(P1), [c]Rtilde(P2)>, which for
d = e0 is R3c's <R1 - kappa/2, c(R2 - kappa/2)>.)

## 6. Prior art (short search, 14:00-14:10 UTC; no novelty claimed)
- Demjanenko-Manin with rank one and factors isogenous to y^2 = x^3 + a^2 x (the j = 1728 twist family) is
  classical: L. Kulesz, "Application de la methode de Dem'janenko-Manin a certaines familles de courbes de genre 2
  et 3", J. Number Theory 76 (1999) 130-146 (cited for exactly this by Checcoli-Veneziano-Viada, Forum Math. Sigma 7
  (2019) e31, arXiv 1602.04097, appendix by Stoll); M. Girard, L. Kulesz, "Computation of sets of rational points of
  genus-3 curves via the Dem'janenko-Manin method", LMS J. Comput. Math. 8 (2005); L. Kulesz, G. Matera, E. Schost,
  "Uniform bounds for the number of rational points of families of curves of genus 2", J. Number Theory 108 (2004).
  I did not read Kulesz 1999 itself (only its citation): it may already contain the twist-uniform form of the
  argument. Explicit CM Manin-Demjanenko: Viada, Canad. J. Math. 70 (2018); Veneziano-Viada, Pacific J. Math. 315
  (2021) (already cited by push3_cm1).
- Twists and uniformity: Silverman, "A uniform bound for rational points on twists of a given curve" (J. London
  Math. Soc. 1993, as cited by Stoll), and M. Stoll, "Independence of rational points on twists of a given curve"
  (arXiv math/0603557; Chabauty-based, no height comparison). The observation behind Lemma B (heights computed over
  Qbar do not see the twist) is standard; the specific use here (one constant C0 for every class of F_tau, the
  base-point-free formula through phi_d, the CM phase identity in rank one) was not found in this short search.
- "Finite Weil restriction" curves (arXiv 1210.4407) and the KMS shape x(P1) x(P2) = 1: see push3_cm1 R4.
- Nothing found on magic squares of squares or on F_tau through this route (searches as in push3_cm1 R4).
**Conclusion of the search: no prior art found for the specific statement in a short search; the method is
Demjanenko-Manin (Kulesz 1999 and successors), and the twist-invariance is standard. No novelty claimed.**

## Log
- 13:27 start; read brief, push3_cm1 (R1-R3c, log), heights.md, review_r3c, push3_cong (Lemmas 0-2, Thm 1(d)),
  push3_search (verdict, census B), push3_certify (verdict, table), IDEAS.md, ht_ratio_out.txt.
- 13:45 Lemmas A-C written (section 1). Key point: Psi_c^(d) = (1/2)<phi_d(P1), [c]phi_d(P2)> on E_{dm} needs no base
  point, so twist invariance is an identity of functions (Lemma B), not an estimate. Correction: hhat(phi_d(P)) =
  hhat(Rtilde)/2 (2-isogeny), so the sharp box is 2 C0*, not 4 C0*.
- 13:50 Kill test code `killtest.gp` (own code: cubic/quadratic points of H through Q(i)-points, lifted to Y_d over
  fields of degree 12/8, global heights by PARI over nfinit(L) divided by [L:Q]); `kill_run.py` -> `kill_run.log` (the
  run was stopped after 8+3i pt 9, so no kill_run.json). Classes with D_d(Q(i)) non-empty from `classes_small.py` -> `classes_small.log` (2+i: 2, 13;
  4+i: 11, 221; 8+3i: 574, 2881).
- 13:56 **Kill test passed on 2+i and 4+i, 8+3i running.** At every point, 8Psi_c^(d) is IDENTICAL (difference 0.0 at
  60 digits) for d in {ab, e0, d1, d2}; on 2+i the value at the first cubic point equals review_r3c's independent
  value from cm1's base-point definition (-4.278363253513, +0.671164580740). The 40 cubic points per fibre fall
  into only 2 value-orbits (automorphisms of H), so this is 2 independent points per fibre, not 5 (quadratic points
  added below). All values inside the estimated C0: |8Psi_1| <= 0.974 * 4h(G) (2+i: 6.476 vs 6.646; 4+i: 11.310 vs
  11.659), |8Psi_i| <= 1.25. (H-b) at the 8 degenerate real points (2+i, 4+i): (Psi_1, Psi_i) = (+-h(G)/2, 0),
  |Psi_1 + iPsi_i| = hhat(phi_e0(P))/2 = h(G)/2 to 1e-10, and hhat(phi_e0(P)) = h(G) = hhat(P_tri)/4 (so
  hhat(Rtilde) = 2h(G) = 4|Psi|, the brief's base-point-free form, holds with equality).
- 13:58 8+3i: pt 1 and pt 9 (the two value-orbits) identical for d = 721 (e0 = ab), 574, 2881 (difference 0.0);
  |8Psi_1| = 17.192 at pt 9 vs 4h(G) = 17.274 (ratio 0.995: inside the estimate, and close to it). Run stopped after
  pt 9 (the remaining cubic points repeat pt 9's orbit on every fibre); quadratic points and the 8+3i degenerate
  check moved to `kill_quad.py`.
- 13:59 **Step 3(b) done** (`box_known.py`, `run_ab.py` -> `box_known.jsonl`, `run_ab.log`, `summarize_ab.py`).
  All 563 both-odd classes of push3_cong's survivors that have rank [1,1] and a generator (push3_search) were run:
  candidates gamma B + T with N(gamma) hhat(B) <= max(3.72 h(G_e0), 2 C0*_est, and on the 108 fibres 4 C0*_cert):
  16,144 candidate points in all (max 224 per class, median 16); exact test N(X0) = (n0 s1/s2)^2 over Q(i).
  **0 non-degenerate circle points; 12 classes (all degenerate classes g = core|ab|) have exactly the 4 degenerate
  images.** So all 563 classes are closed modulo C0*. With the sharp bound 2 C0*_est the box contains no lattice
  point at all on 356 of 563 classes (101 with 3.72 h(G)). hhat(B)/h(G_e0) ranges over [0.21, 6.17] (median 1.95).
  E(Q(i))/tors = (1+i)^-1 Z[i] P0 on 34 classes (half point recomputed by ellisdivisible). Saturation: the BST/Chan
  index bound k^2 <= hhat(P0)/((1/4)log n0 - (1/2)log 2) gives k <= 4 on all 563, so ellsaturation(200) suffices.
- 13:59 **Step 4 counts** (`count_pairs.py` -> `count_pairs.log`): of the 221,859 both-odd survivor lines (111,290
  unordered pairs) of push3_cong, 160,694 lines = 72.4% (80,524 unordered pairs) have at least one side closed
  modulo C0* (53,580 lines both sides). Remaining 61,165 lines: both sides rank 1 without generator 55,762; one side
  rank 1 without generator and the other rank 3 or bounds [1,3] 5,274; rank 3 / [1,3] on both sides 129.
- 14:00 Quadratic points (`kill_quad.py`): one value-orbit per fibre, Psi_1 = 0 (Galois), Psi_i identical for all d
  (spread <= 1e-75) and equal to review_r3c's values on 2+i, 4+i. 8+3i degenerate check (`deg83.py`): as on 2+i, 4+i.
- 14:02 `idx_check.py`: on the 34 index-2 classes the (1+i)-half is not (1+i)-divisible again (index exactly 2).
- 14:05 Sections 2-6 written (kill test table, step 3 (a)-(c), step 4 statement and counts, lemma, prior art).
- 14:06 Generator hunt (`gen_hunt.py`, ellrank effort 5, alarm 75 s) on the 16 generator-less rank-1 classes of
  the 30 violation survivors: **(1047+644i, 17): generator found in 0.6 s, hhat(P0) = 67.31 > 3.72 h(G) = 53.24 >
  2C0* = 20.39: box EMPTY, class closed modulo C0*** (it sits in 8 of the 30 lines). 8 others: rank [1,1], no point
  within the time. (A cysignals AlarmInterrupt escaped PARI's iferr; caught in Python and the run resumed.)
- 14:13 2-cover route for (c) (`cover_try.py`, `cover_try2.py`, `cover_hunt.py`, `cover_calib.py`): ell2cover +
  hyperellratpoints (ratpoints, exhaustive to naive height H on PARI's 2-cover model). On the 15 generator-less
  rank-1 classes of the violation survivors: no non-torsion point on any 2-cover up to H = 1e5 (one class, n0 =
  5.3e6 from the sample, also none up to H = 1e6). Calibration on 12 classes WITH known generators (hhat 1.7 to 73):
  the search finds the generator at H <= 1e5 for 10 of 12, including hhat up to 55, but MISSES one of hhat 18.2
  (715+16i, class 1). So "no point up to 1e5" suggests hhat(P0) > ~50 > 3.72 h(G) (empty box) but is NOT a
  certificate: the explicit constant relating the naive height on PARI's (non-reduced) cover model to hhat on E is
  not derived (via the resultant of the covering map it would be far too weak). (c) stays open.
- 14:16 cover_hunt on a random sample of 150 of the generator-less both-odd classes (H = 1e5) started.
- 14:16-14:21 cover_hunt sample: 0 of 150 random generator-less both-odd classes have a non-torsion point on a
  2-cover up to naive height 1e5 (`cover_hunt_sample.jsonl`). Robustness of the 563 closures against C0* computed
  from push3_search's K (>= 1.45e4 h(G) on every class).
- 14:22 `run_all.py`: the 11 remaining rank-[1,1] classes with generators among all 2,331 survivor classes boxed
  (`box_other.jsonl`): all closed. All survivor lines: 214,046 of 344,637 (62.1%) have a side closed modulo C0*.
- 14:24-14:29 extra kill-test points of degree 4 over Q(i) (fields of degree 16, `kill_deg16.py`,
  `kill_deg16.log`, `kill_deg16b.log`): Psi_1^(d) identical for d = e0 and a second class on 2+i (two orbits), 4+i,
  8+3i; Psi_i = 0 there (Galois). `kill_more.py` (2+2 splittings) gave only Psi = 0 points.
- 14:29 outputs labelled (`label_outputs.py`), table rebuilt (`make_table.py` -> `allclass_table.md`, 575 classes +
  generator-hunt rows). Verdict final.

## Files (all in `<workspace>/next/push4/allclass/`, each labelled "Written with Claude (an AI model)")
Kill test: `killtest.gp` (H-points, psid = Psi^(d) by Lemma A), `kill_run.py`/`.log`, `kill_quad.py`/`.log`/`.json`,
`kill_deg16.py`/`kill_deg16*.log`, `kill_more.py`/`.log`/`.json`, `deg83.py`/`.log`, `classes_small.py`/`.log`,
`cubicpts.log` (review_r3c's r_cubicpts.py run read-only), helpers `kt_try.py`, `kt_dbg.py`, `kt_orbits.py`
(`kt_orbits.log` empty: that run was stopped). Boxes: `box_known.py` (run_class), `run_ab.py`/`.log`,
`box_known.jsonl` (563 both-odd classes), `run_all.py`/`.log`, `box_other.jsonl` (11 more), `summarize_ab.py`,
`idx_check.py`/`.log`, `viol30.py`/`viol30.json`, `gen_hunt.py` (`gen_hunt_viol.*`, `gen_hunt_sample.*`,
`gen_hunt_box.jsonl`), `cover_try.py`, `cover_try2.py`, `cover_calib.py`, `cover_hunt.py` (`cover_hunt_*.jsonl`,
`cover_hunt_sample.log`), `count_pairs.py` (`count_pairs*.log`), `make_table.py` -> **`allclass_table.md`**,
`label_outputs.py`. Read-only inputs: push3 search/cong/certify/review_r3c files named in the text.
