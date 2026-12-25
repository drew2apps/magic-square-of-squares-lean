Written with Claude (an AI model)

# RANK4: the four-prime case M = M0 p1 p2 p3 p4 of the centre root

Agent RANK4 (restarted run), research program of Drew Carlson. Work 2026-12-24, 16:45 to 17:55 UTC (date -u). One agent, own code; **everything here is tier D and unreviewed.** Nothing was pushed, published or sent; nobody was contacted; no issue or comment on anyone's repository. No novelty is claimed. Setting throughout: M0 has no prime 1 mod 4; p1, ..., p4 are distinct primes 1 mod 4, each to the first power.

## BOTTOM LINE (final, 17:55 UTC)

- **Our tools alone close 3,204 of the 3,598 pattern orbits; 394 stay open, 354 of them of rank 4** (rank 4: 2,010 of 2,364 closed). 3,083 orbits close by exact rational Farkas certificates (all re-checked exactly and regenerated from the matrix), 121 by an exact finite check of a bounded region (pruning by floating LP). The lemmas behind the inequalities are proved in prose in section 2; one agent, unreviewed.
- **With the prior art applied first** (Long's rank theorem removes every orbit of rank <= 3, 1,234; Long's balanced directions 290 rank-4 orbits; prior art, not reproduced except Long's 36-set finite check), **319 rank-4 orbits remain open.** 43 of them have a bounded region whose finite check did not finish (largest prime bound from 6.7e4 to 1.1e15 per orbit); **276 have an unbounded region.**
- Independent overlap with the prior art: our tools close 1,194 of the 1,234 orbits of rank <= 3 and 255 of Long's 290 balanced orbits.
- Kill tests passed: on three primes the pipeline reproduces REV_SQ's 80, REV_HALF's 26 and 16 survivor lists orbit by orbit and then closes all 16 (as LAST26 does); on four primes the binomial tools reproduce SQUEEZE's 1,692 closures orbit by orbit; mutated coefficients or right sides are rejected 6,002 of 6,002; planted satisfiable systems are not closed; random primes never meet the zero-row congruences of an orbit closed by binomials (a weak test, 4.3).
- **The rank-four case does not look closable by these tools.** In every unbounded open orbit each prime is bounded above by some product of the others, but there is a direction in which (typically) two primes of rows without a zero grow at the same rate while the zero-row primes stay fixed or grow slower; all inequalities here are "sum a_i log p_i <= constant", and the extra tools (resultant and Groebner eliminants, factored eliminants, p = 1 mod 8) removed 20, 62, 0 and 0 orbits. The most concrete idea (section 5): along that direction the integer t of Lemma R is bounded, which turns two relations at one row into a quadratic equation for u_q with finitely many coefficient choices.

## The table

Pipeline A (the order of the task: prior art first, then our tools) and pipeline B (our tools only). "removed" counts orbits closed at that step among those still open.

**Pipeline A** (task order: prior art first, then our tools)

| step | removed | left | removed (rank 4) | left (rank 4) |
|---|---|---|---|---|
| 0. orbits | | 3598 | | 2364 |
| 1a. <= 3 distinct rows: three blocks (Schwarz; prior art, see text) | 1090 | 2508 | 0 | 2364 |
| 1b. rank 3, four distinct rows (Long rank theorem; prior art) | 144 | 2364 | 0 | 2364 |
| 2.  Long balanced directions + mod 16 (prior art; finite check reproduced) | 290 | 2074 | 290 | 2074 |
| 3a. Z/Z'/J binomials and products (squeeze 3.1-3.2, own engine) | 795 | 1279 | 795 | 1279 |
| 3b. + half relation (rev_sq 6 / rev_half) | 258 | 1021 | 258 | 1021 |
| 3c. + N* on all four relations, every split of the six terms | 556 | 465 | 556 | 465 |
| 3d. + Lemma R eliminants (two variables) | 20 | 445 | 20 | 445 |
| 3e. + finite check of bounded regions | 65 | 380 | 65 | 380 |
| 3h. + Groebner eliminants with verified identities | 51 | 329 | 51 | 329 |
| 3i. + finite check of regions bounded after 3h | 10 | 319 | 10 | 319 |

**Pipeline B** (our tools only)

| step | removed | left | removed (rank 4) | left (rank 4) |
|---|---|---|---|---|
| 0. orbits | | 3598 | | 2364 |
| 3a. Z/Z'/J binomials and products (squeeze 3.1-3.2, own engine) | 1692 | 1906 | 908 | 1456 |
| 3b. + half relation (rev_sq 6 / rev_half) | 484 | 1422 | 302 | 1154 |
| 3c. + N* on all four relations, every split of the six terms | 825 | 597 | 654 | 500 |
| 3d. + Lemma R eliminants (two variables) | 20 | 577 | 20 | 480 |
| 3e. + finite check of bounded regions | 83 | 494 | 65 | 415 |
| 3h. + Groebner eliminants with verified identities | 62 | 432 | 51 | 364 |
| 3i. + finite check of regions bounded after 3h | 38 | 394 | 10 | 354 |

Steps 3f (p = 1 mod 8 at edge-zero rows) and 3g (factored resultant eliminants) close nothing and are left out of the table. Step 3e uses `r4_finite2.json` (102 bounded regions, 83 closed, 19 not finished); step 3i `r4_finite3.json` (81 regions bounded once the 3h inequalities are added, 38 closed, 43 not finished).

## 1. Setting and conventions

p_i, pi_i a Gaussian prime above p_i, c_i = conj(pi_i). K is the 4 x 4 pattern matrix (rows = primes, columns n1, n2 corners, n3 = n1 + n2, n4 = n1 - n2 edges), entries in {-1, 0, 1}, at most one zero per row (R1), columns non-zero and pairwise different up to sign (R2).

    A_x = prod_i pi_i^(2+2K[i][x]) c_i^(2-2K[i][x]),     |A_x| = R := prod_i p_i^2,     n_x = M0^2 Im(A_x).

**Convention U (units; proved, two lines).** An element of C(M) with pattern column k is Im(beta^2) with beta = unit·M0·prod pi^(1+k) c^(1-k); unit^2 = +-1, so n = +-M0^2 Im A(k). Since -Im A(k) = Im conj A(k) = Im A(-k), a sign is the same as negating the column; the list of matrices contains every column sign, so we may take n_x = M0^2 Im A_x exactly, and M0^2 cancels from E1, E2. The orbit moves are symmetries of this sign-fixed system (row sign = renaming pi_i; g1 swaps n1, n2 and negates n4; g2 negates n2 and swaps n3, n4). The task's "eps_a" is this sign.

Relations used (all four, as the task asks): E1 on columns (1,2,3) with coefficients (1,1,-1); E2 on (1,2,4), (1,-1,-1); E1+E2 on (1,3,4), (2,-1,-1); E1-E2 on (2,3,4), (2,-1,1). In Gaussian form each says sum_x lam_x (A_x - conj A_x) = 0: **six monomial terms of equal modulus R.**

Step 0 (enumeration, own code from the first RANK4 run, `r4_enum.py`, `r4_enum.log`): 4,555,008 matrices, **3,598 orbits**, by rank 46 / 1,188 / 2,364, by number of zeros 24 / 272 / 980 / 1,408 / 914, by number of distinct rows up to sign 2: 46, 3: 1,044, 4: 2,508; **the set of representatives is identical to SQUEEZE's `q4_orbits_m4.json`** (all 3,598, not a sample), and the same program gives pattern.md's 67,968 matrices and 384 orbits for three primes. The 144 orbits of rank 3 with four distinct rows are listed by `r4_orbits_long.json` (fields rank, distinct_rows).

## 2. Statements and status

**Lemma P0 (non-vanishing; proved in prose).** For K satisfying R2 and a relation with coefficients of absolute value 1 or 2, the sum T_S of any set S of at most three of its six terms is non-zero. *Proof.* A monomial in the pi_i, c_i is determined by its exponents, so two terms are equal up to sign only if they are equal monomials; A_x = A_y or A_x = conj A_y means column x = +-column y (excluded), A_x = +-conj A_x means A_x real or imaginary, impossible because its part at the rows with a non-zero entry is a one-sided product of Gaussian primes of odd norm > 1 (every column has a non-zero entry). All terms have modulus R; write them as R·e_t with |e_t| = 1 and e_t/e_s in Q(i). |S| = 1: trivial. |S| = 2: equal moduli of the coefficients force e_s = -+e_t (excluded); (2,1) cannot cancel. |S| = 3 with coefficient moduli (1,1,1): a zero sum is an equilateral triangle, e_s/e_t a primitive cube or sixth root of unity, not in Q(i); (2,1,1): forces e_s = e_t up to sign (excluded); (2,2,1) (two terms of one column and one other, in E1+-E2): |e_1 - e_2| = 1/2, so e_2/e_1 = 7/8 +- i·sqrt(15)/8, not in Q(i); (1,1,2): e_2 = -e_1, i.e. A_x = -conj A_x (excluded). QED. Computed check: the engine also tests every split for formal cancellation; 0 of the splits of the 3,598 orbits cancel formally (`r4_p0check.log`).

**Lemma P (splits; proved in prose; it contains Lemma I/Z/Z'/J of squeeze.md 3.1-3.2 and squeeze4.md 2, the half relation of rev_sq 6 / rev_half 1, and Lemma N* of rev_half 4.3).** Let S be a set of at most three of the six terms of one relation, D the other terms, h_S, h_D their monomial gcds (exponentwise minima at pi_i and at c_i) and G = lcm(h_S, h_D). Then T_S = -T_D, so G divides T_S, which is non-zero (P0). Write Q' = G/h_S. With L_i = log p_i:
- (P1) |S| = 1: T_S/h_S is the coefficient (1 or 2), so Q' must be trivial. (Never fires on the list: it would need two zeros in a row.)
- (P2) |S| = 2: T_S/h_S = c_a X + c_b conj X with X a one-sided monomial (checked by assertion for every split), N(X) = prod p_i^(x_i). If |c_a| = |c_b| this is a unit times 2 Re X or 2 Im X, a rational integer up to a unit, so the real closure prod p_i^(q_i), q_i = max of the two exponents of Q' at p_i, divides Re X or Im X, both non-zero and of modulus < |X|: **sum q_i L_i < (1/2) sum x_i L_i**. If {|c_a|, |c_b|} = {2, 1} (the half relation): N(Q') <= N(2X +- conj X) < 9 N(X): **sum (q_i^+ + q_i^-) L_i < 2 log 3 + sum x_i L_i**.
- (P3) |S| = 3 with one term from each column: Im T_S is the relation itself, so **T_S is a non-zero rational integer**; the real closure of G divides it and |T_S| < (sum |lam|) R: **sum (g_i - 2) L_i < log(sum |lam|)**, g_i = max of the two exponents of G at p_i. This is Lemma N*: g_i = 4 on a row constant on the three (re-signed) columns, 2 on a row with one zero and otherwise constant, 0 on a row with both signs; gcds of composite blocks are included automatically. (P3') Other triples: N(G) <= |T_S|^2 < (sum|c|)^2 R^2.
Every inequality is strict except P1. The engine generates all 4 x 41 splits per orbit (`r4_engine.py`, `partition_ineqs`).

**Lemma B (binomial group; proved in prose).** Each single-row statement of P2 at a row j (Q' contains pi_j^2 or c_j^2, X free of p_j) reads v^m = s·2^t modulo pi_j^2 with v_i = pi_i/c_i, s = +-1, t in {-1, 0, 1}. Products of powers of such statements at the same row are again valid (all v_i and 2 are units at pi_j). For a product with exponent vector m and X = prod pi_i^(m_i) (c_i^(-m_i) if m_i < 0): t = 0 gives p_j^2 | Im X (s = +1) or Re X (s = -1), so 2L_j < (1/2) log N(X); if all m_i are even, X = Y^2 and the coprime factors Re Y, Im Y (s = +1) or Re Y +- Im Y (s = -1) give 2L_j < (1/4) log N(X) (+ (1/2) log 2 for s = -1); if all m_i are divisible by 4 and s = +1, 2L_j < (1/2) log 2 + (1/8) log N(X) (factors of Re W^2, Im W^2). t != 0: p_j^2 | N(X - s 2^|t| conj X) < (2^|t|+1)^2 N(X). m = 0 and s·2^t != 1: p_j^2 divides 2, 1, 3, 5, 7 or 9, a contradiction (**"B0"**). Products: up to three base statements with exponents -2..2, |t| <= 3.

*Worked example of B0 (re-derived by hand).* K = [[-1,-1,-1,-1], [-1,-1,-1,0], [-1,-1,-1,0], [-1,1,0,-1]] (rows 2 and 3 equal: a composite block). Row 2 has its zero in column 4, so p_2^2 | n4. E2 gives n1 = n2 (mod p_2^2); columns 1 and 2 differ only in row 4, so c_4^4 = pi_4^4, i.e. v_4^4 = 1 (mod pi_2^2). E1+E2 gives 2n1 = n3 (mod p_2^2); columns 1 and 3 differ only in row 4 (-1 against 0): 2 c_4^4 = pi_4^2 c_4^2, i.e. v_4^2 = 2. Hence 4 = 1 (mod pi_2^2), p_2^2 | 3: impossible. 83 orbits close by one B0 statement alone (`r4_run_all.json`).

*Worked example of N* (re-derived by hand).* K = [[-1,-1,-1,-1], [-1,-1,-1,0], [-1,0,-1,-1], [-1,1,1,1]], relation E1-E2: 2n2 - n3 + n4 = 0, so T = 2A_2 - A_3 + A_4 is a non-zero rational integer. Row 1 is constant (-1) on columns 2,3,4, row 4 constant (+1), rows 2 and 3 have one zero and are otherwise constant. So p_1^4 p_2^2 p_3^2 p_4^4 | T while |T| < 4 R = 4 p_1^2 p_2^2 p_3^2 p_4^2: p_1 p_4 < 2, impossible.

**Lemma 8 (proved in prose; also in rev_half's bottom line).** If row j has its zero in an edge column, p_j = 1 mod 8. *Proof* (zero in column 3; column 4 is symmetric): E1+E2 gives n4 = 2 n1 (mod p_j^2). At pi_j each 2i n_x (x = 1, 4) is congruent to +-A_x or +-conj A_x, a unit times the square of a Gaussian integer, modulo pi_j; Z[i]/pi_j = F_p and -1 is a square there, so n4/n1 = 2 is a square mod p_j, i.e. p_j = +-1 mod 8, and p_j = 1 mod 4. Used as L_j >= log 16 at such rows (step 3f): **it closes none of the 500** (`r4_mod8.log`).

**Lemma R for m rows (LAST26 2.1(a,b), re-derived for four rows).** For a row j and a relation r put F_r = sum over the columns a of r with eps_a = K[j][a] != 0 of (-lam_a eps_a) prod_{i != j} X_i^(-eps_a K[i][a]). Then 2i E_r = c_j^4 Phi_r - pi_j^4 conj(Phi_r) with Phi_r = Q^2 F_r(u), Q = prod_{i != j} p_i, u_i = (pi_i/c_i)^2, so E_r = 0 gives F_r(u) = 0 mod pi_j^4 (no zero of row j in r) or mod pi_j^2 (one zero). Status: LAST26's proof read and followed; the identity tested on 14,000 (case a) and 34,000 (case b, the difference divisible by p_j^2) random instances with four rows, 0 failures (`r4_elim_test.log`).
**Lemma E2V (two-variable eliminants and their size; proved in prose).** g = Res_Z(F_1, F_2) (F's cleared of monomials; Z one of the other three variables, occurring in at least one F) is A F_1 + B F_2 with integer polynomials, so g(u_X, u_Y) = 0 mod pi_j^e, e = min(e_1, e_2). Strip a monomial factor; let dX, dY be the degrees, S the sum of |coefficients|, G = c_X^(2dX) c_Y^(2dY) g(u_X, u_Y) in Z[i]; |G| <= S p_X^dX p_Y^dY, pi_j^e | G. **G != 0 if one face of the Newton box (deg_X = 0, deg_X = dX, deg_Y = 0 or deg_Y = dY) carries exactly one monomial, with |coefficient| < 25**: reducing G modulo pi_X^2 (resp. c_X^2, pi_Y^2, c_Y^2) leaves that monomial times a unit, and p^2 does not divide a non-zero integer below 25. Then **e L_j <= 2 log S + 2 dX L_X + 2 dY L_Y**, used with log S <= ceil(log2 S) log 2. A constant g, |g| < 25, is a contradiction. (Sympy's resultant of two polynomials free of Z is 1 by convention and is not in the ideal; such Z are skipped.) Example (checked by hand): K = [[-1,-1,-1,-1], [-1,-1,0,-1], [-1,-1,1,1], [0,-1,-1,1]], row 1: F_1 = 1 + x4 - x2 x3^2, F_2 = x4 - 1 - x3^2 x4^2, Res_x3 = (x2 x4 - x2 - x4^3 - x4^2)^2; the face deg_x4 = 0 is the single monomial x2^2; this gives 4L_1 <= 8 log 2 + 4 L_2 + 12 L_4, which with two binomials closes the orbit.
**Groebner eliminants with an explicit identity (step 3h; the version LAST26 2.2 uses).** The resultant is often the square of the generator of the elimination ideal (example: for the three-prime orbit [[-1,-1,-1,-1],[-1,-1,0,1],[-1,1,1,-1]], first row, eliminating u_3: Res = (X^3 - X^2 - X + 2)^2 with X = u_2, while the Groebner generator is the cubic itself), and from h^2 = 0 mod pi_j^4 one only gets h = 0 mod pi_j^2, which halves the inequality. So h is taken from a lex Groebner basis of (F_1, F_2, 1 - T·prod X_i) over Q, and an identity mono·h = A F_1 + B F_2 is found by linear algebra over Q (A, B with exponents <= 3 in each variable) and **verified by expansion**; with D the common denominator of A, B, D·mono·h = (D A) F_1 + (D B) F_2 has integer cofactors, so h(u) = 0 mod pi_j^e whenever p_j does not divide D; h is used only if every odd prime factor of D is 3 mod 4. Size and non-vanishing as above (one variable: LAST26's Lemma V; two variables: the face criterion). (`r4_gelim.py`.)
**Factored eliminants (step 3g).** If g = prod h_k^(e_k), pi_j^e divides prod G_k^(e_k); each minimal valuation vector is a branch. Closing every branch of one eliminant: **0 of the 500** (`r4_elimfac.log`).

**Certificates (computed).** For each orbit: inequalities sum a_i L_i <= (<) r2 log 2 + r3 log 3 + r5 log 5 and L_i >= log 5. A certificate is a rational y >= 0 with mu = sum y_k a_k >= 0 and value sum y_k rhs_k - (sum mu_i) log 5 < 0, or = 0 exactly with a strict inequality in the support; log 2, log 3, log 5 are independent over Q, so "= 0" is decided on rationals. LP (scipy HiGHS) finds y; it is rationalised and **re-checked in exact arithmetic**, and the checker also regenerates every inequality of the certificate from the matrix (`r4_lp.py`, `r4_check.py`).

**Finite check (computed; pruning by floating LP).** If the region is bounded, rows are fixed one at a time (smallest LP upper bound first; bounds recomputed with the fixed values, margin 1e-7 in log), and every tuple of distinct primes 1 mod 4 that survives is tested exactly: all 16 choices of Gaussian primes, n_x = Im A_x, E1 and E2. No tuple satisfies E1 and E2. The pruning uses floating LP bounds, so this step is a computation, not an exact certificate (`r4_finite.py`, `r4_finite2.py`, `r4_finite*.json`).

**Prior art (cite; not reproduced except where said).**
- Long, `long/notes/rational-points.md`, "Theorem for the magic-square problem" (8 Dec 2026, AI-assisted, not peer reviewed): if all Gaussian exponents lie in {-k, 0, k} (true for a squarefree centre), the valuation matrix has rank four; lower ranks are in `valuation-rank.md`. It removes **all 1,234 orbits of rank <= 3**, among them the 144 of rank 3 with four distinct rows. Prior art, not reproduced.
- Schwarz, `schwarz/research/prime-support/three-block-squarefree.md`, Status and section 17: a centre supported on exactly three prime-power blocks with all local indices balanced or extreme is impossible. Our 1,090 orbits with at most three distinct rows are three-block systems in which one block is a product of two primes (a one-sided composite block). Section 17 is written for prime-power blocks pi^k; its listed block facts (primitivity of disjoint one-sided products, the residue of Theta^4 mod 16 for block norms 1 or 5 mod 8, conjugate divisibility) look valid for a one-sided product of two Gaussian primes, but the note does not state the composite case and I did not check it; `composite-blocks.md` gives composite block inequalities, not the three-block theorem. **So step 1a rests on Long's theorem; Schwarz's covers it only if section 17 extends to composite blocks (not checked).** Prior art, not reproduced. Our own tools close 1,063 of the 1,090 and 131 of the 144 (`r4_table2.log`).
- Long, `long/notes/balanced-directions.md` (12 Dec 2026, "proposed proof"): if at most two endpoint directions of each parity occur, no square. The first RANK4 run reproduced his finite check over the 36 sets (12 / 11 / 13, none survives; `r4_long.log`) with own code and applied the endpoint rule to our matrices: **290 rank-4 orbits are "balanced"**, verdict invariant under 2,400 random moves. Prior art; the finite check is reproduced, the proof is read, not re-derived.

## 3. Closures by tool (pipeline B, all orbits; `r4_run_*.json`, `r4_run.log`, `r4_run_Zp.log`)

| tool set | closes (all) | closes (rank 4) |
|---|---|---|
| binomials Z, Z', J and their products (no half, no N*) | 1,692 | 908 |
| + half relation | 2,176 | 1,210 |
| N* (P3 one-per-column) alone | 746 | 430 |
| all splits + binomial group | 3,001 | 1,864 |
| + Lemma R eliminants (resultants) | 3,021 | 1,884 |
| + finite check of bounded regions | 3,104 | 1,949 |
| + Groebner eliminants with verified identities | 3,166 | 2,000 |
| + finite check of regions bounded after that | 3,204 | 2,010 |

Certificates: 3,001 + 20 + 64 exact (`r4_check_all.log`: all pass, all regenerated); sizes 1 to 4 inequalities (453 / 934 / 1,070 / 544 for the 3,001); 5 have value exactly 0 and close by strictness. Inequality kinds used (with repetition): Bsq 3,485, P3real (N*) 1,792, P2eq (multi-row J) 1,234, Bqu 843, P2half 208, B0 143, Bt 2 (`r4_check.log`).

## 4. Kill tests

4.1 **Three primes** (`r4_kill3.log`; lists read as JSON data). On PATTERN's 384 three-prime orbits: binomials only close 74 of the 154 of `s4_initial_OPEN.json` and leave **exactly the 80 of `rev_sq/rq_survivors_80.json`**; + half relation closes 54 of those and leaves **exactly the 26 of `rh_half_survivors_26.json`**; all tools leave **exactly the 16 of `rh_survivors_16_after_Nstar_UNREVIEWED.json`**, plus 10 orbits outside the 80 (REV_HALF reports the same 16 + 10). **With eliminants (three rows give one-variable eliminants):** resultant eliminants close 0 of the 16 (the resultants are squares, see 3h), which is how the defect of the resultant version was found; Groebner eliminants with verified identities close 10 of the 16 by certificate (`r4_run_gelim_3.json`), and the other 6 have bounded regions (one prime <= 16, the others <= 181) and fall to an exact finite check (`r4_kill3f.log`: at most one tuple of primes per orbit satisfies the inequalities, none solves E1, E2). **So the pipeline closes all 16, the same verdict as LAST26** (whose certificates I did not read; LAST26 is itself unreviewed).
4.2 **Four primes against SQUEEZE** (`r4_vs_squeeze.log`): with binomials only, the closed set equals SQUEEZE's 1,692 size closures orbit by orbit (1,692 both, 0 disagreements).
4.3 **Random primes against first-order congruences** (`r4_cong.log`, `r4_cong_3000.log`): for an orbit closed by binomials alone no primes may satisfy the zero-row congruences sum_{x != c} lam_x n_x = 0 (mod p_j^2). 3,000 random samples per orbit (zero rows from {5, 13, 17, 29}, others below 200): **0 hits on the 1,692 closed orbits**; control: 137 hits on 4 of the 1,882 open orbits. The control shows the test can fire, but it fires rarely, so it is a weak test.
4.4 **Mechanism on true relations** (`r4_kill_mech.log`). Three-term relations with coefficients 1, 2 do not occur among the elements of C(M) for small M (none for the 258 products of two or three primes below 20,000, none for 200 random products of three or four primes below 400; `r4_real.log`), so the split mechanism was tested on the true relation n_c n_a + n_c n_b - (n_a + n_b) n_c = 0 among three random elements of C(M): 16,400 splits; T_S = -T_D always; gcd(S) and gcd(D) divide T_S in 16,394 of 16,394 (6 splits with T_S = 0, possible only because these coefficients are arbitrary); one-per-column sums real and divisible by the real closure 3,194 of 3,194; two-term shape (X one-sided, conjugate residuals) 6,000 of 6,000.
4.5 **Planted satisfiable systems** (`r4_planted.log`): K = [c, 0, c, c] gives n2 = 0, n1 = n3 = n4 and satisfies E1, E2 for every choice of primes. 80 such systems: **none closed**; 4,800 evaluations of their derived inequalities at random true primes, 0 violated (880 formally cancelling splits skipped, as the engine does).
4.6 **Certificates and mutations** (`r4_check.log`): 3,001 of 3,001 pass the exact checker and are regenerated from the matrix. Mutations: coefficient +1/2: 3,001 of 3,001 rejected; right side - (1/2) log 2: 3,001 of 3,001 rejected; a non-strict inequality marked strict: 109 of 109 rejected; halving one multiplier: 1,706 of 3,001 rejected, dropping one inequality: 2,452 of 2,548 rejected (the others are still valid certificates, checked exactly).
4.7 Lemma R identity: section 2.

## 5. What remains

Open after pipeline B: 394 orbits (354 of rank 4; 27 three-block orbits and 13 rank-3 orbits with four distinct rows, all covered by Long's rank theorem); after pipeline A: 319 (all rank 4). 43 of the open orbits have a bounded region and an unfinished finite check (`r4_bounded_open.log`); the other 351 have unbounded regions. Lists: `r4_FINAL_open_B.json`, `r4_FINAL_open_A.json`; per-orbit data (shape, bounded rows, LP upper bounds) in `r4_open_final.json`.

Shapes (rank, zeros, corner zeros, edge zeros) of the open orbits of pipeline B (a row has at most one zero, so free rows = 4 - zeros):

| shape (rank, zeros, corner zeros, edge zeros) | open orbits |
|---|---|
| (4, 2, 1, 1) | 90 |
| (4, 1, 0, 1) | 64 |
| (4, 2, 0, 2) | 63 |
| (4, 1, 1, 0) | 40 |
| (4, 3, 1, 2) | 36 |
| (4, 2, 2, 0) | 27 |
| (4, 0, 0, 0) | 18 |
| (3, 2, 0, 2) | 13 |
| (3, 2, 1, 1) | 8 |
| (4, 3, 0, 3) | 8 |
| (3, 0, 0, 0) | 6 |
| (3, 2, 2, 0) | 5 |
| (4, 3, 2, 1) | 5 |
| (3, 1, 0, 1) | 4 |
| (3, 3, 0, 3) | 4 |
| (4, 4, 2, 2) | 3 |

Three most common shapes (`r4_free.log` on the 475 unbounded orbits open before step 3h, `r4_free3.log` on the final list; both computed with the inequalities of steps 3a-3d, without 3h). In all of them **every prime is bounded above by some inequality and every prime occurs on some right side**: there is no prime that "no inequality bounds". What fails is contraction: the region in (log p_i) is unbounded, the recession cone {d >= 0 : a·d <= 0 for every inequality} is non-zero, and along it the primes of rows **without a zero** carry the largest share (before 3h, median largest share of log M on the cone 0.43 to 0.44 for free rows against 0.20 to 0.23 for zero rows).
- **(4, 2, 1, 1)**: two free rows, one corner zero, one edge zero (90 open). Example K = [[-1,-1,-1,-1], [-1,-1,-1,0], [-1,0,1,-1], [-1,1,-1,1]]: escaping direction d = (3/7, 0, 1/7, 3/7): the two free primes grow at equal rate, the corner-zero prime a third as fast, the edge-zero prime stays fixed; tight along d: two N* and two eliminant inequalities. *Idea:* with the edge-zero prime p_j fixed, its binomial and half relation are residue conditions modulo p_j^2 on u of the other primes, not sizes; branch over those finitely many residue classes and combine each with the eliminants at the two free rows.
- **(4, 1, 0, 1)**: three free rows, one edge zero (64 open). Example K = [[-1,-1,-1,-1], [-1,-1,-1,0], [-1,-1,1,-1], [-1,1,-1,1]]: d = (1/2, 0, 0, 1/2): two free primes grow together, the third free prime and the edge-zero prime stay fixed; tight: six N*, a half relation, eliminants. *Idea:* the bounded-t argument below at the two growing free rows, plus Lemma 8 and REV_HALF's quartic conditions at the edge-zero row as residue conditions.
- **(4, 2, 0, 2)**: two free rows, two edge zeros (63 open). Example K = [[-1,-1,-1,-1], [-1,-1,-1,0], [-1,-1,0,-1], [-1,1,-1,1]]: d = (1/2, 0, 0, 1/2), the two free primes grow together and both edge-zero primes stay fixed; tight: six N*, two half relations, eliminants. *Idea (the most promising, untested):* along such a direction the integer t of Lemma R(a) at a free row j is bounded, |t| <= 3 Q^2/p_j^2 with Q the product of the other three primes (the other free prime q grows like p_j, the rest are fixed). Then t_2 Phi_1 = t_1 Phi_2 at row j is an exact equation alpha·pi_q^4 + beta·p_q^2 + gamma·c_q^4 = 0 with alpha, beta, gamma from the fixed primes and finitely many (t_1, t_2): a quadratic in u_q, so u_q, hence p_q, lies in a finite set unless alpha = beta = gamma = 0. A rigorous version needs a quantitative form (how far the region may stray from the direction) and the degenerate case.

The 43 open orbits with bounded regions are a separate, purely computational remainder: their finite checks did not finish within 20,000 to 200,000 nodes.

**Is the rank-four case closable by these tools?** Not by these tools as they stand. They are all of the form "a non-zero integer built from the relation is divisible by a known ideal and smaller than a known bound", which gives inequalities homogeneous in log p_i up to constants; 311 rank-4 orbits (354 open, 43 of them bounded) keep a non-zero recession cone, and adding more inequalities of the same kind (resultant eliminants, Groebner eliminants, factored eliminants, p = 1 mod 8) removed 20, 62, 0 and 0 orbits, while finite checks of the regions that did become bounded removed 121. Bigger finite searches would shrink the 43 bounded cases; they cannot touch the unbounded ones. A closure needs an input that is not homogeneous in this sense, for instance the bounded-t equations above (exact equations with finitely many coefficient choices) or local conditions that are not sizes.

## Not done

- No hostile review of any lemma; P0, P, B, E2V and the use of Lemma R for four rows are one agent's prose.
- Schwarz's three-block theorem was not checked for composite blocks; step 1a therefore rests on Long's rank theorem (prior art).
- Long's rank theorem and balanced-directions proof: read at their statements only (balanced directions: finite check reproduced in the first run).
- LAST26's substitution Lemma S was not ported. Groebner eliminants were computed only for E1, E2 at each row (the same ideal as any other pair) with cofactor exponents <= 3; a larger box might find identities for more h. Eliminants were not combined across rows.
- The finite check uses floating LP bounds for pruning; 43 open orbits have bounded regions whose check did not finish within the node limit (a C implementation or a smarter order would likely finish many of them).
- The bounded-t idea of section 5 is a proposal, not tested.
- Second-order conditions (modulo pi_j^4 at zero rows) and the quartic residue conditions of REV_HALF were not used.

## Files (all in <workspace>/outputs/rank4/; python3 -I; nothing from the untrusted folders was run)

- `r4_enum.py` / `.log`, `r4_orbits.json`, `r4_long.py` / `.log`, `r4_orbits_long.json`: enumeration and Long's tests (first RANK4 run, reused after checking the full list against SQUEEZE's). `r4_core.py`, `r4_close.py`, `r4_close.log`: the first run's engine, which stopped with an error; superseded, not used.
- `r4_engine.py` (Lemmas P, B), `r4_lp.py` (LP, exact certificates, checker), `r4_elim.py` (Lemma R, E2V), `r4_gelim.py` (Groebner eliminants with verified identities), `r4_elimfac.py`, `r4_mod8.py`, `r4_finite.py`, `r4_finite2.py`, `r4_finite3.py`: the engine.
- `r4_run.py` and `r4_run_{Zp,Zp_half,Nstar,all}.json` (certificates), `r4_run_elim.py` / `.json` / `.log`, `r4_run_gelim_4.json`, `r4_run_gelim_3.json`, `r4_run_elimfac.json`, `r4_run_mod8.json`, `r4_finite.json`, `r4_finite2.json`, `r4_finite3.json`: results. Final open lists: `r4_FINAL_open_A.json` (319), `r4_FINAL_open_B.json` (394); `r4_open_final.json` holds the per-orbit data of the 577 open after step 3d. `r4_run.log` holds an earlier Zp run in which the binomial group still used half-relation statements; the Zp numbers above are from `r4_run_Zp.log`.
- `r4_table.py`, `r4_table2.py` / `.log`: the tables. `r4_shapes.py`, `r4_free.py`, `r4_free3.py` and logs: section 5.
- Kill tests: `r4_kill3.py`, `r4_kill3e.py`, `r4_kill3f.py`, `r4_kill_mech.py`, `r4_real.py`, `r4_cong.py`, `r4_planted.py`, `r4_check.py`, `r4_check_all.py`, `r4_elim_test.py`, with logs; `r4_vs_squeeze.log`, `r4_p0check.log`.
