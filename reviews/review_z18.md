# z18 report

Written by an AI model (z18), not read by a person.

Started: Sat Nov 28 05:08:41 UTC 2026

Claim under review: E1: y^2 = x(x+161^2)(x-719^2) has rank 0 by Fisher higher descent (Theta_4 != 0), computations (A) research-pairing/theta4_440_279 and (B) r12e.

## 1. Re-runs under PARI 2.17.4 (cypari2 2.2.9), python3 -I, nice, in a full copy of int13 (z18/repo)

Run in a copy so that a hint-cache write (theta4_E1.py writes theta4_E1_hints.json when a key is missing) could not
touch int13; `git status` in the copy was clean after every run (no cache written).

| command | time here | stdout vs committed |
|---|---|---|
| `python3 -I experiments/research-pairing/theta4_440_279/theta4_E1.py` (repo root) | 13.9 s | identical to theta4_E1.txt; `# matches` |
| `python3 -I experiments/research-pairing/theta4_440_279/theta4_controls.py` | 52.7 s | identical to theta4_controls.txt; `# matches` |
| `python3 -I experiments/research-pairing/theta4_440_279/bsd_class.py` | 1.7 s | identical except the PARI stack line on stdout (not in the committed file) |
| `cd experiments/r12e && python3 -I e_theta.py` | 47.5 s | identical to e_theta.txt (after the PARI stack line); `# matches` |
| `cd experiments/r12e && python3 -I e_theta.py --negative` | 3.1 s | identical to e_theta_negative.txt; 7 of 7 refused; `# matches` |

- [nit] theta4_E1.py:277 and theta4_controls.py:49 print `# matches` when the *result* is as expected, not when the
  output equals the committed file (unlike e_theta.py:279). The docstring (theta4_E1.py:28) says "Last line:
  # matches / # DIFFERS" without saying which; a CI line must diff against the committed .txt itself.
- [nit] theta4_E1.py:182-187: on a missing hint key the checked run calls the PARI finder and *writes* the hints file
  in the repository (the key contains lam and xi, chosen at run time). e_theta.py refuses a missing hint instead.
  Under 2.17.4 the keys were found (nothing written), but a CI run should not be able to write: add a `--check` mode
  that asserts `hk in H`.
- [nit] bsd_class.py prints the PARI stack message on stdout (cypari2 allocatemem), so its stdout is not byte-equal
  to bsd_class.txt.

## 2. Reconciliation of (A) and (B): same isogenies, opposite orientations, same code

Notation (mine): E1: y^2 = x(x+161^2)(x-719^2), T_1 = (-25921,0), T_2 = (0,0), T_3 = (516961,0);
phi_j: E1 -> E_j' = E1/<T_j>. E_2' = E_A: Y^2 = X(X^2 + 982080 X + 542882^2) (torsion Z/4, 2-torsion field Q(i));
E_1' = E_B: Y^2 = X(X^2 + 1137606 X + 719^4) (torsion Z/4, field Q(sqrt 2)); E_3' torsion Z/2. Checked by reading
both scripts' curve set-up and both outputs: A's E' of isogeny A *is* B's E_T of phi2 (same a, b), A's E' of
isogeny B *is* B's E_T of phi1. So:

| isogeny | A's label | B's label | Sel^phi_j(E1) | Sel^phihat_j(E_j') | torsion classes |
|---|---|---|---|---|---|
| kernel T_2 = (0,0) | "isogeny A", S_1 / S'_1 | phi2, "E side" / "E' side" of E_T | {1,2,521,1042} | {+-1,+-719} | 2 ; -1 |
| kernel T_1 = (-161^2,0) | "isogeny B" | phi1 | {+-1,+-719} | {1,2,521,1042} | -1 ; 2 |
| kernel T_3 | "third isogeny", |S_1| = 1, |S'_1| = 16 | phi3: E side trivial, E' side dim 4 | {1} | 16 classes | - ; <-1,2> |

The groups agree class for class (B's "E side, d | b" of E_T is Sel^phi_j(E1); its "E' side" is Sel^phihat_j(E_j')).

**Orientation.** Each computation lifts the class of a *different* side:
- A lifts the class of Sel^phi_j(E1) (521 for T_2, 719 for T_1): level 1 and level 3 (C3) are torsors under E1
  (full 2-torsion: both cone pairs over one field, Q(sqrt 521) resp. Q(sqrt 719)); C4 is a torsor under E_j'
  (one rational 2-torsion point).
- B lifts the class of Sel^phihat_j(E_j') (719 for T_2, 521 and 1042 for T_1): C3 is a torsor under E_j' (cone
  fields Q(sqrt -719), Q(sqrt 719) for phi2 -- compositum contains i, the 2-torsion field of E_A; Q(sqrt 1042),
  Q(sqrt 521) for phi1); **C4 is a torsor under E1, with full rational 2-torsion**.
- So A's Theta_4(521, 719) = <a_4, b_1> and B's Theta_4(719, 521) = <b_4, a_1> are the two expressions of one value
  (Fisher Thm 3.1(i) and the antisymmetry of the Cassels-Tate pairing give <a_4, 2phi(b_4)> = <2phihat(a_4), b_4>;
  my derivation, not a sentence of the paper). Each orientation alone gives S_5, S'_5 = torsion classes.
- 719 vs -719 (B phi1 pairs with -719): -719 = 719 * (-1) and -1 is the torsion class of Sel^phi_1(E1), which is in
  the right kernel; B prints both: Theta_4(521, -719) = Theta_4(521, 719) = -1 and Theta_4(521, -1) = +1. Same class
  modulo the image of torsion. A's NOTES table is right that the A computation of T_1 uses y = 521 and B's uses
  y = -719; they are the two orientations, not the same pairing entry.
- B's NOTES_R12E.md "There, the torsors are those of E, with full 2-torsion, and (19) holds" is half wrong: on B's
  E' side the level-1 and level-3 curves are torsors under E_T (that is why the cone fields differ and the
  repository's step (4) passes); the level-2 and level-4 curves are torsors under E1. [fix] Replacement: "There the
  level-3 curves are torsors under E_T (one rational 2-torsion point; the repository's step (4) holds) and the
  level-4 curves C4 are torsors under E, which has full rational 2-torsion."

**Values.** Both 1/2 (product -1), on 2 + 3 (B) and 1 + 2 K3 twists (A) level-4 curves, on different C3, different
cone fields, different twists Xi and different place sets S (A: 17-18 primes, largest 108387161 or 2821601; B phi1: 21
primes, largest 16848577; B phi2: 16 primes, largest 719). I recomputed the finite part of B's sums from the
captured local classes with my own Hilbert symbols (z18/check_B_class.py): phi2: -1, -1, +1 for y = 521, 1042, 2;
phi1: +1, -1, -1 for y = -719, 719, -1, which with B's real term (-1 exactly for y < 0) gives B's -1, -1, +1.
Agrees.

**Shared code (they are not independent implementations).** Both run, unchanged, scripts/g1_full: rank_indep
(first descent, Selmer groups, second descent, conic points), rank_second.DLam (level 2 and Theta_2),
rank_fisher.selmer_set_level3 / certify_C3 (level 3), rank_fisher5.analyse steps (1)-(8) (C3', cones, conic points,
f, f_dag, q, c), rank_fisher_theta4 (build_g0, check_g0 = (I1)-(I3'), the (I4) test, c4_points, p-adic classes,
Hilbert symbols, real term, degenerate primes), rank_fisher_theta4_gen (theta4_value, pencil_primes, choose_Xi_lin,
f0_degenerate_primes). A wraps them itself (re-done first_descent/run/setup, bypasses); B through
experiments/conductor-t11 (t11_lib.level3_lift, theta4_gen_module, choose_Xi_lin_images; t11_theta.theta2/theta3).
What differs: the inputs (curve, side lifted, hints, twists) and the wrappers. So "computed twice" means "the same
code on two different coverings whose values theory says must agree"; it is a consistency check of that code, not
a second implementation. A bug common to the shared modules (in particular the good-reduction place set S, or
the Hilbert symbols) would hit both.

### 2b. Own recomputation of the six 2-isogeny Selmer groups (independent of rank_indep)

z18/work/selmer_own.py (own code, exact rationals): local images of both Kummer maps of each phi_j at 2, 7, 23,
521, 719 from sampled points with rational coordinate (each class certified by a point), completeness by
|Im delta_phi,p| * |Im delta_phihat,p| = |Q_p*/Q_p*^2| with the two images checked to be mutually orthogonal under my
Hilbert symbol (Tate local duality, quoted); the real image exactly. Result (68 s):
Sel^phi_1(E1) = {+-1, +-719}, Sel^phihat_1(E_B) = {1, 2, 521, 1042}; Sel^phi_2(E1) = {1, 2, 521, 1042},
Sel^phihat_2(E_A) = {+-1, +-719}; Sel^phi_3(E1) = {1}, Sel^phihat_3(E_3') = <-1, 2, 521, 719> (16). **Holds**: all
six agree with A and B (and with rank0_ct's dim Sel^2(E1) = 4: the sequence for phi_2 forces Sel^2(E1) ->
Sel^phihat_2(E_A) onto). (A first version of my real-place test sampled too coarsely and gave 8 for the last group;
fixed to the exact root test before this result.)

## 3. Soundness

### What I read of Fisher 2017 (arXiv:1509.03234; only v1 exists)

Direct download (curl of the PDF) is refused by the proxy (403). I read the PDF through WebFetch (a small model
answering; four calls, quotes requested verbatim, each fragment under 125 characters). So, like the research
session, I did not see the text itself. What came back (page numbers as the tool gave them):
- p. 4: S_1 = S^(phi)(E/K), S'_1 = S^(phihat)(E'/K); S_m = image of S^(p^n)(E'/K) (m = 2n) or S^(p^n phi)(E/K)
  (m = 2n+1); filtrations (2) E'(K)/phi E(K) in ... in S_2 in S_1 and (3) primed; the identity
  "rank E(K) = dim E'(K)/phiE(K) + dim E(K)/phihat E'(K) - dim E(K)[phi] - dim E'(K)[phihat]".
- Thm 2.1: m odd: alternating Theta_m on S_m x S_m and Theta'_m on S'_m x S'_m, kernels S_{m+1}, S'_{m+1}; m even:
  Theta_m on S_m x S'_m, left kernel S_{m+1}, right kernel S'_{m+1}. No hypothesis beyond m >= 1.
- Lemma 2.2: the p^n-descent bound is dim S_{2n-1} + dim S'_{2n} - dim E(K)[phi] - dim E'(K)[phihat].
- Thm 3.1 (i) <psi x, y> = <x, psihat y>; (ii) image criterion. Sect. 3: T a generator of E'(K)[phihat], b a
  K-rational divisor in the class of T, div f = p b, "<x, y> = sum_v (f(P_v), y)_v", P_v avoiding zeros and poles of
  f; S(C, f) empty if some y in S^(phihat)(E'/K) pairs non-trivially, otherwise a coset of S^(phi)(E/K).
- Sect. 4: "Theta_m(alpha_1, beta_1) = <alpha_m, beta_1> where alpha_m in Sel(m) is any lift of alpha_1"; which
  group (S_m or S'_m) "is often determined by the context".
- Sect. 5: E with a rational 2-torsion point, only 2b(a^2 - 4b) != 0: **no condition that b or a^2 - 4b is a
  non-square; full 2-torsion allowed.**
- Sect. 7: T corresponds to the partition (Gamma_1, Gamma_2; Gamma_3, Gamma_4); (19) Im(rho) in <(12),(34)>, with a
  split and a non-split case; Lemma 7.1 f = l_1 l_2 is a pushout form (proof: div(f/x_1^2) = 2(a_1 + a_2 - H) and
  a_1 + a_2 - H ~ a_1 - a_2); Thm 7.3: pi: D -> C is a phihat-covering; **Thm 7.4: H - H_dag represents T' in
  Pic^0(D) = E', T' generating the kernel of the dual isogeny**; after it: C3 satisfies (19), Theta_4 on S_4 x S'_4
  computable, S_m, S'_m for m <= 5.
- Sect. 8 (full 2-torsion): on a 4-covering, "repeating the method of Section 7 three times" gives pushout forms f_i
  with b_i in the class of T_i; Lemma 8.1, (26); rank <= dim S_5 + dim S'_6 - 2.
These agree with FISHER_CHECK.md rows 1, 2, 4, 6, 7, 9, 10, 11, 12, 14 as far as they go.

### The deduction (both) -- holds

Theta_1, Theta'_1, Theta_3, Theta'_3 are alternating on F_2-spaces of dimension 2 with a non-zero vector (the
torsion class, in every S_m by (2), (3), hence in every kernel) in the kernel, so they vanish: correct. Theta_2 = 0
computed (A: 4 lifts; B: 2 lifts each way). Then S_4 = S_1, S'_4 = S'_1; Theta_4 bilinear with the torsion classes in
its kernels is determined by one value; != 0 gives S_5 = {1, tors}, S'_5 = {1, tors'}. The bound
rank <= dim S_5 + dim S'_5 - 2 = 0 follows from the p. 4 identity and the filtrations (dim E(K)[phi] =
dim E'(K)[phihat] = 1 for a 2-isogeny), as A says. B's "Lemma 2.2" is also right if read with n = 3 and
S'_6 in S'_5 [nit: say so; e_theta.py:170, NOTES_R12E.md "Lemma 2.2 gives 1 + 1 - 2"]. **What Theta_4 != 0 removes:**
the cosets 521<2> from S_5 and 719<-1> from S'_5, i.e. it shows 521 is not in the image of E_A(Q) and 719 not in
the image of E1(Q); with the identity that is rank 0. It says nothing about Sha beyond that (Sha finite comes from
Kolyvagin, not from this).

### A's bypass (a) (a^2 - 4b a square) -- holds
rank_indep.first_descent:437 refuses it, but selmer()/local_image() (rank_indep.py:393-427) are a generic quartic
solubility test that uses no torsion structure, and A asserts possible = certified at every bad prime
(theta4_E1.py:135). My own Selmer groups (2b) agree. (rank_indep.py:438 `assert ... or True` is a no-op [nit].)

### A's bypass (b) (both cone pairs over one field) and the cone-pair argument -- holds (my re-derivation)
The bypass (theta4_E1.py:173-174) makes issq false for exactly the integer dU*dV, so only the third clause of
rank_fisher5.py:207 is skipped; the dV*dd test at :211 is not affected unless dd == dU (fail-safe). The step it
replaces (rank_fisher5 docstring (4): "the only Galois-stable partition") is false here (all three are stable), so
the identification needs A's argument. I re-derived it: (i) C3' -> D_lam has deck involution (c:d:e:g) ->
(c:d:-e:-g) (rank_fisher5 step (2)), a degree-2 unramified map of genus-one curves, hence translation by the
generator of the kernel of Jac(C3') = E1 -> Jac(D_lam) = E_A, i.e. by T_2 (the three quotients E1/<T_j> are
pairwise non-isomorphic: torsion Z/4, Z/4, Z/2 and Tamagawa products 128, 256, 16 in bsd_class.txt); (ii) in a
diagonal model, the projection from the vertex v_i is the involution P -> a_i - P, the composite of those for v_1
and v_2 is translation by a_2 - a_1, which represents the point of the partition (12|34) (Lemma 7.1's proof), and is
diag(1,1,-1,-1), fixing the lines v_1v_2 and v_3v_4 pointwise; (iii) the pencil of C3' is block-diagonal in (c,d),
(e,g) by construction, rank_fisher5.py:227-230 asserts that at the roots of U the (c,d)-block has rank 1 and the
(e,g)-block is non-singular, so det of the (c,d)-block is proportional to U and the U-vertices lie on {e = g = 0},
the V-vertices on {c = d = 0}. So the U/V partition is T_2's. Note also that there is no real *choice*: with
Galois acting through (12)(34) (both pairs non-split over the same field), the only Galois-stable *pairs* of cones
are {1,2} and {3,4}; the pairs of the other two partitions are swapped by Galois, so no rational pushout l_i l_j
can be formed from them. The code can only use the U/V partition; the argument is needed only to say whose it is.
**Holds**; it is a written argument by AI models
(A, and my check), not read by a person.
[nit] theta4_E1.py:174/222: R5.issq is not restored when run() raises (controls catch AssertionError and retry),
so a later patch wraps an earlier one; harmless (exact-value test), but use try/finally.

### A's change (c) (degenerate primes added to the twist places) -- holds
Adding places where f0 mod p is in span(QA, QB) to the places of the twist and of S only means more terms are
computed explicitly; nothing outside S changes. A's NOTES "the primes where the normalised g0 degenerates (A:
108387161 ...)" are the den(r) primes of R3 (detail lines 25, 134), which rank_fisher_theta4 already puts into S; the
f0-degenerate primes are [2, 7, 23, 719] and [2, 7, 23, 521]. The term at 108387161 is -1 (detail line 30): the
value would flip without it. Wording [nit] in NOTES.md "The local places".

### A's orientation at level 4 -- holds
C4 is a torsor under E_A (E_B), whose rational 2-torsion is {0, T'}; the repository's "[B] in E'(Q)[2] = {0, T'}
(b is not a square)" (rank_fisher_theta4.py docstring) applies: b = -161^2*719^2 resp. 161^2*2*521^2, neither a square.

### B's orientation at level 4 -- gap in the written argument, closed below [fix]
In B, C4 is a torsor under E1 (full 2-torsion) and the working curve's b is a square (542882^2, 719^4; my
check_B_class.py prints it). The repository's written step "[B] is in E'(Q)[2] = {0, T'} (b is not a square)", and
the printed line "(I4) ... [B] = T'" (rank_fisher_theta4_gen.py:286), do not apply: (I4) shows only [B] != 0, and
[B] could a priori be any of T_1, T_2, T_3. If [B] were not the generator of ker(Jac C4 -> Jac C3), the sum would
not be <[C4], y>. NOTES_R12E.md and the CP2 note do not mention this; B's notes say only that the E-side branch is
untested.
- **Repair 1 (written, mine):** with iota: W -> -W the deck involution of C4 -> C3', (I1) gives N1 iota*(N1) =
  N1 N1' = const delta1^2 and R3 iota*(R3) = -R3 R3' = const W^2 delta3^2 modulo I(C4), so
  Nm_{C4/C3'}(g0) = g0 iota*(g0) = const (delta3/delta1)^2. Hence pi_*(div g0) = div Nm(g0) = 2 div(delta3/delta1),
  i.e. 2 pi_*B = 2 div(delta3/delta1) as divisors, so pi_*B is principal: pi_*[B] = 0 in Pic^0(C3'). pi_* on Pic^0
  is the isogeny Jac C4 -> Jac C3 induced by the covering, whose kernel is {0, R} with R the deck translation. So
  [B] = R, the generator of the kernel of the dual isogeny, as Fisher's Thm 7.4 says for H - H_dag. This uses only
  (I1) (checked exactly) and the evenness argument already in the repository, and works in both orientations; it
  makes "b is not a square" unnecessary.
- **Repair 2 (computed, partial):** z18/check_B_class.py captures the classes of g0 on C4(Q_p) in B's own run
  (phi2: Xi = 14; phi1: Xi = -2; 4 s and 7 s) and tests them against my own local images (z18/work/images.py): a
  ratio r of two g0-classes and z in Im delta_{phi_j,p} with (r, z)_p = -1 proves [B] != T_j. Result: phi2: T_1
  excluded (at 2 and 719), phi1: T_2 excluded (at 2 and 521); T_3 cannot be excluded by any local test at the bad
  primes, because Im delta_{psi_2,p} and Im delta_{psi_1,p} are contained in Im delta_{psi_3,p} at 2, 7, 23, 521,
  719 (computed). The class counts found (phi2: 2, 2, 2, 1, 4 at 2, 7, 23, 521, 719) equal the coset sizes for the
  right point and are smaller than those for T_3 (8, 2, 2, 4, 4), which is consistent but not a proof. So the
  computed check excludes the one wrong point whose Selmer group contains y, and Repair 1 excludes T_3.
- Replacement text for NOTES_R12E.md (after "So Θ₄ is computed one way only."): "In this orientation C4 is a
  torsor under E, which has full rational 2-torsion, and the working curve's b is a square, so the repository's
  step '[B] ∈ E′(ℚ)[2] = {0, T′} (b is not a square)' does not apply; (I4) shows only [B] ≠ 0. That [B] is the
  generator of the kernel of Jac C4 → Jac C3 follows from (I1): the norm of g0 to C3′ is a constant times
  (δ3/δ1)², so π_*[B] = 0 (written argument, reviewer z18, not checked by a person; it is Fisher's Thm 7.4 for this
  g0)." And in rank_fisher_theta4.py's docstring, after "so [B] is in E'(Q)[2] = {0, T'} (b is not a square)", add:
  "(when b is a square, use instead: by (I1), Nm_{C4/C3'}(g0) = const (delta3/delta1)^2, so [B] lies in the kernel
  of Jac C4 -> Jac C3, which is {0, T'})".

## 4. Controls

**A's orientation (C3 under the full-2-torsion curve, both cone pairs over one field, bypass (b) in force; C4
under a curve with one rational 2-torsion point).** A vanishing control at the same level and orientation exists:
theta4_controls.txt, y^2 = x(x+17)(x-9) (rank 2, points (-16,20), (-9,36)), kernels (0,0) and (-17,0): every class
of both Selmer groups is the image of a rational point (bound 2 = rank), so Theta_4 must vanish; it does
(Theta_4(2, -1) = 0 with K2 on [-1, 17, -17]; Theta_4(-1, 2) = 0 with K2 on 7 classes), cone fields Q(sqrt 2),
Q(sqrt 2) resp. Q(i), Q(i) -- the same configuration as E1. Re-run here: identical. Limits: a wrong pair of cones
could also give 0 on such a curve, so this tests gross errors more than the Lemma 7.1 choice; the choice is tested by
the two (C) curves (non-zero as BSD predicts) and by the orientation agreement below.

**B's orientation (C4 under the full-2-torsion curve) had no control with a rational point.** I built one with
B's code path unchanged (t11_lib.level3_lift, analyse3, find_conic, theta4_gen_module, choose_Xi_lin_images,
rank_fisher_theta4_gen.prepare/theta4_value), z18/ctrl_B_orient.py, finders in finder mode (qfsolve,
t11_lib.find_conic; points re-checked by rank_fisher5 as in B; hints in z18/ctrl_hints_*.json). One change: a level-2
lift with a rational point over p_X or p_Y (t11_lib.py:159 asserts `not D.special_rational`, which stops the whole
class) is skipped so the next lam is tried; A's code uses such lifts.
- y^2 = x(x+17)(x-9), rank 2, all three kernels, lifted classes on the E' side of E_T (C4 a torsor under E): 13
  level-4 computations (T = (0,0): lift 17, 4 twists; T = (-17,0): lifts 2, 26, 221, 5 twists; T = (9,0): lifts -13,
  -26, 4 twists), each with K5: **all 0, as they must be** (23 s, 22 s, 27 s with finders; about 20 s each cached).
  Refused by exact checks: lift -1 (T = (0,0)): l_3, conj(l_3) meet on C3' for all 4 twists; -17: a conic point with
  T0 = 0 (rank_fisher5.py:88); several classes with no level-3 lift found.
- Cross-orientation, on A's two (C) curves, kernel (0,0), B's orientation: y^2 = x(x-202)(x-9): Theta_4(2, z) =
  Theta_4(101, z) = -1, -1, +1 for z = -1, 193, -193 on 6 level-4 curves (28 s); A's orientation gave
  Theta_4(-1, 2) != 0. y^2 = x(x+13)(x-199): 12 level-4 curves on 6 lifted classes; -1 exactly on the coset
  {-1, 13, -199, 2587}, +1 on the torsion classes {-13, 199} (103 s); A gave Theta_4(53, -1) != 0. Both agree
  with A's values and with linearity and K2.

So both orientations now have a vanishing control at level 4 with classes of rational points of infinite order,
and the two orientations agree on three curves (E1 and the two (C) curves). There is still no rank-0 control with
a predicted 0 (Sha of exponent >= 8 on these shapes); A says it found none, and I did not search.

### 4b. Own re-derivation of the local terms of the four main computations

z18/hensel_recheck.py (mine; the Hensel logic follows rank_fisher_theta4_gen_recheck.py's description, the square
classes and Hilbert symbols are my own code): the pipeline's g0, C4 and place set S are captured; PARI's p-adic
points are only starting values; each point is certified by multivariate Hensel on (QA, QB, Xi W^2 - f0) with the
precision of the classes of R3^0 and W N1^0 checked. Results (the real term is the pipeline's; all main y > 0):

| computation | Xi | |S| | certified points | finite primes with term -1 for the main y | product, mine | pipeline |
|---|---|---|---|---|---|---|
| A, kernel T_2, Theta_4(521, 719) | 2 | 17 | 1865 | 7, 719, 108387161 | -1 | -1 |
| A, kernel T_1, Theta_4(719, 521) | -23 | 18 | 2075 | 23, 10039, 2821601 | -1 | -1 |
| B phi2, Theta_4(719, 521) | 14 | 16 | 2311 | 23 | -1 | -1 |
| B phi1, Theta_4(521, 719) | -2 | 21 | 2392 | y = 719: 2, 7, 101, 719, 120049 (y = -719: 23, 101, 359, 719, 120049, 536051) | -1 (y = 719) | -1 |

K2 classes: A T_2 y = -1: my finite product -1, pipeline +1 (real term -1, detail line 31); A T_1 y = 2: +1; B phi2
y = 2: +1; B phi1 y = -1: -1 finite, real -1, total +1. All agree. Times 15-32 s each.

**A test of the good-reduction step (not a proof):** the same certified terms at every prime 47 <= p < 600 outside
S: no term -1, for A T_2 (94 primes, 6255 points), A T_1 (94, 6120), B phi2 (94, 6057) and B phi1 (91, 5963).
This tests, does not prove, the written argument that the terms outside S are +1 (a missed prime would flip
the value: in A T_2 the term at 108387161, a den(r) prime, is -1).

(My Hilbert symbol, z18/z18_qp.py, agrees with PARI's `hilbert` on 4000 random pairs at p in {2, 3, 5, 7, 23, 521,
719}; used only as a test of my code.)

## 5. Consistency

- **L(E,1).** lball_exact.txt: L(E,1) >= 1.104924973 > 0 (exact, reviewed), so with modularity and Kolyvagin rank 0
  and Sha finite. Theta_4 != 0 gives rank <= 0: consistent. Note what each proves: the L-route gives rank 0 from
  strong quoted theorems; the Theta_4 route gives the upper bound 0 from Fisher's theorems and written steps.
- **Analytic Sha (bsd_class.txt, floating, re-run here identical):** 16 on E1, E_A, E_B and 64 on E_3'. With rank 0:
  dim Sel^2(E1) = 4 (rank0_ct.txt line 9) gives Sha(E1)[2] = (Z/2)^2; Cassels-Tate 0 on Sel^2 (same line) gives
  Sha(E1)[2] in 2 Sha(E1); with |Sha| = 16, Sha(E1) = (Z/4)^2. Then 4 Sha = 0, so (A's hand analysis, which I checked)
  the non-torsion class of each Z/4-isogeny is in S_4 and not in S_5: **Theta_4 != 0 is exactly what BSD predicts**,
  and Theta_2 = Theta_3 = 0 likewise. Without BSD, rank 0 (Kolyvagin) with Theta_1..3 = 0 forces only *some* Theta_m,
  m >= 4, to be non-zero; a computed 0 at level 4 would have contradicted BSD, not a theorem.
- **phi3 (E1 -> E_3', |Sha(E_3')| = 64):** Sel^phi_3(E1) = {1}, Sel^phihat_3 of dimension 4 (mine too); Theta_4
  pairs with the trivial side, so the first possibly non-zero pairing is Theta'_5 (alternating on S'_5); B's
  "stays at 2 (needs Theta_5)" and the coordinator's prediction agree. Consistent.
- **rank0_ct (dim Sel^2(E1) = 4, pairing 0, bound 2):** B's Theta_2 on the lifts of the Sel^phihat side
  (level-2 curves torsors under E1) is a restriction of the Cassels-Tate pairing on Sel^2(E1), so it must be 0, and is;
  A's Theta_2 (level-2 curves under E_A) is a restriction of the pairing on Sel^2(E_A), PARI's ellrank s = 0 there
  (bsd_class: [0, 2, 0] on all four curves). The sequence 0 -> Sel^phi_2(E1) -> Sel^2(E1) -> Sel^phihat_2(E_A) has
  4 = 2 + 2, so the last map is onto. All consistent; nothing contradicts.
- **Magma.** TwoPowerIsogenyDescentRankBound is Fisher's method (FISHER_CHECK row 22). So the Theta_4 computation
  is a second implementation of the same method as Magma's (AI-written, here), not a third independent method;
  the independent method is the L-value.

## Other wording points

- [fix] NOTE_FOR_CONDUCTOR_R12_CP2.md §E and NOTES_R12E.md: "rank E ≤ 0, by φ1 and by φ2 independently" ->
  "rank E ≤ 0, by φ1 and by φ2 separately (two isogenies, the same code)". "Status: conditional on Fisher's Thm
  2.1, Thm 3.1 and Lemma 2.2 (and Lemma 7.1)" -> "conditional on Fisher's Thm 2.1, Thm 3.1, the Sect. 3 pairing
  formula, Lemma 7.1 and Thms 7.3-7.4 as the repository implements them, and on the written arguments of
  rank_fisher_theta4.py (evenness of div g0, good reduction outside S) and, in this orientation, on [B] being the
  kernel point (reviewer z18's norm argument)".
- [nit] NOTES_R12E.md "hypothesis (19) fails on the E side ('a pair of singular quadrics splits')": Fisher's (19) allows
  the split case; what fails is the repository's own requirement (rank_fisher5.py:207) that both pairs be non-split
  and dU dV a non-square. Replacement: "rank_fisher5's step (4) refuses them (a pair of singular quadrics splits,
  a case Fisher's (19) allows but the repository does not treat)". The same conflation is in rank_fisher5.py's
  docstring item (4).
- [nit] ROUND6_NOTES §1 item 4: "with full 2-torsion all four cones are rational" -- on C3' (a torsor under E1) the
  cones are conjugate in pairs over Q(sqrt 521) (resp. Q(sqrt 719)); what holds is that all three partitions are
  Galois-stable. Replacement: "with full 2-torsion on the Jacobian of C3 all three partitions of the four cones are
  Galois-stable, so the Galois action does not single out the pair of T".
- [nit] ROUND6_NOTES §1, "Not done: ... the orientation with the 4-covering under E1": done by B (e_theta.py), with
  the gap and repair of §3 above.
- [nit] theta4_E1.py:13 says "about 25 s"; NOTES says 17 s; here 13.9 s.

## Procedure note (my own slip, no content harmed)

My scratch copy (`cp -a int13 z18/repo`) carried int13's gitfile (`gitdir: .../worktrees/int13`). I ran
`git status --short` in the copy four times; git may refresh the stat cache of the shared index when it does that.
No content can change that way, and `git status` in int13 is clean (checked at 05:53 UTC; HEAD dcb1de8, which has
two new conductor commits since my start, none touching the files reviewed here). I removed the gitfile from my
copy. Reviewers who copy a worktree should `rm .git` in the copy first.

## 6. Bottom line

**Claim: rank E1(Q) = 0 for E1: y^2 = x(x+161^2)(x-719^2) by Fisher's higher descent (Theta_4 != 0).**
Verdict: **holds with gaps.** Status it can carry: *computed (exact), conditional on Fisher 2017's statements
(Thm 2.1, Thm 3.1, the Sect. 2 rank identity, the Sect. 3 pairing formula, Lemma 7.1, Thms 7.3-7.4) as the
repository's modules implement them, and on written arguments read by no person; reviewed by a separate AI agent
(z18): holds with gaps* -- LEDGER tier C, like the other Theta_4 rows. Not "proved".

- (A) theta4_440_279: holds with gaps. Bypasses (a), (b), (c) sound; the cone-pair argument re-derived (§3);
  level 4 under E_A/E_B, where the repository's [B] step applies.
- (B) r12e: holds with gaps. One gap the notes do not state: C4 is a torsor under E1 (full 2-torsion; b of E_T a
  square), so the repository's "[B] = T' (b is not a square)" does not apply; closed by the norm argument from (I1)
  (written, mine) and, for the one wrong point whose Selmer group contains y, by a computed local test.
- "Two computations": one implementation (scripts/g1_full) run in the two orientations of each isogeny; they agree,
  as theory requires; the written steps they need differ (cone pair for A, kernel point for B) and are complementary.
- Gaps that remain: Fisher read through a fetch tool (v1 only; printed version not read; no proof checked); the
  evenness of div g0 and the good-reduction step are written arguments (the latter tested at 47 <= p < 600); the
  older modules (rank_fisher, rank_fisher5, rank_second) not re-audited beyond the parts read here; no rank-0
  control with a predicted 0.

**Beside, not instead.** In SECOND_DESCENT_CHAIN step 7 it can stand beside the L-value route as this repository's
own exact computation of the method Magma implements (Magma's TwoPowerIsogenyDescentRankBound is Fisher's
method), so that route is no longer "single program"; it should not replace the L-value route, which rests on an
exact reviewed computation and standard quoted theorems, where Theta_4 rests on AI-written arguments.

Replacement text, SECOND_DESCENT_CHAIN.md:
- table row (440,279), last column, append: "; since run 13 (28 November 2026, not released) also Fisher's `Θ₄`
  computed here (tier C)".
- step 7, the (440,279) bullet, after "Magma's 2-power isogeny descent gives 0 **[single program]**." add: "Since
  run 13 (28 November 2026, not released) the same 2-power isogeny method is also computed here in exact
  arithmetic: Fisher's `Θ₄` is non-zero for both 2-isogenies from `E1: y² = x(x + 161²)(x − 719²)` to the curves with
  torsion ℤ/4, each in both orientations (`experiments/research-pairing/theta4_440_279/theta4_E1.py`,
  `experiments/r12e/e_theta.py`), so the 2-isogeny bound 2 drops to 0 without `L(E,1)` and without Magma **[exact
  script, one implementation run in two orientations; tier C]**. It rests on Fisher 2017 as read through a fetch tool
  and on written arguments read by no person (the evenness of `div g0`, the good-reduction step, which pair of cones
  belongs to the kernel, and that the divisor class of the pushout is the kernel point when the 4-covering is a
  torsor under `E1`); reviewed by a separate AI agent (z18): holds with gaps."
- "What a reader has to check", item 3: replace "…modularity and Kolyvagin, and Magma." by "…modularity and
  Kolyvagin, and Magma; and, since run 13, also on Fisher's `Θ₄` computed here (the method of Magma's bound; tier C)."

LEDGER.md, tier C, new row after the (945,248) row:

| **`Θ₄ ≠ 0` on the curve of (440,279) and (719,161), `y² = x(x + 161²)(x − 719²)`: rank 0 by Fisher's higher descent, without `L(E,1)` and without Magma** (run 13, 28 November 2026, not released; the curve of step 7 of the second-descent chain of two open ratios, which stay open) | `experiments/research-pairing/theta4_440_279/theta4_E1.py` (the class of `S^φ(E1)` lifted, `C4` a torsor under the ℤ/4 curve; `theta4_controls.py`) and `experiments/r12e/e_theta.py` (the class of the other side lifted, `C4` a torsor under `E1`; `--negative`), both on the modules of `rank_fisher_theta4_gen.py`; review files `experiments/referee_z18/`; CI job `research` | For the kernel `(0,0)`: `Θ₄(521, 719) = Θ₄(719, 521) = 1/2`; for `(−161², 0)`: `Θ₄(719, 521) = Θ₄(521, ∓719) = 1/2` (the two orientations of each); so `S₅`, `S′₅` are the torsion classes and `rank ≤ dim S₅ + dim S′₅ − 2 = 0` (Sect. 2 identity). The third 2-isogeny stays at 2 (it needs `Θ₅`). Reviewed by a separate AI agent (z18): holds with gaps; reproduced under PARI 2.17.4; the six Selmer groups recomputed with its own local images; every local term of the four main computations re-derived at Hensel-certified points with its own Hilbert symbols, and no term −1 at the primes 47 ≤ p < 600 outside the place set; a vanishing control in the `E1`-torsor orientation (rank-2 curve, 13 level-4 curves) and agreement of the two orientations on three curves. Gaps: Fisher's paper read through a fetch tool; one implementation run twice, not two; written arguments read by no person: the evenness of `div g0`, the good-reduction step, which pair of cones belongs to the kernel (`theta4_440_279/NOTES.md`) and, for `C4` under `E1`, that the pushout's divisor class is the kernel point (the repository's "b is not a square" does not apply; z18's norm argument from (I1)) |

CI lines (research job; times here, 4 shared cores, nice):

```
          # (440,279)/(719,161): Fisher's Theta_4 on y^2 = x(x+161^2)(x-719^2) (research round 6; long-running session r12e; review z18)
          A=experiments/research-pairing/theta4_440_279
          d $A theta4_E1.txt -I theta4_E1.py                    # 14 s (prints '# matches' on the result, so compare the file)
          d $A theta4_controls.txt -I theta4_controls.py        # 53 s
          hm experiments/r12e -I e_theta.py                     # 48 s
          hm experiments/r12e -I e_theta.py --negative          # 3 s
          Z=experiments/referee_z18
          for w in phi2 phi1; do d $Z check_B_class_$w.txt -I check_B_class.py $w; done            # 5 s, 8 s
          for w in A B phi2 phi1; do d $Z hensel_recheck_$w.txt -I hensel_recheck.py $w 600; done  # 83, 69, 61, 62 s
          d $Z selmer_own.txt -I selmer_own.py                                                     # 79 s
          for a in "1 17_9" "0 17_9" "2 17_9" "0 202_9" "0 m13_199"; do hm $Z -I ctrl_B_orient.py $a; done   # 22, 22, 14, 21, 48 s
```
(about 10 minutes in all; the job ends with `git diff --exit-code`, which also catches theta4_E1.py's hint-cache
write.) Not for CI: bsd_class.py (floating point; a guide). ctrl_B_orient.py uses PARI's qfsolve as a finder at
run time and writes its hint file if a key is missing, so it is fragile across PARI versions, and its SUMMARY line carries the run time; hence `hm`. All my scripts were re-run after being made path-relative: outputs identical.

Files for experiments/referee_z18/ (all in /home/claude/conductor/z18/, written by me, path-relative):
z18_qp.py, check_B_class.py (+ check_B_class_phi2.txt, _phi1.txt), hensel_recheck.py (+ hensel_recheck_{A,B,phi2,phi1}.txt),
selmer_own.py (+ selmer_own.txt), images.py, ctrl_B_orient.py (+ ctrl_B_orient_*_T*.txt, ctrl_hints_*.json).

## Final

Written by an AI model (z18), not read by a person. Bottom line: the claim holds with gaps; it can carry "computed
(exact), conditional on Fisher 2017 as implemented; reviewed (z18): holds with gaps", tier C, beside (not instead of)
the L-value route. Both bundles reproduce exactly under PARI 2.17.4. A and B are the same code in the two
orientations of each isogeny, and they agree. One [fix] in B: in its orientation C4 is a torsor under E1 and the
repository's "[B] = T' since b is not a square" does not apply; repaired by a written norm argument from (I1) and
partly by a computed local test. Own checks: the six Selmer groups; every local term at Hensel-certified points;
terms outside S at 47 <= p < 600; a new vanishing control and cross-orientation checks. Not checked: Fisher's text
itself (fetch tool only), proofs of the written arguments, a rank-0 control with value 0.
Ended: see the timestamp below.
Sat Nov 28 05:56:06 UTC 2026
