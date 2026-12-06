# E_08 and Lemma F, part 2: the other j-invariants, the cross-check, and proofs of the local images

Written by an AI model (Claude), 4 Dec 2026; not read by a person. Tier D throughout. Computations are one program
each (PARI/GP 2.15.4 or Python 3 with SymPy 1.14.0); the written proofs in section 3 have not been checked by anyone.
This adds to `E08_SELMER_NOTE.md` (same folder). Inputs: the conductor's `LEMMA_F_NOTE.md` (§1 forms, §3 table) and
the other research session's `selmer_matrix_e08.py`, both read from the notes package the owner sent; neither was edited.

## 1. j-invariants of all 16 elliptic classes of Lemma F (`lemma_f_j/`)

Forms of LEMMA_F_NOTE §1 with n = 1, m = r. For each piece C_T the quotients were built exactly as LEMMA_F_NOTE §3
says: σ-quotients y² = g(X), y² = X·g(X) with f(t) = g(t²); τ-quotients after t = (1 + s)/(1 − s) (the script checks
that each f used is palindromic of the stated degree); E_a, E_b from the σ̄ι-quotient of 08LU, which is palindromic as
a sextic in X (checked), split the same way. j was computed exactly over Q(r) from the quartic invariants I, J, and
checked against PARI's own `ellfromeqn` model at r = 7/3 and r = 12201/7360: all 24 curves agree.

| class (LEMMA_F name) | atoms computed | deg of j in r (num, den) |
|---|---|---|
| E_08, E_LU | 08, LU | 24, 20 (same j: the Q(i) twist pair of LEMMA_F §3) |
| E_0L | 0L (0U, 8L, 8U in `jpairs.out`) | 24, 22 |
| E_04 | 04 | 12, 10 |
| E_L4 | L4 | 12, 8 |
| E′ | 084/σ̄, 084/σ̄ι | 12, 8 |
| E″ | LU4/σ̄, LU4/σ̄ι | 12, 12 |
| E₁ | LU0/σ̄, LU8/σ̄ι | 36, 30 |
| E₂ | LU0/σ̄ι, LU8/σ̄ | 36, 34 |
| E_τ1 | 08L/τ̄, 08U/τ̄ι | 36, 34 |
| E_τ2 | 08L/τ̄ι, 08U/τ̄ | 36, 34 |
| E(08LU) | 08LU/σ̄ | 48, 46 |
| E_a | from 08LU/σ̄ι | 48, 40 |
| E_b | from 08LU/σ̄ι | 48, 44 |
| E(LU04) | LU04/σ̄, LU84/σ̄ | 24, 24 |
| E(08L4) | 08L4/τ̄, 08U4/τ̄ | 24, 20 |

- **No j(r) is constant**: none of the 16 elliptic classes is isotrivial.
- The 16 classes give **15 distinct j-functions**; the only coincidence is E_08 / E_LU, LEMMA_F's known twist pair.
  (E_04 and E_L4 have different j, as expected for 2-isogenous curves.)
- Within each class the atoms have identical j(r), and the pairing of atoms matches LEMMA_F's transport rules
  (τ sends LU0/σ̄ to LU8/σ̄ι; σ sends 08L/τ̄ to 08U/τ̄ι). This is consistent with Theorem F2; it does not re-prove it.

**The 4 genus-2 classes** (A₂, B(LU04), B(08L4), B(all)) have no j. `g2_iso.gp` computes the Igusa–Clebsch ratios
A⁵/D and A³B/D from the six branch points (200 digits) at r = 7/3, 11/4, 12201/7360: they differ for every class, so
**none of the genus-2 classes is isotrivial** either (numeric, one program). The two σ-quotients of B(all), which
LEMMA_F says are exchanged by τ, give identical invariants at all three r, a useful self-check.

## 2. Cross-check against the other session's `selmer_matrix_e08.py` (`xchk/`)

`xchk.py` loads that script's own functions unchanged (by extracting their definitions; its Parts A–C were not run)
and compares its 2-isogeny bound dim Sel^φ + dim Sel^φ̂ − 2 with my full 2-descent bound dim Sel₂ − 2 (`selm.py`).
Its local solubility test searches all residues mod p, so ratios with a prime above 2·10⁵ (3·10⁶ for the family) were
skipped; no ratio timed out and none had an undecided class.

| set | compared | equal | its bound larger | its bound smaller | skipped |
|---|---|---|---|---|---|
| p : 2 family (240 members) | 15 (p ≤ 1543) | 15 | 0 | 0 | 225 |
| my 560 ratios (m ≤ 20000) | 297 | 274 | 23 | 0 | 263 |

- On the 15 family members both say rank 0.
- On the 23 differences its bound is always **exactly 2 more** than mine, and PARI's `ellrank` (`val2_pari.out`)
  agrees with mine on all 23: rank 0 proved on 5 of them (where its bound says ≤ 2), rank exactly 1 on 12, and the
  remaining 6 have R + s equal to my bound.
- So nothing contradicts either program: both are valid rank bounds, and mine is the sharper one. But the script's
  stated identity "dim Sel²(E) = dim Sel^φ + dim Sel^φ̂" (its docstring, checked there on 11 rows) **fails on these
  23 ratios**; in general only ≤ holds. In its favour, it never undercounted.
- Its validation row (947, 459) is not directly comparable with `selm.py`: with m, n both odd its primitive triple
  swaps the roles of m² − n² and 2mn, so its "E_08" there is the E_LU of (703, 244) in my convention.

## 3. The local images are now proved (written argument)

Notation as in `E08_SELMER_NOTE.md` §1: E: y² = x(x − a²)(x − b²), a = m² − n², b = m² + n², c = 2mn, gcd(m, n) = 1,
m − n odd, descent map P ↦ (d1, d2) = (x, x − a²) mod squares; d1·d2·(x − b²) is a square. Standard facts used:
the local descent map is injective on E(Q_v)/2E(Q_v), and |E(Q_v)/2E(Q_v)| = |E(Q_v)[2]| = 4 for odd p,
= 8 for p = 2, = 2 for v = ∞ (full rational 2-torsion). So in each case it suffices to show that every local point
lands in the claimed set, which has exactly the right size. Odd primes of mn, of b and of m² − n² are distinct
(pairwise coprimality), so each odd bad p is in exactly one case.

**Key lemma.** If p is odd and e_i ≢ e_j, e_k mod p (the other two roots are allowed to collide), then x − e_i has
even valuation for every P ∈ E(Q_p), and its unit part is a square times a fixed class determined below. Proof: if
v(x) < 0 all three factors have the same even valuation and each is x·(1 + O(p)), so x − e_i is a square times x,
and x itself is then a square (the product is). If x is integral and close to e_i, then x − e_i = y²/((x − e_j)(x − e_k))
with the denominator ≡ (e_i − e_j)(e_i − e_k) mod p, a unit. Otherwise x − e_i is a unit and the reduction
ȳ² = (x̄ − ē_i)·(x̄ − ē_j)(x̄ − ē_k) decides its class.

- **∞.** Real points have x ∈ [0, a²] ∪ [b², ∞), so d1 = x ≥ 0, and d2 changes sign: W_∞ = {d1 > 0}, 2 elements. ∎
- **p | mn, p odd.** Here a² ≡ b² (b² − a² = c²), and 0 is isolated. Mod p, ȳ² = x̄(x̄ − ā²)²: if x̄ ≠ ā², x̄ is a
  square; if x̄ = ā², x ≡ a² is a square unit; near 0 the class is (0 − a²)(0 − b²) = a²b², a square; at v(x) < 0 a
  square. So d1 is always a square and W_p = {(1, ·)}, 4 elements. ∎
- **q | b.** Here 0 ≡ b², and a² is isolated (a² ≡ −c² ≢ 0). The isolated factor is x − a² = d2. Mod q,
  ȳ² = x̄²(x̄ − ā²): for x̄ ≠ 0 it is a square; at x̄ = 0 its class is −a², a square because q ≡ 1 mod 4; near a² the
  class is a²(a² − b²) = −a²c², a square. So d2 is a square: W_q = {(·, 1)}. ∎
- **p | m ± n, p odd.** Here 0 ≡ a², and b² is isolated; its factor x − b² has class d1·d2. Mod p, ȳ² = x̄²(x̄ − b̄²):
  x − b² is a square except possibly at x̄ = 0, where its class is −b². *p ≡ 1 mod 4:* −b² is a square, so d1d2 = 1 and
  W_p = {(d, d)}. ∎ *p ≡ 3 mod 4:* d1d2 is a unit class; moreover v(x) is even: if 0 < v(x) < v(a²) the product is
  x²·(1 − a²/x)(x − b²) ≡ x²·(−b²)·(1 + O(p)), not a square; if v(x) > v(a²) it is x·a²b²·(1 + O(p)), so v(x) is even;
  v(x) = v(a²) and v(x) ≤ 0 are even anyway. So d1, d2 are units: W_p = units × units. ∎
- **2, v₂(mn) = 1.** a, b odd, a² ≡ b² ≡ 1 mod 8, v₂(b² − a²) = 4. Claim d1 ∈ {1, 5}, d2 ∈ {±1, ±5}.
  v(x) < 0: v(x) = −2k, and (1 − a²/x)(1 − b²/x) ≡ 5·5 or 1·1 ≡ 1 mod 8, so x is a square: d1 = 1, d2 ∈ {1, 5}.
  v(x) > 0: the product is x·a²b²·(1 − x/a²)(1 − x/b²), forcing v(x) = 2k; for k = 1 the last two factors are each
  ≡ 5 mod 8, for k ≥ 2 each ≡ 1 mod 16, so the unit part of x is ≡ 1 mod 8: d1 = 1, d2 = −a²(1 − x/a²) a unit.
  v(x) = 0: write x − a² = 2^s·w (w odd, s ≥ 1), so x − b² = 2^s w − 16c″ (c″ odd). s = 1: the product is
  4·x·w(w − 8c″) ≡ 4x mod 32·(…), needing x ≡ 1 mod 8, but x ≡ 3 mod 4. s = 3: needs x·w(w − 2c″) ≡ 1 mod 8 with
  x ≡ 1 mod 8, but w(w − 2c″) ≡ 3 or 7 mod 8. Both impossible. s = 2: x ≡ 5 mod 8, d1 = 5, d2 = w odd. s ≥ 4:
  x ≡ 1 mod 16, d1 = 1, and the total valuation s + v(x − b²) is even with one of the two equal to 4, so d2 has even
  valuation. So W_2 ⊆ {1, 5} × {±1, ±5}, 8 elements. ∎
- **2, v₂(mn) ≥ 2.** Now v₂(b² − a²) = 2v₂(c) ≥ 6. Claim d1 is a square. v(x) < 0 and v(x) > 0: as above, but now
  a² ≡ b² mod 64 makes (1 − a²/x)(1 − b²/x) (resp. (1 − x/a²)(1 − x/b²)) a square times 1 + O(2⁶), so x is a square.
  v(x) = 0, x − a² = 2^s w: s = 1 needs x ≡ 1 mod 8 but x ≡ 3 mod 4; s = 2 needs x ≡ 1 mod 8 but x ≡ 5 mod 8; s ≥ 3
  gives x ≡ 1 mod 8, a square. So W_2 ⊆ {1} × (all 8 classes), 8 elements. ∎

**Consequence.** Every row of the matrix in `E08_SELMER_NOTE.md` §3 is now derived, not observed, so `selm.py`
computes dim Sel₂(E_08) exactly from Legendre symbols (agreement with PARI on 560 ratios [0.9.0 (PROMO): 500 ratios of `val2_pari.out` and
the 60 family members of `fam_pari.out`, see `E08_SELMER_NOTE.md` §3] is now a check of the code, not of the rules). With §4 below, the p : 2 family statement (§4 there) is now also derived; its infinitude still
needs Schinzel / Bunyakovsky, and "the ratio closes" still assumes, as before, that the torsion of E_08 pulls back
to t = 0, ∞, ±1 only.

## 4. The p : 2 family formula, proved from §3 (written argument)

> Correction (4 Dec, later): Result 1b of the repo (Lean `IsMSS.edge_norm`) already excludes every ratio with
> v₂(mn) = 1, so every p : 2 ratio. The derivation below is kept, but the family adds nothing; see `NOTE_4DEC_PART3.md` §1.

n = 2, m = p an odd prime, q = p² + 4 prime. Then a = (p − 2)(p + 2), b = q, c = 4p, mn = 2p with v₂(mn) = 1.
Let s run over the primes ≡ 1 mod 4 dividing p² − 4 (t of them; each divides exactly one of p ± 2), and k of them
≡ 5 mod 8.

*Support.* By §3: d1 is a square at p (so even valuation there), d2 a square at q, d1 = d2 at each s, both units at
the primes ≡ 3 mod 4 of p² − 4, and both odd at 2 (W_2 ⊆ {1, 5} × {±1, ±5}). So d1 = q^x ∏ s^{y_s} (d1 > 0 by ∞),
d2 = (−1)^β p^z ∏ s^{y_s}. The 2-adic condition then holds automatically: d1 ≡ 1 mod 4 lies in {1, 5}, d2 is odd.

*Symbols.* q ≡ 4 mod p gives (q|p) = 1 = (p|q) (q ≡ 1 mod 4). p ≡ ±2 mod s gives (p|s) = (±2|s) = (2|s) = (s|p).
p² ≡ 4 mod s gives q ≡ 8 mod s, so (q|s) = (2|s) = (s|q). (−1|q) = (−1|s) = 1. And (2|s) = −1 exactly when s ≡ 5 mod 8.

*Conditions.* At p: (d1|p) = Σ_{s ≡ 5 (8)} y_s = 0. At q: (d2|q) = the same equation. At each s: (d1/d2|s) =
(2|s)·(x + z) = 0, which is one equation x + z = 0 if k ≥ 1 and nothing if k = 0. β never appears.

*Count.* Unknowns β, x, z and t values y_s. If k ≥ 1 the two distinct equations are independent: dim Sel₂ = t + 1.
If k = 0: dim Sel₂ = t + 3. This is the formula that was checked on 418 primes; it is now derived.

**So (unconditional, given §3 and the standard descent facts): if p and p² + 4 are prime and p² − 4 has exactly one
prime factor ≡ 1 mod 4, which is ≡ 5 mod 8, then dim Sel₂(E_08) = 2 and rank E_08(Q) = 0.** (p = 3: p² − 4 = 5, q = 13.)
What stays conditional is only that infinitely many such p exist.

## Files

`lemma_f_j/lemf_j.gp` + `.out` (j of all 24 elliptic atoms, classes, PARI cross-check), `lemma_f_j/g2_iso.gp` + `.out`
(genus-2 non-isotriviality), `xchk/xchk.py` (the cross-check; run as
`python3 -I -B xchk.py selmer_matrix_e08.py <folder with selm.py> <list> <out> <max prime> <seconds>`),
`xchk/fam_pairs.txt`, `xchk/all560.txt`, `xchk/fam_small.out`, `xchk/fam_big.out`, `xchk/r560.out`. The other
session's script is not copied here; it is in the notes package.
