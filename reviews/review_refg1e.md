> Integrator's note (I25, release 0.8.5; an AI model, not read by a person): the report of REFG1E, the separate hostile review of agent g1e's genus-1 classification G1E (`experiments/genus1_classification/G1E.md` and its scripts), copied unedited from the conductor's reports folder (`reports/refg1e.md`, Final of 19:36 UTC 2 December 2026; sha256 bd06fa9f691724c9…). Verdict: no FATAL, no MUST; the headline **holds with gaps** at tier D, given P1 (the regularity of the nine tensors, cited and not reviewed by REFG1E; since then re-derived and re-implemented by H1, `experiments/genus1_classification/h1/`); S1 (the field of definition in the visibility step) and S2 (the method's prior art) and the nits N1–N4 were applied by g1e to G1E.md the same evening (G1E.md §14). REFG1E reproduced route (a) end to end with its own code and its own combinations `C_j` (544 specialisations; 27184 = 27184) and certified five lines with its own code. REFG1E's programs (`rk.py`, `t1`–`t7`, `p5.py`; the conductor's folder `refg1e/`) are not in this repository. Paths in the report are those of the conductor's machine.

Written by an AI model (REFG1E), not read by a person.

# REFG1E report: hostile review of G1E

Started: Wed Dec  2 15:35:05 UTC 2026

## Log
- 15:35 Read brief_refg1e.md and BRIEF_COMMON20.md. Scratch /home/claude/conductor/refg1e (git init).
- 15:35 Read G1E.md at HEAD 4a5286b (dae7f54 + symbolic-check output only; G1E.md unchanged since dae7f54: yes).
- 15:43 Read CONTRACTED_LOCUS.md (G1Z-1..7), REF17 plan line, tensor file format (round 17 ts_new24_exact.py header: Q_k keys "i,j" = x^i y^j, A_k = W_k Q_k, N = sum A_k u^(24-k)). First pass over the logic of G1E.md sec. 3, 5, 6 done in my head; notes to follow. Writing own code rk.py (python-flint, own algorithms: per-b valuation for Newton polygons, flint bivariate resultant mod p).
- 15:45 rk.py written from prose. Decoding checks: total degree 78, y-degree 64, N(x,x,1)=0 for all 9. My minors on y=7x+3 with my reading of G1E's C_j (Random(20261202), randint(-9,9), 3 x 9 x 3 row-major) give the same M_j(3/7,11/13) as G1E's p6 log (prefix/suffix of 3 rationals of ~450 digits): convention confirmed. Minors 5 s.
- 15:45 t2.py 7 3 (G1E's C_j): my exact local data reproduce G1E's sec. 4.2 table exactly (all contents, all Newton chains at all 16 centres + infinity, bounds 2809^4 2539^4 2565 295 5 5 2922, sum 27184); 14 s.
- 15:52 Own code, G1E's C_j, line y=-2x+9 (the route-(a) reference/upper-bound slope c*=-2), p=67108763 via flint bivariate resultant (not G1E's evaluation/interpolation): deg R_01 = deg R_02 = 30164, affine gcd 24262, D_p = 27184, gcd multiplicities at the 13 special points = my exact lower bounds point by point, non-special rest of the gcd degree 0. VERDICT CERTIFIED. Confirms G1E's upper bound D_p(c*=-2) = 27184. y=7x+3 same (185 s).
- 15:54 Read G1E's code after my implementation (generic_cert.py; g1e_lib newton_e, shift_x, support_at, support_curve_inf; line_cert special_layout, general_position; run_pencil.slopes). No bug found: local coordinates are rescaled (eps = dd(x-s), tau = r u - q), which does not change supports; newton_e's hull stops at the first b=0 vertex, correct; in_region correct given non-None chains. My general-position predicate gives the identical list of 1977 good slopes (skipped 2,3,4,-4,5,6,-6,8).
- 15:55 Prior-art pass (web search, 3 queries; G1E's own sec. 11 not yet compared). Found: BTVA, ANT 16:6 (2022), arXiv:1912.08908 (magic-squares surface algebraically quasi-hyperbolic; no list); Auel-Singer arXiv:2609.09351 (16 genus-1, 32 genus-5, 16 genus-17 curves over the cell lines: consistent with P5); Vojta (2000, Buchi surfaces), Garcia-Fritz (thesis 2015; TAMS 2018; "Quadratic sequences of powers and Mohanty's conjecture", arXiv:1610.05340: "unconditionally finding all curves of genus 0 or 1 on certain surfaces of general type") and Garcia-Fritz-Urzua arXiv:1804.07671 ("explicit method to find low genus curves", Vojta's method via the differential equations that symmetric differentials impose on genus <= 1 curves, extended to singular surfaces incl. the surface of cuboids). The method family (symmetric differentials -> algebraic differential condition on genus <= 1 curves -> classification) is prior art; G1E sec. 11 does not cite Vojta / Garcia-Fritz / Garcia-Fritz-Urzua. Not found in the sources searched: a classification of genus-1 curves on this surface; a Newton-polygon-lower-bound + mod-p-gcd certificate for a rank locus over a generic line.
- 15:58 MANIFEST sha256 of G1E's scripts/outputs and of gen_spec match the files. t5.py (own reading of G1E's 544 gen_spec files, no G1E code): every file's line is y=c(x-2)+5, every slope in general position (my predicate), per point all data identical to c=-2, counts 240/473/544/311 > 234/467/538/305: ALL OK. Lemma D re-derived: entries have c-degree <= y-degree of A_k = 64 (not only 78), so the bounds 234/467/538/305 are valid with margin (sharper: 192/425/496/263).
- 15:59 P5: p5.py (own Kummer/Riemann-Hurwitz count, exact points, F_2 ranks) gives for the 13 special lines exactly G1E's special_lines.txt: corner cells b6 r5 4x genus 17; edge cells b5 r4 8x genus 5; centre b4 r3 16x genus 1; alpha=0, beta=0 b3 r2 64x genus 0; alpha=+-beta b5 r4 16x genus 5. Controls: general line (1,2,7): b9 r8 1 component genus 321; through one double point: 129. Agrees with the paper's prop:table (which has no rows for alpha=+-beta), round 17 G1Z-6 and Auel-Singer's counts (16 g1, 32 g5, 16 g17). Nit: special_lines.txt labels E+2alpha+5beta 'a general line'; it passes through a double point (G1E.md sec. 7 says so correctly).

## Step 1: logic, as a referee (written by 16:00 UTC, before reading reports/g1e.md)

Restatements (every hypothesis), with my verdicts. Notation as G1E.md sec. 1.

- **Theorem G1E.** Over an algebraically closed field k of characteristic 0 (G1E.md does not name the field; see
  finding S1), let C be an irreducible curve of geometric genus g <= 1 on V~. Then pi(C) is a point or one of the 13
  special lines; hence g = 1 => C is one of the 16 curves over E = 0, g = 0 => exceptional or one of the 128 conics.
  Rests on P1 (cited), P2, Lemma GL (+ R, E, S, D), G1E-V, P5. Verdict: **holds with gaps** (S1, S2; P1 cited).
- **P1.** pp_1..pp_9 of new24_exact.json (sha256 5f7b4a7c...; identical in all 18 copies under /home/claude/conductor;
  the file G1C's check_more.py and round 17's ts_new24_exact.py read) are regular symmetric 24-differentials on V~.
  Cited, not re-checked by G1E or by me. G1C's check_more.txt: every pp_* item True, negative control fails. The
  check is complete in codimension 1 (poles can only lie over the nine cell lines, the line at infinity and the
  exceptional curves; V is smooth over the double points, Hartogs). Verdict: cited (tier D), not reviewed here.
- **P2 = G1Z-1.** Hypotheses: eta_i regular on V~; char 0; C irreducible, geometric genus <= 1, Gamma = pi(C) a
  curve other than the nine cell lines and beta = 0. Conclusion: the tangent lift Gamma^ (closure in A^2 x P^1 of
  (P, T_P Gamma), u = inf read through the degree-71 form) lies in Z = {all 3x3 minors of (N; a; b) vanish}, and
  Gamma^ -> Gamma is onto. Re-derived: nu^* eta_i in H^0(omega^24) = k theta^24 (g = 1) or 0 (g = 0); on the open
  set U (unramified, off D = 0, x' != 0) N_i(x(t), y(t), u(t)) = c_i lambda(t) with ONE lambda = D^12 (theta/dt)^24
  / x'^24; differentiate: x' a + u' b = c lambda' = (lambda'/lambda) N (c != 0) or N = 0 (c = 0); so rank <= 2;
  closure. For x constant, det(N, a, b) = -u^71 det(N~, N~_y + w N~_x, N~_w) (I re-derived N = u^24 N~,
  a = u^25 a~, b = 24 u^23 N~ - u^22 N~_w), so the degree-71 homogenisation is the right closed set at u = inf, and
  the u^72 coefficient vanishes identically (rows N and b proportional at top degree). Verdict: **holds.**
- **Lemma R.** k char 0, A = k[e]_(e), F, G in A[u] of formal degree n, Res_n(F, G) != 0, e does not divide F.
  Then ord_e Res_n = sum over P in P^1(kbar) over e = 0 of l(O_P/(F, G)); and the content formula. Proof checked
  (PGL_2 move so that f_n is a unit; Res = f_n^n N_{B/A}(G); ord det = length of cokernel; base change to kbar
  splits a degree-r point into r points of equal length, char 0). Used with F = Mhat_0, G = Mhat_j at x = s and at
  xi = 0 (homogenised to x-degree 233, consistent with R^h of degree 33086). Verdict: **holds.**
- **Lemma E.** O = k[e,t] localised at (e,t), F, G in O, l(O/(F,G)) < inf, J monomial, m-primary, F, G in J. Then
  l(O/(F,G)) >= 2 covol(Gamma_+(J)). Checked: parameter ideal in a CM ring, l = e (G1E cites Matsumura sec. 17
  "from memory": finding N2); e((F,G)) >= e(J) by inclusion; O/J^n = k[e,t]/J^n has the monomials outside J^n as a
  basis (J^n is m-primary and monomial, so localisation changes nothing), and these include all lattice points
  outside n Gamma_+; so e(J) >= 2 covol. "F in J" needs every monomial of F (in the local coordinates) in J, which is
  what "support in the region" gives. Verdict: **holds** (reference to be fixed).
- **Lemma S.** D a UFD, F_1, F_2 in D[x, z] binary forms, G their gcd over Frac(D) made primitive, phi: D -> F_p with
  phi(F_1) != 0. Then deg G <= deg gcd(phi F_1, phi F_2). Checked: Gauss's lemma, phi(G) a non-zero FORM of degree
  deg G dividing both. No leading coefficient needs to be a unit: the homogeneous form carries the degree drop at
  infinity. What must hold: phi(R_0j^h) is computed as the formal-degree (71 in u, 33086 in x) resultant of the
  specialised minors (true for G1E's evaluation code with _res_formal, and for my flint bivariate resultant because
  all three minors keep u-degree 71 modulo p at c* = -2, which my code checks). Verdict: **holds.**
- **Lemma D.** For the pencil L_c: y = c(x-2) + 5: each local Taylor coefficient of M_j at (s(c), centre(c)),
  multiplied by Q(c)^233 S(c)^71 (Q, S the denominators of s and of a c-dependent centre), is in Z[c] of degree
  <= 234 (x = k), 467 (y = k, x+y = k, alpha = 0), 538 (alpha = +-beta), 305 (infinity, with xi^233 and u = c +
  (5-2c) xi + t). Re-derived: entries of N, a, b on L_c have c-degree <= (y-degree of the A_k) = 64 <= 78, so the
  minors have c-degree <= 192 <= 234 (G1E's symbolic check finds 189 for M_0); x = s(c) adds <= 233 (P^(a-m)
  Q^(233-a+m), P, Q linear); a centre of degree 1 adds <= 71; at infinity the substitution adds <= 71. The
  specialisation c -> c* (Q(c*)S(c*) != 0) commutes with the expansion up to that non-zero factor and rescalings
  of e, t. A polynomial of degree <= d vanishing at d+1 distinct values is 0. What is needed is NOT "identical data"
  but: every coefficient OUTSIDE the reference region vanishes at each c* (support inside the region); identity
  is a stronger observed fact. The content: >= cont_j generically (region), = cont_j because the e^cont_j
  coefficient is non-zero at c* = -2. Verdict: **holds.**
- **Lemma GL.** Over K = Q(c): gcd(R_01^h, R_02^h) = const prod_s (x - s(c) z)^mu_s z^mu_inf, sum mu = 27184.
  Chain: (i) Lemma S at c* = -2, p = 67108763: deg G <= 27184 and R_0j != 0; (ii) Lemma D + spec data: generic
  contents and supports in the reference regions at all 13 points and all centres (centres pairwise distinct as
  elements of K: at alpha = beta, 1 = (5c-6)/(c-2) only for c = 1; at alpha = -beta, 1 = (c+4)/(8-3c) only for
  c = 1); Lemma R (F = Mhat_0, e-free by the exact content) + Lemma E: ord >= the table; (iii) sum = 27184 = upper
  bound, so G has no other factor. The special points s(c) are 12 distinct elements of K plus z = 0. Verdict:
  **holds**, given the computations (re-done below).
- **G1E-V.** Gamma irreducible, not special, Gamma^ in Z => contradiction. Over Kbar: L_c meets Gamma (Bezout); a
  point P of L_c on Gamma and on a special line l lies in Gamma n l (finite), so the slope of OP would be algebraic
  over the field of definition of Gamma. G1E says "coordinates in Qbar", i.e. assumes Gamma defined over Qbar
  (finding S1). With that: P non-special and affine; (P, u_P) in Gamma^ in Z (surjectivity survives base change);
  M_j(x(P), u_P) = 0 (Cauchy-Binet; u_P = inf in the form); x(P) a common root of R_01, R_02, a root of G; Lemma GL
  => x(P) = s(c) => P special (L_c is not vertical, x determines the point). Verdict: **holds with gap S1** (one
  sentence to fix; mathematically harmless).
- **P5.** Components over the 13 special lines and their genera (lem:genera). Verdict: **holds** (my own count,
  p5.py, agrees line by line).
- **Why the special points are exactly the 13 traces:** by definition the certificate only needs "contained in";
  every one of the 13 has positive multiplicity in the gcd (mod p and in the lower bounds), explained by G1Z-2
  (Z contains the fibres over the cell lines), the base locus over alpha = 0 (+ K_sigma), K_tau, K_tau' and the
  lifts of alpha = +-beta, and K_nu at infinity. The explanation is not needed for the proof.
- **Lines through special configurations.** Not used: the specialisations are general-position slopes (my predicate
  reproduces the 1977-slope list exactly; skipped 2, 3, 4, -4, 5, 6, -6, 8), and the generic L_c is in general
  position. c = 2 (S(c) = 0 at alpha = beta) is excluded (L_2 passes through (1, 3) on x = 1 and alpha = beta).

Gaps ranked (logic only): no FATAL, no MUST. SHOULD: S1 (field of definition in sec. 5.4 / theorem statement),
S2 (prior art: Vojta / Garcia-Fritz / Garcia-Fritz-Urzua not cited for the method). Nits: N1 (Lemma D could state
the sharper and simpler bound via the y-degree 64), N2 (Lemma E "from memory" citation), N3 (special_lines.txt label).
- 16:00 Line y=4099x-7 with MY C_j (Random(31415926), entries in [-20,20]) and p = 2^61-1: identical contents/chains at all 13 points, sum 27184, D_p 27184, gcd multiplicities = bounds point by point, VERDICT CERTIFIED (418 s). Rational line y=-13/5 x+7/3 (my C_j): lower bounds identical (sum 27184); its mod-p step crashed on a file name ('/'), re-running with y=2x+5/3.
- 16:04 t6.py exact ranks of (N; a; b) (own code, exact over Q): random points 3 (x4); over the centre line x+y=0 with random u: 1 (x4) (the fibre over the line carrying the 16 genus-1 curves is in Z: positive control); alpha=0 lift N = 0; K_sigma 1; K_tau 1 (0 once, x presumably on a cell line); alpha=beta lift 2; tangent lift of the non-special conic y = x^2+x-3: 3 (negative control); corner cell x=0: 0; edge cell x=1: 1. Consistent with round 17 G1Z-3/G1Z-5.
- 16:09 Rational line y = -13/5 x + 7/3, my C_j, p = 2^62-57: CERTIFIED, identical table (482 s).
- 16:12 Line y = 2x + 5/3 (my C_j, p = 67108763): CERTIFIED, identical table. In all, my code certifies 5 lines (two with G1E's C_j: y=7x+3, y=-2x+9; three with my own C_j and other primes: y=4099x-7, y=-13/5x+7/3, y=2x+5/3), every one with the 13 bounds (2809^4, 2539^4, 2565, 295, 5, 5; 2922), D_p = 27184, gcd multiplicity = bound at every point, no non-special factor. Spec comparison (t3.py, 29 slopes) started 16:11; first two (c=-2, -3) identical to G1E's files at all 13 points.
- 16:25 Spec comparison done (t3.py, my code, G1E's C_j; out/spec_cmp.jsonl): 30 slopes (-2, -3, -5, 7, +-125, +-161, +-242, +-276, +-277, -236, 197, -146, -180, -28, -207, 156; beyond G1E's run: 278, 994, -993, 4097, -65537, 1000003, 7/3, -11/4, 1/2), all 13 points: contents and Newton chains of all three minors at every centre identical to the c=-2 reference at every slope (0 differences), and identical to G1E's gen_spec files at all 185 (slope, point) pairs those files hold (0 mismatches). 15-49 s per slope.
- 16:25 Read reports/g1e.md (after my step-1 verdicts and the computational comparisons). Their self-review (01:32 entry) found no gap; their visibility step uses the same 'c transcendental over Qbar' reading as G1E.md 5.4 (my S1). Every number they report that I recomputed agrees (lines y=7x+3, c=-2 upper bound, local data at 30 slopes, P5).
- 16:33 Attacks (t4.py, my code, line y = 7x+3, G1E's C_j, p = 67108763):
  * PLANT (my construction: N_i' = c_i pp_1 + g^2 pp_i + g h pp_(i+1) + h^2 pp_(i+2), g = y - x^2 - x + 3,
    h = u - 2x - 1; rank 1 on the lift of the non-special conic): VERDICT NOT CERTIFIED (D_p 27767 > sum of lower
    bounds 27697); the non-special part of the mod-p gcd is exactly (x^2 - 6x - 6)^9, i.e. the two conjugate points
    3 +- sqrt(15) of L on the conic, multiplicity 9 each; no lower bound exceeds its mod-p order. The certificate
    detects a planted component, also when its points on L are irrational. (271 s)
  * PERTURB (pp_5, Q_7 coefficient of x^3 y^5 + 1; G1E perturbed pp_2): NOT CERTIFIED (22956 < 23242); no
    non-special factor; deficits at x+y=0 (1118 < 1164) and x+y=+-2 (1509 < 1629); no lower bound exceeds its
    mod-p order. (Compare G1E's own perturbation: 22957 < 23244.)
- 16:37 General position attack: y = 7x - 7 passes through the double point (1, 0) (x = 1 and y = 0
  only). My predicate refuses it (as G1E's would: two special points coincide). Forced through my code: the two
  coinciding points are each charged the content term (71 x 72 = 5112), sum of lower bounds 32338 > D_p 27226:
  the impossible inequality that a misuse must produce (G1E's code merges such points instead and reports FAIL).
  Merging by hand (5112 + 265 at u = inf + 13 at u = 0 = 5390) equals the mod-p order 5390 at x = 1 and would
  close (27226). So general position is needed only for the bookkeeping, and its violation is detected.
  Parallel lines (slope 0, +-1): refused by both predicates (my special_points raises ZeroDivisionError, caught).
- 16:39 Independent replication of route (a) with MY C_j (Random(31415926), [-20,20]): upper bound at
  c* = -2, p = 67108763: D_p = 27184 (gcd multiplicities = bounds, no non-special factor). Lower-bound side:
  t7.py spec 544 started 16:38 (background, nice 5, ulimit -v 4 GB; restartable: one JSON per slope in
  out/myspec/; resume with ./run_attacks.sh lines 'my C_j spec run' or directly
  'flintenv/bin/python3 t7.py spec 544; ... t7.py check 544'). ETA ~2 h.

## Findings, ranked (with exact replacement text for G1E.md; G1E.md is frozen, so these go to the integrator)

No FATAL. No MUST.

**S1 (SHOULD) Field of definition in the visibility step (sec. 5.4, sec. 0, sec. 0.1 item 8).** The argument "the
points of Gamma on a special line have coordinates in Qbar, but c is transcendental" covers only curves defined over
Qbar; the theorem names no field. Harmless (Lemma GL over Q(c) holds over k(c) for every field k containing Q, since
the gcd does not change under field extension), but the text must say it.
- sec. 0, Theorem G1E, first sentence, replace "Let `C` be an irreducible curve of geometric genus `g <= 1` on the
  minimal resolution `V~` of the surface `V` of 3x3 magic squares of squares." by: "Let `k` be an algebraically
  closed field of characteristic 0 (for example `C` or `Qbar`) and `C` an irreducible curve of geometric genus
  `g <= 1` on the minimal resolution `V~` (over `k`) of the surface `V` of 3x3 magic squares of squares."
- sec. 0.1 item 8, replace "(the slope `c` is transcendental and `O` is not special)" by "(the slope `c` is
  transcendental over a field of definition of `Gamma`, and `O` is not special)".
- sec. 5.4, replace the first three sentences ("Let `Gamma` be ... -- but `c` is transcendental.") by: "Let `k` be an
  algebraically closed field of characteristic 0 and `Gamma` an irreducible plane curve over `k`, not a special line,
  whose tangent lift `Gamma^` lies in `Z`. Lemma GL also holds over `k(c)`: the gcd over `Q(c)` of two polynomials
  with coefficients in `Q(c)` is their gcd over `k(c)` (Euclid's algorithm stays in `Q(c)`), and the special points
  `s(c)` are the same. Over `Kbar = k(c)bar`, `L_c` meets `Gamma` (Bezout). A point `P in L_c ∩ Gamma` is not
  special: if `P = O`, O is on no special line; if `P != O` lay on a special line `l`, then `P in Gamma ∩ l`, a
  finite set of points with coordinates in `k` (`Gamma != l`), and the slope `c` of the line `OP` would be in `k`
  (or infinite) -- but `c` is transcendental over `k`."

**S2 (SHOULD) Prior art of the method (sec. 11).** Insert after the first sentence of sec. 11: "REFG1E's search
(2 Dec 2026) adds the ancestry of the method: symmetric differentials impose an algebraic differential condition on
every curve of geometric genus <= 1, and solving it lists such curves -- Bogomolov (1977), Vojta (2000, surfaces of
Buchi's problem), Garcia-Fritz (thesis, Queen's 2015; Trans. AMS 370 (2018); arXiv:1610.05340, all curves of genus 0
or 1 on certain surfaces of general type) and Garcia-Fritz-Urzua (arXiv:1804.07671, an explicit method extended to
singular surfaces such as the surface of cuboids). G1Z-1 is a criterion of this kind, with nine tensors at once."
Keep the "Not found in the sources searched" sentence (REFG1E's search did not find these two items either).

**N1 (nit) Lemma D, sec. 5.2, first paragraph:** after "with `c`-degree <= 78," insert "(in fact <= 64, the
`y`-degree of the `A_k`, so the minors have `c`-degree <= 192; the larger bounds below are used and are valid a
fortiori)".

**N2 (nit) Lemma E, sec. 3:** replace "(Serre; e.g. Matsumura, *Commutative ring theory*, sec. 17, from memory)" by
"(Serre: for a system of parameters of a Cohen-Macaulay local ring, length = multiplicity; Matsumura, *Commutative
ring theory*, secs. 14 and 17 -- exact theorem numbers to be checked by a person)".

**N3 (nit) special_lines.txt / special_lines.py:** the control "a general line E + 2 alpha + 5 beta = 0" passes
through a double point (b = 8, r = 7, genus 129, as sec. 7 says). Relabel it "a line through one double point" and
add a general line, e.g. E + 2 alpha + 7 beta = 0: b = 9, r = 8, one component, genus 321 (REFG1E p5.py).

**N4 (nit) sec. 0 table, row G1E-12:** replace "a second proof of M3-12's classification, by a different route" by
"a second proof of M3-12's classification by a different route for the reduction to the 13 special lines (it still
uses the paper's Lemma `lem:genera` and the identification of the 128 genus-0 components as conics)".

(An N5 drafted here was withdrawn at 16:52: G1E.md sec. 5.2 already states Lemma D with containment in the region, which is exactly what is needed; "identical" appears only in the results.)
- 16:52 RESUMED after a session stop (machine not rebooted, uptime 3:42; t7 spec run alive, 47 slopes done). Findings section written above (S1, S2, N1-N4).

## Final (PROVISIONAL, 16:55 UTC; replaced below when the my-C_j replication finishes)

Verdict on the headline: **holds with gaps** (tier D): S1 (visibility step written for curves over Qbar only;
one-paragraph fix), S2 (method prior art not cited); conditional on P1 (regularity of pp_1..pp_9, cited, not
reviewed here). No FATAL, no MUST. Every computation I redid with my own code agrees with G1E: 5 lines certified
(2 with G1E's C_j incl. the c* = -2 upper bound D_p = 27184; 3 with my C_j, other primes, one rational line), 30
specialisations (incl. 9 beyond G1E's range) identical to G1E's files at 185 (slope, point) pairs, P5 recounted,
planted conic detected, perturbation and forced non-general line fail. Pending: the full route-(a) replication with
my C_j (t7.py, ~544 slopes).
- 17:22 My-C_j replication: 134 slopes done, partial t7 check: no slope outside the c=-2 reference regions, contents equal, generic bounds sum 27184 (counts not yet enough). Kill test of t7.check: a copy with one hull vertex moved below the reference chain (x=1, minor 1: (32,1) -> (31,1)) is flagged 'outside region'.
- 18:31 My-C_j replication at slope index 327 (no error so far).
- 19:36 My-C_j route (a) replication COMPLETE (t7.py; 544 slopes, 16:38-19:35, out/myspec/, sha256 of
  the concatenated JSONs ad2f6d3d...): at every special point every specialisation's contents and Newton chains lie
  in the c = -2 reference region (0 flags), counts 241/474/544/312 > 234/467/538/305, generic lower bounds sum
  27184 = D_p(c* = -2, p = 67108763, my C_j). So Lemma GL is reproduced end to end by an independent program with
  independent C_j (a different set of minor combinations), not only re-checked on G1E's data.

## Final (replaces the provisional one above)

Started Wed Dec  2 15:35:05 UTC 2026; finished Wed Dec  2 19:36:57 UTC 2026.

**Bottom line.** G1E's headline -- every curve of geometric genus <= 1 on V~ maps to a point or one of the 13
special lines, so the 16 curves over E = 0 are the only genus-1 curves (and 256 + 128 the only rational ones), with
no degree bound -- **holds with gaps** at tier D: S1 (the visibility step 5.4 is written for curves over Qbar; a
one-paragraph fix over any algebraically closed k of char 0, text above) and S2 (the method's prior art, Vojta /
Garcia-Fritz / Garcia-Fritz-Urzua, not cited). It rests on P1 (regularity of pp_1..pp_9), cited and not reviewed
here. No FATAL, no MUST.

**Verdicts per claim.** P2 = G1Z-1: holds. Lemma R: holds. Lemma E: holds (citation N2). Lemma S: holds (no
leading coefficient condition needed with forms; formal degrees kept, checked). Lemma D: holds (bounds valid with
margin; y-degree 64 gives 192/425/496/263). Lemma GL: holds (recomputed twice, see below). G1E-LC: holds on every
line I ran. G1E-V: holds with gap S1. P5: holds (own count). Theorem G1E: holds with gaps S1, S2; P1 cited.

**Independent computations (own code rk.py, python-flint; algorithms differ from G1E's: per-power-of-t valuation
by exact division, Horner shifts, flint bivariate resultant).** (1) 5 lines certified with identical 13-point
tables (2809^4, 2539^4, 2565, 295, 5, 5; 2922), D_p = 27184, gcd orders = bounds point by point: y = 7x+3 and the
route-(a) reference y = -2x+9 with G1E's C_j (reproducing the theorem's upper bound), y = 4099x-7, y = -13/5x+7/3,
y = 2x+5/3 with my C_j and primes 2^61-1, 2^62-57, 67108763. (2) 30 specialisations with G1E's C_j (incl. c up to
1000003, -65537 and rational c) identical to the reference and to G1E's gen_spec files (185 pairs, 0 mismatches).
(3) Route (a) end to end with my C_j: 544 specialisations + D_p at c* = -2: 27184 = 27184. (4) G1E's 544 files
re-read by my script: all identical, counts sufficient. (5) P5 recount: identical to special_lines.txt.

**Attacks.** Planted conic (my construction from the real tensors): NOT CERTIFIED, non-special gcd part exactly
(x^2-6x-6)^9 (irrational points). Perturbed pp_5: NOT CERTIFIED. Line through the double point (1,0), forced: lower
bounds exceed D_p (bookkeeping violation detected); predicate refuses it and reproduces G1E's 1977-slope list.
Positive control: rank 1 on the whole fibre over the centre line; the centre point carries 2565 on every line.
No lower bound ever exceeded its mod-p order (kill test of the bound code on 3 non-genuine inputs).

**Statements safe at tier D.** "Given the regularity of the nine tensors pp_1..pp_9 (cited, tier D), every curve of
geometric genus <= 1 on V~ over an algebraically closed field of characteristic 0 maps to a point or to one of the
13 special lines; hence the 16 curves over the centre line are the only curves of genus 1, and the 256 exceptional
curves and 128 conics the only rational curves. The proof uses no degree bound; its computations (exact over Q, plus
one gcd modulo a prime used only as an upper bound) were reproduced by an independent program. Written and reviewed
by AI models only; no person has read it." Not safe: "proved" without tier and P1; "first"/"new method" (prior art
S2); anything claiming a person checked it.

**What a person must read** (about 6 pages): G1E.md sec. 3 (Lemmas R, E, S), 5.1-5.2 (Lemma GL, Lemma D), 5.4 with
the S1 text, 6 (G1Z-1); the paper's Lemma lem:genera (P5); the regularity criterion behind P1 (G1X-1 / G1C sec.
10.2) and that the charts cover V~; and one of the three exact-support implementations (G1E's shift_x/support_at/
support_curve_inf/newton_e, p6_sage.py, or my rk.py local_orders_affine/local_orders_inf/lower_hull/two_covol, ~120
lines).

**Not done.** P1 not re-checked; no person read anything; no Lean; my prior-art pass was 3 web searches (no
library access, Bremner and Clark not searched); I did not re-run G1E's own scripts or its symbolic check (I
replaced them by my own code); Lemma E's reference not looked up.

Files: /home/claude/conductor/refg1e/ (rk.py library; t1 match of minors, t2 line certificate, t3 specialisation
comparison, t4 attacks, t5 check of G1E's data, t6 rank controls, t7 route-(a) replication, p5.py; outputs in out/:
run_lines*.log, spec_cmp.jsonl, run_attacks.log, myspec/). Report: this file.
