Written with Claude (an AI model), 23–24 December 2026 (UTC), research session wall_r2 (theory round, then
conducting). Tier D throughout: AI-written arguments and AI-run computations, with separate AI reviews where stated;
not read by a person. Nothing was pushed, published or sent. No novelty is claimed; a prior-art search (agent LIT,
reading only) is reported in section 7c L, with what it could not read.

**Correction (24 December 2026, 02:55 UTC, from the reading agents of round 3).** Three results below are not new within
the project: Theorem S is the descent lemma of `research_1223/push2_aprime.md` ("Z1, Z2 are each squares in Q(i)");
Lemma E is `push2_aprime` Theorem 1 = `push3_cong` Theorem 1(d) with `d = 1`; Law S contains `push2_aprime`'s (D1). They
were re-derived here independently, which is a check and not a discovery. The fourth-power law and the statement "all
four outer gcds square ⇒ every prime of the centre root is 1 mod 8" are also in C. D. Long's notes of 12 December. Note a
clash of names: the repository's own "Theorem S" is its S-unit finiteness theorem, and its "T4" is the four-class descent,
not the linear system called T4 below. Where the text says "new", read "new to this session".

# wall_r2: the wall did not fall; the classes with e = 1 or f = 1 are pushed off every small fibre

## 0. Verdict

**No proof that the magic square of squares does not exist, and no uniform theorem on W.** What changed:

**Third-hour update (section 7c; it supersedes rows 3, 4 and 7 of the table where they differ):**

- **Long's note is found.** His conditional bound is `log M <= Ack(21, 14)`, so there is no finite gap for a search to
  close; 2*10^15 is his unrestricted search bound. His note of 12 December 2026 (unrefereed) reports what looks like my
  class (1, 1) census carried to `N(tau) <= 10^18`, centre root above 10^36. If the classes match, row 3 is a partial
  independent reproduction, not a new bound.
- **`e = 1` (or `f = 1`): the fibre now has `r > 3*10^6`.** Nine fibres with `r <= 3*10^6` pass every local test; all nine
  are excluded by 2-descent (two reviewed; seven by agent T4X with two existing implementations), four of them also by
  the new **Lemma E**: `e = 1` on the fibre `r + si` needs `2rs(r^2 - s^2)` to be a congruent number.
- **The local law for `e = 1` is complete at large primes (T4X, argued with the Weil bound, not reviewed):** for
  `l > 150100` a fibre is bad at `l` exactly when `l = 5 mod 8` and `l` divides `N`, `r^2 - s^2` or the octic.
- **Sign +1 surfaces `W_617`, `W_2857`, `W_5233`: `M > k*10^16`** (no fine class survives on any fibre with
  `|Re tau0|, |Im tau0| <= 10^4`; agent MIX2, one program). **Mixed classes on W: `r > 13,000`.**
- **No map from W or its class covers to a fixed curve** (agent OCTA: irregularity 0 on numerical evidence), so no
  finiteness from that side; what the octahedral structure gives is twist conditions, of which Lemma E is the new one.
- **No explicit reciprocity law behind the 2-descent exclusion was found** (agent CERT): the certificate cannot be
  pinned to any set of places; it needs the curve E1 as a whole.

| | statement | status |
|---|---|---|
| PROVED (elementary) | **Theorem S**: at a point of W (and of every twisted surface) with `e = 1`, `Z1` and `Z2` are squares of Gaussian integers; with `f = 1`, `Z3` and `Z4` are. So for these classes the local conditions depend on the fibre only modulo each prime. | AI proof; review rev_r2: HOLDS; re-proved for all classes by GEN |
| PROVED (congruences + enumeration) | Sign laws at the bad primes: Law N from `Z1, Z2` alone; **Law S** (`e = 1` ⇒ no prime ≡ 5 mod 8 divides `r² − s²`); **Law D** (`e = 1` ⇒ every prime > 3 of `s1⁸ + 14s1⁴s2⁴ + s2⁸` is ≡ 1 mod 24); `e = 1` ⇒ `65 \| rs`. | N, S: reviewed, HOLDS. D: found by the reviewer, mechanism by hand here, enumerated (208 of 208 classes, `l ≤ 1200`) |
| COMPUTED | **Class (1, 1) on W: centre root `M > 10^24`** (no admissible fibre with `r ≤ 10^6`); GEN's lattice census gives `M > 10^28`. Any class with `e = f = 1`: `M > 10^14`. | first: reproduced in full by the reviewer; others: controls only |
| COMPUTED + 2-descent | **`e = 1` (or `f = 1`, which includes the degenerate class of every fibre): the fibre has `r > 10^6`, and `N > 2·10^12` with GEN's census.** Two fibres in that disc pass every local test, `τ* = 208025 + 147004i` and `τ** = 1318292 + 56225i`; on both, `e = 1` is excluded by 2-descent on the quotients `A1, A2, E1` (the 2-Selmer system is infeasible; no Cassels pairing). | local part to `r ≤ 10^6` reviewed (rev_r2); the 2-descent reviewed with independent code (rev_nine: HOLDS, and it did `τ**`); the disc beyond `r = 10^6` is GEN's census, controls only |
| COMPUTED | Mixed classes (`e ≠ 1`, `f ≠ 1`) on W: `r(τ), r(σ) > 4000`. Sign +1 surfaces with `(k/5) = −1`: the generic point is mixed, none has `e = f = 1`. | MIX; controls only |
| DIED | A uniform proof for the seven-square configuration; a reciprocity contradiction for class (1, 1) or for mixed classes at the level of quadratic symbols; the other conductor's fibre-level descent idea in the form "good at every prime ⇔ fixed forms are squares" (section 7, `c7`); spherical trigonometry; heights on the two equal-area triangles. | argued; `c7` computed |
| NOT DONE | Long's bound (the note was not found); targets D and F; a proof for all fibres of anything. The remainder is what it was: **mixed classes on W, and the sign +1 surfaces**, both at open-conjecture level. | |

In one sentence: every class with `e = 1` or `f = 1` now needs a fibre from a set of density about 10^−10
(10^−31 for class (1, 1)), the members of that set with `N(τ) ≤ 2·10^12` are exhausted (two fibres, both closed by 2-descent), and the tables can never prove
emptiness, because good fibres exist by the Chinese remainder theorem.

## 1. Target 0: Long's bound (reading only): found in the third hour, see 7c L; the text below is as written before

What I could read (web, 23 December 2026 UTC): the abstract page and the PDF of hexagon:2612.01455 (v1). Its reference 7
is "C. D. Long, *A conditional upper bound for the largest root* (notes/conditional-height.md), research note,
December 9, 2026, repository revision 394149d", with **no URL**. The PDF states no number such as 2·10^15. Its Lemma 3.1
takes the prescribed-constant form of the effective statement in "OpenAI, *Vojta's conjecture and strong
Bombieri–Lang*" (reference 9, Theorem A) with ε = 1/2 and the integer constant set to −b_H (b_H = the number of binary
digits of H), for a smooth projective variety with big and globally generated canonical bundle, and concludes that
algebraic points of degree ≤ r and root discriminant ≤ H lie in a computed proper closed subset; Theorem 1.2 also
assumes the classification of curves of genus ≤ 1 (aiXiv:2612.02329v2). So the preprint is an algorithm statement,
conditional on two inputs, and bounds no centre root by itself. The note that would carry the number was **not found**:
the organisation page github.com/long-mathematics lists 53 repositories, the stored copy I could read shows 12 (none
about magic squares of squares), and two further fetches of that site were refused by the fetch service's rate limit.
**Status: unverified, as in round 1.** What is left of the finite gap therefore cannot be stated. If a bound `B` on
the centre root for all squares were established, the gap after round 1 would be: classes `c = k > 10^6` with centre
root ≤ `B` (and `c = 1` between 10^17 and `B`); section 6 below removes more of `c = 1`, but only for classes with
`e = 1` or `f = 1`.

## 2. Setting, and three restatements (exact algebra; no new mathematics claimed)

`τ = r + si`, `σ = u + vi` normalized (`r > s > 0`, coprime, `r − s` odd; same for `u, v`);
`s1 = r² − s²`, `s2 = 2rs`, `a = s1 + s2`, `b = s1 − s2`, `N = r² + s²`; `t1 = u² − v²`, `t2 = 2uv`, `A = t1 + t2`,
`B = t1 − t2`, `N' = u² + v²` (`A, B` are the `a, b` of `σ`). The corner forms are norms of

    Z1 = a·t1 + i·b·t2,   Z2 = b·t1 + i·a·t2,   Z3 = A·s1 + i·B·s2,   Z4 = B·s1 + i·A·s2,

`F_j = N(Z_j)`, and `F1,2 = M² ± n1`, `F3,4 = M² ± n2` with `M = N N'`, `n1 = 2 s1 s2 (t1² − t2²)`,
`n2 = (s1² − s2²)·2 t1 t2` (checked: 100,000 random quadruples, 0 failures, `out/c1_signlaws.log`). The swap `τ ↔ σ`
exchanges `(Z1, Z2)` with `(Z3, Z4)`. Classes as in the repository (history/surface_w_2026-12-08/fibre_laws/REPORT.md):
`e = core gcd(ab, t1 t2)`, `f = core gcd(s1 s2, t1² − t2²)`.

- **Tangent form.** With `m = b/a` and `n = t2/t1`: `F1 = (a t1)²(1 + m²n²)`, `F2 = (a t1)²(m² + n²)`,
  `1 + n² = (N'/t1)²`, `1 + m² = 2(N/a)²`. Let `P = {x ∈ ℚ : 1 + x² a square}` (tangents of rational angles; also
  `P = {(ρ − 1/ρ)/2 : ρ ∈ ℚ*}`), and `ι(x) = (1 − x)/(1 + x)`, which maps `P` onto `{x : 1 + x² twice a square}`. Then
  `F1, F2` squares ⇔ `n/m, n, nm` all lie in `P`: **a three-term geometric progression in `P` whose ratio `m` has
  `1 + m²` twice a square**. With `x = n`, `y = ι(m) = s2/s1`: W is `x, y ∈ P` with
  `x·ι(y), ι(y)/x, y·ι(x), y/ι(x) ∈ P`, visibly symmetric.
- **Equal areas.** `F1, F2` squares ⇔ `(a t1, b t2)` and `(b t1, a t2)` are the legs of two rational right triangles;
  they have the same area `ab·t1 t2/2`, and the squares of their hypotenuses are `M² ± n1`.
- **Complementary moduli.** With `α = 4 arg τ`, `β = 4 arg σ`: `F1,2 = M²(1 ± sin α cos β)`,
  `F3,4 = M²(1 ± cos α sin β)`. For fixed `τ`, `(cos β, sin β, √(F1F2)/M²)` is a point of the Jacobi curve
  `c² + s² = 1, d² + k²c² = 1` of modulus `k = sin α`, and `(sin β, cos β, √(F3F4)/M²)` a point of the Jacobi curve
  of the complementary modulus `k' = cos α`. (Hand derivation, not machine-checked: the two Legendre curves
  `y² = x(x − 1)(x − k²)` and `y² = x(x − 1)(x − k'²)` are quadratic twists of each other by −1.) The quotient
  `y² = (1 + n²)(1 + m²n²)` of the curve "`F1, F2` squares on `F_τ`" has Jacobian `Y² = X(X − s1²)(X − s2²)`, the twist
  by −1 of the curve `Y² = X(X + s1²)(X + s2²)` with `s1² + s2²` a square (the classical family with torsion
  ℤ/2 × ℤ/8). I expect all of these to be in the repository under other names (five-form system, Theorem T,
  Corollary F); I did not check line by line. They are listed because section 3 came out of the first one.

## 3. Theorem (structure of the classes with e = 1 or f = 1)

**Theorem S (tier D; AI-written proof; elementary).** Let `(τ, σ)` be a normalized point of W.
If `e = 1`, then `Z1` and `Z2` are `±` squares in `ℤ[i]` (so squares, since `−1 = i²`). If `f = 1`, then `Z3` and
`Z4` are. The normalization (`r − s`, `u − v` odd) is what excludes the unit `i`; both consequences below (Law N and
Law S) use only `Z1, Z2`, Law S only `Z1`.

*Proof.* `gcd(a, b) = gcd(t1, t2) = 1`, `a, b, t1` odd, `t2` even. A prime dividing `a t1` and `b t2` divides
(`a` and `t2`) or (`b` and `t1`), so `g1 := gcd(a t1, b t2) = gcd(a, t2)·gcd(b, t1)`; likewise
`g2 := gcd(b t1, a t2) = gcd(b, t2)·gcd(a, t1)`. The four factors are pairwise coprime and
`g1 g2 = gcd(ab, t1 t2)`. `Z1/g1` has coprime coordinates and norm `F1/g1²`, a square; a Gaussian integer with coprime
coordinates and square norm is a unit times a square (each split prime enters from one side only, to an even power;
`1 + i` does not divide it because its real part is odd). Real part odd and imaginary part even force the unit to be
`±1`. So `Z1 = ±g1 ζ1²`, `Z2 = ±g2 ζ2²`. `e = 1` says `g1 g2` is a square, hence `g1` and `g2` are squares. For
`f`: `gcd(A s1, B s2) = gcd(A, s2) gcd(B, s1)`, `gcd(B s1, A s2) = gcd(B, s2) gcd(A, s1)`, product `gcd(AB, s1 s2)`,
with `A, B, s1` odd and `s2` even. ∎

Since `−1 = i²`: **at a point with `e = 1`, `Z1, Z2` are squares or 0 modulo every prime of `ℤ[i]`; at a point with
`e = f = 1` (class (1, 1)) all four are.** For `l ≡ 1 (mod 4)` with `ι² ≡ −1`: `x + iy` is a square modulo both primes
above `l` iff `x + ιy` and `x − ιy` are squares mod `l`; for `l ≡ 3 (mod 4)` iff `x² + y²` is. The point of the
theorem is that these conditions do not depend on the point: the tuple of classes is `(1, 1, 1, 1)` on every fibre.
For every other class the tuple contains primes of `ab·s1 s2`, and nothing uniform in `τ` follows.

## 4. Sign laws at the bad primes (proved by the congruences below; each checked by enumeration)

Write `χ(l) = ((1 + ι)/l)` for `l ≡ 1 (mod 8)`. `χ(l) = +1` exactly when `l = x² + 32y²` (101 primes below 3000,
0 mismatches; `χ(l) = 1` says that `−4 = (1 + i)⁴` is an eighth power mod `l`, which is the classical criterion of
Barrucand and Cohn (1969) for `x² + 32y²`: quoted from memory, not re-read), and `(1 + i)(1 + √2) = (1 + ζ8)²` in `ℤ[ζ8]`.

Congruences (mod a prime `λ` of `ℤ[i]` above `l`; exact algebra):

    l | N, λ | τ (s1 ≡ −i s2):  Z1 ≡ (1−i) s2 A,  Z2 ≡ −(1+i) s2 B,  Z3 ≡ −2i s2 t1,  Z4 ≡ 2 s2 t2
    l | a  (s2 ≡ −s1):          Z1 ≡ i b t2,  Z2 ≡ b t1,  Z3 ≡ (1−i) s1 σ²,  Z4 ≡ (1−i) s1 conj(σ)²,  T = τ² ≡ (1−i) s1
    l | s2 (a ≡ b ≡ s1):        Z1 ≡ Z2 ≡ s1 σ²,  Z3 ≡ A s1,  Z4 ≡ B s1
    l | s1 (a ≡ s2, b ≡ −s2):   Z1 ≡ s2 conj(σ)²,  Z2 ≡ −s2 σ²,  Z3 ≡ i B s2,  Z4 ≡ i A s2

Laws for `σ mod l` at which all four `Z_j` are non-zero squares modulo both primes above `l` (`l ≡ 1 mod 4`):

| prime | law | cases checked | failures |
|---|---|---|---|
| `l \| N` | exists only if `l ≡ 1 (mod 8)` (Law N of round 1, now from `Z1, Z2` alone) | 3,626 `(τ, l)` with `l ≡ 5 (8)` | 0 |
| `l \| N` | `(t1/l) = (t2/l) = (s2/l)`, `(A/l) = (B/l) = χ(l)(s2/l)`; here `(s2/l) = +1` always (reviewer), so `(t1/l) = (t2/l) = 1`, `(A/l) = (B/l) = χ(l)` | 20,192 | 0 |
| `l \| ab`, `l ≡ 1 (8)` | `(s1/l) = χ(l)` for every `τ` (automatic) | 3,409 | 0 |
| `l \| ab`, `l ≡ 1 (8)` | `(t1/l) = (t2/l) = χ(l)` | 202,584 | 0 |
| `l \| s1` | **Law S**: exists only if `l ≡ 1 (mod 8)` | 3,489 `(τ, l)` with `l ≡ 5 (8)` | 0 |
| `l \| s1` | `(A/l) = (B/l) = 1` | 51,584 | 0 |
| `l \| s2` | `(s1/l) = 1` automatically; `(A/l) = (B/l) = 1` | 4,384; 64,664 | 0 |

(4,000 random primitive `τ`, `r ≤ 600`; `5 ≤ l ≤ 1500`; `code/c1_signlaws.py`, `out/c1_signlaws.log`.)

**Consequences at a point with `e = 1`:** every prime of `N(τ)` is ≡ 1 (mod 8) (Law N); **`r² − s²` has no prime
factor ≡ 5 (mod 8)** (Law S: such `l` splits, `Z1 ≡ s2·conj(σ)²` with `(s2/l) = (2/l) = −1`, so `Z1` is a non-zero
non-square modulo at least one of the two primes above `l`). At a point with `f = 1` the same holds for `N(σ)` and
`u² − v²`. I did not find Law S in the repository by grep (no novelty claimed). These are the bad-prime part of
the tables of section 5.

**No closed loop (argued, not proved).** I formed the Jacobi-symbol products these laws give (`(t1/N)`, `(t2/N)`,
`(A/N) = χ(N)`, the same with `τ, σ` exchanged, and the symbols at the primes of `ab`, `s1 s2`). Each either reduces to
quadratic reciprocity for rational integers, or contains a symbol `(N(τ)/q)` at a prime `q` of the other side, which
for `q ≡ 1 (mod 4)` is a quartic symbol of `N(τ)²` and is not fixed by any law above. I found no product formula
that the laws contradict. This agrees with the repository's "Conjecture J is false" and with round 1 (the cover of
class (1, 1) is everywhere locally soluble).

## 5. Tables: which fibres can carry a point with e = 1, or of class (1, 1)

For a prime `l` and a class of `τ` in `P¹(F_l)` (`r/s mod l`, or ∞ when `l | s`):

    G11_l(τ) = [some σ in P¹(F_l) has all four Z_j square or 0 modulo every prime above l]
    Ge1_l(τ) = [some σ in P¹(F_l) has Z1, Z2 square or 0 modulo every prime above l, and F3, F4 square or 0 mod l]

By Theorem S: a point of class (1, 1) has `G11_l(τ)` and `G11_l(σ)` true for every `l`; a point with `e = 1` has
`Ge1_l(τ)` true for every `l`; a point with `f = 1` has `Ge1_l(σ)` true for every `l` (the swap). The tables depend
only on `τ mod l`, so they are finite computations, done once for all fibres.

- `l ≡ 3 (mod 4)`: every class is good, for every such `l` (proof: `σ = 1` gives `F = a², b², N², N²`; computed for
  `l ≤ 199`, by the reviewer to 5000). Modulo 8
  (necessary condition "`Z ≡ ±1 (8)` or `Z ≡ ±3 + 4i (8)`"): all 32 classes good. So only `l ≡ 1 (mod 4)` matters.
- `G11`: good classes `r/s` — `l = 5`: {0, ∞}; `13`: {0, ∞}; `17`: {0, 1, 4, 5, 7, 10, 12, 13, 16, ∞};
  `29`: {0, 2, 4, 7, 14, 15, 22, 25, 27, ∞}; `37`: {0, 2, 7, 16, 18, 19, 21, 30, 35, ∞};
  `41`: {0, 1, 9, 16, 18, 23, 25, 32, 40, ∞}. Numbers of good classes: 53: 14; 61: 18; 73: 26; 89: 42; 97: 42;
  101: 30; … ; 1993: 1514 of 1994; 1997: 1866 of 1998. **Partial product of the shares over the 147 primes
  `l ≡ 1 (mod 4)`, `l ≤ 2000`: 10^−31.06**; the reviewer finds 10^−36.53 for `l ≤ 5000`, still falling
  (`out/c3_tables_2000_r3000.log`, review `tables_5000.log`).
- `Ge1`: `l = 5`: {0, ∞}; `13`: {0, ∞}; `29`: 14 of 30; `37`: 10 of 38; `53`: 18; `61`: 22; **every `l ≡ 1 (mod 8)`:
  all classes good** (computed for `l ≤ 1000`; reason: where `2` is a square there is `σ` with `t1 ≡ t2`, and then
  `Z1 = t1(1 + i)·conj(τ)²`, `Z2 = i·t1(1 − i)·τ²`, `F3, F4 = 4t1²s1², 4t1²s2²`; `(1 + i)(1 + √2)` is a square in
  `ℤ[ζ8]` and `(t1/l) = ((1 + √2)/l)`). Partial product of the shares, `l ≤ 1000`: 10^−9.36
  (`out/c4_e1_tables_1000_r3000.log`); it has nearly stopped moving (reviewer: 10^−10.13 for `l ≤ 5000`).
- **Forced congruences** (these are the tables at 5 and 13): at a point with `e = 1`, **65 | rs**; at a point with
  `f = 1`, 65 | uv; in class (1, 1) both, and `τ mod 17, 29, 37, 41` in the ten classes listed.
- The same also answers part of target B: for `l ≡ ±1 (mod 8)` the four residues with `Re σ⁴ ≡ 0` are always in
  round 1's `R_l(τ)` (`F1 = F2 = M²`, `F3, F4 = 4t1²s1², 4t1²s2²` there), and residues come in orbits of 8 under
  `σ → iσ, conj(σ), (1 + i)σ`. The law for "only the degenerate residues" (shares 0.67 at 11, 0.81 at 19) I did
  not find.

## 6. Census, and what it gives (computed; exact integers)

Fibres: normalized `τ` with `r ≤ R`. There are 202,861 with `r ≤ 1000` (the repository's count) and 1,824,231 with
`r ≤ 3000`.

| run | range | tables | candidates after CRT mod 5·13·17·29 | survivors |
|---|---|---|---|---|
| plain loop, `G11` (`c2`) | `r ≤ 3000` | mod 8 and all odd `l ≤ 199` | (1,824,231 fibres) | **0** |
| CRT, `G11` (`c3`) | `r ≤ 10^6` | `l ≡ 1 (4)`, `l ≤ 400` (`r ≤ 3000`: `≤ 2000`) | 2,093,949,587 | **0** |
| CRT, `Ge1` (`c4`) | `r ≤ 10^6` | `l ≡ 1 (4)`, `l ≤ 1000` | 5,276,987,407 | 72 |
| `Ge1`, deeper (`c6`) | the 72 | `l ≡ 1 (4)`, `1000 < l ≤ 20000` | | **9** |

Control (`c5`, tables computed a second way in plain Python): with the tables cut at `l ≤ 41` and `r ≤ 1200` the plain
double loop and the CRT census give the same non-empty sets, 132 = 132 fibres for `G11` and 1618 = 1618 for `Ge1`.
The 63 fibres removed in `c6` all fall at primes `l ≡ 5 (mod 8)`.

The nine fibres `(r, s)` with `r ≤ 10^6` that pass `Ge1_l` for every `l ≡ 1 (mod 4)`, `l ≤ 20000`:

    (208025, 147004)  (544429, 508950)  (557960, 184611)  (569690, 190307)  (579494, 64285)
    (607274, 431665)  (622580, 80067)   (804695, 67288)   (936351, 177230)

**Consequences (tier D; given Theorem S and these runs):**

1. **Class (1, 1).** A non-degenerate point of W with `e = f = 1` has `r(τ) > 10^6` and `r(σ) > 10^6`, so
   `N(τ), N(σ) > 10^12` and **centre root `M > 10^24`**. (Round 1's search gave `10^17` for all classes together.)
2. **Every class with `e = 1`:** the fibre `τ` is `τ* = 208025 + 147004i`, or `r(τ) > 10^6` (after section 6b: eight of
   the nine fall at larger primes).
3. **Every class with `f = 1`, in particular the degenerate class `(core|ab|, 1)` of every fibre `F_τ`:** the point
   `σ` is `τ*`, or `r(σ) > 10^6`. This is uniform in `τ`: it is a statement about wall item (3)
   on all fibres at once, with no rank hypothesis. It does not close any class: by the Chinese remainder theorem
   good fibres exist for both tables.
4. What the tables do not touch: points with `e ≠ 1` and `f ≠ 1` (there Lemma R2 gives rank ≥ 2 conditions on both
   fibres), and the twisted surfaces `W_k`.

**Precise conjectures left by the data** (not proved):
- (E-density) Among normalized fibres the `G11`-good ones have density `∏_l share_l`, which is below `10^−31`; so the
  smallest fibre that can carry a point of class (1, 1) should have `r` of the order of `10^15` or more, and then
  `M` far beyond `10^24`. (For finitely many primes the density statement is the Chinese remainder theorem; the
  conjecture is only about the size of the first good fibre.)
- (E-list, corrected after the review) Exactly one fibre with `r ≤ 10^6`, `τ* = 208025 + 147004i`
  (`N = 73 · 888829817`), is good for `Ge1_l` at every prime: it passes every `l ≤ 3·10^6` (reviewer's run) and laws
  N, S, D; beyond that the expected number of good `σ mod l` exceeds 40,000, so no further prime should remove it
  (not proved). It would be the first fibre on which a non-degenerate class with `e = 1` is everywhere locally
  soluble.

## 6b. After the review: Law D, and nine fibres become one

The reviewer (section 8) tested the 72 survivors at larger primes and found a law I had missed. Put `τ⁴ = X + iY`
(`X = ab`, `Y = 2 s1 s2`) and

    D(τ) = F3(τ, τ)·F4(τ, τ) = (X² + XY + Y²)(X² − XY + Y²) = s1⁸ + 14 s1⁴ s2⁴ + s2⁸

(the octic of the repository's list of bad primes; identity checked, `out/c8_lawD.log`).

**Law D (reviewer: observed, 240 of 240 classes for 58 primes in [3000, 5000]; here: the mechanism for non-zero
values, by hand).** If `l ≡ 5 (mod 8)` divides `D(τ)`, the class of `τ` is `Ge1`-bad. Reason: let `ι² ≡ −1`,
`θ = s1 + ιs2`, `θ' = s1 − ιs2`, `z1± = a t1 ± ιb t2`, `z2± = b t1 ± ιa t2` (the residues of `Z1, Z2` at the two primes
above `l`), and `F4 = (θ t1 − θ' t2)(θ' t1 − θ t2)`. The condition `aθ' + ιbθ ≡ 0`, i.e. `N² + ι(X − Y) ≡ 0`, has norm
`2(X² − XY + Y²) = 2F4(τ, τ)`; under it `z1+ = (a/θ)(θ t1 − θ' t2)` and `z2− = (b/θ')(θ' t1 − θ t2)`, so
**`z1+ · z2− = (ab/N²)·F4` for every `σ`**. Moreover `X ≡ ρY` with `ρ` a primitive sixth root of unity and
`Y ≡ ιN²/ρ²`, so `(ab/l) = (Y/l) = (ι/l) = (2/l) = −1`. Hence `Z1, Z2` squares at both primes and `F4` a non-zero
square cannot hold together. The other root of `−1` and the factor `X² + XY + Y²` are the same computation with
`θ ↔ θ'`. (The cases where one of the three vanishes are covered by the reviewer's enumeration and mine, not by
this argument.) Since `l | D` forces `l ≡ 1 (mod 12)`: **at a point with `e = 1`, every prime factor `> 3` of
`s1⁸ + 14 s1⁴ s2⁴ + s2⁸` is ≡ 1 (mod 24).** With laws N and S this is a bad-prime law for each form in the
repository's list `{N, s1, s2, a, b, W}`; they restrict prime factors, they do not make any form a square.

Applied to the nine fibres (reviewer's runs; my check by factoring in `out/c8_lawD.log`): `(804695, 67288)` has
`31181 | N`; `(579494, 64285)`, `(607274, 431665)`, `(936351, 177230)` have a prime ≡ 5 (mod 8) in `N`;
`(544429, 508950)`, `(569690, 190307)`, `(622580, 80067)` fall at primes of `D` (931837, 45181, 523357);
`(557960, 184611)` has `373349 | r − s` (Law S). **One fibre is left: `τ* = 208025 + 147004i`.**

## 7. What died, and what was not found

- **A uniform proof for the seven-square configuration (target A): not found.** On a fibre, "`F1, F2` squares" is a
  genus-5 curve `{1 + n², 1 + m²n², m² + n² squares}`; its Jacobian splits (hand derivation, not machine-checked)
  into `Y² = X(X − s1²)(X − s2²)` twice, `Y² = X(X − N⁴)(X − 4s1²s2²)`, and `y² = (x + 1)(x + m²)(m²x + 1)` twice.
  Every route I tried ends in a rank statement for one of these families, or on the surface
  `w² = (m² + n²)(1 + m²n²)` (a (2,2,2) surface in `P¹×P¹×P¹`, so K3 type, with three genus-one fibrations),
  on which I see no reason for rational points to be scarce. No quotient that is independent of the fibre was found.
  Theorem S does apply to this configuration (it uses only `F1, F2`): its `e = 1` part lives on sparse fibres.
- **A reciprocity contradiction for class (1, 1) (target C): none at the level of quadratic symbols** (section 4).
- **The tables cannot prove emptiness** (Chinese remainder theorem), only sparsity and bounds.
- **"Good at every prime ⇔ fixed forms are squares" (the other conductor's question, BOARD 23:25): no.** The good
  set of `G11_l` is (a symbol rule) or (a generic `σ`). The rule, read off the special `σ`
  (`t1 t2 (t1² − t2²) N' ≡ 0`): `(a/l) = (b/l) = 1`; or, for `l ≡ 1 (mod 8)`, `(s1/l) = (s2/l) = χ(l)`; or
  `(s1/l) = (s2/l) = 1` and `(a/l) = (b/l) = χ(l)`. It never gives a bad class (0 for all `l ≤ 400`) and is exact for
  `l = 5, 13, 17, 29, 37, 41, 61, 73, 89, 97, 113`; generic witnesses start at `l = 53` (4 classes) and grow
  (68 of the 174 good classes at `l = 389`), and the shares tend to 1 (`out/c7_symbolfit_400.log`). What is true
  in the conductor's sense are the bad-prime laws N, S, D: rules independent of `l` on the forms `N`, `r² − s²`,
  `W`; they restrict prime factors and do not cut out a curve.
- **Spherical trigonometry** (`sin γ1 = sin α cos β` is Napier's rule for a right triangle; Gauss's pentagramma):
  restates the system; no new relation between rational angles came out.
- **Heights on the two equal-area triangles:** they are two points on one congruent-number curve; either they are
  independent (rank ≥ 2, the shape of Lemma R2) or one is `≥ 2` times the other up to torsion, which forces
  `M² − n1 ≪ M² + n1`; no contradiction.

## 7b. The conducted part (24 December 2026 UTC): three agents, each with its own code

After the first review I acted as conductor and ran three research agents in the cloud container (reports and code
in `agents/`). What each established, in its own words of status:

**GEN — Theorem S and the tables for every class `c`** (`agents/gen/gen.md`; controls: lattice code against plain
loops in 13 comparisons, my census reproduced exactly: 72, then the same nine).
- Theorem S holds for general primitive normalized `T = s1 + i s2`, `S = t1 + i t2` (`s1, t1` odd): the proof uses
  only primitivity, the parities, `F1, F2` squares and `e = 1`. Test: 3,068,000,000 quadruples, 248 pairs with
  `F1, F2` squares; the 88 with `e = 1` have `Z1, Z2` Gaussian squares and none of the other 160 has.
- **A sign I had hidden.** "Square modulo both primes above `l`" is not invariant when `S` is scaled by a
  non-residue. My tables `G11, Ge1` are the fixed-sign tables (right for class 1); for a class `k > 1` the sign at
  `l` is `(d/l)` for one fixed `d | k` (`T·S = ±d·γ²`, tested on 47,734 pairs), and the free-sign tables must be
  used unless that pattern is imposed.
- **`e = f = 1`, any class:** no non-degenerate `T` with `N(T) ≤ 10^14` passes (438,128,155 lattice nodes), so
  `N(T), N(S) > 10^14` and centre root `M > 10^14`. **Class 1:** no `τ` with `N(τ) ≤ 10^14` passes
  (928,846,699 nodes), so `M > 10^28`.
- **`e = 1`, any class:** of the 1044 `T` with `N(T) ≤ 10^12` that pass the free-sign tables to 20000, none has a
  consistent sign pattern, so `N(T) > 10^12` (the branch `d > 1` of that filter has no positive control).
  **Class 1:** on the disc `N(τ) ≤ 2·10^12`, 15 fibres pass `l ≤ 20000`: my nine and six more.
- Without any census: every solution has `(k/7) = (k/31) = (k/47) = +1` (the repository's condition, again);
  `e = f = 1` needs `(k/5) = (k/13) = (k/29) = (k/37) = +1`, so **`W_617`, `W_2857`, `W_5233` carry no point with
  `e = f = 1`**.

Laws N, S, D applied by factoring to GEN's six further fibres (`out/c9_six_more.log`): five fall; one,
**`τ** = 1318292 + 56225i`**, has no prime ≡ 5 (mod 8) in `N`, `r² − s²` or `D`. It is tested only to `l ≤ 20000`.

**MIX — the mixed classes and the surfaces of sign +1** (`agents/mix/mix.md`).
- Complete sign laws at the bad primes for a general fine class `d = (d1, d2, d3, d4)` (0 failures in exhaustive
  enumeration for `l < 2000`); a "partner law" at the primes of the class. No product formula that mixed classes
  violate: **argued that none exists at the level of quadratic symbols.**
- A fine-class sieve uniform in `T`: on all 3,242,956 fibres of W with `r ≤ 4000` the only fine class that passes
  every `l ≡ 1 (mod 4)`, `l < 1000`, is the degenerate one (the repository's laws A, B, known before for
  `r ≤ 1000`). So **a point of a mixed class has `r(τ) > 4000` and `r(σ) > 4000`**.
- The sieve cannot make the mixed piece finite: the cheapest mixed class passes at rate 10^−11.4, so locally
  admissible mixed classes should appear near `r ~ 10^6` (heuristic).
- **Law at 5:** on `W_k` with `(k/5) = −1` (617, 2857, 5233) a point with `5 ∤ N(T)N(S)` has `(e/5) = (f/5) = −1`:
  **the generic point is mixed**; `f = 1` needs `25 | N(T)`. Census: for `k = 617, 2857, 5233` no fine class
  passes `l < 400` on any of the 405,723 fibres with `r ≤ 1000`.

**NINE — the fibre curve and the class `e = 1` on the nine fibres** (`agents/nine/nine.md`; PARI/GP 2.19.1, own
2-descent and Cassels pairing, Selmer dimensions equal to PARI's on all 54 curves).
- `D_τ = {F1, F2 squares}` maps to `A1: Y² = X(X + a²)(X + b²)` (twice), `A2: Y² = X(X + a⁴)(X + b⁴)`,
  `E1: Y² = X(X + νa²)(X − νb²)` (twice), `ν = s1 s2`; my hand models `H4, H1` are 2-isogenous to `A1, A2`
  (point counts on 516 pairs). `A1` and `E1` have a point of infinite order on every fibre, so a fibre is closed
  by a rank-0 quotient exactly when `rank A2 = 0`; that closes one of the nine.
- Class formula `d1 = ±a·X(Q1)`, `d2 = ±a·X(Q2)` and five relations between the descent classes on `A1, A2, E1`.
  With them: **on all nine fibres there is no point with `e = 1`** — seven by Law N or Law S (found again there,
  independently), and **`τ*` and `(622580, 80067)` by 2-descent**: the linear system on the 2-Selmer groups is
  infeasible ("T4"), and separately a class argument on the congruent number curve `E_ν` over `ℚ(i)` ("TEN").
  Status in the agent's words: "excluded by 2-descent with my implementation, cross-checked in dimension against
  PARI, not a refereed proof". The independent review rev_nine (section 8) re-implemented it: HOLDS, and the same test excludes `e = 1` on `τ**`.
- No uniform obstruction for the curve `D_τ` alone: for `r ≤ 2000`, eight fibres pass every test it has for the
  cover "`Z1, Z2` squares" (they fail my tables, which also use `F3, F4`).

**Put together (tier D; each line names what it rests on):**

| piece | what now holds | rests on |
|---|---|---|
| W, class (1, 1) | `M > 10^24` | Theorem S, census `c3` (reviewed: reproduced in full by the reviewer) |
| W, class (1, 1) | `M > 10^28` | GEN's lattice census to `N(τ) ≤ 10^14` (controls only, not reviewed) |
| any class, `e = f = 1` | `M > 10^14`; none on `W_k` unless `(k/5) = (k/13) = (k/29) = (k/37) = 1` | GEN, MIX (two codes for the tables) |
| W, `e = 1` (resp. `f = 1`; includes the degenerate class of every fibre) | `r(τ) > 10^6` (resp. `r(σ) > 10^6`) | tables to `3·10^6` (rev_r2), laws N, S, D, and the 2-descent on `τ*` (NINE; rev_nine: HOLDS) |
| the same | `N(τ) > 2·10^12` (resp. `N(σ)`) | GEN's census of the disc (controls only), laws N, S, D on its six further fibres, 2-descent on `τ**` (rev_nine) |
| any class, `e = 1` | `N(T) > 10^12` | GEN's sign-pattern filter (no positive control for `d > 1`) |
| W, mixed classes | `r(τ), r(σ) > 4000` | MIX's fine-class census (reproduces the repository to 1000) |
| `W_k`, sign +1 | generic point mixed when `(k/5) = −1`; nothing uniform | MIX |

## 7c. The third hour (24 December 2026, about 01:13 to 02:15 UTC): what Long has, a rank criterion, the census to 3·10^6

Six more agents ran (LIT, OCTA, MIX2, T4X, CERT, REV_E), and I extended the `e = 1` census on the Mac. Tier D.

### L. Long's note is found, and it changes two rows of the verdict (agent LIT; reading only)

Read at `raw.githubusercontent.com/long-mathematics/magic-square-of-squares` (revision 394149d and main); all of it is
labelled there as AI-assisted and unrefereed.

1. **The conditional bound** (`notes/conditional-height.md`, 9 December 2026) is `log M ≤ Ack(21, 14)` (Ackermann
   function), for the largest root of any primitive square, assuming Alpöge's announced height statement (statements
   with proof placeholders) and the genus 0 and 1 curve classification (aiXiv:2612.02329). A later note
   (`tower-bound.md`) proposes ten iterated powers of two. **So there is no finite gap that a search can close.**
2. **The figure 2·10^15 is a lower bound from a search** (`notes/edge-sieve.md`, 12 December 2026): centre root
   above 2·10^15, with no restriction on the class. Earlier: 10^15 (Tiber Labs, October 2026), 10^14 (Chaffin).
3. **Restricted classes.** `notes/square-gcd-sieve.md` (12 December 2026) treats the squares in which all eight
   progression gcds are perfect squares. As I read it (fetched summary, not line by line): two Gaussian integers of norm
   `e²` are squares `α²`, `β²` with `α = XY`, `β = X·conj(Y)`, `N(X)N(Y) = e`; for each of 61 odd primes below 300 it
   keeps the directions of `X` that pass a local square test, and enumerates all `X` with `N(X) ≤ 10^18` by lattices
   (47,423,313,841 vectors, no survivor). Claim: **centre root above 10^36 in that class**; 10^26 with at least
   seven square gcds; 10^22 when the four opposite pairs are coprime.
   **This looks like the same census as my class (1, 1) census on W** (`X = τ`, `Y = σ`, the tables `G11`), carried
   to `N(τ) ≤ 10^18` where mine stops at 10^12 (reviewed) and GEN's at 10^14. The two definitions of the class were
   **not** matched line by line. If they agree, the row "class (1, 1): `M > 10^24`" above is an independent partial
   reproduction (no survivor on the overlap), not a new bound.
4. **Prior art for the laws.** Long's `eight-progressions.md` has: if the four outer gcds are squares, every prime of
   the centre root is 1 mod 8 (my Law N in class (1, 1)), and a product formula with fourth-power symbols of 2 (the
   sign law for `c > 1`). **Not found** in anything LIT read: a statement for half of the outer conditions (`e = 1`
   alone), Law S, Law D or the octic `s1⁸ + 14s1⁴s2⁴ + s2⁸`, and the octahedral description. LIT read a subset of
   about 80 notes, so absence there is not established.

### E. Lemma E: a rank criterion for `e = 1` (argued here; review REV_E: see section 8)

**Statement.** If `ν = 2rs(r² − s²)` is not a congruent number, i.e. `rank E_ν(ℚ) = 0` for `E_ν: Y² = X³ − ν²X`, then
the fibre `τ = r + si` carries no rational point of a class with `e = 1`. Same for `f = 1` with `σ`.

**Argument.** `Z1 + Z2 = 2s1·S` and `Z1 − Z2 = 2s2·conj(S)`, so `Z1² − Z2² = 4·s1·s2·N(S) = ν(2N′)²` on W. By
Theorem S, `Z1 = ±α1²`, `Z2 = ±α2²`, hence `α1⁴ − α2⁴ = ν(2N′)²`: a point with `y ≠ 0` on `C_ν: νy² = x⁴ − 1`
over ℚ(i). The Jacobian of `C_ν` is `Y² = X³ + 4ν²X`, which over ℚ(i) is `E_ν` (because `−4 = (1+i)⁴`). `E_ν` is its
own twist by −1, so `rank E_ν(ℚ(i)) = 2·rank E_ν(ℚ)`; and the torsion over ℚ(i) is `E_ν[2]`, because `ν` is never
± a rational square (Fermat: the area of a Pythagorean triangle is neither a square nor twice a square) and 2 is not
a square in ℚ(i). With rank 0, `C_ν(ℚ(i))` is the four points with `y = 0`. ∎ (This is the rank form of NINE's test TEN.)

**Data** (PARI 2.15.4 `ellrank`, which adds the Cassels pairing to the 2-descent; `m` = squarefree part of `ν`):

| fibre | `m` mod 8 | root number | rank of `E_ν(ℚ)` | `e = 1` by Lemma E |
|---|---|---|---|---|
| τ* = (208025, 147004) | 6 | −1 | 1 | not excluded |
| τ** = (1318292, 56225) | 6 | −1 | 1 | not excluded |
| (1333163, 1280060) | 2 | +1 | **0** | **excluded** |
| (1896256, 465855) | 2 | +1 | **0** (2-Selmer rank 2) | **excluded** |
| (1966640, 1010911) | 6 | −1 | 1 | not excluded |
| (2352285, 559124) | 2 | +1 | **0** (2-Selmer rank 4) | **excluded** |
| (2458781, 725580) | 6 | −1 | 1 | not excluded |
| (2613195, 2458504) | 3 | +1 | **0** | **excluded** |
| (2776887, 891280) | 6 | −1 | 1 | not excluded |

(Also (622580, 80067): rank in [0, 2].) In every row the root number agrees with the parity of the rank found.

### C. The `e = 1` census, now to `r ≤ 3·10^6` (my code `c4`, `c10`; Mac; about 25 core-minutes)

| range of `r` | candidates after CRT | pass tables `l ≤ 1000` | pass `l ≤ 20000` | pass laws N, S, D |
|---|---|---|---|---|
| `≤ 10^6` (section 6) | 5,276,987,407 | 72 | 9 | 1 (τ*) |
| `(10^6, 2·10^6]` | 15,831,550,909 | 278 | 27 | 4 |
| `(2·10^6, 3·10^6]` | 26,385,211,920 | 434 | 54 | 4 |

The nine fibres of the last column are the nine rows of the table in E. Of the 50 removed by the laws in the last
range, 31 died at a prime of `N`, 8 at a prime of `r² − s²`, 11 at a prime of the octic. Agent T4X then tested the
seven new ones directly at every prime `l ≡ 5 mod 8` in (20000, 2·10^6] (and most of them to 6·10^6): **all pass**;
its control (622580, 80067) fails at 523357 as known. So these nine are locally good as far as anyone has looked.

**2-descent (T4X, with the code of the reviewer rev_nine, validated first on τ*):** the 2-Selmer system T4 is
**infeasible for `e = 1` on all seven new fibres** (degenerate targets feasible on each). With τ* and τ** (reviewed):

> **Every fibre with `r ≤ 3·10^6` that passes the local tests is excluded for `e = 1` by 2-descent (9 of 9), and four of
> the nine also by Lemma E.** So a point of W with `e = 1` has `r(τ) > 3·10^6`, i.e. `N(τ) > 9·10^12`, and by the swap
> a point with `f = 1` (which includes the degenerate class of every fibre) has `r(σ) > 3·10^6`.

Status: the census beyond `r = 10^6` and the seven new descents were **not** separately reviewed (T4X reused the
reviewer's code). And 9 of 9 is **not** evidence for a law: NINE measured that T4 passes only about 4% of fibres in
general, so if the two tests are independent the first fibre passing both is expected near `r ≈ 5·10^6`.

### K. What the exclusion is made of (agent CERT; computed on τ*, τ**, (622580, 80067); not reviewed)

- One relation and one target suffice: `{R5, x1 = ±a}` and `{R3, y1 = ±a}` are each infeasible on all three. So on these
  fibres the 2-Selmer data exclude "`Z1` is ± a square" alone, and "`Z2` is ± a square" alone.
- The certificate is **not** localised: no place is in every minimal infeasible subsystem (60 random reductions on τ*
  gave 60 different ones); deleting all conditions at the primes of `N`, or at 2, or at infinity, keeps it infeasible.
  What cannot be deleted is the curve `E1: Y² = X(X + νa²)(X − νb²)` as a whole.
- On the passing fibres (600, 121) and (807, 800) no certificate exists (control passed).
- So no explicit product of Hilbert symbols was found. CERT's guess (speculation): `e = 1` passes exactly when the
  Selmer group of `E1` is large enough to contain one specific class; a pairing of Cassels–Tate type on (A1, A1, E1) may be
  the cleaner form.

### M. Sign +1 surfaces and mixed classes (agent MIX2; computed once with one program; review REV_MIX2: see section 8)

- **`W_617`, `W_2857`, `W_5233`: no fine class survives on any fibre `T = π·τ0²` with `|Re τ0|, |Im τ0| ≤ 10^4`**
  (40,531,639 fibres for each `k`, primes `l ≡ 1 mod 4`, `l ≤ 797`). By the swap the same holds for `σ0`, so a
  rational point has `N(τ0), N(σ0) > 10^8` and **`M > k·10^16`: 6.1·10^18, 2.8·10^19, 5.2·10^19**. This is beyond the
  direct search of round 1 (2·10^15) on these three surfaces. Necessary conditions only.
- **W: only the degenerate fine class survives for `r ≤ 13,000`** (MIX's 3,242,956 fibres plus 31,005,037 here; `l < 1000`).
  So a mixed class needs `r(τ), r(σ) > 13,000`, `M > 2.86·10^16`. The target 2·10^4 was not reached; this does not pass
  the direct search of round 1 (10^17).
- **Every surface at once (free sign):** for primitive `T` with `N(T) ≤ 10^8` (15,915,492 of them) the only survivors
  are degenerate classes on squares `T = τ²`. Weak, but it needs no `k`.
- Controls: a plain loop without tables gives the same lists in 11 small configurations. The control found a defect in
  MIX's `W_k` tables (too permissive at some primes: weaker, never wrong for "no class survives").
- Heuristic from the measured pass rates: the first mixed survivor of the small primes on W is expected near
  `r ≈ 5·10^4`; on `W_k` not before `r ≈ 10^10`. So on the sign +1 surfaces this census can only give bounds
  `M > k·R⁴`, never a list.

### O. The octahedral structure: verified, and no fixed quotient (agent OCTA)

- All identities of my hand derivation hold (computer algebra), except one sign (`D2 − D1`, not `D1 − D2`). The eight
  corner factors are the eight elements of order 3 of the octahedral group in the coordinates `s = s2/s1`, `t = t2/t1`.
- **No map from W, from the cover `{Z1, Z2 squares}`, from the class (1, 1) cover, or from any cover in between, to a
  fixed curve of genus ≥ 1:** for all 255 characters of the (ℤ/2)^8 cover generated by the eight corner factors the
  exact character sums over F_p are of size `p`, not `p^{3/2}` (77 primes to 1297; 21 more near 4000 for the largest).
  Strong numerical evidence that the irregularity is 0; not a proof. The moonshot "a fixed curve with finitely many
  points" is dead at this level.
- Fixed curves appear only after adjoining square roots of the cusp forms; all elliptic ones found have `j = 1728`.
  So what a point gives is **twist conditions**, not finiteness. OCTA derived, without seeing Lemma E, the same
  condition for `e = 1` (`sqf|s1·s2|` must be a congruent number, a condition on `τ` alone) and a second one on `σ` alone
  (`sqf|t1² − t2²|`); for `f = 1` the mirror pair. I checked by hand that the second one is automatic:
  `(N′², 2N′t1t2)` is a rational point of infinite order on `Y² = X³ − (t1² − t2²)²X`. So Lemma E is the only new one.

## 8. Reviews

**rev_r2** (independent agent, own C and Python; `review/rev_r2/rev_r2.md`): C1 identities HOLDS; C2 Theorem S
HOLDS (4,549 instances); C3 sign laws HOLDS (all `l ≤ 400`); C4 tables HOLDS (every count reproduced, products to
4 digits, to `l ≤ 5000`); C5 census HOLDS ((i) reproduced in full to `r = 10^6` with the same candidate count
2,093,949,587 and 0 survivors; (ii) exact; (iii) exact, with the full list of 72); C6 HOLDS with wording gaps.
No MUST-fix; its two cautions and SHOULD 1–5, 7, 8 are applied in this text (partial products labelled; `(s2/l) = 1`
at `l | N`; the three fibres I had quoted as examples fall at 1069, 1181, 31181; the bound of consequence 1 is for
`e = f = 1` only). SHOULD 6 (a reference for `x² + 32y²`) is answered from memory only. The reviewer found Law D.
Not reviewed by it: sections 2 (restatements), 6b's hand proof, 7b.

**rev_nine** (independent agent, own code, PARI only for Selmer dimensions; `review/rev_nine/rev_nine.md`), on
NINE's exclusion of `e = 1`: the maps to `A1, A1, A2, E1, E1` HOLD; the class formula HOLDS; the five relations HOLD
with their constants (the written justification needs repair); `dim Sel_2 = 6, 6, 6` on `τ*` HOLDS; **"the 2-Selmer
system excludes `e = 1` on `τ*`, no Cassels pairing, degenerate targets feasible" HOLDS** (the exclusion rests on the
`E1` relations; on five fibres where NINE says the test does not exclude, the reviewer's test is feasible too); the
route through `E_ν` over `ℚ(i)` HOLDS WITH GAPS (result reproduced; one general statement in NINE's text is false
and is replaced by a proof for the point in question). New in the review: **the same test excludes `e = 1` on
`τ**`**, and on `(622580, 80067)`. Not reviewed by it: laws N and S as written by NINE, NINE's statistics, and the
sieve statements (taken from the brief). Its MUST-fix items are text corrections to NINE's report, not applied
there (NINE's file is left as written; this paragraph records them). Limits the reviewer states: its local images
are found by the same strategy as NINE's (exact sampling of local points, separately coded) and PARI confirms only
the dimensions; the tests at the Cassels level and seven of the nine fibres were not checked; the relations were
never tested on a non-degenerate rational point of `D_τ`, because none is known (2,930 fibres searched). So the
exclusion on `τ*` and `τ**` is a verified computation, not a refereed proof.

### Third hour: REV_E on Lemma E, REV_MIX2 on the fine-class census (independent agents, own code)

**REV_E** (sympy, PARI 2.19.1, its own Monsky-matrix 2-Selmer code; 15 minutes). Lemma E on W: **HOLDS, given
Theorem S** (identities; Jacobian; rank doubling; torsion `E[2]`, confirmed by PARI over ℚ(i) on ten fibres; exactly four
points when the rank is 0). It recommends the map `φ(x, y) = (νx², ν²xy)` from `C_ν` to `E_ν` as the cleaner proof.
The ten rank bounds reproduce. Two of the four rank-0 fibres are rank 0 by plain 2-descent (confirmed by its own
method); **the other two, (1896256, 465855) and (2352285, 559124), are rank 0 only through the Cassels pairing step
(PARI, and NINE's pairing code per T4X): two implementations, no third.** Positive control: 356 non-degenerate pairs
of general `(T, S)` with `Z1, Z2` both ± squares; in none is the rank bound 0, and it built an explicit rational point
in each. A remark of mine about general `T` (not in this report) failed as worded: the twist is `s1·s2·N(S)`, and
`N(T)` may replace `N(S)` only where `N(T)N(S)` is a square. Not checked by REV_E: Theorem S itself (reviewed in round
2 by rev_r2), and that both units are ±1 and not one of them ±i.

**Observation of REV_E, now Conjecture E2 (evidence only):** in all 356 controls the rank bound of the twist is at
least 2 (PARI's lower bound is ≥ 2 in 312), because one ℚ(i)-point `P` gives two rational points, `P + conj(P)` and
`[i](P − conj(P))`. **If a non-degenerate point with `e = 1` always forces `rank E_ν(ℚ) ≥ 2`, then all nine locally good
fibres are excluded by rank alone (their ranks are 0 or 1), with no 2-descent on the genus 5 curve.** Agent E2 was
asked to prove the independence of the two points from their descent classes; its result, if it arrived, is in 9.

**Agent E2 (10 minutes; exact computation on the 356 controls; not reviewed) and my own derivation: E2 does not follow
from descent classes, and on W it reduces to a test we already have.**
- In the controls the two points are independent in 356 of 356 (exact certificate through `(R1 − R2)/2`), so the twist
  has rank ≥ 2 there. Their classes are `δ(R1) = δ(R2) = (1, N(S), N(S))` (norm of the ℚ(i)-class of `P`).
- **On W `N(S)` is a square, so both classes are trivial: `R1` and `R2` are doubles of rational points, and the control
  evidence does not transfer.** By hand: the ℚ(i)-class of `P` is `(ν, 2s1, 2s2)`; writing `P = R1′ + [i]R2′ + torsion`
  with `R1′, R2′` rational gives the necessary condition "`(ν, 2s1, 2s2)` is a product `c·swap(c′)` of classes of
  rational points, up to signs and torsion". That is NINE's test TEN. It excludes five of the nine fibres at the 2-Selmer
  level and does **not** exclude (1966640, 1010911), where only the system T4 does. So "rank ≥ 2 is needed" is not
  established on W, and is not what closes the nine fibres.
- E2 as a statement is equivalent to: no Gaussian multiple of `P` is rational up to torsion. Open.

**REV_MIX2** (own C code, no table or program of MIX2 used; 11 minutes; file `review/rev_mix2/rev_mix2.md`).
- The logic **HOLDS**: the candidate set for the classes is the full one (proved from the coprimalities); the rule for
  the digit 0; the treatment of the sign for `k > 1` (weaker than the truth, so safe for "no class survives"); both
  signs of `s` cover both primes above `k`; the swap gives the bound on `σ0`.
- **Reproduced:** for `k = 617, 2857, 5233` and `r ≤ 300` (36,563 fibres each) no class survives `l ≤ 797`, with a larger
  candidate set than MIX2's; MIX2's printed survivor counts at small `l` are reproduced to the unit; a mutation of
  either rule changes the counts.
- **HOLDS WITH GAPS** for the full claim `M > k·10^16`: nothing was re-run beyond `r = 300`, and the reduction of `τ0`
  of even norm to the normalised case (GEN's lemma) was not checked. The W claim was barely examined (`r ≤ 88`).
- Positive control with gaps: no true class was rejected, but no pair with exactly three square norms exists in its
  range, so the control is thin.

## 9. Not done, and next moves

Not done: target D (the closed formula for the slack-class pairing), target F (rank mining), the uniform proof of
target A, the joint tables in `(τ, σ)`, a 2-adic table beyond the mod-8 test, Long's note (section 1). GEN's runs
to `10^14` and MIX's censuses have controls but no separate review.

1. **Close `e = 1` / `f = 1` further out.** Census of `Ge1`-good fibres to `r ≤ 10^7` (GEN: about 100 CPU-minutes),
   laws N, S, D by factoring, then the 2-descent test on each survivor. Precise conjecture to test (2 of 2 so far:
   `τ*`, `τ**`):
   *no fibre passes the tables at every prime and the 2-descent test T4*. If it keeps holding, the degenerate
   classes (wall item 3) are empty as far as the census goes, with no rank hypothesis; a proof for all `τ` would
   need a reason why the two tests are complementary, which I do not have.
2. **Mixed classes** (the real remainder on W): MIX's fine-class census in C to `r ~ 10^5`, to see the first
   locally admissible mixed class; then second descent (the equations `a t1 = g1(x² − y²)`, `b t2 = 2 g1 x y`, …)
   or a Cassels–Tate law written in the fine class.
3. **Sign +1 surfaces:** a per-`k` census in `τ0`-space with the sign-pattern tables (GEN), for `k = 617, 2857,
   5233` first; `e = 1` or `f = 1` there needs `25 | N` on one side (MIX).
4. Lattice census for class (1, 1) beyond `N(τ) = 10^14` is cheap (cost about `X^0.8`) but adds little: the bound is
   already far beyond the search.

### Third hour: not done, and the next moves I would make

- **Not reviewed:** the census beyond `r = 10^6`; the seven new 2-descents (two existing implementations were reused);
  T4X's genus 193 and Weil step; CERT; OCTA's character sums; MIX2 beyond the partial REV_MIX2.
- **Not done:** matching Long's class definitions with ours line by line; a proof that the irregularity is 0; the
  census of mixed classes on W for `13,000 < r ≤ 2·10^4` (about 10 CPU-minutes).
- **Next 1 (decides whether `e = 1` can be closed by known tools):** about 100 locally good fibres, each put through
  the 2-descent and the rank test. That needs the `e = 1` census to `r ≈ 10^7`, about 6 core-hours on the Mac, which is
  over the limit of this brief: **Drew decides.** At the measured 4% base rate, no passer among 100 would be a real
  signal of a law; one passer would be the first fibre that survives everything known.
- **Next 2 (cheap, theory):** Conjecture E2. If the two rational points on `E_ν` are always independent, `e = 1`
  needs rank ≥ 2, and with root number −1 rank ≥ 3. This is the same shape as Lemma R2 for the mixed classes.
- **Next 3:** read Long's `square-gcd-sieve.md` and `partial-square-gcd.md` in full and compare with section 5; his
  class (1, 1) claim (10^36) should replace ours in any table that compares bounds.

## 10. Files (`<workspace>/wall_r2/`)

`code/c1_signlaws.py` (identities, sign laws, χ), `c2_census11.py` (plain census, all odd `l ≤ 199`, mod 8),
`c3_census11_crt.py`, `c4_census_e1_crt.py` (CRT censuses), `c5_control.py`, `c6_deepen.py`, `c7_symbolfit.py`
(the conductor's question), `c8_lawD.py`; logs in `out/` (`c1_signlaws.log`, `c2_census11_3000.log`,
`c3_*.log`, `c4_*.log`, `first_e1/`, `c5_control.log`, `c6_deepen_20000.log`, `c7_symbolfit_400.log`,
`c8_lawD.log`, `c9_six_more.log`); `review/rev_r2/`, `review/rev_nine/`; `agents/gen/`, `agents/mix/`,
`agents/nine/` (each: report and a tar of code and logs). Nothing was pushed, published or sent.

Third hour: `code/c10_deepen_laws.py` (deepening and laws N, S, D on census survivors), `code/c11_patch_report.py`;
`out/e1_2e6/`, `out/e1_3e6/` (census logs and survivor files), `out/c10_deepen_laws_2e6.log`, `out/c10_deepen_laws_3e6.log`,
`out/_body_D.md`, `out/_body_E.md`, `out/_REPORT_before_7c.md`; `agents/lit/`, `agents/octa/`, `agents/mix2/`, `agents/t4x/`,
`agents/cert/`, `agents/e2/` (if present); `review/rev_e/`, `review/rev_mix2/`.
