> Integrator's note (DOCS, integration INT095, 24 December 2026 (UTC); written with Claude, an AI model): the report of REVQ, the separate hostile AI review (not peer review) of `experiments/exceptional_locus/surface_w/twists_sign/` as packaged at commit `e31df18` (24 December 2026, 21:10 to about 21:30 UTC). Copied from the conductor's reports folder (`reports/REVQ.md`, sha256 `d506a546a5c4fd2b…`) with only one machine path (of the read-only clone of Long's notes) written `<workspace>/`. Verdict: holds with gaps on every section, no FATAL; 4 MUST, 12 SHOULD, 14 NIT. **Applied** (by DOCS, in `twists_sign/SIGN_LAW.md` and its `README.md`, marked [REVQ] where a sentence is added, and in the shared files where they repeated the old wording): every MUST, SHOULD and NIT as written, with these decisions of the conductor: MUST 1 with the conductor's text for the remark on repeated entries (re-derived by hand by the integrator); MUST 3 not as "the case analyses are not in this repository" but by filing them: the conductor copied proof_g and proof_g2 byte for byte to `history/wall_2026-12-24/`, and the note now points there; MUST 4 carried into every shared file ("one proof of Theorem R, shared, and two proofs of the rest"); SHOULD 9 and 10 checked by DOCS against Long's note (commit 1699c2ee) and against the edge-ratio paper's Theorems 6.2, 6.3 (`papers/edge-ratios/`): they match the sources; NIT 11 by dropping "word for word" ("merged" kept); NIT 14 by a print change only in `check_sign.py` (the class of `π` printed as the representative of §4.4), with `check_sign.txt` regenerated (`ALL CHECKS PASS`; the four planted faults still exit 1 with `REFUSED`). Not applied: none. The reviewer's programs are in `reviews/checks/revq/` (unedited except one line of five programs: the absolute path in `sys.path.insert` replaced by the script's own directory); they need sympy, one cypari2, and no CI job runs them. Its verdicts are an AI reviewer's, not a person's.

Written with Claude (an AI model)

# REVQ: hostile review of experiments/exceptional_locus/surface_w/twists_sign/ (INT095)

Start: 2026-12-24 21:10:25 UTC. Hard stop: 22:25 UTC.

## Task 1: the reduction (section 1). Verdict: HOLDS WITH GAPS (all gaps are wording; no counterexample)

Programs: `work/REVQ/t1.py` (sympy, symbolic), `work/REVQ/t1b.py` (exact integers). Run about 21:13 UTC, under 5 s each.

- Lemma 1.1, symbolically (sympy, generic s1,s2,t1,t2): for both eps the array has all eight line sums 3e^2 identically;
  corners (a^2, i^2, c^2, g^2) = (N Z1, N Z2, N Z4, N Z3) for eps = 1 and (N Z3, N Z4, N Z2, N Z1) for eps = 0, exactly as
  the note says; (b + d)n - (h + f)m = 0 identically. HOLDS.
- Lean statements read (`MagicSquareOfSquares/G1Centre.lean:653`, `G1Norm.lean:201`). `IsMSS.primitive_factorization`
  assumes `Primitive`, coprime (m,n), (m',n'), `(b+d)n = (h+f)m`, `(b+d)n' = (f-h)m'`, `h+f != 0`, `f-h != 0` (no `b != d`;
  the note lists `b != d` too, harmless) and gives b = s(mm'+nn'), d = s(mm'-nn'), f = s(nm'+mn'), h = s(nm'-mn'),
  (m^2+n^2)(m'^2+n'^2) = 2e^2. `IsMSS.edge_norm` gives: m^2+n^2 a square mod 7, 17, 31, 47 and every prime = 5 (mod 8) to
  even exponent. That is enough for "every prime of c is 1 mod 8" only together with the elementary fact that odd primes
  of a sum of two coprime squares are 1 mod 4; the note says "(Lean IsMSS.edge_norm, in part)" without saying what the
  other part is (NIT 1).
- c invariance: by hand from the Lean parametrisation, (b-d):(f-h) = n:m, (b+d):(f-h) = m':n', (b-d):(h+f) = n':m',
  (b+f):(d+h) = (m'+n'):(m'-n') (norm 2(m'^2+n'^2)); all have the same odd squarefree part, since (m^2+n^2)(m'^2+n'^2) = 2e^2.
  Exact test: 291 non-degenerate Lemma-1.1 arrays, all 8 orientations and all 16 sign choices of the edge roots with the
  Lean hypotheses: one value of c on 291 of 291 (2 more arrays had s1 = -s2, no admissible choice).
- 1 + i, g | k, conjugates: checked by hand. Norm injectivity on K*/Q*K*^2 is true (a primitive Gaussian integer with square
  norm is a unit times a square, and i, -1 lie in Q*K*^2); pi-bar = pi * pi-bar^2 / k, and the swap of one pi_p to its
  conjugate multiplies by pi-bar_p^2/p. The sentence "the choice of pi_p or pi-bar_p per prime is absorbed in sigma up to Q*"
  is right but should say "in tau and sigma" (the class of T changes too) (NIT 2).
- **Counterexample hunt on repeated entries.** Writing the general 3x3 magic square as E+a, E-a-b, E+b / E-a+b, E, E+a-b /
  E-b, E+a+b, E-a, every coincidence of two entries is one of a = 0, b = 0, a = +-b, a = +-2b, b = +-2a. The last four put
  five or seven terms of an arithmetic progression among the nine squares, impossible by the four-squares theorem (Fermat,
  Euler; over Q as over Z). So a magic square of nine rational squares with a repeated entry is (up to symmetry) the
  3-term-AP square y^2 x^2 z^2 / z^2 y^2 x^2 / x^2 z^2 y^2 with x^2 + z^2 = 2y^2, and for it every admissible choice gives
  c = 1 (tested on four APs, all orientations and signs: {1} each). **Consequence: no counterexample can exist with c > 1,
  and the note's caveat is weaker than the truth**: a rational point of W_k, k > 1, gives a magic square of nine rational
  squares with nonzero corners and NO repeated entry (an edge entry could still be 0: b = mm'+nn' = 0 is not excluded by
  anything in the note). This is MY argument (tier D at best, one quoted theorem), offered as SHOULD 1, not as a fix the note
  must adopt; at minimum the note's "possibly with repeated entries" should be replaced by an accurate caveat.
- Gap: "magic square of squares" is never defined in the note (distinct entries? positive? nonzero?). Theorem 2.3 (b) quantifies
  over "every 3x3 magic square of squares"; Lemma 1.1's converse needs b != d, h+f != 0, f != h in SOME orientation and sign
  choice, which holds for distinct entries but the note does not say so (MUST 1).

## Task 2: Theorem R (sections 3.1 to 3.3), by hand (written 21:15 UTC)

Re-derived on paper (summarised):
- **Lemma 3.1.** chi_q(x) = 1 for rational x prime to q: inert, x^((q^2-1)/4) = (x^(q-1))^((q+1)/4) = 1; split, the two
  symbols are the residue x^((q-1)/4) read through the two embeddings i -> +-iota, hence conjugate, product 1 (the note's
  "for rational x prime to q, chi_q(x) = 1" is right but this step deserves its one line, NIT 3). chi_q(i) = (2/q) and
  chi_q(tau)^2 = (N(tau)/q) in both types: hold. q | s1 forces q not dividing k (else q | s2) and q not dividing N(tau):
  holds. The reciprocity step needs [-1/q]_4 = 1 for inert q ((q^2-1)/4 even) and the sign exponent ((p-1)/4)((Nq-1)/4)
  even since 8 | p - 1: holds.
- **(a) at 2.** rho - 1 = -2 s2 (s2 + i s1)/N(T); with 4 | s2, rho = 1 - 2 i s2/s1 mod 32, rho^2 = 1 mod 16; one t_j odd and
  the other 0 mod 4 follows from t1^2 + t2^2 in k Q_2*^2 with k = 1 mod 8 (both odd gives 2 mod 4); units = 1 mod lambda^5 are
  squares in Z_2[i] (Hensel with v_lambda(2) = 2); Q_2* cap K_2*^2 = +-Q_2*^2 (2 = -i(1+i)^2 is not a square since i is not).
  HOLDS. Gap: "primitive" (t1, t2) for a LOCAL sigma means scaled to min valuation 0; the note says "(t1, t2) is primitive"
  without saying it is a normalisation (NIT 4).
- **(b, c).** Holds as written (l splits because s1, s2 coprime; exactly one of T+-, T- divisible by l; both branches
  t1 unit / l | t1 covered; -1 in Q_l*^2). The note calls it "(b, c) At every odd l | s1^2 + s2^2 (every p | k and every
  l | N)": with g | k, N(tau) = gN, s1^2 + s2^2 = kN^2 the set is primes of k and of N, right.
- **(d).** Holds, but the step "(k/q) = 1" is used without its one-line reason (q | s1 gives s2^2 = kN^2 mod q with q not
  dividing s2) (NIT 5). Note the lemma uses only that k N(S) is a local square, which is the fibre's defining condition
  t1^2 + t2^2 in kQ_v*^2, as the note says.
- **(e).** Holds. Slip: "if q | Z3+ then Z4+ = 2 t1 T+" is right (Z4+ = 2t1T+ - Z3+); its unit-ness needs t1 a unit, which
  follows because q | t1 and q | Z3+ would give q | t2 T-, T- a unit: unstated (NIT 6).
- **Theorem R assembly.** f squarefree in +-Q_2*^2 gives f odd; q | f with q | s1^2+s2^2 contradicts (b, c); with q not
  dividing s1 s2 (s1^2+s2^2) contradicts (e); (f/k)_4 = [f/pi]_4 uses [-1/pi_p]_4 = 1 (f may be negative); the Jacobi step
  (g/|f|) = (|f|/g) = (f/g) uses g, N > 0, = 1 mod 4 with all primes 1 mod 4: all available. HOLDS.
- **Well-definedness.** Every statement of Theorem R is about the squarefree representative f (sign free since (-1/p)_4 = 1);
  lemma (a) gives the squarefree f is odd, so "(f/k)_4" is defined. Law R_k ("every rational point has (2e/k)_4 = ...")
  is well defined for the same reason. C4_d is stated for squarefree d. I found no statement that silently uses a
  non-squarefree representative. OK.

### Task 2, the sampler (`work/REVQ/t2.py`, `t2b.py`, `t2ctl.py`; run 21:15 UTC, 3.2 s each)
Own code (sympy only for factoring): squareness in Q_v exact; classes in K_v*/K_v*^2 at 2 by (1+i)-valuation and the unit
mod lambda^5 = 4(1+i) modulo the squares of units; at inert q by valuation and the norm of the unit; at split l on both
components with a Hensel-lifted sqrt(-1) to precision v_l(N x) + 2. Controls: class invariant under multiplication by a
square on 17,994 tests, 0 mismatches; 16, 4, 16 classes seen at 2, 3, 13 (the orders of K_v*/K_v*^2).
- 10 values of k: sign -1: 17, 41, 97, 977, 1513 = 17*89; sign +1: 73, 89, 113, 617, 697 = 17*41. pi a random choice of
  conjugates, normalised to odd real part and 4 | imaginary part. 25 random primitive tau (N(tau) odd) per k: **250 fibres**.
  Asserted on all 250: s1 odd, 4 | s2, g | k.
- Local points: 500 random sigma in Z[i] per fibre used as local points at every place of {2, primes of s1^2+s2^2, odd primes
  of s1 s2 (up to 6), 3, 7, 13, 29}; a point counts at v when N(Z3), N(Z4) are nonzero squares in Q_v.
- Candidates: squarefree f = (+-1, +-2) x (subset of the odd primes of s1 s2) x (optionally one of 3, 7, 13, 29): 46,964.
  Certified (a local point in f K_v*^2 at 2, at every odd l | s1^2+s2^2 and at every odd q | f): **704 classes (204 with
  |f| > 1; 392 on sign -1 fibres, 312 on sign +1)**. Violations of "f odd, (f/p) = 1 for p | k, (f/k)_4 = +1": **0 of 704**.
  No certified f contains an auxiliary prime not dividing s1 s2 (s1^2+s2^2) (consistent with lemma (e)).
- Mutation control (the conditions at the primes of s1^2+s2^2 removed from the certification): 772 violations, so the test
  has power. **Theorem R: HOLDS** (by hand and on this sample; no FATAL).
- Limitation: local points are global sigma in a box; the sample does not enumerate all local classes (as the note's own §7
  says of its part 3).

## Task 3: proof A, second half (3.4 to 3.7). Verdict: HOLDS WITH GAPS (no FATAL; quoted input under-documented)

- **Swap (3.4).** (s1, s2, T) <-> (t1, t2, S) sends Z1 = s1S + s2S-bar to t1T + t2T-bar = Z3, Z2 to Z4: an exact relabelling.
  HOLDS.
- **Trace identities (3.5)**, `work/REVQ/t3sym.py` (sympy, real symbols a, b, c, e, h, d, s1, s2; pi' = a + ib general,
  sigma = c + ie, all four units): Z1Z2 = S-bar^2 (S1^2 W^4 - s2^2); rho = k lambda^2; Q on Y^2 = X^3 - (d S1 s2)^2 X;
  d S1 s2 / lambda^2 = m = d s1 s2 k; X' -+ m = d S1 Z_{2,1}/(S-bar lambda^2): **True on all 4 x 5 identities.** By hand: the
  norm of X' is d^2 s1^4 k^2 (a square), the norm of X' -+ m is k N(Z_{2,1}) times a square, so delta(R) = (1, kN(Z2), kN(Z1)).
  A = (1, k, k) is not in delta(E[2]) = {1, (-1, -m, m), (m, 2, 2m), (-m, -2m, 2)} since k > 1 squarefree is not 1 or 2 mod
  squares. "R torsion impossible" also needs E_m(Q)_tors = E[2] (true for y^2 = x^3 - m^2 x, but unstated; NIT 7).
- **Logic of C4_d and 3.7.** Order of the argument, as I reconstruct it: R in E(Q) with delta(R) = A gives A in delta(E(Q))
  in Sel^2; by C4_d (i) ("iff") the local conditions then hold AUTOMATICALLY, and B in Sel^2; Cassels' pairing kills
  delta(E(Q)), so <A, B> = 1; C4_d (ii) gives <A, B> = (2d/k)_4; Theorem R on the tau-fibre gives (d/k)_4 = 1 with
  d = f = e_sigma; so (2/k)_4 = 1. Not circular. Two observations: (1) the note derives C4_d (i)'s hypotheses from Theorem
  R ("the hypotheses of C4_d (i) hold for d on the sigma-fibre"), but they also follow from A in Sel^2; the only
  indispensable output of Theorem R in proof A is (d/k)_4 = +1 (SHOULD 2: say so, it shows exactly what Theorem R carries).
  (2) "Lift R to a rational point of C_A; take that point at every place ... by Hilbert reciprocity the product at the
  global point is 1" needs the tangent forms H_i to be nonzero at that global point; C_A(Q) is infinite (R has infinite
  order), so such a point exists, but the note does not say it (SHOULD 3).
- **What is quoted from Cassels 1998.** The note (§5 (d)) quotes "only that the local factors (H_i(P_v), b_i)_v of his
  formula are constant on C_A(Q_v) for b in Sel^2", with the index convention "fixed twice independently" numerically.
  The repository's own tier-E row (LEDGER.md, row "Cassels' formula ... Theorem C4 (surface W)") says **"Cassels 1998 not
  opened"** and gives the index convention as read in **Wang–Zhang, arXiv:2303.05058, §2.3** (rev_c4k). The note omits
  both facts: a reader is led to think the constancy statement and the convention were read in Cassels. Also, the row
  quotes the formula as a product over v of the local terms giving the pairing; "each local factor is independent of
  the point" is a stronger, per-place statement (true in Cassels' set-up as far as I know, and it is what makes the
  formula well defined, but it is not what the tier-E row records). **MUST 2.**
- **C4_d (ii), the local factor at p | k.** I checked (s1 s2)^((p-1)/4) = (-1)^((p-1)/8) (s2/p) (from s1 = +-iota s2 mod p) and
  the shape factor_p = (2d/p)_4 (s2/p)(R0/p); the 2-part "(2/p)_4" arises from H2 = kU, U = 2 d s1 s2 R0 mod p together with
  the (-1)^((p-1)/8), which I did NOT re-derive (no time); not checked: the claim "every place where k is a local square
  contributes 1" (C4's step (2)), and C4's steps (3), (5), taken from `twists_c4/`.
- **No Cassels evaluator written** (not feasible in the time). Instead a falsifier with PARI 2.19.1 `ellrank`
  (`work/REVQ/t3.py`, 3.5 s): 53 curves E_{d s1 s2 k} (8 values of k, both signs, d squarefree satisfying C4_d (i)'s
  hypotheses; a few (k, s1, s2, d) repeat). Prediction: if (2d/k)_4 = -1 then A is not in delta(E(Q)). Result:
  **A in delta(span of PARI's points + E[2]) on 0 of 19 curves with predicted -1; on 27 of 34 with +1** (positive control:
  at +1 the class is usually in the image, so the 0/19 is informative). No contradiction. This does not test (ii) at +1
  or the value of the pairing itself.

## Task 4: proof B (section 4). Verdict: HOLDS WITH GAPS (computations reproduce; the hand case analyses are not in the repository)

- **I0 to I7, by hand** (all re-derived; written out in my notes): I1 from I0; I2 (2(y+X)(y+Y) = (X+Y+y)^2), I4
  ((y+Z)^2 = 2Z(y+X), N(y+Z) = 2y(y+X), N(y - iZ) = 2y(y+Y)); I5 (Z3Z4 = AB(s1^2-s2^2) + i s1 s2 (A^2+B^2), A^2+B^2 = 2N(S);
  Z4 Z3-bar = AB N(T) + i s1 s2 (A^2 - B^2), A^2 - B^2 = 4 t1 t2); I3 (zeta^2 = Z34/d, N(zeta) = y34/d,
  eta^2 = d(y3+X3)(y4+X4) Z3Z4/Z34, eta real from (y+Z)/(y+Z-bar) = Z/y); I6; I7 (2 (Re xi)^2 = N(xi) + Re(xi^2)). All hold.
  The step 4.3 "Gamma_d = Gamma'_d + (d, -1)" needs Gamma1 = (2k, y3) + (s1 s2, y3(y3+Y3)) + (2, s1), which is defined only
  later, in 4.4, and the identity (s1, (y3+X3)(y3+Y3)) = (s1, 2) (from I2); I checked it, but the note does not say it
  (SHOULD 4: define Gamma1 before 4.3 and give the one line).
- **S6 at infinity.** Holds for both signs of y3 (y3(y3+X3) >= 0 and y3(y3+Y3) >= 0 because |X3|, |Y3| <= |y3|; 2k, k > 0).
- **L_2, my own exhaustion** (`work/REVQ/t4cells2.py`, standard library; 21:30 UTC; under 3 s per pi). Charts tau = (x:1),
  x in Z_2 and (1:y), y in 2Z_2, the same for sigma; a cell x in a + 2^n Z_2; every polynomial value is known to absolute
  precision 2^min(n1,n2), y3 to 2^(p - v(y3) - 1); the class of y3 + Y3 is read from y3 - Y3 when that is the larger
  ((y3+Y3)(y3-Y3) = X3^2); Gamma1 is written bilinearly as (2, y3) + (s1, 2y3(y3+Y3)) + (s2, y3(y3+Y3)) and a symbol whose
  second entry is a square class is taken as 0 without knowing the first entry. A cell is decided when F1..F4 are decided
  and both signs of y3 give one value. **Result on 10 admissible pi covering all 8 residue types (a0 mod 8, b0 mod 8), so
  each of the four classes mod 4(1+i) at least twice: 76,416 decided cells each (76,428 for pi = 1+4i), 0 undecided, one
  value, equal to flag(pi) on 10 of 10.** Mutation control ((2, y3) dropped): both values occur (2 of 2 pi). Also random
  2-adic points (`t4pt.py`, `t4near.py`): 330,000+ points on 24 + 48 pi, 137,175 of them concentrated near the degenerate
  locus s1 s2 = 0: 0 mismatches with flag(pi).
  Findings: (i) **0 cells fail a defining condition**: in every cell all four corners are 2-adic squares, i.e. every point of
  P^1(Q_2)^2 off the degenerate locus lies in W_k(Q_2). The note's description ("until on every cell either a defining
  condition fails or ...") suggests otherwise; worth one sentence (NIT 8). (ii) A naive cell rule (all symbol entries' classes
  determined) does NOT terminate (my first version: undecided measure 0.52 at depth 10), because near the degenerate tau with
  s2 = 0 (they exist over Q_2: Im(pi tau^2) = 0 has discriminant 4k, a 2-adic square) the class of s2 is not constant on any
  cell; exhaustion works only with a bilinear cancellation rule like mine. **The note does not say what decision rule the
  three programs use, so its "exhaustive" cannot be reproduced from the note alone** (SHOULD 5: state the rule, and that the
  degenerate points are handled by it).
- **Assembly S13** (`t4asm.py`): 1,910 admissible pi (one to three primes below 1,500, all conjugate choices; 355 values of k):
  flag(pi) + Sum [p = 9 mod 16] = Sum [(2/p)_4 = -1] mod 2 on 1,910 of 1,910; the full total against [(2d/k)_4 = -1] for random
  admissible d: 0 mismatches. By hand: flag is a homomorphism (b, d in {0, 4} mod 8: (a+bi)(c+di) = (ac, ad+bc) = (ac, b+d) mod 8);
  [p = 9 mod 16] = [a = +-3 mod 8] (b^2 = 0 mod 16); Gauss's criterion [(2/p)_4 = -1] = [b = 4 mod 8]. HOLDS.
- **L_good, L_d, S7: not in the repository.** Section 4.4 gives one-line summaries and cites "proof_g §4.2", "proof_g §4.4",
  "proof_g2 §C", "proof_g2 §B"; those reports are not in the tree (the README says so: "not copied"; `history/wall_2026-12-24/`
  has bm_r3_REPORT.md but not proof_g or proof_g2). So the note **writes out none** of: the 25 corner points of L_good (it only
  says "13 trivial + 12"), the four configurations of L_d, the S7 reductions (it gives only fragments: "s1s2 = +-iota(T_u/2)^2,
  Z34+- = c^2, y3 = zeta8 c" and one branch). A reader of the repository cannot check proof B's three hand analyses. **MUST 3.**
  My judgement on whether these hold: not checked (no source).
- **Does the frame give "no rational point" without unramifiedness?** Yes, as a matter of logic: for P in U^(d)(Q) every
  symbol has nonzero rational entries, Hilbert reciprocity gives total 0; if inv_v is a constant c_v on U^(d)(Q_v) for EVERY
  v and Sum c_v = 1, there is no such P; with S1 (rational points lie in U and lift to some X^(d)) W_k(Q) is empty. No smooth
  model is needed. The weight therefore falls entirely on constancy at every place, including every good p (L_good must hold
  for all p not dividing 2kd, small p included) and at q | d (L_d) - exactly the analyses that are not in the repository.
  Also: at sign -1 the note's conclusion uses both classes, Gamma'_d (total [(2d/k)_4 = -1]) and beta_d (total
  [(d/k)_4 = -1]); beta_d's constancy is Theorem R in local form (S14), so proof B's conclusion needs Theorem R, as §5 says.
- **The "two readings" of lemma (d) (§4.5).** My derivation of (d) (task 2) uses only that k(t1^2+t2^2) is a square in Q_q,
  which holds identically on the fibre; F1 is not needed. So the note can reconcile the readings instead of leaving them
  open (SHOULD 6; my derivation, a separate AI review, not peer review).

## Task 5: comparison (after tasks 1 to 4 were written; 21:28 UTC)

- `python3 -I -B .../check_sign.py` once: 6.5 s, ends ALL CHECKS PASS, stdout byte-identical to `check_sign.txt` (diff empty).
  Agreement with my results: Lemma 1.1 (same corner order), the trace (4 units), Theorem R (its 106 + 98 admissible classes,
  0 violations; mine 704, 0 violations), L_2 (its 8 pi, 1,632 leaves each, one value = flag; mine 10 pi, 76,416 leaves,
  same values; its "empty 0 ... in W_k(Q_2) 1632" agrees with my "0 cells fail"), S13 (its 1,800 pi; mine 1,910). Reading
  its part 4 now: it uses the same two devices I had to add (a symbol with a square second entry is 0 whatever the first;
  the class of y + X read from y - X), and writes Gamma1 as (2, y3) + (s1, y3(y3+X3)) + (s2, y3(y3+Y3)), which equals the
  note's Gamma1 = (2k, y3) + (s1s2, y3(y3+Y3)) + (2, s1) only via (s1, (y3+X3)(y3+Y3)) = (s1, 2) (I2); the note should say
  which form the programs evaluate (part of SHOULD 5).
  One thing check_sign part 3 calls a control is not one: "the chain's contradiction on 106 of 106 at sign -1 and on 0 of 98
  at sign +1" is implied algebraically by (f/k)_4 = +1 on the same classes ((2f/k)_4 = (2/k)_4), so it adds nothing to the
  Theorem R count (SHOULD 7).
- **The four reviews' verdicts vs §9 and the README.** rev_lawq (holds, tier D; no FATAL; 2 MUST, 7 SHOULD), rev2_wk (HOLDS;
  1 MUST, 5 SHOULD), rev_trace (holds; 3 MUST, 6 SHOULD) are reported faithfully. REV_PG: §9 says "no FATAL or SERIOUS error;
  objections 1-10, P2-1"; its own overall verdict is "Part 1 alone: conditional; with Part 2: holds at tier D, modulo S14"
  and "L_good: not every one of the 25 re-derived; B.3 error terms not written out". §7 records the S14 caveat and the two
  limits, so nothing is hidden, but §9's one-line summary omits "modulo S14" (NIT 10). §9's row "word for word up to
  notation (both texts merged ...)" is self-contradictory (NIT 11).
- **Section 8.1 against Long's note** (`<workspace>/untrusted/long/notes/diagonal-sign.md`, HEAD 1699c2ee, read only):
  - His statement is transcribed correctly (F, G, H, d, s(L), Q_p(2), the second clause, "extends" Carlson's Theorems B,
    6.2, 6.3 by removing (E2), "All these calculations allow repeated entries").
  - Dictionary: with s1 = x, s2 = y, A = t1 + t2 = b, B = t1 - t2 = a: F = (As1)^2 + (Bs2)^2 = X3^2 + Y3^2 = N(Z3),
    G = (Bs1)^2 + (As2)^2 = N(Z4), H = N(T)(A^2+B^2)/2 = N(T)N(S), d = squarefree part of N(T) = k. **Right.**
  - "the same statement as Theorem 2.3 (a), (c)": right in substance, with two corrections. (1) "with the same hypotheses"
    (Status/prior-art paragraph) is not exact: Long does NOT assume that k is squarefree with primes 1 mod 8; he takes any
    coprime x odd, y even and DERIVES (local classification) that 5 mod 8 primes occur to even exponent and 4 | y; so his
    hypotheses are weaker (SHOULD 8). (2) His theorem is about the three forms on the diagonal curve; the magic-square reading
    (c) is his title's "seven square entries"; fine.
  - What Long has that the note lacks: the clause at primes 5 mod 8 (the note says so); an explicit example 4667:644
    (L = 5^4*17*2089, (E2) fails, Theorem 6.3's sign +1, y/4 odd) and an infinite family of locally soluble ratios built from
    its powers, excluded on the diagonal: the note does not mention them, though they are exactly the "what Theorem 2.3 adds"
    of §8.2 (SHOULD 9). What the note has that Long lacks: Theorem R / Law R_k at the level of classes (both signs), the
    twisted-surface statement W_k(Q) empty, the Brauer-class proof B, the Cassels proof A. Correctly stated.
- **Section 8.2 against LEDGER (rows "Theorem B (forced class)", "Theorem B' (forced class)") and the paper's statements**
  (`papers/edge-ratios/Carlson_edge_ratios.tex`, Theorem B (thm:sign), Theorem thm:signE (= B'), Theorem thm:OP; statements
  only): N = r^2 + s^2 = (m^2 + n^2)/2 for the odd-odd member, so its squarefree part is c, and
  prod_{p^e || N}(2/p)_4^e = (2/c)_4. On F, Theorem B's -1 excludes the ratio and its partner; under (E1), (E2) Theorem B'
  gives (-1)^{s/4 + Sum v_p/2} = prod_{p = 1 (8)}(2/p)_4^e = (2/c)_4 and the same exclusion. (E1) holds for every magic square
  (IsMSS.edge_norm). So **"for squares whose edge ratio lies in F or satisfies (E1) and (E2), the conclusion of Theorem 2.3 (b)
  was already there at tier C" is correct.** What Theorem 2.3 adds for full squares is exactly the case "some p = 5 (mod 8)
  divides N (to even exponent) with (d/p) = -1". The note omits that the paper's Theorem OP (thm:OP) already treats part of
  that case (all (d/p) = -1) with a DIFFERENT sign, (-1)^{Sum v_p(N)/2}; so in that region the two exclusions overlap
  only partly and Theorem 2.3 is new to the repository only where OP's sign is +1 or OP does not apply (SHOULD 10, exact
  text below). The note's "(no review has checked it)" can now say "checked by one separate AI review (REVQ)".

## Task 6: wording (claims beyond their support)

- "two AI-written proofs" (Status), "Two written proofs" (README), "two further written proofs" (prior-art paragraph): the
  two proofs share Lemma 1.1, the descent to classes and Theorem R (§5 says so honestly, and so does the LEDGER row), but a
  number theorist reading the Status line or the README alone will take "two proofs" as two independent proofs of the sign
  -1 theorem. They are one proof of Theorem R and two proofs of the second half. MUST 4.
- "**It closes the corner law only for c of sign -1.**" (§7): "closes" claims more than tier D; and 697 in the sign +1 list is
  already locally empty ((697/31) = (697/47) = -1, my computation), so it is not "untouched" in any useful sense. SHOULD 11.
- The Hasse-principle bullet (§7): (i) local solubility of W_1513, W_2753 at primes beyond 10^4 rests on "a Weil-bound
  sketch" (so "locally soluble at every place" is itself only sketched); (ii) "the obstruction is of Brauer-Manin type"
  is loose: proof A is a descent (2-covering of E_core) plus Cassels' pairing; proof B uses quaternion classes on the
  class covers X^(d), i.e. on torsors of W_k, which is a descent / torsor-Brauer-Manin argument; the next sentence and §7
  say it is not identified with Br(W_k). (iii) W_k is singular (L_sing, S1's "singular on X^(d)"), so "Hasse principle"
  should be about a smooth model or the smooth locus. SHOULD 12.
- "with the same hypotheses" (Status/prior art, README): Long's hypotheses are weaker (SHOULD 8).
- README heading "What this folder shows": for tier D, "What this folder states" (NIT 12).
- §2 "nothing else: no Selmer group, rank, ...": C4_d (i) is a Selmer-membership statement; "no Selmer-group dimension"
  is meant (§3.7 says exactly that) (NIT 13).
- README "controls: at sign +1 the chain must give no contradiction ... it gives one on 106 of 106 at sign -1": not an
  independent control (SHOULD 7).
- Novelty: "No novelty is claimed" is present; I found no "first", "new", "proved", "verified" in the two files (grep).
  Tier D labels are consistently present. OK.

## Numbered findings (exact old text -> exact new text)

**FATAL:** none.

**MUST 1** (§2, Theorem 2.3 (b); the undefined object). Old: "- (b) Hence `W_k(ℚ) = ∅`, and every 3×3 magic square of
squares (if one exists) has" New: "- (b) Hence `W_k(ℚ) = ∅`, and every 3×3 magic square of squares (if one exists; nine
distinct squares of integers; scaled to be primitive; in an orientation and with signs of the
roots for which `b ≠ d`, `h + f ≠ 0`, `f ≠ h`, which exist when the entries are distinct) has". And in §1, after "The
converse needs care: a point of `W_k` gives a magic square of rational squares, possibly with repeated entries." replace that
sentence by: "Conversely a point of `W_k` gives a magic square of rational squares with nonzero corners (Lemma 1.1). By
Fermat's theorem on four squares in arithmetic progression, a magic square of nine rational squares with a repeated entry
is, up to symmetry, `y² x² z² / z² y² x² / x² z² y²` with `x² + z² = 2y²`, and has `c = 1`; so for `k > 1` the square has
no repeated entry (an edge entry may still be 0). This remark is a separate AI review's (REVQ), tier D." (If the conductor
prefers not to add a new argument, at least replace "possibly with repeated entries" by "possibly with a zero edge entry;
whether it can have repeated entries is not examined here" - the present text suggests a gap that does not exist.)

**MUST 2** (§5 (d), what is quoted from Cassels). Old: "with the index convention \"the conic omitting `z_i` pairs with
`b_i`\", fixed twice independently (C4K: the only alternating form; rev2_wk: the only matching that kills `δ(E(ℚ))` on
curves with rank 1 and `Sha[2] ≠ 0`)." New: "with the index convention \"the conic omitting `z_i` pairs with `b_i`\", read
in Wang–Zhang, arXiv:2303.05058, §2.3 (by rev_c4k; Cassels 1998 itself has not been opened by anyone in this project, as
the tier-E row of `LEDGER.md` records) and fixed twice independently by computation (C4K: the only alternating form;
rev2_wk: the only matching that kills `δ(E(ℚ))` on curves with rank 1 and `Sha[2] ≠ 0`). The per-place constancy used in
§3.7 is the statement that makes Cassels' formula independent of the local points; it was not read in the source."

**MUST 3** (§4.4, proof B not in the repository). Old (end of the bullet "Good p ∤ 2kd"): "at the 25 corner points by the
case analysis of proof_g2 §C, in which the corners" ... New: add after §4.4 a sentence: "The case analyses cited here
(proof_g §4.2 and §4.4, proof_g2 §B and §C) are not in this repository; only REV_PG's account of them
(`reviews/review_rev_pg.md`, Part 1 §4–§5, Part 2 §P2.2–P2.3) and its sampled tests are. A reader cannot check S7, L_good
and L_d from this folder." and in §7, bullet "Proof B is not independent of Theorem R", add: "the hand analyses L_good and
L_d themselves are not in the repository." Alternative: copy proof_g2 §B and §C into the folder (one file).

**MUST 4** (Status line). Old: "**Status.** Tier D: two AI-written proofs resting on quoted theorems (section 5), each
checked by separate AI reviews," New: "**Status.** Tier D: one AI-written proof of Theorem R and two AI-written proofs of the
rest of the sign −1 theorem (proof A through Cassels' pairing, proof B through Hilbert reciprocity on class covers), resting
on quoted theorems (section 5), each checked by separate AI reviews,". README, old: "Two written proofs: **A**" New: "One
written proof of Theorem R, shared, and two written proofs of the rest: **A**".

**SHOULD 1** = the repeated-entries remark in MUST 1 (if not applied there).
**SHOULD 2** (§3.7). After "the hypotheses of C4_d (i) hold for `d` on the σ-fibre." add: "(They also follow from
`A = δ(R) ∈ Sel²` and C4_d (i); what Theorem R contributes to proof A is only `(d/k)₄ = +1`.)"
**SHOULD 3** (§3.7). Old: "Lift `R` to a rational point of the 2-covering `C_A`; take that point at every place." New:
"Lift `R` to a rational point of the 2-covering `C_A` at which every tangent form `H_i` is nonzero (one exists: `R` has
infinite order, since `E_core(ℚ)_tors = E[2]` and `δ(R) ∉ δ(E[2])`, so `C_A(ℚ)` is infinite); take that point at every place."
**SHOULD 4** (§4.3). Before "By I3," add: "Write `Γ1 = (2k, y3) + (s1s2, y3(y3 + Y3)) + (2, s1)`; by I2, `(y3 + X3)(y3 + Y3) ∈
2ℚ*²`, so `(s1, y3(y3 + X3)) = (s1, y3(y3 + Y3)) + (2, s1)`."
**SHOULD 5** (§4.4 L_2). After "every point, with both signs of `y3`, has the same invariant." add: "On a cell every value is
known modulo the power of 2 given by the cell; a symbol whose second entry is a square class on the cell is 0 whatever its
first entry, and the class of `y3 + Y3` is read from `y3 − Y3` when that is better determined (their product is `X3²`).
Without the first rule the cells around the points of `ℙ¹(ℚ₂)` where `s1s2 = 0` (they exist: `Im(πτ²) = 0` has
discriminant `4k`, a 2-adic square) never stabilise. The programs evaluate `Γ1` as `(2, y3) + (s1, y3(y3 + X3)) + (s2,
y3(y3 + Y3))`. No cell fails a defining condition: every point of `ℙ¹(ℚ₂)²` off `s1s2t1t2 = 0` lies in `W_k(ℚ₂)`."
**SHOULD 6** (§4.5). Old: "The two readings are recorded here; no review has reconciled them." New: "Lemma (d) as proved
in §3.2 uses only that `k(t1² + t2²)` is a square in `ℚ_q`, which holds identically on the fibre; so `β_d`'s constancy
does not need `F1` (re-derived by REVQ, a separate AI review)."
**SHOULD 7** (README "controls", §6 item 3). Old (README): "at sign +1 the chain must give no contradiction (0 of 98
sampled admissible classes; it gives one on 106 of 106 at sign −1);" New: "(the chain's verdict on the sampled classes,
106 of 106 at sign −1 and 0 of 98 at sign +1, follows algebraically from Theorem R's `(f/k)₄ = +1` on the same classes and
is not an independent control);". Same change in §6 item 3 ("the positive control: ...").
**SHOULD 8** (prior art, Status paragraph and README). Old: "with the same hypotheses," New: "under weaker hypotheses (he
assumes only `x` odd, `y` even, coprime, and derives from his local classification that primes `≡ 5 (mod 8)` occur in
`x² + y²` to even exponent and `4 | y`),".
**SHOULD 9** (§8.1). Add at the end of "His statement": "He also gives the ratio 4667 : 644 (`L = 5⁴·17·2089`, (E2) fails,
Theorem 6.3's sign +1, `y/4` odd) and an infinite family of locally soluble ratios from its powers, excluded on the
diagonal by this sign."
**SHOULD 10** (§8.2). Old: "What Theorem 2.3 adds for full squares is the case where `N` has a prime `≡ 5 (mod 8)` (to even
exponent) and (E2) fails, as in Long's note;" New: "What Theorem 2.3 adds for full squares is the case where `N` has a prime
`≡ 5 (mod 8)` (to even exponent) with `(d/p) = −1`, as in Long's note; where every such `p` has `(d/p) = −1`, the edge-ratio
paper's Theorem 6.3 (the opposite-parity law, sign `(−1)^{Σ v_p(N)/2}`) already excludes the ratios of sign −1 for that
other sign, so the two exclusions overlap only in part there;". And old "(This comparison is the integrator's reading of
the two LEDGER rows; no review has checked it.)" New: "(This comparison is the integrator's reading of the two LEDGER rows
and of the paper's statements, checked by one separate AI review, REVQ.)"
**SHOULD 11** (§7). Old: "- **It closes the corner law only for `c` of sign −1.** Sign +1 (e.g. `k` = 617, 2857, 3761, 5233,
12377, 697) and" New: "- **At tier D it bears on the corner law only for `c` of sign −1.** Sign +1 (e.g. `k` = 617, 2857,
3761, 5233, 12377; 697 is already locally empty at 31 and 47) and".
**SHOULD 12** (§7 Hasse principle). Old: "With this theorem they would fail the Hasse principle; the obstruction is of
Brauer–Manin type (descent by the corner-class 2-torsor, then quaternion algebras `(H_i, k)` split by `ℚ(√k)`), not
identified with `Br(W_k)`." New: "If both the local solubility beyond `10⁴` (sketched) and this tier-D theorem hold, a smooth
proper model of `W_1513` and of `W_2753` would be a counterexample to the Hasse principle. The obstruction found is a descent
obstruction (2-coverings, then quaternion algebras `(H_i, k)` split by `ℚ(√k)` in proof A, classes on the covers `X^(d)` in
proof B); whether it comes from `Br(W_k)` was not determined."

**NIT 1** (§1) "(Lean `IsMSS.edge_norm`, in part)" -> "(Lean `IsMSS.edge_norm` gives every prime `≡ 5 (mod 8)` to even
exponent; odd primes of a sum of two coprime squares are `≡ 1 (mod 4)`)". **NIT 2** "absorbed in `σ` up to ℚ*" -> "absorbed
in `τ` and `σ` up to ℚ*". **NIT 3** Lemma 3.1: add "(split `q`: the two symbols of a rational are conjugate)". **NIT 4**
lemma (a): "and `(t1, t2)` is primitive" -> "and `(t1, t2)` is scaled to be primitive in `ℤ₂`". **NIT 5** lemma (d): after
"with `(k/q) = 1`" add "(`q | s1` gives `s2² ≡ kN² (mod q)`, `q ∤ s2`)". **NIT 6** lemma (e): after "`Z4+ ≡ 2t1T+`" add
"(`t1` a unit: `q | t1` and `q | Z3+` would give `q | t2`)". **NIT 7** §3.5: after "the identity forces `δ(R) = A ∉ δ(E[2])`"
add "(and `E_core(ℚ)_tors = E[2]`)". **NIT 8** see SHOULD 5 (no failing cell). **NIT 9** see SHOULD 11 (697). **NIT 10** §9
REV_PG summary: add "holds at tier D modulo S14 (`β_d`: holds with gaps)". **NIT 11** §9 first row: drop "word for word"
or "merged". **NIT 12** README "## What this folder shows" -> "## What this folder states (tier D)". **NIT 13** §2 "no
Selmer group, rank," -> "no Selmer-group dimension, rank,". **NIT 14** check_sign part 4 prints "(mod 4(1+i): (7, 4))" for a
class whose representative in §4.4 is written `(3, 0)`; print the §4.4 representative.

## Verdicts per section

| Section | Verdict | Evidence |
|---|---|---|
| 1 Reduction, Lemma 1.1 | HOLDS WITH GAPS (MUST 1, NIT 1-2) | sympy identity both eps; c invariant 291/291 arrays x 8 orientations x 16 sign choices; repeated-entry analysis |
| 2 Statements | HOLDS WITH GAPS (MUST 1, MUST 4, SHOULD 8, NIT 13) | examples' signs and (k/7,31,47) recomputed: all 16 correct |
| 3.1-3.3 Theorem R | HOLDS | by hand; 704 certified classes on 250 fibres of 10 k, 0 violations; mutation 772 |
| 3.4-3.7 Proof A second half | HOLDS WITH GAPS (MUST 2, SHOULD 2-3, NIT 7) | trace identities 20/20 (sympy); PARI falsifier 0/19 at -1, 27/34 at +1; factor_p at p | k only partly re-derived |
| 4 Proof B | HOLDS WITH GAPS (MUST 3, SHOULD 4-6) | I0-I7 by hand; L_2 own exhaustion 10 pi, 0 undecided, value = flag 10/10, mutation 2/2; 330k random 2-adic points 0 mismatches; S13 1,910/1,910 |
| 5 What it rests on | HOLDS WITH GAPS (MUST 2) | |
| 6 Checker | HOLDS (SHOULD 7) | reran: 6.5 s, ALL CHECKS PASS, byte-identical |
| 7 Weak points | HOLDS WITH GAPS (SHOULD 11, 12) | |
| 8.1 Long | HOLDS WITH GAPS (SHOULD 8, 9) | dictionary re-derived |
| 8.2 Theorem B, B' | HOLDS WITH GAPS (SHOULD 10) | LEDGER rows and paper statements read |
| 9 Reviews | HOLDS (NIT 10, 11) | verdict sections read |

## What I did not check
- C4_d (ii)'s local factor at p | k in full (the (2/p)_4 from H2 = kU); C4's steps (2), (3), (5) (taken from twists_c4/);
  no Cassels-pairing evaluator was written (PARI falsifier only, which cannot test the pairing's value at +1).
- Proof B's S7 (p | k), L_good (25 corners), L_d (q | d) and beta_d's constancy: their texts are not in the repository;
  not sampled by me either.
- Hasse–Minkowski / Hasse–Weil inputs, the corestriction functoriality (accepted as standard).
- Long's proof itself (only his statement and the dictionary); his other notes; Long's code (not run, per the rules).
- The edge-ratio paper beyond the three theorem statements.

## What a person must still check
- Cassels 1998 itself: the per-place constancy and the index convention, read in the paper (no one has opened it).
- Proof B's three hand analyses (S7, L_good, L_d), once they are put in the repository, and beta_d's local constancy.
- Theorem R (it carries both proofs): identity 2.1's reciprocity signs and lemmas (a)-(e).
- C4_d (ii)'s computation at p | k.
- Whether the repeated-entries remark (MUST 1) should be adopted, and the Theorem OP overlap (SHOULD 10).

Stop: 2026-12-24 21:32 UTC (well inside the 22:25 hard stop).
