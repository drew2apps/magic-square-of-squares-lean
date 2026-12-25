> Integrator's note (INT095, agent PACK3, 24 December 2026; written with Claude, an AI model): the report of the separate hostile AI review REV_SQ (not peer review), copied from `<workspace>/rev_sq/rev_sq.md` (sha256 0799783eba8e516cc29d7fe2c678aa59ff18298d307887437c44de1218677b0e), unedited except that machine paths are replaced by `<workspace>/`. It judged SQUEEZE's `squeeze.md` section 3 (Lemma I, Lemma Z, Lemma Z′, Proposition Q, the types of section 3.4) with its certificates, as it stood at 07:37 UTC on 24 December 2026; its section 6 is an exploratory lead (the half relation, "Lemma H"), which became link 3 after the review REV_HALF. Where its findings went: Remarks 1, 4, 5 and 6 of its section 4 and remark 2 of its section 2.3 (strict inequalities) are applied word for word in `THREE_PRIMES_SQUAREFREE.md` section 4, marked `[rev_sq ..., applied:]`. Remarks 2 and 3 (how SQUEEZE counted its 108 and 48) and 7, 8 (SQUEEZE's types and class-1 profile) concern parts of `squeeze.md` that the folder does not restate: not applied, for that reason. Its certificate files `rq_closed_74_certificates.json` and `rq_half_closed_54_certificates.json` are the committed data of links 2 and 3 (`data/link2_certificates_74.json`, `data/link3_certificates_54.json`, byte for byte). Its main programs are in [checks/rev_sq/](checks/rev_sq/README.md); the rest of its record (logs, outputs and further scripts) is not in the repository. The folder it bears on: `experiments/centre_primes/nine_three_primes_squarefree/`.

Written with Claude (an AI model)

# REV_SQ: hostile review of SQUEEZE section 3 (Lemma I, Lemma Z, Lemma Z', Proposition Q, types)

Agent REV_SQ, research program of Drew Carlson. 2026-12-24, 07:37 to 08:30 UTC. One agent; my own code has not been reviewed by anyone. Nothing was pushed, published or sent. No novelty is claimed. Reviewed: `squeeze/squeeze.md` as it stood at 07:37 UTC (43,020 bytes), sections 3.1 to 3.4, and the certificates `s9_union_OPEN.json`, `s15_square_OPEN.json`, `final_open_orbits*.json` read as data. I did not run, import or copy SQUEEZE's code. Every number below comes from the scripts beside this file (python3 -I, numpy, scipy; the deciding steps in rational and integer arithmetic).

## BOTTOM LINE

- **Lemma I (first-order cancellation): HOLDS.** Re-derived from scratch (section 2.1): same exponents m_i, same sign s, and the congruence holds modulo pi_j^2 and conj(pi_j)^2, which is what Lemma Z' needs. Units, the prime 2, M0 and the choice of conjugates cannot change s. Tests with own code: 2,543,520 integer comparisons on arbitrary Gaussian primes, 0 mismatches; on real data (4,712 values M = pqr up to 600,000, C(M) found by brute force) 1,017,792 tests modulo p^2, of which 17,314 with the hypothesis true, 0 mismatches in either direction; and a formula-free comparison on all 356 orbits (the true relations modulo p_j and p_j^2 against the binomials): identical solution sets.
- **Lemma Z (size, modulo p): HOLDS.** Proof written out in section 2.3. The integers are never zero, B is primitive whatever the signs and sizes of the m_i, the constants are right (the inequalities are even strict). 106,048 positive instances on arbitrary primes and 137,646 on real data: no inequality violated.
- **Lemma Z' (size, modulo p^2): HOLDS.** Passing to p_j^2 is legitimate and the factors are pairwise coprime (section 2.3). 8,482 positive instances on arbitrary primes and 17,314 on real data: no inequality violated, and p_j^2 always sits in a single factor.
- **Proposition Q: HOLDS, as a computed statement on top of the three lemmas and of PATTERN's list.** My own implementation gives 64 orbits closed with Z and 74 with Z' among PATTERN's 154 open orbits, 12 resp. 13 classes entirely: orbit by orbit **0 disagreements** with SQUEEZE, and the same 80 (resp. 90) survivors as its two lists. Every closure has an exact certificate (rational weights; the final comparison of a power of 2 with a power of 5 is done in integers). All 138 of SQUEEZE's certificates pass my checker: every binomial lies in the lattice of its own row (no combination across moduli) and the support re-certifies exactly. No triple of primes below 2000 satisfies the binomials of a closed orbit or the chain of any certificate; the controls do have triples; 10 of 10 mutations are noticed.
- **No error found.** Remarks on wording in section 4; none changes a count.
- **Exploratory, outside the order, unreviewed (section 6):** a row with a zero in an edge column carries a second first-order relation that neither SQUEEZE nor Lemma I uses (the monomial equals ±1/2 instead of ±1). With its size bound p_j <= 3·prod p_i^|m_i| the same certificate machinery closes 54 of the 80 survivors, leaving 26 orbits in 4 classes. Proof of ten lines, integer tests, exact certificates, one implementation: treat as a lead until it has had its own hostile review.

**The statement I would sign.** Let M = M0·p·q·r with p, q, r distinct primes 1 mod 4 and no prime 1 mod 4 in M0. *Inherited from PATTERN as reviewed by REV_PAT (of this I recounted only the orbit list: 356 orbits of rank 3, 28 of rank 2):* a 3x3 magic square of nine distinct squares with centre M^2 gives Gaussian primes above p, q, r and a pattern matrix K satisfying E1, E2 which, up to PATTERN's symmetries, is one of 356 representatives, 202 of which (12 classes) PATTERN excludes. *Proved in prose here (Lemmas I, C, Z, Z') and computed twice independently (SQUEEZE; this review, with exact certificates):* 74 further representatives have no solution. **Hence the square lies on one of 80 orbits in 14 classes:** (0,1,1,2) coset +1: 12 orbits; (1,2,1,2) coset -1: 12; (1,2,1,2) coset +1: 12; and 4 orbits each in (1,2,2,3) -1, (1,2,2,3) +1, (1,3,2,2), (1,2,3,4) -1 and +1, (1,3,2,4) -1 and +1, (1,4,2,3) -1 and +1, (2,3,1,4) -1 and +1. List: `rq_survivors_80.json` (the same set as SQUEEZE's `final_open_orbits.json`). Using only the congruences modulo p (Lemma Z): 90 orbits in 15 classes (the above, plus the 8 orbits of (1,2,1,3) and two more of (0,1,1,2) +1). This is a statement about exactly three primes 1 mod 4, each to the first power; it says nothing about more primes, and it is not "p·q·r is impossible".

Status words: the lemmas are prose proofs written by one AI agent and re-derived by a second (this file); no person has read them. The orbit-by-orbit part is computed, by two independent implementations.

## 1. What was checked, in numbers

| # | check (own code) | result | log |
|---|---|---|---|
| 1 | Binomials of every row derived two ways: leading terms of u_j·(E1 or E2) as Laurent polynomials, and SQUEEZE's closed formula for (m, s) | identical on all 356 orbits (assertion in `rq_core.system`) | rq_propQ_R3.log |
| 2 | Lemma I on integers, arbitrary Gaussian primes: "p_j^l divides lam_a·n_a + lam_b·n_b" against "p_j^l divides Re(B)Im(B), resp. (Re B - Im B)(Re B + Im B)", l = 1, 2; all sign patterns, all conjugate choices; exhaustive in the primes below 100 plus 60,000 random cases with a small modulus prime | 2,543,520 comparisons, 106,048 positive modulo p, 8,482 positive modulo p^2, **0 mismatches**; 0 inequalities of Z or Z' violated; p^2 never split over two factors; no factor ever zero | rq_lemma_tests.log |
| 3 | Planted binomials: choose (m, s), search primes satisfying it modulo p_j^2, confirm on the integers n_a, n_b | 13,486 planted instances, 0 failures | rq_lemma_tests.log |
| 4 | Real data: every M = pqr <= 600,000 (4,712 values), C(M) by brute force over x^2 + y^2 = M^2 (13 elements each, 61,256 in all, labelled by patterns); every pair of elements, every row where both patterns are non-zero, both signs | modulo p^2: 1,017,792 tests, hypothesis true in 17,314, conclusion true in the same 17,314, **0 mismatches**; modulo p: 137,646 hypothesis instances, 0 mismatches; 154,960 size inequalities evaluated on these real instances, 0 violated | rq_realdata.log |
| 5 | Unit, M0, associates: Im(alpha^2) for alpha = i^t·M0·(...) equals (-1)^t·M0^2 times the value without them; k -> -k changes the sign; associates of pi_j change nothing; C(M0·M') = M0^2·C(M') by brute force | 20,000 cases, 0 failures; 120 brute-force checks, 0 failures | rq_unit.log, rq_realdata.log |
| 6 | Formula-free end-to-end: the true relations n1 + n2 - n3 = 0, n1 - n2 - n4 = 0 modulo p_j and p_j^2 (integers n_a computed from K; no binomial, no Lemma I) against the binomials, as sets of (ordered triple of primes, conjugate choice), all 356 orbits | primes below 200: identical sets on 356 of 356 orbits at both levels (64,862 solutions modulo p, 2,456 modulo p^2 in total); primes below 600: the same, 471,353 and 29,824 solutions | rq_endtoend_200.log, rq_endtoend_600.log |
| 7 | Proposition Q recomputed: 154 open orbits, Z and Z', combinations in [-3,3] and in [-6,6] | 64 and 74 closed in both runs; per class identical to SQUEEZE's table; 0 disagreements orbit by orbit; 0 closures without an exact certificate; 0 orbits closed by Z but not by Z' | rq_propQ_R3.log, rq_propQ_R6.log |
| 8 | SQUEEZE's 64 + 74 certificates read as data | every binomial in the lattice of its own row: 64 of 64, 74 of 74; exact re-certification on their support: 64 of 64, 74 of 74; chain lengths 50 + 14 and 48 + 26, largest exponent 3 (once) resp. 4, as SQUEEZE says | rq_kill_2000.log |
| 9 | Kill test S1: all base binomials of an orbit, primes 1 mod 4 below 2000 (147 primes, 3,111,990 ordered triples, 4 conjugate choices) | closed orbits: **no triple** (64 modulo p, 74 modulo p^2). Controls: 84 of the 90 orbits left by Z have triples modulo p; 20 of the 80 left by Z' have triples modulo p^2. Below 300: 67 of 90, the number SQUEEZE reports | rq_kill_2000.log, rq_kill_300.log |
| 10 | Kill test S2: the chain of binomials of each certificate (mine: 64 + 74; SQUEEZE's: 64 + 74) | **no triple below 2000 for any chain.** Control: the same chains with one binomial removed have triples in 141 of 142 cases (modulo p) and 114 of 175 (modulo p^2) | rq_kill_2000.log |
| 11 | Combinations are sound: each binomial used in any certificate is implied by the base binomials of its row on every triple | 2,532 implications, 15,481,272 hypothesis instances, 0 failures | rq_kill_2000.log |
| 12 | Random chains of 2 or 3 binomials (not from any K), primes below 700: the size method must not call infeasible a chain that has prime solutions | 1,500 chains at 2 levels: "closed, with solutions" 0 times; open with solutions 1,268 + 187; closed without 131 + 429; 89,920 inequalities evaluated on actual solutions, 0 violated | rq_extra.log |
| 13 | Mutations of ten SQUEEZE certificates (sign flipped, or one exponent changed by 1) | 10 of 10 noticed twice over: not in the lattice of the row, and explicit triples satisfy the row's base binomials but not the mutant | rq_kill_2000.log |
| 14 | Verdict on images under PATTERN's symmetries (row signs, row permutations, the two role moves) | 616 random images of the 154 representatives: 0 differences; all 29,568 matrices of their orbits: 0 differences | rq_extra.log, rq_fullorbit.log |
| 15 | Orbit list recounted from scratch (rows with at most one zero, columns non-zero and pairwise different up to sign) | 356 orbits of rank 3 (65,664 matrices), 28 of rank 2; PATTERN's 356 representatives hit 356 different orbits; the 154 open ones cover 29,568 matrices (SQUEEZE's figure) | rq_orbits.log |
| 16 | Types of section 3.4, by the rule of D3 | (2,1,0): 75 / 20 / 8; (2,0,1): 84 / 44 / 24; (1,1,1): 94 / 56 / 32; (1,0,2): 92 / 34 / 16; (0,0,3): 11 / 0 / 0 (all, open in pattern.md, open now): **identical to SQUEEZE's table**; the ten orbits that need Z' are all of type (1,0,2) | rq_extra.log |
| 17 | Lemma Z, Z' with exponents up to 4 (certificates use combinations up to \|m_i\| = 4; checks 2 and 12 stop at 2) | 302,400 cases, 14,044 positive modulo p and 1,381 modulo p^2 (11,248 with an exponent 3 or 4, 4,080 in the all-even case): 0 bounds violated (strict form), p_j^l always in exactly one factor, B always primitive, no factor zero | rq_bigexp.log |

## 2. The proofs, written out for checking

### 2.0 Setting (inherited) and notation

p_1, p_2, p_3 are distinct primes 1 mod 4; pi_j is a Gaussian prime with pi_j·conj(pi_j) = p_j; u_j = (pi_j/conj(pi_j))^2, an element of Q(i) of absolute value 1. K is a 3x4 matrix with entries in {-1, 0, 1} and at most one zero in each row. Z_a = prod_j u_j^(K[j][a]) for a = 1..4, and the hypothesis is

    E1:  Im Z_1 + Im Z_2 - Im Z_3 = 0,        E2:  Im Z_1 - Im Z_2 - Im Z_4 = 0.

(PATTERN: a square with centre (M0·p_1p_2p_3)^2 gives such data, with steps n_a = M^2·Im Z_a.) For |Z| = 1, Im Z = (Z - 1/Z)/(2i).

Fix a row j. Let v be the pi_j-adic valuation of Q(i): v(pi_j) = 1, v(conj(pi_j)) = 0 (pi_j and its conjugate are not associate because p_j is odd), so v(u_j) = 2, v(u_i) = 0 for i != j, v(2) = v(i) = 0. Congruences modulo pi_j^k are congruences in the valuation ring of v.

**Why units, 2, M0 and conjugates are harmless.** (a) Units: alpha_a = unit·M0·prod pi_j^(1+k_j)·conj(pi_j)^(1-k_j) gives alpha_a^2/M^2 = ±prod u_j^(k_j). A minus sign is absorbed without leaving the monomials, because -Im Z = Im(1/Z): the step is M^2·Im of the monomial with pattern -k. So each Z_a in E1, E2 is exactly a monomial with no unit in front, and the proof below never sees a unit; s cannot depend on one. The price is that the sign of each column of K matters, which is why PATTERN enumerates all signs. (b) An associate of pi_j gives the same u_j (i·pi/conj(i·pi) = -pi/conj(pi), squared). (c) Replacing pi_i by its conjugate replaces u_i by 1/u_i and row i of K by its negative: for i != j the factor u_i^(m_i) of Lemma I is unchanged; for i = j the lemma becomes its own complex conjugate. (d) M0 and the prime 2 do not occur in E1, E2 at all; 2i is a unit at pi_j. (e) Of the primes only this is used: p_j is odd and different from the other two.

### 2.1 Lemma I

**Statement.** Let row j have its zero in column c. Let (columns; lambda) be one of E1 = ((1,2,3); (1,1,-1)), E2 = ((1,2,4); (1,-1,-1)) containing c, and a, b its other two columns, with eps_a = K[j][a], eps_b = K[j][b] (both ±1). Put m_i = -eps_a·K[i][a] + eps_b·K[i][b] for i != j and s = -(lambda_a·eps_a)(lambda_b·eps_b). Then

    prod_{i != j} u_i^(m_i) = s   modulo pi_j^2  and modulo conj(pi_j)^2.

**Proof.** Write Z_x = u_j^(eps_x)·R_x with R_x = prod_{i != j} u_i^(K[i][x]), a unit at pi_j (x = a, b, c; eps_c = 0). Then u_j·(Z_x - 1/Z_x) = u_j^(1+eps_x)·R_x - u_j^(1-eps_x)/R_x, and

- eps_x = +1: this is u_j^2·R_x - 1/R_x = -1/R_x modulo pi_j^4;
- eps_x = -1: this is R_x - u_j^2/R_x = R_x modulo pi_j^4;
- eps_x = 0: this is u_j·(R_x - 1/R_x) = 0 modulo pi_j^2.

In the first two cases the value is -eps_x·R_x^(-eps_x). Multiply the relation sum_x lambda_x·(Z_x - 1/Z_x) = 0 by u_j: lambda_a·eps_a·R_a^(-eps_a) + lambda_b·eps_b·R_b^(-eps_b) = 0 modulo pi_j^2. Multiply by the unit lambda_a·eps_a·R_b^(eps_b) and use (lambda_a·eps_a)^2 = 1: R_a^(-eps_a)·R_b^(eps_b) = -(lambda_a·eps_a)(lambda_b·eps_b) = s. The left side is prod u_i^(-eps_a·K[i][a] + eps_b·K[i][b]). For conj(pi_j): complex conjugation is an automorphism of Q(i) that exchanges pi_j and conj(pi_j) and sends each u_i to 1/u_i; applied to the congruence it gives prod u_i^(-m_i) = s modulo conj(pi_j)^2, and inverting both sides (s = 1/s) gives the claim. QED

**In integers.** n_x = (M^2/(2i·u_j))·u_j·(Z_x - 1/Z_x), and M^2/u_j = M0^2·prod_{i != j} p_i^2·conj(pi_j)^4 is a unit at pi_j. So p_j^2 | n_c, p_j does not divide n_a·n_b, and for l = 1, 2: p_j^l | lambda_a·n_a + lambda_b·n_b if and only if the binomial holds modulo pi_j^l. This equivalence is what checks 2, 4 and 6 test. A zero in column 1 or 2 lies in both E1 and E2 and gives two binomials; a zero in column 3 or 4 gives one. (The relations 2n_1 = n_3 + n_4 and 2n_2 = n_3 - n_4 give nothing new for a corner zero and, for an edge zero, a relation with a coefficient 2, which is not a binomial; SQUEEZE does not use it and nothing in sections 1 to 5 does. Section 6 explores it.)

**Two degenerate outcomes** (neither occurs on the 154 open orbits). If the two leading monomials coincide and add, the relation reads 2X = 0 with X a unit: impossible. If they coincide and cancel, the relation is empty. In my runs neither occurs on any of the 356 orbits.

### 2.2 Lemma C (combinations)

If prod u_i^(m_i) = s and prod u_i^(m'_i) = s' modulo the same pi_j^l, then prod u_i^(a·m_i + b·m'_i) = s^a·s'^b for all integers a, b, because the units modulo pi_j^l form a group. So the binomials of one row form a lattice with a sign character, and every non-zero element is a binomial. A combination with exponent vector 0 and sign -1 reads 1 = -1 modulo an odd prime: the orbit then has no solution at all (this happens on 15 orbits that PATTERN had already closed, on none of the 154). Congruences modulo different primes cannot be combined, and in neither implementation are they (check 8 for SQUEEZE's certificates; in mine the lattice is built row by row).

### 2.3 Lemmas Z and Z'

**Statement.** Let (m_i)_{i != j} be non-zero, s = ±1, l = 1 or 2, and prod u_i^(m_i) = s modulo pi_j^l. Put beta_i = pi_i if m_i > 0 and conj(pi_i) if m_i < 0, and B = prod beta_i^|m_i| (over the i with m_i != 0). Then

- (i) s = +1: p_j^l divides Re(B) or Im(B), and p_j^l < prod p_i^(|m_i|/2);
- (ii) s = -1: p_j^l divides Re B - Im B or Re B + Im B, and p_j^l < sqrt(2)·prod p_i^(|m_i|/2);
- (iii) s = +1 and all m_i even: with C = prod beta_i^(|m_i|/2), p_j^l divides one of Re C, Im C, Re C - Im C, Re C + Im C, and p_j^l < sqrt(2)·prod p_i^(|m_i|/4).

l = 1 is Lemma Z, l = 2 is Lemma Z'. By Lemma I the equations give the binomials modulo pi_j^2, so l = 2 is available for every binomial and, by Lemma C, for every combination.

**Proof.** Step 1. u_i^(m_i) = (beta_i/conj(beta_i))^(2|m_i|) for either sign of m_i, so the monomial is B^2/conj(B)^2. N(B) = prod p_i^|m_i| is prime to p_j, so conj(B) is a unit at pi_j and pi_j^l divides B^2 - s·conj(B)^2 in Z[i].

Step 2. B^2 - conj(B)^2 = 4i·Re(B)·Im(B) and B^2 + conj(B)^2 = 2·(Re B - Im B)(Re B + Im B). Let N be the rational integer Re(B)·Im(B) for s = +1, (Re B - Im B)(Re B + Im B) for s = -1. Since pi_j does not divide 2, pi_j^l divides N; N is real, so conj(pi_j)^l divides N too, and the two primes are not associate: p_j^l divides N.

Step 3 (B is primitive). By unique factorisation the Gaussian primes dividing B are the beta_i, up to associates. A rational prime q dividing B would be 2 (impossible, N(B) is odd), or inert (impossible, N(B) is a product of primes 1 mod 4), or some p_i, and then both pi_i and conj(pi_i) would divide B; but only one of them is among the beta's, and the beta's of different rows have different norms. This holds whatever the signs of the m_i and for |m_i| = 2, 3, 4: a power of one beta_i never contains the conjugate prime. So gcd(Re B, Im B) = 1. N(B) = (Re B)^2 + (Im B)^2 is odd, so Re B and Im B have opposite parity, Re B ± Im B are odd, and gcd(Re B - Im B, Re B + Im B) divides gcd(2·Re B, 2·Im B) = 2, hence equals 1.

Step 4 (nothing vanishes). If Re B = 0 or Im B = 0, coprimality forces |B| = 1, but N(B) >= 5 because m != 0. If Re B = ±Im B then N(B) is even. So B is not real, not imaginary and not on a diagonal.

Step 5. p_j^l divides a product of two coprime integers, so it divides one of them (for l = 1 because p_j is prime, for l = 2 by coprimality), and that one is not zero: p_j^l <= |factor|. In (i) |Re B| and |Im B| are < |B| = prod p_i^(|m_i|/2), strictly, because the other coordinate is not zero. In (ii) |Re B ± Im B| <= sqrt(2)·|B| with equality only for |Re B| = |Im B|, which is excluded.

Step 6 (iii). B = C^2, so Re B = (Re C - Im C)(Re C + Im C) and Im B = 2·Re(C)·Im(C). Steps 3 and 4 apply to C (C is not a unit because m != 0). The four integers Re C, Im C, Re C - Im C, Re C + Im C are pairwise coprime: gcd(Re C ± Im C, Re C) = gcd(Im C, Re C) = 1, the same with Im C, and the last pair as in step 3. p_j is odd, so p_j^l divides one of the four, each non-zero and of absolute value < sqrt(2)·|C|. QED

**Remarks.** (1) For s = -1 and all m_i even there is no further factorisation (Re B ± Im B = x^2 ± 2xy - y^2 for C = x + iy), only p_j = 1 mod 8; SQUEEZE claims none. (2) SQUEEZE writes "<=" in two of the three bounds; "<" is true, and the weaker form is what both implementations use. (3) SQUEEZE's parenthesis "Lemma I holds modulo pi_j^2 (it is p_j^2 | n_c)" is right but terse: the point is that the terms dropped in the proof of Lemma I are 0 modulo pi_j^2 (the zero column) or modulo pi_j^4 (the other two), so nothing of order pi_j^2 is lost.

### 2.4 Proposition Q: what is proved and what is computed

For a matrix K: take the binomials of every row with a zero (Lemma I), all combinations inside each row (Lemma C; coefficients in [-3,3], a finite subset, which can only weaken the test), and turn each (m, s) with m != 0 into the inequality of Lemma Z' in L_i = log p_i:

    s = +1, some m_i odd:   2·L_j <  sum |m_i|/2·L_i
    s = +1, all m_i even:   2·L_j <= (1/2)·log 2 + sum |m_i|/4·L_i
    s = -1:                 2·L_j <= (1/2)·log 2 + sum |m_i|/2·L_i

together with L_i >= log 5 (with L_j in place of 2·L_j for Lemma Z). **Certificate:** non-negative rationals y_k such that w = sum y_k·(coefficient vector of inequality k) has no negative entry and 5^(sum of the w_i) > 2^(sum of y_k·a_k), a_k = 0 or 1/2 being the constant of inequality k. Then sum_i w_i·L_i <= (sum y_k·a_k)·log 2 by adding the inequalities, and sum_i w_i·L_i >= (sum w_i)·log 5 by the lower bounds: a contradiction, so K has no solution. My checker verifies w >= 0 in rational arithmetic and the last comparison in integers after clearing denominators; the weights come from a floating-point linear programme, but nothing floating-point enters the check. A solution for another matrix of the orbit is carried to a solution for the representative by PATTERN's symmetries, so closing the representative closes the orbit.

Proved in prose: the three lemmas, Lemma C, and the validity of a certificate. Computed: the binomials of each K, the lattice, the weights, and the fact that a certificate exists for exactly 74 of the 154 (`rq_closed_74_certificates.json`). "No certificate" for the other 80 proves nothing and is not used.

**Three closures by hand.**

1. SQUEEZE's worked example, K = [[-1,-1,-1,-1],[-1,0,-1,1],[0,-1,-1,1]], class (2,2,1,3). Row 2, zero in column 2, E1 with a = 1, b = 3: eps_a = eps_b = -1, m_i = K[i][1] - K[i][3] = (0 for row 1, 1 for row 3), s = -(1·(-1))·((-1)·(-1)) = +1: u_3 = 1 modulo pi_2, so p_2 | x_3·y_3 and p_2 < sqrt(p_3). Row 3, zero in column 1, E1 with a = 2, b = 3: m = (0 for row 1, 1 for row 2), s = +1: p_3 < sqrt(p_2). Together p_2 < p_2^(1/4). I agree with SQUEEZE's text line by line (the second binomial at row 2, which gives u_1^2 = -1, is also right and not needed).
2. The weakest certificate with Z, K = [[-1,-1,0,-1],[-1,0,-1,1],[0,-1,-1,-1]], class (1,3,1,2). Row 1 (zero in column 3): u_2/u_3 = -1, so p_1 < sqrt(2·p_2·p_3). Row 2 (zero in column 2): u_1/u_3 = +1, so p_2 < sqrt(p_1·p_3). Row 3 (zero in column 1; checked directly: n_4 = -n_2 modulo p_3^2 with patterns (-1,0,-1) and (-1,1,-1) gives u_2 = -1): p_3 < sqrt(2·p_2). Then p_2^2 < p_1·p_3 < sqrt(2·p_2·p_3)·p_3 gives p_2 < 2^(1/3)·p_3, and p_3 < sqrt(2·p_2) then gives p_3 < 2^(4/3) < 5. Weights 1/6, 1/3, 1/2.
3. One of the ten that need Z', K = [[-1,-1,-1,0],[-1,0,-1,-1],[-1,1,0,1]], class (1,2,1,3). Binomials: u_2·u_3^2 = 1 at row 1; u_3 = 1 and u_1·u_3^2 = 1, hence u_1 = 1, at row 2; u_1^2·u_2 = 1 at row 3. With Z': L_2 < L_1/4, L_3 < L_1/2 + L_2/4, L_1 < L_2/4 + L_3/2, hence L_1 < (11/32)·L_1, as SQUEEZE writes. With Z the same three give only L_1 < L_1 + L_2: no contradiction, and indeed (p_1, p_2, p_3) = (109, 5, 61) satisfies all four base binomials modulo p (`rq_extra.log`).

## 3. The kill tests in detail

**(a) Positive controls.** The method never closed anything that has solutions: not on the 154 orbits (check 9), not on 1,500 random chains that are tied to no K (check 12: 1,268 + 187 chains with explicit prime solutions, all left open by the size test), not on the sub-chains of the certificates (check 10). For each of the 74 closed orbits no triple of primes below 2000, with any choice of conjugates, satisfies the chain of its certificate, nor the full set of its base binomials (modulo p for the 64, modulo p^2 for the 74). For the worked example this is the statement that no primes p_2, p_3 below 2000 have p_2 | x_3·y_3 and p_3 | x_2·y_2.

Power of these enumerations. Modulo p the control is strong: 84 of the 90 orbits that Z leaves have triples below 2000. Modulo p^2 it is weaker, but no longer empty as it was below 300: 20 of the 80 open orbits have triples below 2000 (for example (13, 5, 313) for K = [[-1,-1,-1,-1],[-1,-1,1,0],[-1,1,-1,-1]]), and 114 of 175 sub-chains do. For the ten orbits that need Z' (`rq_ten.log`): each single binomial of their chains has between 5,220 and 21,940 solutions modulo p^2 below 2000, 20 of the 30 chains with one binomial removed have solutions, the full chains have none; and for 4 of the ten the base binomials have triples modulo p, which confirms that Z alone cannot close those. So the enumeration is not blind on the ten, but it is thin (a few solutions per sub-chain), and in some cases empty for a reason of size alone: in example 3 the binomials of rows 1 and 2 force p_1 > 625 and p_3 > p_1^(15/8) > 1.7·10^5. The ten rest mainly on section 2.3, on the 8,482 + 17,314 + 1,381 instances where a congruence modulo p_j^2 was tested against its inequality, and on the exact certificates.

**(b) Mutations.** Ten of SQUEEZE's certificates, one binomial each altered (five signs flipped, five exponents changed by one): all ten are rejected by the lattice test, and for all ten there are thousands of triples below 2000 that satisfy the base binomials of the row but not the mutant, so the integer side notices too (`rq_kill_2000.log`, last block).

**(c) The orbits PATTERN closed (`rq_c.log`).** Of PATTERN's 202 closed orbits the size method closes 108 with Z (93 by inequalities, 15 by a combination reading 1 = -1) and 148 with Z' (133 + 15). SQUEEZE's "172 on all 356, of which 108 PATTERN-closed" is reproduced (64 + 108). By PATTERN's closing method, primes below 2000:

| PATTERN's closure | orbits | closed by size, Z / Z' | not closed, explicit triple satisfies every binomial, mod p / mod p^2 | not closed, no triple found, Z / Z' | no row with a zero |
|---|---|---|---|---|---|
| rank 0 curve (including the three classes closed in the final pattern.md) | 116 | 46 / 80 | 48 / 16 | 20 / 18 | 2 |
| all solutions degenerate (addition formula) | 44 | 38 / 44 | 0 / 0 | 6 / 0 | 0 |
| all solutions degenerate (discriminant 0) | 12 | 8 / 8 | 4 / 4 | 0 / 0 | 0 |
| discriminant 3 times a square | 30 | 16 / 16 | 14 / 8 | 0 / 6 | 0 |
| total | 202 | 108 / 148 | 66 / 28 | 26 / 24 | 2 |

So on 48 orbits that PATTERN closed by a rank 0 curve (66 over all methods) the first-order conditions modulo p are satisfied by explicit small primes, for example (5, 17, 13) for K = [[-1,-1,-1,0],[-1,-1,0,-1],[-1,1,0,1]]; modulo p^2 the numbers are 16 and 28. This is not a contradiction: first-order solubility at the three primes is far from solubility. No conflict in the other direction can show, since no solution is known anywhere.

## 4. Remarks on SQUEEZE's text (none changes a verdict or a count)

1. "A combination reading 1 = -1 ... does not occur" is true on the 154 open orbits. On PATTERN's closed orbits it occurs 15 times; the count 172 includes them.
2. "108 are orbits that PATTERN closed by rank-0 curves" is loose: the 108 are spread over all of PATTERN's methods (46 rank 0, 46 identically degenerate, 16 discriminant 3 times a square). "108 of the 202 orbits PATTERN closed" is the accurate form.
3. "48 of the 64 are plain two-cycles": in both sets of certificates I count 50 chains of length two for Z, each a two-cycle between two primes, and 14 of length three. The 48 comes from an earlier script of SQUEEZE with a narrower shape; I did not trace the difference of two. Immaterial.
4. S5 says the enumeration modulo p^2 has no power below 300. Correct. At 2000 it has some (section 3a). "74 / 13 classes rests on Z'" is the right way to put it; I add that Z' is proved as solidly as Z (the only extra input is the coprimality of the factors, step 3).
5. Lemma I is stated modulo pi_j and used modulo pi_j^2. Both follow from the same three lines (section 2.1).
6. The bound L_j >= log 5 enters every certificate with positive weight; that the primes are distinct is used only for the primitivity of B.
7. Section 3.4 depends on D3 (which primes divide the class k, read off the edge columns). I recomputed the table from that rule and it agrees; I checked that the rule follows from D2 by two lines of arithmetic (k_p(beta_3) ± k_p(beta_4) = kappa_p(T), kappa_p(S), with v_p(N(T)) + v_p(N(S)) = 2), but not D1 and D2 themselves, which need the (T, S) parametrisation of the master proof. So "class k has at most two primes" has the status: computed from PATTERN's table, given D3.
8. Outside the order, cheap (`rq_class1.log`): the eight class-1 survivors of section 4.2 do have exactly one zero, in a corner column, and the two binomials there force the other two blocks to orders (4; 1 or 2) on four orbits, (4; 4) on two, (1 or 2; 1 or 2) on two. So "q^2 <= sqrt(2)·(each other prime) on all eight, q^4 <= 2·(another prime) on six, q = 1 mod 8 on six" is reproduced, and (641, 661, 5) does satisfy both binomials of one of them modulo 25.

## 5. Late results (runs that finished after the first draft)

- **Check 6 at primes below 600** (51 primes, 124,950 ordered triples, 4 conjugate choices; `rq_endtoend_600.log`): the set of solutions of the true relations modulo p_j (resp. p_j^2) at the rows with a zero equals the set of solutions of the binomials on **356 of 356 orbits at both levels**; 471,353 solutions modulo p and 29,824 modulo p^2 in total. On the 154 open orbits: the 64 (resp. 74) closed ones have no solution of the true congruences; 80 of the 90 left by Z and 14 of the 80 left by Z' do.
- **Check 14 on all matrices** (`rq_fullorbit.log`): the verdicts with Z and with Z' were recomputed on each of the 29,568 matrices in the orbits of the 154 open representatives: 0 differences from the representative. (Not needed for the proof, since a solution for any matrix of an orbit is carried to the representative; it is a test of the bookkeeping of signs and columns.)
- **The certificate file verifies standalone** (`rq_certfile.log`): `rq_closed_74_certificates.json` lists, for each of the 74 orbits, the binomials (row, exponents, sign) and rational weights; re-read from the file, membership in the row lattice and the exact contradiction hold for 74 of 74 (64 with the congruences modulo p, 10 needing p^2).

## 6. EXPLORATORY, not part of the review: one more first-order relation at an edge zero ("Lemma H")

Status: found at 08:12 UTC while checking which relations Lemma I leaves unused. One agent, one implementation, **no review of any kind**; the proof below is ten lines and the tests are listed, but it changes the count (80 to 26) and must not be relied on before it has had its own hostile review. I report it because the order says the technique will be extended.

**Statement.** Let row j have its zero in an edge column c (3 or 4), let d be the other edge column, eps_1 = K[j][1], eps_d = K[j][d]. Then, in addition to the single binomial of Lemma I,

    prod_{i != j} u_i^(m'_i) = t/2   modulo pi_j^2,      m'_i = -eps_1·K[i][1] + eps_d·K[i][d],   t = eps_1·eps_d.

**Proof.** In the notation of 2.1 put X_x = R_x^(-eps_x). The relation containing c gives lambda_1·eps_1·X_1 + lambda_2·eps_2·X_2 = 0 modulo pi_j^2, with (lambda_1, lambda_2) = (1, 1) for c = 3 and (1, -1) for c = 4. The other relation has no zero in row j, and the same expansion gives its three leading terms: lambda'_1·eps_1·X_1 + lambda'_2·eps_2·X_2 + lambda'_d·eps_d·X_d = 0 modulo pi_j^2, with (lambda'_1, lambda'_2, lambda'_d) = (1, -1, -1) for c = 3 and (1, 1, -1) for c = 4. In both cases lambda'_1 = lambda_1 = 1 and lambda'_2 = -lambda_2, so the first two terms of the second relation are eps_1·X_1 - lambda_2·eps_2·X_2 = 2·eps_1·X_1 by the first relation. Hence 2·eps_1·X_1 = eps_d·X_d, i.e. X_1/X_d = eps_1·eps_d/2. In integers this is n_4 = 2·n_1 modulo p_j^2 when p_j^2 | n_3 (resp. n_3 = 2·n_1 when p_j^2 | n_4). QED

**Consequences.** (i) The left side is a square modulo pi_j (each u_i is), and -1 is a square, so 2 is a square modulo p_j: **p_j = 1 mod 8.** Through D3 (a prime of the class k is a row with an edge zero) this is the program's known fact that the primes of k are 1 mod 8, obtained here from the patterns alone; I read it as a consistency check of the relation. (ii) Let (b, s_b) be the binomial of row j and m'' = m' + k·b, t'' = t·s_b^k for an integer k. If m'' = 0 the relation reads 1 = ±1/2 modulo p_j, impossible. Otherwise, with B built from m'' as in 2.3, pi_j^2 divides G = 2·B^2 - t''·conj(B)^2, which is not zero (|2B^2| = 2·N(B), |conj(B)^2| = N(B)), so p_j^2 = N(pi_j^2) <= N(G) <= 9·N(B)^2:

    p_j <= 3·prod p_i^(|m''_i|)        (and p_j <= 9·prod p_i^(2|m''_i|) if only the congruence modulo pi_j is used).

This is a much weaker exponent than Lemma Z' (|m| instead of |m|/4), but it bounds the prime of an edge zero by a power of ONE other prime, and that is what the survivors lacked.

**Result (exact certificates, `rq_half_exact.log`, `rq_half_closed_54_certificates.json`).** Adding these inequalities (k in [-3,3]) to those of Proposition Q:

| variant | new closures among the 80 | left |
|---|---|---|
| binomials modulo p^2 (Z') + Lemma H modulo p^2 | **54** | **26 orbits in 4 classes**: (0,1,1,2) +1: 6; (1,2,1,2) -1: 8; (1,2,1,2) +1: 8; (1,3,2,2): 4 |
| binomials modulo p^2 (Z') + Lemma H modulo p only | 28 | 52 orbits in 10 classes |
| binomials modulo p (Z) + Lemma H modulo p | 0 (of the 90) | 90 |

All 54 certificates have the same shape: one inequality of Z' and one of H, between two primes. Example by hand, K = [[-1,-1,-1,-1],[-1,0,-1,-1],[-1,1,0,1]], class (0,1,1,2) +1. Row 2 (zero in column 2): u_3 = 1 modulo pi_2^2, so p_2^2 | x_3·y_3 and p_2^4 < p_3. Row 3 (zero in column 3): binomial u_1^2·u_2 = 1; the other relation gives -u_1·u_2 = 1/(u_1·u_2) + u_1 = 2·u_1, so u_2 = -2 modulo pi_3^2, i.e. pi_3^2 | pi_2^2 + 2·conj(pi_2)^2, hence p_3 <= 3·p_2. Together p_2^4 < 3·p_2: impossible. (With the relation modulo pi_3 only: p_3 <= 9·p_2^2 and p_2^2 < 9, still impossible.) The 26 survivors (`rq_half_survivors_26.json`) are the 8 class-1 orbits (one corner zero), 12 orbits with a single edge zero and 6 with two edge zeros and no corner zero: in each of them some prime is bounded by nothing.

**Tests of Lemma H (own code, same session).**
- Arbitrary rows and primes, exact integers (`rq_half_test.log`): "both true relations hold modulo p_j^l" against "binomial and half-binomial hold modulo pi_j^l (divisibility of G by pi_j^l in Z[i])": 276,641 trials, 752 instances modulo p and 3 modulo p^2, 0 mismatches in either direction, G never zero, the size bound never violated (37,275 evaluations). (The moduli tried were 5, 13, 17, 29; by consequence (i) only 17 can give instances.)
- Modulo p_j^2 with many instances (`rq_half_test2_3000.log`, `rq_half_test2_9000.log`): for p_j = 17 and 41, every edge-zero row of the 80 survivors, all eight sign choices of the rows, all pairs of other primes below the bound: the pairs satisfying the true relations modulo p_j^2 (integers reduced modulo p_j^2, no embedding) are exactly the pairs satisfying binomial and half-binomial; below 3000: 652 instances, 0 mismatching pairs in 1,408 comparisons of 43,890 ordered pairs each; below 9000: 4,920 instances (4,800 for 17, 120 for 41), 0 mismatching pairs in 1,408 comparisons of 305,256 ordered pairs each.
- Modulo p_j, moduli 5, 13, 29, 37 and 17 (`rq_half_test3.log`): same comparison, pairs of primes below 1500. For the four moduli that are 5 mod 8: **no pair at all** satisfies the two true relations at an edge-zero row (704 comparisons each), which is consequence (i) seen on the integers; for 17: 54,720 instances, 0 mismatching pairs.
- Symmetries (`rq_half_sym.log`): the verdict of the first variant was recomputed on every matrix of the orbits of the 80 survivors: 15,360 matrices, 0 differences from the representative (54 closed, 26 open).
- Two derivations (`rq_half_formula.log`): the relation obtained by elimination on the leading terms (what the code uses) and the closed formula of the statement above agree, modulo the row lattice, on all 72,576 edge-zero rows of the 65,664 matrices of the 356 orbits.
- What is missing: a second implementation; any enumeration of whole chains (none has power here: the conditions are modulo p_j^2 with p_j = 1 mod 8); a reading by anyone. On the order of the expansion: the three-term relation is expanded exactly as in Lemma I, its three columns are non-zero in row j, so its error terms are 0 modulo pi_j^4; the result is limited to pi_j^2 only by the binomial that is substituted into it.

If it survives review, the natural next step is the same idea at rows without a zero: there the two relations are both three-term, eliminating gives fixed polynomials in the residues (SQUEEZE's "cubics and sextics"), and each would yield a bound of the same norm type for the one prime that nothing bounds yet. I do not know whether such bounds are strong enough to close anything: their exponents will be larger than those of Lemma H.

## Not done

- PATTERN's side was not re-derived: the dictionary (a square gives a K with E1, E2), the completeness of the enumeration beyond the recount of check 15, and the 202 closures are taken from pattern.md and REV_PAT.
- squeeze.md sections 1, 2 and 4 to 7 were not reviewed (except remarks 7 and 8). In particular Lemma 2A, the dictionary D1 to D9, L1 to L4 and section 7 are untouched.
- The claim of 3.1 about rows without a zero ("finitely many solutions in 452 of 462 rows, never none") was not checked; Proposition Q does not use it.
- I did not run SQUEEZE's scripts, so its own test counts (799,680 comparisons and so on) are not confirmed as numbers; my counterparts are checks 2, 4, 6.
- Enumerations stop at primes below 2000 (700 for the random chains; 600 and 200 for the end-to-end comparison).
- No attempt on Omega1(M) = 4 or on two primes with large exponents. On the 80 survivors only the exploratory section 6, which is unreviewed and is not part of the statement I sign.
- My code is unreviewed. Protection against a mistake shared with SQUEEZE: the binomials are derived two ways and tested against exact integers and against brute-force C(M); the certificates are checked in exact arithmetic; the comparison of check 6 uses neither Lemma I nor any formula for (m, s).

## Files (all in <workspace>/rev_sq/)

| file | what |
|---|---|
| rq_core.py | binomials from leading terms, lattice, inequalities, exact certificate checker |
| rq_propQ.py, rq_propQ_R3.log, rq_propQ_R3.json, rq_propQ_R6.log, rq_propQ_R6.json | Proposition Q on all 356 orbits, comparison with SQUEEZE |
| rq_closed_74_certificates.json, rq_survivors_80.json | my certificates for the 74; the 80 survivors |
| rq_lemma_tests.py, .log; rq_bigexp.py, .log | checks 2, 3, 17 |
| rq_realdata.py, .log; rq_unit.py, .log | checks 4, 5 |
| rq_endtoend.py, rq_endtoend_200.log, rq_endtoend_600.log | check 6 |
| rq_kill.py, rq_kill_2000.log, rq_kill_300.log; rq_ten.py, .log | checks 8 to 11, 13; the ten orbits that need Z' |
| rq_extra.py, .log | checks 12, 14 (sample), 16 |
| rq_orbits.py, .log; rq_fullorbit.py, .log | checks 15, 14 (all matrices) |
| rq_c.py, .log; rq_class1.py, .log | section 3(c); remark 8 |
| rq_certfile.py, .log | standalone verification of rq_closed_74_certificates.json |
| rq_half.py, rq_half_exact.py, rq_half_test.py, rq_half_test2.py, rq_half_sym.py, their logs; rq_half_closed_54_certificates.json, rq_half_survivors_26.json | section 6 (exploratory) |
