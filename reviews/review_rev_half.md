> Integrator's note (INT095, agent PACK3, 24 December 2026; written with Claude, an AI model): the report of the separate hostile AI review REV_HALF (not peer review), copied from `<workspace>/rev_half/rev_half.md` (sha256 344a46028486a4e60a1423b6bca1d91ae30a050b4c124bdf36a68fa2526fd207), unedited except that machine paths are replaced by `<workspace>/`. It judged REV_SQ's section 6 (the half relation at an edge zero) with the files `rq_half_closed_54_certificates.json` and `rq_half_survivors_26.json`; its own Lemma N* (section 4.3) is an unreviewed lead. Where its findings went: It asked for no change to the statement it reviewed. Its derivation without denominators (section 1), the constant at the conjugate prime and the bound through the norm (section 2) are what `THREE_PRIMES_SQUAREFREE.md` section 5 states. Lemma N* is recorded in section 9 of the note as not part of the chain. Its main programs are in [checks/rev_half/](checks/rev_half/README.md); the rest of its record (logs, outputs and further scripts) is not in the repository. The folder it bears on: `experiments/centre_primes/nine_three_primes_squarefree/`.

Written with Claude (an AI model)

# REV_HALF: hostile review of the "half" relation at an edge zero (REV_SQ section 6, "Lemma H")

Agent REV_HALF, research program of Drew Carlson. 2026-12-24, 08:28 to 09:15 UTC. One agent; my own code and all of section 4 have been reviewed by nobody. Nothing was pushed, published or sent. No novelty is claimed. Reviewed: `rev_sq/rev_sq.md` section 6 and item 8 of its summary, with `rq_half_closed_54_certificates.json` and `rq_half_survivors_26.json` read as data. I did not run, import or copy REV_SQ's or SQUEEZE's code; the list of 80 orbits was read from `rq_survivors_80.json`. All numbers come from the scripts beside this file (python3 -I; the deciding steps in integer and rational arithmetic).

## BOTTOM LINE

- **The relation: HOLDS**, exactly as REV_SQ states it: for a row j with its zero in an edge column c, d the other edge column, prod_{i != j} u_i^(m'_i) = t/2 modulo pi_j^2 with m'_i = -eps_1 K[i][1] + eps_d K[i][d], t = eps_1 eps_d. Right sign, right exponents, right power of pi_j (2, and in general not 3). At the conjugate prime the constant is the inverse (2t, not t/2), so p_j^2 divides no small rational integer, only a norm. Proof re-derived without denominators (section 1). Own tests: 720,000 integer comparisons on arbitrary Gaussian primes modulo p_j^2 (594 instances) and 4,071,168 on real data (all 4,712 values M = pqr up to 600,000, the steps checked against brute force; 1,786 instances): 0 mismatches in either direction.
- **p_j = 1 mod 8: HOLDS**, and has a two-line elementary proof (n_1 and n_d are squares modulo p_j and n_d = 2 n_1). 240,000 trials with p_j = 5 mod 8: no instance.
- **The bound: HOLDS, strictly.** p_j^2 divides the integer 5 N(B)^2 - 4 t'' Re(B^4), which lies strictly between N(B)^2 and 9 N(B)^2; hence p_j < 3 prod p_i^|m''_i|. Never violated on 594 + 1,786 instances (smallest 3 N(B)/p_j seen: 26.5), nor on 476 bounds of the whole family m' + k b on real triples. A planted control on explicit primes (533,862 true relations of every kind used, levels 1, 2, 4) violates no inequality.
- **Closures: reproduced, 54 of 80, orbit by orbit 0 disagreements.** Left: 26 orbits in 4 classes, (0,1,1,2)+ 6, (1,2,1,2)- 8, (1,2,1,2)+ 8, (1,3,2,2) 4. Every closure has an exact rational certificate of my own; REV_SQ's 54 certificates also pass my checker (108 of 108 relations found in my row families, 54 of 54 re-certify). With the relation modulo p only: 28 (REV_SQ: 28). The congruence p_j = 1 mod 8 changes no count. Kill tests: no triple of primes below 3000 satisfies the first-order congruences, or the certificate chain, of any closed orbit; 90 of 108 chains with one relation removed do have triples; 10 of 10 mutated certificates are noticed.
- **Further closures of my own: UNREVIEWED, found in this session, one implementation.** (i) The second-order relations at a zero (modulo pi_j^4) are real but close nothing. (ii) An exact, global inequality ("Lemma N*", section 4.3: each equation says that one Gaussian integer is real, so the local conditions at the three primes hold for the same small number and their moduli multiply) closes **10 of the 26**, leaving **16 orbits in 2 classes: (1,2,1,2)- 8 and (1,2,1,2)+ 8**; class (1,3,2,2) and the rest of (0,1,1,2)+ go. Prose proof of fifteen lines; exact tests on real data (4,008,310 divisibility checks and 2,445,420 inequalities on true relations between steps, 0 failures); exact certificates. It needs its own hostile review before it is relied on.

**What I would sign** is in section 5: the 26 orbits (Lemma H). The 16 are a lead.

## 1. The relation, proved line by line

**Setting (inherited from PATTERN; re-derived as far as it is used).** p_1, p_2, p_3 distinct primes 1 mod 4, pi_i a Gaussian prime above p_i, c_i = conj(pi_i), u_i = (pi_i/c_i)^2. K is a 3x4 matrix with entries in {-1,0,1}, at most one zero per row, columns non-zero and pairwise different up to sign. Put

    A_x = M0^2 prod_i pi_i^(2+2K[i][x]) c_i^(2-2K[i][x])   in Z[i],     |A_x| = M^2,     n_x = Im A_x = (A_x - conj A_x)/(2i).

(A_x = M^2 Z_x. A unit in front of alpha_x^2 is a sign, and -Im Z = Im(1/Z) turns it into the sign of the column, so no unit is left.) Hypotheses E1: n_1 + n_2 = n_3 and E2: n_1 - n_2 = n_4.

**Step 1 (which power of pi_j divides what).** Fix a row j and let v be the pi_j-adic valuation; v(c_j) = 0 because p_j is odd. Then v(A_x) = 2 + 2 eps_x and v(conj A_x) = 2 - 2 eps_x with eps_x = K[j][x]. So

- eps_x = -1: conj(A_x) = 0 modulo pi_j^4 and A_x is a unit: 2i n_x = A_x modulo pi_j^4;
- eps_x = +1: 2i n_x = -conj(A_x) modulo pi_j^4, a unit;
- eps_x = 0: pi_j^2 divides A_x and conj(A_x), so pi_j^2 | n_x; n_x is a rational integer, so p_j^2 | n_x.

Write a_x = A_x (eps_x = -1) or -conj(A_x) (eps_x = +1). Everything is in Z[i]; there are no denominators. For two non-zero columns x, y the quotient is a unit of the local ring at pi_j (the elements of Q(i) whose denominator is prime to pi_j):

    a_x / a_y = eps_x eps_y prod_{i != j} u_i^(-eps_x K[i][x] + eps_y K[i][y]),

because a_x = -eps_x M^2 Z_x^(-eps_x) and the factor u_j^(-1) is the same in both. "Modulo pi_j^l" below means: in that local ring; the u_i (i != j) and 1/2 are units there. The integral form of a congruence prod u_i^(m_i) = kappa is "pi_j^l divides den(kappa) B^2 - num(kappa) conj(B)^2 in Z[i]", with B as in section 2.

**Step 2 (the half relation).** Let the zero of row j be in the edge column c (3 or 4) and d the other edge column. E1 and E2 give n_d = 2 n_1 - n_c in both cases (n_4 = 2 n_1 - n_3, n_3 = 2 n_1 - n_4). By step 1, p_j^2 | n_c, so n_d = 2 n_1 modulo p_j^2, hence a_d = 2 a_1 modulo pi_j^2, i.e. a_1/a_d = 1/2:

    prod_{i != j} u_i^(m'_i) = t/2  modulo pi_j^2,    m'_i = -eps_1 K[i][1] + eps_d K[i][d],    t = eps_1 eps_d.      (H)

This is REV_SQ's statement, sign and exponents included. It is one relation more than Lemma I because Lemma I uses only the equation that contains column c (n_2 = -n_1, resp. n_2 = n_1, modulo p_j^2).

**Step 3 (how far it holds).** The congruences 2i n_x = a_x hold modulo pi_j^4, but n_c is only 0 modulo p_j^2 (it is p_j^2 times a step of M/p_j, and nothing forces p_j^3 | n_c). So (H) holds modulo pi_j^2 and in general not modulo pi_j^3. What holds modulo pi_j^4 is its square corrected by the binomial (4.1).

**Step 4 (the conjugate prime).** Complex conjugation sends u_i to 1/u_i and pi_j to c_j: prod u_i^(m'_i) = 2t modulo c_j^2. The constant is inverted, not kept (in Lemma I the constant is ±1, its own inverse). Consequence: there is no rational integer of the size of |G| that p_j^2 must divide; the bound of section 2 has to go through a norm, and that is why its exponent is |m| where Lemma Z' has |m|/2.

**Step 5 (p_j = 1 mod 8), two proofs.** (a) Each u_i is a square and t = ±1 is a square modulo p_j = 1 mod 4, so by (H) 2 is a square modulo p_j: p_j = ±1 mod 8, hence 1 mod 8. (b) Without Gaussian integers: M^2 + n_x is a square and p_j | M, so every n_x is a square modulo p_j; n_1 is not 0 modulo p_j (step 1) and n_d = 2 n_1, so 2 is a square modulo p_j. Proof (b) does not depend on any bookkeeping of signs.

**Step 6 (corner zero).** If the zero is in column 1: n_3 = n_2 and n_4 = -n_2 modulo p_j^2; these are the two binomials of Lemma I, and n_3 + n_4 = 2 n_1 = 0 is their difference. No relation with a constant 2 exists at a corner zero at first order. The only further relation there is of second order: n_3 n_4 = n_1^2 - n_2^2 = -n_2^2 modulo p_j^4 (4.1).

**Tests (own code: `rh_test_int.py`, `rh_test_int3.py`, `rh_real.py`).**

| test | result |
|---|---|
| Step 1 on arbitrary Gaussian primes below 400, random K, conjugates and associates: n_x T_y = n_y T_x modulo p_j^4 (exact integers n against residues of the monomials T) | 503,136 comparisons, 0 failures; 72,288 zero columns, p_j^2 divides n in all |
| (H) in pair form, exact in Z[i] (no embedding): "n_d = 2 n_1 modulo p_j^2" against "pi_j^2 divides G", p_j in {17, 41, 73, 89, 97, 113} | 720,000 comparisons, 594 instances, **0 mismatches** |
| the same modulo p_j | 240,000 comparisons, 7,931 instances, 0 mismatches |
| p_j in {5, 13, 29, 37, 53, 61, 101, 109} (5 mod 8), modulo p_j | 240,000 comparisons, **no instance** |
| base relations of rows with a zero, integer form against divisibility in Z[i] (`rh_test_int3.log`) | binomials 400,000 and 199,671 comparisons (30,560 and 17,762 instances); half 200,329 (541 instances); product modulo p^4 199,671 (4,669 instances, 4,565 of them the trivial 1 = 1); quarter modulo p^4 200,329 (no instance): 0 mismatches, 0 size bounds violated |
| real data: every M = pqr <= 600,000 (4,712 values, 61,256 steps; the 13 steps computed from the patterns equal the brute-force set for every M); every ordered pair of signed steps prime to p_j, at every prime of M | 4,071,168 tests modulo p_j^2; n_d = 2 n_1 holds in 1,786; the Gaussian congruence holds in the same 1,786; **0 mismatches**; all 1,786 have p_j = 1 mod 8 |
| binomial of Lemma I on the same pairs (control of my bookkeeping) | 69,256 instances, 0 mismatches |

The first run of the third block (`rh_test_int.log`) counted trivial relations 1 = 1 as "size-bound failures"; that was the test's bookkeeping, not the lemma, and those lines are superseded by `rh_test_int3.log` (a note is appended to the old log). The quarter relation got no instance of its own; it is covered by the first row (which is modulo p_j^4) and by the planted control of section 2.

## 2. The size bound

Let (b, s_b) be the binomial of row j, m'' = m' + k b and t'' = t s_b^k for an integer k (legitimate: the units modulo pi_j^2 form a group). Let beta_i = pi_i if m''_i > 0, c_i if m''_i < 0, and B = prod beta_i^|m''_i|. Then prod u_i^(m''_i) = B^2/conj(B)^2 and conj(B) is a unit at pi_j, so

    pi_j^2  divides  G = 2 B^2 - t'' conj(B)^2   in Z[i].

- If m'' = 0: G = 2 - t'' is 1 or 3, not divisible by pi_j, and the orbit has no solution. (Does not occur on the 80.)
- G is not 0: |2 B^2| = 2 N(B), |conj(B)^2| = N(B).
- **The integer.** p_j^2 = N(pi_j^2) divides N(G) = 5 N(B)^2 - 4 t'' Re(B^4). |Re(B^4)| <= N(B)^2 with equality only if B^4 is real, i.e. B on an axis or a diagonal, impossible for a primitive B of odd norm > 1 (REV_SQ 2.3, steps 3 and 4). So N(B)^2 < N(G) < 9 N(B)^2.
- Hence **p_j < 3 prod_{i != j} p_i^|m''_i|** (strict). With the congruence modulo pi_j only: p_j < 9 prod p_i^(2|m''_i|).

The constant 3 is what this argument gives; on data the bound is far from sharp (the smallest 3 N(B)/p_j seen is 26.5). The identity for N(G) and the divisibility p_j^2 | N(G) were asserted on every instance of the tests of section 1 (594 + 1,786). On real triples (p_j^2 | n_1 + n_2 and n_d = 2 n_1 modulo p_j^2; 68 instances up to 600,000) the whole family k in [-3, 3] was evaluated: 476 bounds, 0 violated, m'' = 0 never.

**Planted control (`rh_planted.py`, `rh_planted_400.log`).** For every prime 1 mod 4 below 400 as p_j, every pair of others, all exponents |m_i| <= 4, all constants ±1, ±2, ±1/2, ±4, ±1/4 and levels 1, 2, 4: each relation that really holds was given to my inequality function and the inequality evaluated exactly on the primes. 533,862 true relations (among them 1,500 of the half type at level 2 and 26,002 + 880 of the quarter type at levels 2 and 4), **0 inequalities violated**; the Z bounds are attained to within 0.1 per cent, so a wrong exponent or constant there would show, while the half bound is never closer than a factor 400 on these small primes. A system of congruences satisfied by explicit primes can therefore not be closed by these inequalities.

## 3. The closures

**Method (own code: `rh_core.py`, `rh_close.py`).** For each K: the base relations of each row with a zero are read off the integer identities (zero in n_3: n_2 = -n_1, n_4 = 2 n_1; zero in n_4: n_2 = n_1, n_3 = 2 n_1; corner zeros: the two binomials) and turned into monomial relations by step 1. Inside a row: all products binomial^a·binomial^b (|a|, |b| <= 3) and half·binomial^k (|k| <= 3). Each relation becomes one linear inequality in L_i = log p_i (Z' as in REV_SQ 2.4; half: 2 L_j <= 2 log 3 + 2 sum |m_i| L_i). A certificate is a set of non-negative rational weights whose combination has no negative coefficient and whose constant is below the combination of the lower bounds log 5 (optionally log 17 at an edge-zero row); the last comparison is made on integers. Weights come from a floating-point LP; nothing floating-point enters the check.

| variant | closed | left | REV_SQ |
|---|---|---|---|
| Z' alone (control: the 80 must stay open) | 0 | 80 in 14 classes | 80 |
| Z' + half modulo pi_j^2 | **54** | **26 in 4 classes**: (0,1,1,2)+ 6, (1,2,1,2)- 8, (1,2,1,2)+ 8, (1,3,2,2) 4 | 54 / 26, same classes |
| the same with p_j >= 17 at edge-zero rows | 54 | 26 | not run |
| Z' + half modulo pi_j only | 28 | 52 in 10 classes | 28 / 52 |

Orbit by orbit: closed by both 54, by me only 0, by REV_SQ only 0. All 54 of my certificates consist of one binomial and one half relation (largest exponent in the half relation: 1 in 36 of them, 2 in 18). REV_SQ's certificate file read as data: each of its 108 relations is in my family of the same row (same exponents up to inversion, same sign), and its weights give an exact contradiction with my inequalities in 54 of 54 (`rh_mutate.log`). Files: `rh_half_closed_54_certificates.json`, `rh_half_survivors_26.json`, `rh_close.log`.

**Kill tests.**

- **(a)** `rh_kill2.py 3000`: 211 primes 1 mod 4 below 3000, 9,260,790 ordered triples, 4 conjugate classes. For the 54 closed orbits **no triple** satisfies the first-order congruences (binomials and half relations modulo pi_j^2); on these 54 the binomials alone already have none below 3000. The chain of each certificate alone: no triple. The same chains with one relation removed: 90 of 108 have triples, so the enumeration does see solutions. A slower, differently organised enumeration (`rh_kill.py`) agrees with the fast one on every count at bound 400.
- **(b)** The 26 survivors: 20 have triples below 3000 for the binomials alone and **4 for binomials + half** (class-1 orbits of coset +1, e.g. (569, 661, 17) and (313, 317, 5)). The other 22 have none below 3000. That is expected, not a warning: an edge-zero row asks for two conditions modulo p_j^2 with p_j = 1 mod 8, and on several rows 2 or -2 must be a fourth power modulo p_j (first such primes 73, 89). A targeted search row by row (`rh_target.log`: p_j <= 300, the other two primes below 100,000) finds explicit primes for 26 of the 32 rows with a zero, e.g. (p_j, p_a, p_b) = (89, 44053, 11969) and (73, 4789, 16921). The 6 remaining rows all have the binomial u_b^2 = 1 and a half relation that reduces to u_a^2 = ±2 modulo pi_j^2; by Lemma Z' the prime of the binomial then exceeds 73^4/2, about 1.4·10^7, outside the range. For these I constructed the primes directly (`rh_target_six.log`): p_j = 73 with 4789 and 113593189 = 15^2 + 10658^2 on four rows, p_j = 89 with 19249 and 250969253 = 17^2 + 15842^2 on two. **So every one of the 32 zero rows has explicit primes satisfying its two relations modulo pi_j^2**, which for the 20 survivors with a single zero row is a solution of all their first-order congruences; for the 6 survivors with two zero rows the statement is per row, a joint triple was not searched. The method does not kill what explicit primes satisfy. Note for section 4: the first example satisfies every first-order congruence of an orbit that Lemma N* closes; that is no contradiction, N* is not a congruence.
- **(c)** The planted control of section 2 (533,862 true relations, 0 violations).
- **(d)** `rh_mutate.log`: ten certificates, one relation of each mutated (sign of the constant flipped, or one exponent changed by 1): 10 of 10 are not in the family of their row; 7 of the rows have explicit triples below 3000, and on all 7 the mutant fails on triples that satisfy the true relations.

## 4. One step further: every relation at a prime of M, and what is unused (UNREVIEWED)

### 4.1 The list

From step 1, for a row j: 2i n_x = a_x modulo pi_j^4 on the non-zero columns, and p_j^2 | n_c on the zero column. What E1 and E2 say modulo pi_j^4 about the other blocks alone is:

| row j | relations among the units a_x | status |
|---|---|---|
| no zero | a_1 + a_2 = a_3 and a_1 - a_2 = a_4 modulo pi_j^4 (two trinomials) | SQUEEZE lists the residues (cubics, sextics) and uses no size. Used in 4.3 |
| zero in n_1 | a_3 = a_2, a_4 = -a_2 modulo pi_j^2 | Lemma I, used |
| | a_3 a_4 = -a_2^2 modulo pi_j^**4** (from n_3 n_4 = n_1^2 - n_2^2) | **unused so far** |
| zero in n_2 | a_3 = a_1, a_4 = a_1 modulo pi_j^2; a_3 a_4 = a_1^2 modulo pi_j^4 | Lemma I; the second **unused** |
| zero in n_3 | a_2 = -a_1 modulo pi_j^2 | Lemma I, used |
| | a_4 = 2 a_1 modulo pi_j^2 | Lemma H (this review) |
| | a_4^2 = -4 a_1 a_2 modulo pi_j^**4** (from n_4^2 = n_3^2 - 4 n_1 n_2) | **unused so far** |
| zero in n_4 | a_2 = a_1, a_3 = 2 a_1 modulo pi_j^2; a_3^2 = 4 a_1 a_2 modulo pi_j^4 | Lemma I, Lemma H, **unused** |

Completeness modulo pi_j^4. Corner zero: the full content is "a_3/a_2 - a_4/a_2 = 2 modulo pi_j^4 and a_3/a_2 = 1 modulo pi_j^2", equivalent to the two binomials modulo pi_j^2 plus their product modulo pi_j^4 (write the quotients a_3/a_2 and -a_4/a_2 as 1 + delta and 1 + delta'; delta·delta' = 0 modulo pi_j^4). Edge zero: the content is "a_d/a_1 = 1 + q modulo pi_j^4 and q = 1 modulo pi_j^2" (q the binomial quotient), equivalent to binomial, half and (a_d/a_1)^2 = 4q modulo pi_j^4. Relations at the conjugate prime are the complex conjugates. Anything beyond involves n_c/p_j^2 or u_j^2, i.e. conj(pi_j) modulo pi_j, a new unknown; that is not a relation among the other blocks and is not used. The relations 2 n_1 = n_3 + n_4 and 2 n_2 = n_3 - n_4 read at a corner zero give nothing beyond the table.

### 4.2 The second-order relations close nothing

Size bounds: the product binomial is a Z' inequality with 4 L_j on the left. The quarter relation gives pi_j^4 | 4 B^2 -+ conj(B)^2 = (2B - s·conj B)(2B + s·conj B) with s = 1 or i; the factors are coprime at pi_j, so p_j^4 < 9 prod p_i^|m_i|. Both kinds passed the planted control. Added to Z' + half: **54 closed, the same 54** (`rh_close.log`, last lines). Reason: every survivor has a row without a zero, and no relation at a zero bounds the prime of such a row.

### 4.3 The exact norm inequality (Lemma N*) and 10 more closures

**Idea.** All the local relations above are shadows of one fact: X = sum lam_x A_x is real, for each of the four three-term relations (columns; lam) = ((1,2,3); 1,1,-1), ((1,2,4); 1,-1,-1), ((1,3,4); 2,-1,-1), ((2,3,4); 2,-1,1). Written out:

    sum_x lam_x A_x - sum_x lam_x conj(A_x) = 0        (six monomials in the pi_i, c_i, each of absolute value M^2).

**Lemma N\*.** For each row i choose nothing, or one of pi_i, c_i (call it gamma_i) and d_i in {2, 4}; let Q = prod gamma_i^(d_i). Drop the monomials divisible by Q; let H be the sum of the kept ones with their coefficients, h their gcd (a monomial), s the sum of the absolute values of their coefficients. If one, two or three monomials are kept, then

    N(Q / gcd(Q, h))  <=  s^2 M^4 / N(h),    i.e.    sum_i (d'_i - 4 + h_i + h'_i) L_i <= 2 log s,

where d'_i = d_i - min(d_i, exponent of gamma_i in h), and h_i, h'_i are the exponents of pi_i, c_i in h (M0 cancels).

**Proof.** (1) The six-term identity gives H = 0 modulo Q in Z[i]. (2) Q divides h·(H/h), and Q/gcd(Q,h) is prime to h/gcd(Q,h), so Q/gcd(Q,h) divides H/h. (3) |H/h| <= s M^2/|h|. (4) H is not 0. The six monomials are pairwise different (columns are non-zero and pairwise different up to sign) and have the same absolute value. One kept: clear. Two kept: c_1 m_1 + c_2 m_2 = 0 would make m_1/m_2 rational of absolute value 1, so m_1 = ±m_2, impossible for two different products of Gaussian primes. Three kept, coefficients of absolute value 1 or 2: the three vectors would close a triangle with sides in {1, 2}. The degenerate triangle (1,1,2) forces two of the monomials to be equal up to sign. The others, (1,1,1), (1,2,2), (2,2,2), have area sqrt(3)/4, sqrt(15)/4, sqrt(3): irrational, so the sine of the angle between two of the monomials would be irrational, impossible for a quotient lying in Q(i). (5) Take norms in (2) and use (3). QED

Special cases. Q = pi_j^2 at a row with a zero keeps two terms: that is Lemma I. **Lemma N** (the form I found first): take for Q the conjugate of the primitive part of gcd(A_x); the three conj(A_x) drop out and

    prod_{rows constant and non-zero on the three columns} p_i   <=   (sqrt 3, resp. 2) · prod_{rows containing both +1 and -1} p_i.

Example, class (1,3,2,2), K = [[-1,-1,-1,-1],[-1,1,-1,0],[-1,1,0,-1]], relation 2 n_1 = n_3 + n_4: A_1 = c_1^4 c_2^4 c_3^4, A_3 = c_1^4 c_2^4 p_3^2, A_4 = c_1^4 p_2^2 c_3^4, so X = c_1^4 c_2^2 c_3^2·G with G = 2 c_2^2 c_3^2 - c_2^2 pi_3^2 - pi_2^2 c_3^2. X real forces pi_1^4 pi_2^2 pi_3^2 | G, while 0 < |G| <= 4 p_2 p_3: p_1^2 <= 4, so there is no solution. Read locally these are three conditions that the earlier lemmas treat one at a time (a trinomial modulo pi_1^4; u_3 = 2 modulo pi_2^2 and u_2 = 2 modulo pi_3^2, which are half relations); they hold for the same Gaussian integer G, and the moduli multiply.

**Tests (own code).**

| test | result |
|---|---|
| Bookkeeping of the gcd, of "X real implies conj(g') divides G" prime by prime, and of the exponent table, on arbitrary Gaussian primes (`rh_normN_local.log`) | 120,000 trials, 123,744 local comparisons (4,659 true), 0 mismatches; G = 0 occurred 136 times, never when the three columns are different |
| Lemma N with general integer coefficients on real data: every M <= 150,000 that is a product of primes 1 mod 4 with at least two distinct ones (7,228 values, all exponents), every pair of signed steps with its relation lam_a n_a = lam_b n_b in lowest terms; for M = pqr every triple of steps with its two shortest relations, their sum and difference (`rh_normN_real2_150000.log`) | 387,880 two-term relations, 173,558 with a non-trivial prediction, **0 violated**; 4,498,208 three-term relations, 550,043 non-trivial, **0 violated**; the tightest instance is within 0.1 per cent of equality, so the exponents are sharp |
| Lemma N* on real data: every M = pqr <= 60,000 (331 values), 32,438 exact relations (all pairs; 10 random triples per M with their two shortest relations), all 124 choices of Q (`rh_nstar_real_60000.log`) | Q divides H exactly in 4,008,310 of 4,008,310 cases; the inequality was evaluated 2,445,420 times (1,412,590 informative), **0 violated**; H = 0 with at most three kept terms occurred 4,680 times, never when all coefficients are 1 or 2 in absolute value |

No test on a true relation of magic type (coefficients 1,1,-1 or 2,-1,-1) was possible: `rh_normN_real.py` finds **no** exact relation n_a + n_b = n_c or 2 n_c = n_a + n_b among the steps of any M <= 30,000 (it would be a square with seven square entries on three lines through the centre). The real-data tests therefore use general integer coefficients, for which steps (1), (2), (3), (5) are word for word the same and step (4) is checked numerically. Step (4) for coefficients 1 and 2 rests on the prose argument alone.

**Result on the 80 (`rh_close2.log`, `rh_nstar.log`; exact certificates in `rh_new_closures_10_Nstar_UNREVIEWED.json`).**

| variant | closed | left |
|---|---|---|
| N alone (no congruence at all) | 12 | 68 |
| N* alone | 16 | 64 |
| Z' + N* (without the half relation) | 64 | 16 |
| Z' + half + N | 62 | 18 in 4 classes |
| **Z' + half + N\*** (the same with level 4 and p_j >= 17) | **64** | **16 in 2 classes: (1,2,1,2)- 8, (1,2,1,2)+ 8** |

The 10 new closures: the 4 orbits of (1,3,2,2), each by a single inequality of N* (p_i^4 <= 16), and the 6 orbits left in (0,1,1,2)+, by one or two binomials of Z' and one inequality of N*. Z' + N* gives the same 64 without Lemma H, so the 54 of section 3 are reached by two routes that do not depend on each other. The 16 survivors (`rh_survivors_16_after_Nstar_UNREVIEWED.json`) are the 8 class-1 orbits (one corner zero) and 8 orbits with one edge zero; in each of them a prime of a row without a zero is still bounded by nothing.

On all 356 representatives of PATTERN's table (`rh_nstar_356.log`; a consistency run, it proves nothing new): Z' + half + N* gives a certificate for 330, among them all 184 orbits of the nine classes the table marks closed (100 of these by N* alone). The 26 without a certificate are the 16 above and 10 orbits outside the 80 that the inherited lists close by arguments I did not re-derive.

Kill tests for these 10 closures. The first-order test (a) is not the right test here: N* is an exact statement, not a congruence, and explicit primes satisfying every first-order congruence of an N*-closed orbit do exist (the triple (89, 44053, 11969) of 3(b) is one, for the first orbit of (0,1,1,2)+). What was tested is the lemma itself on true relations, as in the table. For the record, none of the 10 has a triple below 3000, and the four orbits that do have triples all stay open.

## 5. What I would sign for M = M0 p q r

Let M = M0·p·q·r with p, q, r distinct primes 1 mod 4 and no prime 1 mod 4 in M0.

- **Inherited** (PATTERN as reviewed by REV_PAT; SQUEEZE section 3 as reviewed by REV_SQ; not re-derived here beyond the conventions I use): a 3x3 magic square of nine distinct squares with centre M^2 gives a pattern matrix K satisfying E1, E2 which is, up to PATTERN's symmetries, one of 80 representatives in 14 classes (`rq_survivors_80.json`).
- **Prose proofs in this file:** Lemma H (section 1, steps 1 and 2), p_j = 1 mod 8 (step 5), the bound p_j < 3 prod p_i^|m''_i| (section 2). Derived independently of REV_SQ; no person has read either derivation.
- **Computed twice independently** (REV_SQ; this review), each closure with an exact rational certificate: 54 of the 80 have no solution.
- **Hence, and this I sign:** the square lies on one of **26 orbits in 4 classes: (0,1,1,2) coset +1: 6; (1,2,1,2) coset -1: 8; (1,2,1,2) coset +1: 8; (1,3,2,2): 4** (`rh_half_survivors_26.json`, the same set as REV_SQ's `rq_half_survivors_26.json`). In every row of K with an edge zero the prime is 1 mod 8.
- **Not signed, a lead:** with Lemma N* (4.3) the list becomes 16 orbits in 2 classes, (1,2,1,2) coset -1: 8 and coset +1: 8. One agent, one implementation, written in the last half hour of this session. The proof is short and the real-data tests are exact, but step (4) of the proof has no data behind it and nobody has tried to break the lemma.

This is a statement about exactly three primes 1 mod 4, each to the first power. It says nothing about more primes or higher exponents, and it is not "p·q·r is impossible".

## Not done

- PATTERN's dictionary, the completeness of its list and its closures were not re-derived. SQUEEZE's Z, Z' and Lemma C are used as reviewed by REV_SQ; I re-implemented and tested them (section 2) but wrote no new proof.
- Symmetries: only a sample. 400 random images of the 80 representatives under row permutations, row signs, n1 <-> n2, n2 -> -n2 and n -> -n (`rh_sym.log`) give the verdict of the representative in 400 of 400, both for Z' + half and for Z' + half + N*. I did not run all matrices of each orbit, and I took these moves from the equations, not from PATTERN's list of symmetries.
- Kill test (a) stops at primes below 3000. The targeted search of (b) is per row: for the 6 survivors with two zero rows no joint triple was searched.
- Lemma N*: no second implementation and no reading by anyone. Only choices of Q with at most three kept terms are used (more terms need a separate non-vanishing argument). The content of H/h is not exploited: in the example of 4.3 the cofactor has a rational factor of the size of p_2, which would sharpen the inequality a great deal. No attempt to combine N* with the factorisation trick of Lemma Z.
- The status column in `rh_nstar_356.py` is parsed by class from `m3_table.json`; I did not reconcile it with PATTERN's count of 202 closed orbits.
- Nothing on the 16 remaining orbits beyond listing them; nothing at the prime 2 or at primes not dividing M; nothing on Omega1(M) = 4 or higher exponents.

## Files (all in <workspace>/rev_half/)

| file | what |
|---|---|
| rh_core.py, rh_gauss.py | relations from K, row families, inequalities, exact certificate checker; Gaussian helpers |
| rh_close.py, .log, .json; rh_half_closed_54_certificates.json; rh_half_survivors_26.json | section 3 |
| rh_test_int.py, .log; rh_test_int3.py, .log; rh_real.py, rh_real_600000.log | tests of sections 1 and 2 |
| rh_planted.py, rh_planted_400.log | planted control (c) |
| rh_kill2.py, rh_kill2_3000.log, .json; rh_kill.py, rh_kill_400.*, rh_kill2_400.*; rh_kill_3000_slow_partial.log (slow run, abandoned) | kill tests (a), (b) |
| rh_target.py, .log; rh_target_six.py, .log; rh_mutate.py, .log | (b) targeted and constructed; (d) |
| rh_sym.py, .log | verdicts on random images under symmetries |
| rh_normN.py; rh_normN_local.py, .log; rh_normN_real.py; rh_normN_real2.py, rh_normN_real2_150000.log | Lemma N |
| rh_nstar.py, .log; rh_nstar_real.py, rh_nstar_real_60000.log; rh_nstar_356.py, .log; rh_nstar_*.json | Lemma N* |
| rh_close2.py, .log, .json; rh_new_closures_N_UNREVIEWED.json; rh_survivors_after_N_UNREVIEWED.json (the 18) | closures with N |
| rh_new_closures_10_Nstar_UNREVIEWED.json; rh_survivors_16_after_Nstar_UNREVIEWED.json | closures with N* |
