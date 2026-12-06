# Selmer session, part 3: p : 2, a one-prime probe, and generic ranks of the Lemma F classes

Written by an AI model (Claude), 4 Dec 2026; not read by a person. Tier D throughout. Every rank, Selmer and root-number
figure here was computed by one program (PARI/GP, or `selm.py` where it says so). Scripts and outputs are in
`generic_rank/`.

## 1. The p : 2 family is already excluded

The conductor asked for a write-up and certification of the p : 2 family (`E08_SELMER_NOTE.md` §4,
`NOTE_4DEC_PART2.md` §4). That work is not needed: the repo's own Lean theorem `IsMSS.edge_norm` (`G1Norm.lean`,
Result 1b of `G1_FULL_SYSTEM.md`) says every prime ≡ 5 mod 8 divides m² + n² to an even power. For m odd,
m² + 4 ≡ 5 mod 8, so every ratio m : 2 is already excluded, and more generally every ratio with v₂(mn) = 1. This is
why the census has no rows with n = 2. The torsion claim in the brief (Z/4 × Z/2, never Z/8 × Z/2, since that would
need b to be a square) is correct, but there is nothing left to certify.

## 2. One-prime probe: negative

Ratios that pass Result 1b have 4 | mn, which brings in the unknown γ (`E08_SELMER_NOTE.md` §3). With b prime, every
one-prime family tried has dim Sel₂ ≥ 3 (`fam4.py`, dimension: count):

| family (b = m² + n² prime) | dims |
|---|---|
| (p, 4) | 3:61, 4:108, 5:80, 6:21, 7:1 |
| (p, 8), (p, 16), (4p, 1), (8p, 1) | minimum 3 in each |
| (p, 4), b not required prime | 2:23, 3:171, ... |

On all ratios of opposite parity that pass odd5 and the 484 mod-p classes (`probe.py`), m ≤ 1000 gives
{2:19, 3:66, 4:79, 5:68, 6:24, 7:7}; up to m ≤ 2000, 27 have dim 2, and only (576, 257) and (788, 91) of those have
m² + n² not a square. So no family defined by one primality condition forces dim 2.

## 3. Generic Mordell–Weil rank over Q(r) of the 16 Lemma F classes

Method, for each class (one representative each, Jacobian Y² = X³ − 27I·X − 27J of the quartic):

- **Upper bound.** At a value r₀ where the Gusić–Tadić injectivity criterion holds (arXiv:1409.7189, Thm 1.1 for full
  2-torsion, Thm 1.3 for one 2-torsion point; read from a paraphrase, applied conservatively with signs and the
  content's squarefree divisors), the specialization map is injective, so generic rank ≤ rank E_{r₀}(Q). PARI
  `ellrank` gave lower = upper at the r₀ listed (`gt.gp`, `gt.out`).
- **Lower bound.** An explicit point over Q(r) (`ver.gp` checks the quartic value is a square in Q(r)), mapped to a
  Weierstrass model and shown to have infinite order at r₀ = 7/3 and 11/5 by exact `ellorder` (`low.gp`, `low2.gp`).
  A section of infinite order at one specialization has infinite order generically.

| class | Thm | generic rank | upper bound at | section used (X on the quartic) |
|---|---|---|---|---|
| E_08 | 1.1 | **0** | r = 3/2 | none needed |
| E_LU | 1.1 | **0** | r = 3/2 | none needed |
| E′ (084)/σ | 1.1 | **0** | r = 6 | none needed |
| E″ (LU4)/σ | 1.3 | **0** | r = 6 | none needed |
| E_0L | 1.1 | 1 | r = 3/2 | X = r, (r+1)/(r−1), (1−r)/(r+1) |
| E_04 | 1.1 | 1 | r = 5/2 | X = ±1, ±r |
| E_L4 | 1.1 | 1 | r = 3/2 | ∞, 0, r, 1/r |
| E1 (LU0)/σ | 1.3 | 1 | r = 6 | X = 0 |
| E2 (LU0)/σι | 1.3 | 1 | r = 7/2 | X = r(r²+1)/(r³ ± 2r² + r ∓ 2) |
| Eτ1 (08L)/τ | 1.3 | 1 | r = 3/2 | X = 0 |
| Eτ2 (08L)/τι | 1.3 | 1 | r = 3/2 | X = (r−1)(r²+1)/((r−1)(r²+1) ± 4r(r+1)) |
| E (08LU)/σ | 1.3 | 1 | r = 5/2 | ∞, 0, 1 |
| Ea (08LU) | 1.1 | 1 | r = 3/2 | X = 0 |
| Eb (08LU) | 1.1 | 1 | r = 8/3 | X = 4r²/(r²+1)², −((r²−1)/(2r))² |
| E (LU04)/σ | 1.3 | 1 | r = 6/5 | X = 1, −r² (a root of the quartic) |
| E (08L4)/τ | 1.3 | 1 | r = 3/2 | X = 1, −((r−1)/(r+1))² (a root) |

**What it means for target F.** By Silverman's specialization theorem, a section of infinite order over Q(r)
specializes to a point of infinite order for all but finitely many rational r. So each of the 12 rank-1 classes has
positive rank at all but finitely many ratios, and can close at most finitely many ratios [REV25-C: by rank 0, with one map; a class of multiplicity k ≥ 2 closes a ratio by Demjanenko–Manin whenever its rank there is below k, which generic rank 1 does not prevent (Result 4 of `docs/G1_FULL_SYSTEM.md`; (21,20) by E04)]. Only E_08, E_LU, E′ and E″
can do real work. (Consistent with this, `spec.gp` found no rank-0 specialization of any rank-1 class in 63 tries,
while E_08 and E_LU had rank 0 at every small r tried; `spec.out`.)

**Root numbers.** Over 57 ratios each, the root number is about half +1, half −1 for every class (`rootno.out`;
E_08 35/22, E_LU 29/28, E′ 24/33, E″ 28/29). Where it is −1, the 2-parity theorem (Monsky; Dokchitser–Dokchitser,
cited from memory, not checked here) makes the 2-Selmer rank odd, so 2-descent cannot show rank 0 on that curve. So
even the four rank-0 classes each cover only about half the ratios, and any closing argument has to combine them.

## 4. Correction to earlier notes

`NOTE_4DEC_PART2.md` §4 and its Consequence paragraph, and `E08_SELMER_NOTE.md` §4 ("A forced rank 0, on a thin
family"), describe ratios p : 2 that Result 1b already excludes. Their Selmer computations stand, but the family adds
nothing to the census.

## Prior art pointers (not checked against the sources)

- Gusić and Tadić, "Injectivity of the specialization homomorphism of elliptic curves", arXiv:1409.7189. [0.9.0
  (PROMO): arXiv:1409.7189 and arXiv:1211.3851 are different preprints with the same title. This note and the generic-rank
  lower bounds of 0.9.0 cite 1409.7189 (its Thms 1.1, 1.3 were read against the PDF by the review r1 of
  `reviews/tier_promotions_0.9.0/`); `LEDGER.md`'s rows on `E_mix` and its tier-E row cite 1211.3851, Theorem 2.2,
  which review z30 read through a summarising reader (`reviews/review_z30.md` §4a); neither the 0.9.0 writer w1 nor
  its review r1 read 1211.3851.]
- Silverman, specialization theorem (Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, III.11).
- E_08 is the Legendre family over the level-4 modular curve, an elliptic modular surface in Shioda's sense, whose
  Mordell–Weil group over C(r) is torsion; that matches generic rank 0 here.

## 5. A parity barrier for the rank-0 quotients

`fourw.gp` computed the root numbers of E_08, E_LU, E′ and E″ on every coprime opposite-parity ratio with m ≤ 40 and on
the 263 with m ≤ 1000 that pass odd5 and the mod-p classes (`ratios.py`, `four_w.out`; PARI `ellrootno`, one program).

- The four signs look independent: pairwise agreement is close to half, and all four are −1 for 26 of 331 ratios
  (m ≤ 40) and 20 of 263 (filtered, m ≤ 1000), near the 1/16 that independence would give.
- Cross-check: for E_08, the parity of dim Sel₂ − 2 from `selm.py` matches the root number on all 587 ratios
  (w = −1 exactly when it is odd), so the two programs agree on the parity statement used next.
- Where all four are −1, 2-descent on these quotients cannot give rank 0 (2-parity, cited from memory above). Those 20
  ratios are (21,20), (72,65), (91,60), (156,133), (195,28), (220,21), (253,204), (351,280), (388,287), (396,203),
  (460,429), (476,93), (541,476), (609,200), (812,645), (820,799), (868,765), (889,320), (964,541), (992,705). [I25: the 20 such ratios with m ≤ 1000 are all closed in the census by other methods (`docs/CENSUS_TABLE.md`: 16 by Demjanenko–Manin, (195,28) and (609,200) by the Lean second-descent chains, (820,799) and (889,320) by Magma's two-cover descent)]
- **All 20 are among the 157 pairs that the repo's Result 3 leaves open** (`scripts/census/g1_full/open_pairs_1000.txt`), as
  the barrier predicts. Of the 99 filtered opposite-parity pairs in that list, 20 have no +1 sign, 38 one, 34 two,
  7 three; of the 164 filtered pairs Result 3 closes, 20 have four +1 signs and only 25 have one.

So rank 0 on Lemma F's quotients cannot be the uniform route: if the signs really are independent, about 1 ratio in 16
has no quotient that 2-descent can close [I25, corrected by REV25-C: that is, none of the four rank-0 quotients has a rank 0 that 2-descent can prove; Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred], and those ratios need a rank-1 method (Result 4's Demjanenko–Manin) or
something beyond Lemma F. Independence is observed here, not proved.
