# The 1/16 parity barrier: explicit root numbers of the four rank-0 quotients

Written by an AI model (Claude) on 4 Dec 2026. Not read by a person. Tier D throughout.
Every computation here used one program (PARI/GP 2.15.4). The formulas were found from data.

## Question

Lemma F leaves four elliptic quotients of the fibre Jacobian with generic rank 0 over Q(m/n):
E08, ELU (the mirror of E08), E' = Ep(084)/sigma and E'' = Epp(LU4)/sigma (models in models.gp).
NOTE_4DEC_PART3.md observed that about 1 ratio in 16 has all four root numbers -1, and that
2-descent on the four rank-0 elliptic quotients [I25: these words added] cannot close such a ratio (2-parity) [REV25-C: precisely, 2-descent cannot prove rank 0 for any of the four; Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred] [I25: the 20 such ratios with m ≤ 1000 are all closed in the census by other methods (`docs/CENSUS_TABLE.md`: 16 by Demjanenko–Manin, (195,28) and (609,200) by the Lean second-descent chains, (820,799) and (889,320) by Magma's two-cover descent)]. Is the 1/16 a real independence phenomenon or a
congruence artefact, and what would it take to prove it?

## Result 1: closed forms (formula.gp)

Write a = m^2 - n^2, b = m^2 + n^2, gcd(m,n) = 1, m - n odd. Then

- w(E08) = -w2 * prod_{odd p | mn} (-1) * prod_{p | b} (-1) * prod_{p | a} (-(-1/p)),
  with w2 = +1 if v2(mn) = 1, else -1.
- w(ELU) = prod_{p | a} (-1) * prod_{p | b} (-1) * prod_{odd p | mn} (-(-1/p)).
- w(E') = -prod_{odd p | mn} (-(2/p)) * prod_{p | a, v_p(a) odd} (-1/p) * B(m,n,1).
- w(E'') = -w2'' * prod_{p | a} (-(2/p)) * prod_{odd p | mn, v_p(mn) odd} (-1/p) * B(m,n,2),
  with w2'' = -1 if v2(mn) odd, else -(2/o), o the odd part of mn.

B(m,n,t) is the product over p | b with v_p(b) even of -(t*b_p/p), b_p = b / p^{v_p(b)}.

Checks (formula vs PARI's ellrootno on a minimal model): all 18,281 ratios with m <= 300
(chkf.out) and 1,500 random ratios with m <= 10^7 (bigchk.out). No mismatch in any class.

By hand (unreviewed): at odd primes dividing mn or b, E08 has split multiplicative reduction
(w_p = -1); at p | a it is split iff (-1/p) = 1. E' is the twist by 2b of
C: y^2 = (x+m^4)(x+n^4)(x+m^2n^2), and at p | b with v_p(b) even, C is split iff (2/p) = 1.
ELU and E'' are the images of E08 and E' under (m,n) -> (m+n, m-n). The 2-adic factors and the
additive cases were read off data tables, not proved [I25: the 2-adic factors of E08, ELU and E' (the last when 4 | mn) are since proved by hand in `prime2/PRIME2_NOTE.md`; that of E'' is not].

## Result 2: the four signs look independent

On the 96,219 ratios with m <= 1500 that pass the repo's congruences (4 | mn and the edge-norm
law: primes = 5 mod 8 divide b to even power), each of the 16 sign patterns has share between
6.0% and 6.4% (expected 6.25%). The mean of every product of a non-empty subset of the four
signs is at most 0.008 in absolute value (joint.out). All four equal to -1: 6,052 ratios (6.29%).

## What this means

1. The barrier is not a congruence artefact. Every sign is a twisted Liouville-type function:
   a product over the prime factors of the forms m, n, m - n, m + n, m^2 + n^2, each prime
   weighted by a fixed character ((-1/p), (2/p) or a Jacobi symbol). No congruence on (m, n)
   fixes the four signs.
2. So "density 1/16" is exactly a Chowla-type statement: cancellation in sums of twisted
   Liouville functions over products of distinct linear forms and the norm form m^2 + n^2.
3. Every irreducible factor has degree at most 2. That is the range where such results are
   sometimes known: Green-Tao (Mobius along linear forms of finite complexity), Matthiesen
   (multiplicative functions on norm forms), Helfgott (root numbers in one-parameter families;
   his paper math/0408141 proves zero average unconditionally only when the Chowla-type
   hypothesis is known, e.g. degree 3 forms, four linear factors, "essentially" degree 2).
   Our products have degree 6 with a quadratic factor, so the known results do not apply
   directly as far as I can tell. Whether they combine to give 1/16 unconditionally is open:
   it needs cancellation for these degree-6 products with a quadratic factor, which the cited
   results do not give; not proved here [I25: reworded at integration].
4. Infinitely many admissible ratios with all four signs -1 would follow from the density
   statement. I did not find an unconditional construction.

## Status

- New-looking (unreviewed): the closed forms and the independence data. Not checked against
  docs/G1_FULL_SYSTEM.md, NOVELTY.md or LEDGER.md beyond the 1/16 remark in the doc.
- Not proved: 2-adic and additive local factors; density; infinitude. [I25, release 0.8.5: superseded for E08, ELU and E' by `prime2/PRIME2_NOTE.md`, which proves the prime-2 factors by hand for E08 and ELU at all ratios and for E' when 4 | mn (every admissible ratio); w_2(E'') stays from data.]
- This does not close any row. It explains why 2-descent on the four rank-0 elliptic quotients [I25: these words added] alone cannot close all ratios [REV25-C: that is, cannot prove rank 0 of one of the four at every ratio; Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred].

## Files

models.gp, formula.gp, chkf.gp/chkf.out, bigchk.gp/bigchk.out, joint.gp/joint.out, SHA256SUMS.
Run each with `gp -q FILE.gp < /dev/null` from this folder.
