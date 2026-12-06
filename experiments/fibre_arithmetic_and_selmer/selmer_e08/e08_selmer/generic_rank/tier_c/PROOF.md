Written by an AI model (Claude), not read by a person; proposed tier C pending separate review.
Revised 5 Dec 2026 to address the gaps of the separate AI review r1 (`../../reviews/r1/REVIEW.md`); see `../FIXES.md`.

# Generic Mordell–Weil ranks over Q(r) of the 16 elliptic Lemma-F classes: LOWER bounds (and why the upper bounds stay D)

Folder: `tier-promotions/w1/generic_rank_lower/`. Programs (Python 3.13 standard library, exact arithmetic; written
from this text and from `NOTE_4DEC_PART3.md` §3's prose, not from the repository's PARI scripts):

| file | what it does | output | time |
|---|---|---|---|
| `qpoly.py`, `lf_model.py` | same libraries as in `../lemma_f/` (identical copies) | – | – |
| `grl.py` | K1–K3 below | `grl.out` | 0.6 s |

"Tier E" marks a result taken from the literature and not reproved here.

## 0. Statement

Let `K = Q(r)` and let the 16 elliptic classes be those of `../lemma_f/PROOF.md` (atom models from `lf_model.py`;
classes are well defined up to K-isomorphism by Lemma-F §3).

**Dependency.** The passage from one atom to its whole class uses the class isomorphisms of Lemma F §3
(`../lemma_f/PROOF.md`, Theorem LF part 1 and the transport table). This item therefore cannot stand at a higher
tier than Lemma F (review r1, G3).

**Theorem GRL.** Over K the following 12 classes have Mordell–Weil rank **≥ 1**:
`E_0L, E_04, E_L4, E_1, E_2, E_τ1, E_τ2, E(08LU), E_a, E_b, E(LU04), E(08L4)`.
An explicit pair of K-points `P0, P1` on one atom of each class is given in the table of §2; `P1 − P0` has infinite
order in the Jacobian. For the remaining four classes `E_08, E_LU, E′, E″` only the trivial bound `rank ≥ 0` is stated.

**Not promoted (stays tier D):** the upper bounds `rank ≤ 1` (12 classes) and `rank = 0` (`E_08, E_LU, E′, E″`)
of `NOTE_4DEC_PART3.md` §3; see §4. So the generic ranks themselves (`= 1`, `= 0`) remain tier D; this folder
promotes only the lower bounds. Also not promoted: the consequence drawn there from Silverman's specialisation
theorem (positive rank at all but finitely many rational r) — that is tier E given the lower bound, and is not
re-argued here.

## 1. The argument

**Tier E inputs.**
- (S) *Specialisation.* Let `R = Q[r]_{(r − r0)}` (a DVR, residue field Q) and `𝒞 → Spec R` a smooth proper curve
  with geometrically connected genus-1 fibres and a section `P0`. Then `(𝒞, P0)` is an elliptic curve over R (a
  commutative group scheme with zero section `P0`; Katz–Mazur, *Arithmetic moduli of elliptic curves*, Thm 2.1.2),
  every K-point extends to an R-section (properness), and restriction to the special fibre is a group homomorphism
  `𝒞(K) = 𝒞(R) → 𝒞_{r0}(Q)` for the group laws with origins `P0`, `P0(r0)`.
- (T) *Torsion injects under good reduction.* For `E/Q` with good reduction at a prime `p ≥ 3`, `E(Q)_tors → E(F_p)`
  is injective. Two parts: the prime-to-p torsion injects by Silverman, AEC, VII.3.1(b); the p-part needs the
  formal-group result that `E_1(Q_p) ≅ Ê(pZ_p)` has no p-torsion when `v(p) = 1 < p − 1` (AEC Ch. IV §6, torsion in
  formal groups, as applied in Ch. VII §3; review r1 points to "AEC IV.6.1 / VII.3.4"; exact numbering not re-read).
  (An earlier version cited only VII.3.1(b), which covers the prime-to-p part alone.) (T) is used only by route (i)
  below; the main route (ii) needs only (S) and (M).
- (M) *Mazur* (B. Mazur, *Modular curves and the Eisenstein ideal*, Publ. Math. IHÉS 47 (1977), and *Rational
  isogenies of prime degree*, Invent. Math. 44 (1978)). A torsion point of an elliptic curve over Q has order ≤ 12
  (order 1–10 or 12).
- (I) An isomorphism of smooth projective genus-1 curves sending `P0` to O is an isomorphism of elliptic curves (a
  group isomorphism) (AEC III.4.8); a birational map between smooth projective curves extends to an isomorphism.

**Lemma 1 (proof).** Let `y² = q(x)` be an atom model of genus 1 over K (binary form of formal degree 4), and `P0, P1`
two K-points. Suppose that for some good `r0 ∈ Q` (no denominator of `q, P0, P1` vanishes; `q(r0)` squarefree of degree
≥ 3) the point `P1(r0)` has infinite order on `(C_{r0}, P0(r0))`. Then `P1 − P0` has infinite order in `Jac(C)(K)`, so
the class of this atom has rank ≥ 1 over K.
*Proof.* `q(r0)` squarefree of degree ≥ 3 means the model is smooth proper over R (two affine charts, unit
discriminant), so (S) applies with origin `P0`. Specialisation `𝒞(K) = 𝒞(R) → 𝒞_{r0}(Q)` is a group homomorphism
(Katz–Mazur 2.1.2). If `P1` had finite order n in `(C_K, P0)`, its specialisation would be killed by n; so a
non-torsion specialisation forces a non-torsion generic point. By Mazur, "non-torsion at r0" is certified by
`nP ≠ O` for `n = 1, …, 12`. ∎ The classes are K-isomorphic across their atoms (Lemma F §3), so the rank of one atom is the rank of the
class.

**How `grl.py` certifies "infinite order at r0" (K2).** At each `r0 ∈ {7/3, 11/5}` the program specialises `q, P0, P1`,
checks `q(r0)` squarefree of degree ≥ 3, and transforms `(C_{r0}, P0(r0))` to a Weierstrass curve E with `P0 ↦ O`:
- `P0` the point at infinity of a cubic model `y² = Ax³ + Bx² + Cx + D`: `(X, Y) = (Ax, Ay)`, `Y² = X³ + BX² + ACX + A²D`;
- `P0 = (e, 0)` a root of q: `x = e + 1/z`, `y = w/z²` turns the quartic into a cubic in z with `P0` at infinity, then as above;
- `P0 = (x0, y0)`, `y0 ≠ 0`: Washington, *Elliptic Curves* (2nd ed.), Thm 2.17, applied to `v² = q(x0 + u)`. Here the
  program does not rely on the theorem: it checks **in the function field** `Q(u)[v]/(v² − q(x0+u))` that the forward map
  lands on E and that the stated inverse composes to the identity (so the map is birational, hence an isomorphism by (I)),
  and that the image of `P1` maps back to `P1`.
It then checks the image P of `P1` lies on E, scales E to an integral model, and certifies that P has infinite order
by two independent routes: (i) for the first two odd primes `p1, p2` not dividing the discriminant of the integral model,
`g = gcd(#E(F_p1), #E(F_p2))` and `dP ≠ O` for every `d | g` (by (T), both parts, a torsion point has order dividing g);
(ii) `nP ≠ O` for `n = 1, …, 12` (by (M)). Both routes pass for all 12 classes at both `r0`. Route (ii) with (S) is the
proof; route (i) is a second, independent confirmation.

**K1** checks over Q(r) that each `P0, P1` lies on the model: `q(x_i)` is 0 or a constant times a square in `Q[r]` with
square constant (the square root is computed). **K3 (negative control):** on `E_08` (claimed generic rank 0) the K-points
`x = 0` and `x = 1` give a point of finite order at both `r0`; the test must — and does — fail to certify it.

## 2. The sections

`x` is the coordinate of the atom model of `lf_model.py` (for `|T| = 2` pieces, `x = t`); "root" = a K-rational root of q,
"∞" = the K-rational point at infinity of a model with `deg q = 3`. Points are `(x, y)` on `y² = q(x)`; the
y-coordinates are those printed in `grl.out` (K1) and used in K2.

**The y-coordinates are part of the proof** (review r1, G1). Where `P0 = (x0, y0)` has `y0 ≠ 0` (E_0L, E_04, E_L4), the
relative sign of `(y0, y1)` matters: with the opposite sign, `P1 − P0` is a **2-torsion** point (review r1 found this for
all three), so a section is certified only with the signs below. Where `P0` is a root (`y0 = 0`) or the point at infinity
of a cubic model, changing the sign of `y1` replaces `P` by `−P`, which does not affect "infinite order".

| class | atom | P0 = (x0, y0) | P1 = (x1, y1) |
|---|---|---|---|
| E_0L | 0L | `(r, 2r³ − 2r)` | `((r+1)/(r−1), (2r⁴ − 4r³ + 4r² + 4r + 2)/(r−1)²)` |
| E_04 | 04 | `(1, 2r² + 2)` | `(r, 2r³ + 2r)` |
| E_L4 | L4 | `(0, 2r² + 2)` | `(1/r, (2r⁴ − 2)/r²)` |
| E_1 | 0LU/s | ∞ | `(0, 2r³ + 2r)` |
| E_2 | 8LU/s | ∞ | `(0, 2r² + 2)` |
| E_τ1 | 08L/t | ∞ | `(0, 2r³ − 2r² + 2r − 2)` |
| E_τ2 | 08U/t | ∞ | `(0, 2r³ + 2r² + 2r + 2)` |
| E(08LU) | 08LU/s | root `(−r², 0)` | `(0, 2r³ + 2r)` |
| E_a | 08LU/si/t | ∞ | `(0, 4r⁴ − 4)` |
| E_b | 08LU/si/ti, model reversed (`x ↦ 1/x`, `y ↦ y/x²`) | ∞ of the reversed model (the root `x = 0` of the original) | `(0, 8r³ − 8r)` on the reversed model (the point at infinity of the original; leading coefficient `64r²(r²−1)²`, a square) |
| E(LU04) | 0LU4/s | root `(−r², 0)` | `(1, 8r⁴ − 8)` |
| E(08L4) | 08L4/t | root `(−1, 0)` | `(1, 32r³ + 32r)` |

(Several of these differ from the points listed in `NOTE_4DEC_PART3.md` §3; any one non-torsion section suffices. The
first choices tried for `E_L4` (`x = r`), `E(08LU)` (`x = 1`) and `E_b` gave torsion points at r0 and were replaced.)

## 3. Step → how checked

| step | content | how checked |
|---|---|---|
| K1 | `P0, P1` are K-points of the atom | `grl.py` K1 (exact square roots in Q(r)) |
| K2a | smooth specialisation at r0 = 7/3, 11/5 | `grl.py` (squarefree test) |
| K2b | transformation to Weierstrass form, `P0 ↦ O` | explicit formulas; Washington case checked in the function field |
| K2c | image of `P1` has infinite order in `E(Q)` | `grl.py`: Mazur route, given (M) (the proof); reduction at two primes, given (T) (both parts; confirmation) |
| K3 | the test does not certify a torsion point | `grl.py` control on `E_08` |
| Lemma 1 | infinite order at r0 ⇒ infinite order over K | prose, given (S), (I) |
| classes | one atom suffices per class | Lemma F §3 (`../lemma_f/PROOF.md`) — a dependency: this item's tier ≤ Lemma F's |

Rerun: `cd generic_rank_lower && python3 grl.py > grl.out` (0.6 s).

## 4. Upper bounds: attempted, not promoted (stay tier D)

**The theorem.** Gusić–Tadić, *Injectivity of the specialization homomorphism of elliptic curves*, arXiv:1409.7189 (v2, 28 Sep 2014;
a journal version was not checked). Read on 4 Dec 2026 from the arXiv PDF through a text
extraction that garbled the formulas; the statements below are my reading and must be checked against the PDF by the
reviewer.
- *Thm 1.1 (as read).* `E: y² = (x − e1)(x − e2)(x − e3)` with `e1, e2, e3 ∈ Z[t]` (pairwise distinct), `t0 ∈ Q` with `E_{t0}`
  non-singular. If for every non-constant square-free divisor `h ∈ Z[t]` of `(e1 − e2)(e1 − e3)` or of
  `(e2 − e1)(e2 − e3)` or of `(e3 − e1)(e3 − e2)` the value `h(t0)` is not a square in Q, then the specialisation
  `E(Q(t)) → E_{t0}(Q)` is injective.
- *Thm 1.3 (as read).* `E: y² = x³ + A(t)x² + B(t)x + C(t)`, `A, B, C ∈ Z[t]`, with exactly one non-trivial Q(t)-rational
  2-torsion point, the cubic factored as `(x − e1)(x − e)(x − ē)` with `e1 ∈ Z[t]`. If for every non-constant square-free
  divisor `h ∈ Z[t]` of `e1² − (e + ē)e1 + eē` or of `(e − ē)²` the value `h(t0)` is not a square in Q, then `E_{t0}` is
  elliptic and the specialisation at `t0` is injective. (The second polynomial reads as `(e − ē)²` in the extraction; this
  must be checked.)
- The paper (as read) does not say whether the constant ±1 and the square-free divisors of the content of the
  polynomial count as divisors h; the conservative reading includes them.
- Section 2 of 1409.7189 (as read) has no "Theorem 2.2". The "Gusić–Tadić, Theorem 2.2" cited in LEDGER rows 209
  and 356 (at 081e699, for `E_mix`, a different item) is arXiv:1211.3851, an earlier preprint by the same authors with
  the same title (titles checked on the arXiv abstract pages on 4 Dec 2026; 1211.3851 itself not read). So the two
  citations are to different preprints; `NOTE_4DEC_PART3.md` cites Thms 1.1/1.3 of 1409.7189, which matches what was
  read. No error found, but a reader should not conflate the two.
- Review r1 checked Thms 1.1 and 1.3 of 1409.7189v2 against the PDF: they say what is written above, and the second
  polynomial of Thm 1.3 is indeed `(e − ē)²`. It confirmed that 1409.7189 has no "Theorem 2.2". Neither this writer nor
  review r1 has read arXiv:1211.3851, so what its "Theorem 2.2" says is still unchecked. The upper bounds stay tier D.

**What an upper-bound proof needs, per class.** For each class C with the repository's `t0` (E_08, E_LU, E_0L, E_L4,
E_τ1, E_τ2, E_a: 3/2; E_04, E(08LU): 5/2; E′, E″, E_1: 6; E_2: 7/2; E_b: 8/3; E(LU04): 6/5; E(08L4): 3/2):
1. a Weierstrass model of C over Q(r) with the 2-torsion abscissae in `Z[r]` (Thm 1.1: all three; Thm 1.3: one, plus the
   quadratic factor), and a proof that the 2-torsion over Q(r) is as the theorem requires (for Thm 1.3: exactly one point);
2. the complete factorisation over Z of the relevant products of differences into irreducibles (to list all square-free
   divisors h), and for each h the exact test "h(t0) is not a rational square";
3. **`rank E_{t0}(Q)` exactly** (≤ 1, resp. = 0): this needs a descent (e.g. a complete 2-descent; for the rank-0 claims,
   2-Selmer rank 0), done in the repository by PARI `ellrank` (`gt.gp`, `gt.out`, tier D).

**Why not done here.** Step 3 is a full 2-descent on 16 curves with large coefficients; with the Python standard library
alone this means implementing local solubility of 2-coverings at all bad primes and integer factorisation of the
discriminants, which was not attempted in this session. Step 2 needs certified irreducible factorisations over `Z[r]`
(no SymPy/PARI here); partial factorisation by the known factors `r, r ± 1, r² + 1, Q1, Q2` would leave cofactors whose
irreducibility is not certified. Step 1 is feasible with `lf_symbolic.py`-type code but was not done because 2 and 3
would still be missing. **So the hypotheses of Thms 1.1/1.3 were not checked for any class, and the upper bounds — hence
the exact generic ranks — stay tier D**, resting on PARI `ellrank` and on the repository's (paraphrase-based) reading
of Gusić–Tadić.
