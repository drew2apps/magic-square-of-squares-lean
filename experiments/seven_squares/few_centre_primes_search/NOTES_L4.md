# L4: centres with one or two primes ≡ 1 (mod 4)

Written by an AI model; not read by a person. Experiment, not counted. Nothing here changes the census. Reviewed by a
separate AI agent (z31, run 14, `reviews/review_z31.md`): the lemmas and the searches hold; text fixes applied.

The question: is there a configuration of seven squares e², e² ± x₁, e² ± x₂, e² ± (x₁ + x₂) (x₁, x₂, x₁ + x₂ > 0
distinct: three of the four lines through the centre of a magic square complete, in the pattern a, b, a + b that
every magic square of nine squares contains; the configuration of Lemma R1) whose centre root e has exactly one, or
exactly two, distinct prime factors ≡ 1 (mod 4)? The other pattern of three complete lines, deviations x₁, x₂ and
(x₁ + x₂)/2, is not searched.

## Bottom line

- **None in the ranges searched.** *(computed, exact: every candidate the residue search printed was decided in exact
  integers by `l4_check.py`)*
  - e = g·p^a: there is none, by Lemma R1 (review z22, a written proof; kernel-checked in Lean since run 14,
    `MagicSquareOfSquares/FewSplitPrimes.lean`; Theorem S1 of round 8, `centre_primes/sunit_r1/SUNIT_R1.md`,
    reviewed by z27, gives a second proof). The runs for every prime p ≡ 1 (mod 4) with p < 10⁶ and 1 ≤ a ≤ 60
    (2,350,500 values of p^a, 143,380,500 signed deviations) and p < 1.3·10⁶, a ≤ 64 (3,197,504 values) found no
    relation x₁ + x₂ = x₃, nondegenerate or degenerate: a numerical check of that theorem, not evidence for an open
    case.
  - e = g·p^a·q^b for primes p < q ≡ 1 (mod 4), q < 10⁴, 1 ≤ a, b ≤ 30: 185,136 prime pairs, 166,622,400 centres,
    none. Further: q < 3·10⁴ with a, b ≤ 30 (1,296,855 pairs, 1,167,169,500 centres) and q < 10⁵ with a, b ≤ 10
    (11,436,153 pairs, 1,143,615,300 centres): none. Largest: q < 10⁵ with a, b ≤ 30 (11,436,153 pairs,
    10,292,537,700 centres): none. Widest: q < 3·10⁵ with a, b ≤ 10 (84,233,710 pairs, 8,423,371,000 centres):
    none. Longest primes: q < 10⁶ with a, b ≤ 4 (767,320,725 pairs, 12,277,131,600 centres) and q < 10⁶ with
    a, b ≤ 6 (767,320,725 pairs, 27,623,546,100 centres, round 15): none. The CASE3 flags (7,074, 8,425, 566, 10,048,
    609, 41 and 159) were all decided exactly: no relation. The seven-square two-prime search stops here (round 15).
    For a = b = 1 this checks Theorem S2 of round 8 (e = pq; a written proof, reviewed by z27 and z28 in run 14). For
    a + b ≥ 3 the question is open (round 8: the two-prime theorem is not proved; e = p²q is the first open case), and
    these runs are evidence (tier D). By centre root the seven ranges together are complete only for cores
    p^a·q^b < 5,000,165 (the least core left out is 5·1,000,033), well inside seven.c's range; their reach is along
    the family.
  - Here g is any positive integer whose prime factors are 2 or ≡ 3 (mod 4), with no bound on g (Lemma 2), so the
    "extra factor 2^c" of the prompt is covered whatever the normalisation.
- The largest centre root covered is about 10³⁹¹ for one prime ((1,299,989)⁶⁴, a proved case) and about 10³⁰⁰ for
  two primes ((99,961·99,989)³⁰), times any g, far beyond seven.c (centre root 10⁹) and Chaffin (10¹⁴), but only on
  this thin family: below 10⁹, these centres are a small part of all centres.
- **Brute force (`l4_brute.py`):** for every centre root e ≤ 20000, with no restriction on its primes, the deviations
  found by enumerating s directly have no relation x₁ + x₂ = x₃ at all. For each of the 13,027 of those e with one or
  two primes ≡ 1 (mod 4), the enumerated set equals g²·D(p^a q^b) from the parametrisation. The search program's
  checksums agree with the enumeration on seven small ranges, and two planted controls are found every time.

## How it works (each step a written proof here, elementary, read by no person; review z31: holds)

**Lemma 1 (the deviation set).** Let e = p^a·q^b (b = 0 allowed) with p = ππ′, q = σσ′ in ℤ[i]. A line through the
centre is e² − x = s², e² + x = t², i.e. 2e² = s² + t², x = (t² − s²)/2. By unique factorisation,
s + ti = ε(1 + i)·π^k₁π′^(2a−k₁)·σ^k₂σ′^(2b−k₂) for a unit ε, and (s + ti)² = ±2i·z² gives x = ±Im(w) with
w = π^(2k₁)π′^(4a−2k₁)σ^(2k₂)σ′^(4b−2k₂). Conversely each w gives a line (`l4_exact.dev_set` checks e² ∓ x are
squares for every value). The index (k₁, k₂) and its mirror (2a − k₁, 2b − k₂) give x and −x, (a, b) gives x = 0,
and different index classes give different |x| (|x| fixes {s², t²}, and two Gaussian integers with the same
{|s|, |t|} are associates or associate to conjugates). So D, the set of nonzero signed deviations, has
(2a + 1)(2b + 1) − 1 elements, and is closed under negation. A configuration exists iff u + v = w for some
u, v, w ∈ D with |u|, |v|, |w| pairwise distinct (sort the signs out using −D = D).

**Lemma 2 (the factors 2 and ≡ 3 mod 4).** If r ≡ 3 (mod 4) is prime and r | e, then s² + t² = 2e² ≡ 0 (mod r) forces
r | s and r | t. If 2 | e, then s² + t² ≡ 0 (mod 8) forces s, t even. Either way (s, t) ↦ (s/r, t/r) is a bijection
onto the lines of e/r, so D(g·e) = g²·D(e) for every g whose primes are 2 or ≡ 3 (mod 4), and the relation
x₁ + x₂ = x₃ is invariant under the scaling. So nothing new is needed for an extra 2^c, or for any such g.
`l4_brute.py` checks D(e) = g²·D(p^a q^b) for every e ≤ 20000 of this shape. (Step 1 of `centre_primes/sunit_theorem/SUNIT_THEOREM.md` proves the same for primes ≡ 3 (mod 4); its remark
that every prime of a primitive centre root is ≡ 1 (mod 4) also needs the prime 2, which is the mod-8 argument
here. The lemma makes the question of whether the normalisation allows 2^c moot for this search.)

**Lemma 3 (reduction, used by the pruned mode).** In ℤ[i], Im(w) is divisible by p iff 0 < k₁ < 2a (if 0 < k₁ < 2a
then w = p^j·w′ with j ≥ 1; if k₁ ∈ {0, 2a} then w ≢ 0 and w̄ ≡ 0 modulo one of π, π′, so Im(w) ≢ 0 mod p).
Suppose p divides two of x₁, x₂, x₃ = x₁ + x₂. Then it divides the third, and all seven values e² ± xⱼ. They are
squares, so p² divides each, hence p² | xⱼ and p | s, t on every line, and dividing by p² gives a configuration at
e/p. So a configuration at p^a q^b either has at most one deviation divisible by p and at most one divisible by q,
or there is one at p^(a−1)q^b or p^a q^(b−1). The searches cover a, b from 1 up, and b = 0 is the single-prime search
(in every run q < Q ≤ 10⁶ and b ≤ 30, inside the one-prime run p < 10⁶, a ≤ 60; Lemma R1 also proves this case), so it is enough to look, at each (a, b), for relations with at most one deviation divisible by p
and at most one divisible by q. Then one of the three is prime to both p and q, and the pruned mode `twop` tests every
case: u prime to both with v prime to p and u + v prime to q; u prime to both with v prime to q and u + v prime to p;
and u, v both prime to both with u + v divisible by p and q (the CASE3 flags, decided exactly). D being closed under
negation lets any of the three deviations play u.

**Lemma 4 (no degenerate relation).** A degenerate relation means x and 2x both deviations, i.e. e² − 2x, e² − x,
e², e² + x, e² + 2x five squares in arithmetic progression, which the classical theorem that four squares are never
in a nonconstant arithmetic progression (Fermat, Euler; quoted) rules out. So the degenerate counts are 0 of
necessity, and every DEG line could only have been a residue coincidence. None was printed.

## Arithmetic and certification

- `l4_search.c` computes the deviations as residues mod M = 2⁶¹ − 1. An exact relation holds mod M, and the
  distinctness of |u|, |v|, |w| is decided from the indices, not the residues, so no exact relation can be missed.
- A residue relation (CAND, DEG), two indices with one residue (COLL) or a CASE3 flag is only a candidate. Every such
  centre is printed, and `l4_check.py` decides it with exact integers (`l4_exact.py`).
- Positive controls: `plant` adds x(0) + x(1) to each single-prime set and `twopplant` adds one sum to the pruned
  sets; the finder reports every planted centre (147 of 147 and 1,980 of 1,980). The unpruned `two` and the pruned
  `twop` both report no candidate on the same 1,980 centres (q < 100, a, b ≤ 6): agreement of two zeros, not a test
  of the pruning. Review z31 tested the pruning with planted relations in every pattern of cases 1 and 2 (every u in
  Bo, every v, both passes, a new class or an existing element's), and compared the CASE3 flags with an independent
  exact computation (identical on q < 2000, a, b ≤ 3 and q < 300, a, b ≤ 8).

## Three primes (L4-3, rounds 15 and 16; four ranges, stopped)

Reviewed in run 15 by a separate AI agent (z36, part B, `reviews/review_z36.md`): the pruning is complete (hand case
analysis and a mutation test of the C code), every validation number and the four ranges hold (tier D); its text fixes
are applied below.

- **The question.** Centres e = g·p^a·q^b·r^c, primes p < q < r ≡ 1 (mod 4), |D| = (2a+1)(2b+1)(2c+1) − 1: is
  there a relation x₃ = x₁ + x₂ (seven squares, three distinct |x|), or a pair with x₁ + x₂ and x₁ − x₂ both in D
  (nine squares, four distinct |x|)? Theorem T2 (tier C; kernel-checked with Lemma R1 in `NineTwoPrimes*.lean`, tier A)
  excludes nine squares with two primes for all exponents, so three primes is the frontier for the magic square.
- **Reduction (Lemma 3, prime by prime).** If a prime divides two of the three deviations, the configuration
  reduces to e/p. So a minimal relation y₁ + y₂ + y₃ = 0 has each prime dividing at most one yᵢ, and its reductions
  are centres with two primes or one. Those are covered: one prime by Lemma R1 (kernel-checked, `FewSplitPrimes.lean`),
  two primes by the twop runs above (q < 10⁴ with a, b ≤ 30, q < 10⁵ with a, b ≤ 30, q < 10⁶ with a, b ≤ 6), and
  e = pq by Theorem S2 (tier C: a written proof read only by AI agents; reviews z27, z28). Every three-prime range
  below has its reductions inside these. *(a written proof, read by no person (review z36: holds): the lemma; the
  containment is checked range by range)*
- **Patterns.** Up to symmetry: A, all three primes on one y (the other two are corners: 8 values prime to p, q, r;
  flagged as CASEA when y₂ + y₃ ≡ 0 mod p, q and r, then decided exactly); B(t), two primes on y₁ and t on y₂;
  C, one prime on each y. `x(k)` is divisible by pⱼ iff 0 < kⱼ < 2aⱼ.
- **Nine squares are covered by the seven-square search**: a nine-square pair (x₁, x₂) with four distinct |x|
  contains the triple x₁, x₂, x₁ + x₂ with three distinct |x|. Mode `three` (no pruning) also tests nine squares
  directly on small ranges.
- **Validation** *(computed, exact)*: `l4_brute3.py` (independent enumeration of 2e² = s² + t², no parametrisation):
  506 centre roots e ≤ 40,000 with three primes, every deviation set equal to g²·D(core), no relation; the C
  checksums of three full-mode runs equal the brute force's; the CASEA flag lists of two pruned runs (62 and 1 flags)
  equal an exact recomputation (SHA-256); and all 236,928 index triples with each prime dividing at most one
  deviation (a, b, c ≤ 2) are matched by one of the three loop conditions
  of `l4_three.c`, restated in Python (part 4 of `l4_brute3.py`); review z36 tested the C loops themselves with copies
  at moduli 2^13 - 1 and 2^11 - 1: all 1,121 unpruned residue relations meeting the pattern condition were found by
  the pruned mode, and no other. Planted controls (mode `threepplant`) are found in
  the expected numbers: 32·W_t − 16 per pattern B(t) and 16·W·W′ − 16 for C, per centre (e.g. 3,273,984 ×3 and
  5,729,472 for R = 300, a, b, c ≤ 2).
- **Runs** (every p < q < r < R, each exponent from 1 to the bound; complete along each family):
  - R = 100, a, b, c ≤ 30: 165 prime triples, 4,455,000 centres. No candidate; 56,721 CASEA flags, all decided
    exactly: no relation. *(computed, exact)*
  - R = 1000, a, b, c ≤ 10: 82,160 triples, 82,160,000 centres. No candidate; 9,370 CASEA flags, all decided
    exactly: no relation. *(computed, exact)*
  - R = 10⁴, a, b, c ≤ 3: 37,459,184 triples, 1,011,397,968 centres. No candidate; 221 CASEA flags, all decided
    exactly: no relation. *(computed, exact)* 6,619 core-seconds.
  - R = 5·10⁴, a = b = c = 1: 2,757,064,674 triples (every p < q < r < 5·10⁴), as many centres. No candidate; 1 CASEA
    flag, decided exactly: no relation. *(computed, exact)* 15,353 core-seconds. Its reductions are centres pq,
    excluded by Theorem S2 (tier C).
  - The three-prime search stops here (round 16).
- **Coverage by centre root.** Along the families the ranges reach centre roots of about 10¹⁷⁶ ((83·89·97)³⁰), times any g.
  By centre root they are complete only for small cores: after all four ranges the least core left out is
  5·13·50,021 = 3,251,365, inside seven.c's range (every centre root up to 10⁹). So these runs say nothing new for
  centres up to 10⁹; their reach is along the families.
- **Prior art: github.com/uwe-schwarz/magic-squares-of-squares** (AI-generated and unrefereed, as its README says;
  only its READMEs were read, through a summarising reader, and none of its code was run). Its scope is the full
  nine-square configuration and three-offset relations it calls "111" and "211"; whether "111" is exactly the
  relation x₃ = x₁ + x₂ searched here was not checked. As its READMEs state:
  - all 134 switching classes of centre roots p²qr (118 excluded by filters, 16 left) scanned with no hit for
    p, q, r ≤ 2·10⁴ (e ≤ 8·10¹⁶), and the 16 surviving classes, with proved inequalities, to p, q, r ≤ 1.4·10⁵
    (e ≤ 1.2·10¹⁹);
  - an exhaustive centre-root scan for all three-offset 111 and 211 relations up to e = 5·10⁸, and a scan of every
    centre root up to 10¹¹ whose split primes are ≤ about 316,228 (no 111 or 211 relation, no full configuration);
  - squarefree centre roots pqr impossible for the full configuration, and two-prime centre roots impossible, both
    claimed as proofs (unreviewed here; it flags "general intermediate-index configurations" as open). Review z35 read the
    two-prime proof: it is for nine squares, all exponents; for seven squares the general two-prime case is open in
    every source that review read (review z44, run 16: except for `e = p²q`, claimed impossible for all primes, and `p³q`,
    `p²q²` in part, by github.com/Igkerdouki/magic-square-congrua, 7 September 2026, computer-assisted, unaudited).
  **Relation to the ranges here.** For nine squares, its p²qr scan reaches far larger primes (1.4·10⁵ against 10⁴
  here for exponents ≤ 3), and its pqr claim, if correct, contains the R = 5·10⁴, a = b = c = 1 range. What these
  runs add is: seven squares (three complete lines) rather than nine, which its READMEs do not treat under that name;
  and higher exponents (up to 30 for primes below 100, up to 10 below 1000), which its p²qr and pqr work does not
  reach. By centre root its 5·10⁸ scan and seven.c's 10⁹ both exceed the 3,251,365 complete here. Nothing here
  confirms or tests its claims.
- `l4_three.c` (sha256 8bc03ed4cbef27356823eacc1e089cfcfb550873d70d2395c48e260eda06ebf5; compiled with
  `gcc -O2 -Wall -o l4_three l4_three.c -lm`, gcc 13.3.0), `l4_check3.py` (decides CAND, NINE, COLL and CASEA lines
  exactly), `l4_brute3.py` and `l4_brute3.txt`. Times: R = 100, 30 in 432 s; R = 1000, 10 in 1,509 s (core-seconds).

## Files

- `l4_search.c` (sha256 c03a616e6ee0f1aa51419967ff48642dfc56bfd42154954c4861d41f4493fe55; compiled with `gcc -O2 -Wall -o l4_search l4_search.c -lm`, gcc 13.3.0).
- `l4_exact.py` (exact deviation sets), `l4_check.py` (decides the candidates), `l4_brute.py` and `l4_brute.txt`.
- Run outputs (`one_*.txt`, the `twop` parts) are in the hand-off tar, not in the repository folder; their SUMMARY
  lines, times and exact checks are quoted in `l4_runs.txt`. Times on this 4-core machine: one 10⁶ 60 in 14 s;
  twop 10⁴ 30 30 in 616 s of one core; twop 3·10⁴ 30 30 in 4,371 s; twop 10⁵ 10 10 in 2,382 s;
  twop 10⁵ 30 30 in 38,909 s (about 2.7 h on 4 cores).
  twop 3·10⁵ 10 10 in 20,398 s; twop 10⁶ 4 4 in 28,421 s. twop 10⁶ 6 6 in 66,660 s (about 4.6 h on 4 cores; the run shared the
  machine at the end).

## Proposed CI lines

```
python3 -I experiments/seven_squares/few_centre_primes_search/l4_brute.py      # about 40 s, prints l4_brute.txt and '# matches'
python3 -I experiments/seven_squares/few_centre_primes_search/l4_brute3.py     # about 100 s, prints l4_brute3.txt and '# matches'
```
