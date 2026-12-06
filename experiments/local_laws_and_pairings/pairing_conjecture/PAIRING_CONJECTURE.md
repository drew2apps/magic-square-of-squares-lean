# The pairing conjecture: statement, mechanism, and two theorems toward it (27 November 2026)

Written by an AI model, not read by a person. Tier D until reviewed (sub-agent `conj`). No census count changes.
"Proved" below means: an argument written out step by step in this file, on the dependencies named with it, checked
by nobody else. "Tested" always comes with a count of distinct cases. Scripts and outputs are in this folder
(`NOTES.md`).

## 0. Results in short

1. **Theorem E (proved; elementary: no elliptic curve, no pairing).** The tuple of a four-form solution has
   `δ08 = sqf(mn·d0·d8)` in an explicit finite set `Cand(m, n)` given by Legendre symbols and classes modulo 8
   (section C2). If `Cand(m, n)` or `Cand(partner)` is empty, the ratio has no four-form solution.
   Explicit corollaries E1, E2 (C3), and a family that is infinite by Dirichlet's theorem: **for every prime
   `p ≡ ±3 (mod 8)` with `p ≡ ±1 (mod 5)` the ratio `p : 4` has no four-form solution.**
2. **Theorem G (proved given formula (3) of the pairing notes, tier C, and Lemma C1 here).** If no element of
   `Cand(m, n)` lies in the radical of `Θ` on `S′(E_08)`, there is no four-form solution; the same for the partner
   (which is `E_LU`). Corollary G1: `m, n` of opposite parity, `mn ≡ 4 (mod 8)`, every odd prime of `mn` is `±3 (mod 8)`,
   every prime of `m² + n²` is `1 (mod 8)`: no four-form solution.
3. **Coverage (counts, `family_counts.txt`).** Of the 3,566 coprime non-degenerate ratios with `m ≤ 5000` that pass
   both tier-A tests, Theorem E covers 1,851 and Theorems E or G cover 3,082 (Theorem F of the earlier note: 89 of
   the 548 with `m ≤ 2000`; E or G: 487 of those 548). Of the 937 ratios with residual four-form tuples
   (EXPLORATION_4), G covers 608, and 54 of the 71 that pass tier A; of the 57 tier-A passers that keep a five-form
   tuple, 40. No degenerate ratio is covered (910 tested). Among the 484 passers `m ≤ 5000` left uncovered, 459 have
   an empty residual set anyway (computed), 25 keep a four-form tuple and 8 a five-form tuple (`leftover.txt`).
4. **Mechanism (part B).** Tuples are the Selmer set of an unramified `(ℤ/2)⁴`-covering of the genus-49 curve of the
   ratio; a pairing kill is an obstruction from abelian coverings of exponent 4 pulled back from an elliptic
   quotient. Stoll's Theorem 8.6 applies ratio by ratio when some quotient has finitely many points and finite Sha;
   nothing known gives uniformity in the ratio or says that exponent 4 on the ten elliptic quotients suffices.
5. **The strong form is probably false at large height** (B5); the weak form does not need it.

Not done: no closed pairing formula on the mixed or centre curves (C7 says where the proof of formula (2) stops);
no proof that infinitely many ratios of the explicit families pass tier A; no Lean; nothing reviewed.

---

# Part A. Statement

## A1. Objects

Coprime integers `m > n > 0` (the ratio `m:n`); `A = m² − n²`, `B = 2mn`, `C = m² + n²`. Gaussian linear forms in `(u, v)`:

    γ0 = mv + i·nu,    γ8 = nv − i·mu,    γL = (m+n)(u−v) + i(m−n)(u+v),    γU = (m−n)(u−v) + i(m+n)(u+v),
    γ4 = (1+i)(m+in)(u+iv),

with norms `F0 = m²v² + n²u²`, `F8 = n²v² + m²u²`, `L`, `U`, `F4 = 2C(u² + v²)`. The five-form problem asks for
`(u : v) ∈ ℙ¹(ℚ)` with all five norms non-zero rational squares; the four-form problem omits `F4`.
The ratio is *exceptional* (degenerate) if `C` is a square (then `t = u/v = ±1` are solutions) or `2C` is a square
(`t = 0, ∞`).

**Tuples.** An element `z ∈ ℚ(i)^×` of square norm is a rational number times a square (Lemma S1, C1 below), and
`ℚ^× ∩ ℚ(i)^{×2} = ±ℚ^{×2}`. So a solution with coprime integers `(u, v)` has a *tuple* `(d0, d8, dL, dU, d4)` of
squarefree positive integers with `d_j·γ_j(u, v) ∈ ℚ(i)^{×2}`.
*Supports:* an odd prime divides `d_j` only if it divides `γ_j` and `γ̄_j` at `(u, v)`, hence the determinant of the
two linear forms: `d0, d8` are products of primes of `2mn`; `dL, dU` of primes of `2(m² − n²)`; `d4` of primes of
`2(m² + n²)` (and at odd primes only those of odd exponent in `C`; tested by reviewer z16, not proved here).
*Local condition at a prime `p`:* there is a primitive `(u, v) ∈ ℤ_p²` with every `d_j·γ_j(u, v)` a square in
`ℚ_p ⊗ ℚ(i)`. *Bad primes:* the primes of `2mn(m² − n²)(m² + n²)(m⁸ + 14m⁴n⁴ + n⁸)` (the last factor collects the
primes at which roots of two different forms meet).
A *residual tuple* has the supports above and satisfies the local condition at every bad prime (computed by
`scripts/census/cover_descent/tuple_descent.py` with `experiments/census_extended/stress_test_and_degenerate_types/g1/exact_local.py`: exact at odd `p`,
depth 12 at 2, where the computed set can be too large but not too small).

**The ten curves.** For each pair `{j, k}` of the five forms, `C_jk: y² = F_j F_k` is a curve of genus 1 and its
Jacobian `E_jk` has full rational 2-torsion:

| pairs | Jacobian |
|---|---|
| `{0, 8}` | `E_08: y² = x(x − A²)(x − C²)` |
| `{L, U}` | `E_LU: y² = x(x − B²)(x − C²)` |
| `{0,L}, {8,U}, {0,U}, {8,L}` | `E_mix: y² = x(x − 2(C² − AB))(x − 2(C² + AB))` (one curve, four class maps) |
| `{0,4}, {8,4}` | `E_c1: y² = x(x − 2C(m−n)²)(x − 2C(m+n)²)` |
| `{L,4}, {U,4}` | `E_c2: y² = x(x − 16Cn²)(x − 16Cm²)` |

**Class maps.** `Sel²(E)` is written as triples of squarefree integers at the three roots with square product. A
tuple is sent to: `(1, mn·d0·d8)` on `E_08`; `(2C, 2·dL·dU)` on `E_LU`; `(2, κ·d_j·d_k)` on `E_mix` with
`κ ∈ {k, 2k}`, `k = sqf(mn(m² − n²))` (`explore4/pipeline.py`); `(k_r, 2·d_j·d_4·k_*)` on the centre curves with
`k_r = C` on `{0,4}, {8,4}` and `2C` on `{L,4}, {U,4}` and `k_*` an integer computed from a base point
(`five_form_pairing/five.py`); the third component is the product of the two.
**Killed:** the tuple's class `a` on one of the ten (curve, class map) pairs has `⟨a, b⟩ = −1` for some `b ∈ Sel²`,
`⟨·,·⟩` the Cassels–Tate pairing on `Sel²` (equivalently: `a` is not in the image of `Sel⁴`).

## A2. The two forms of the conjecture

- **Strong form (S).** For every non-exceptional ratio, every residual five-form tuple is killed.
- **Weak form (W).** No non-exceptional ratio has a five-form solution. (This is what the reduction to `X_exc`
  needs.)

(S) implies (W) *given* that the class maps are right (a solution's tuple maps to the class of a rational point of
each `E_jk`, which pairs trivially with `Sel²`).

**Which evidence supports which.**
- (S): 57 ratios, 532 tuples (the tier-A passers of `five_form_pairing` that keep a five-form tuple; the other
  3,215 of the 3,272 tested passers have no residual five-form tuple and say nothing about (S)). Per tuple: not
  killed on `E_c1` 32, on `E_c2` 56, on neither 0; not killed by the six old pairings 4 (coordinator's table,
  recomputed here per ratio in B5).
- (W): everything that excludes a ratio. Tier A (proved in Lean: the 484 classes; a prime `≡ 5 mod 8` to an odd power
  in `C`); empty residual sets (computed); Theorems E and G of part C (a proof, for 3,082 of the 3,566 tier-A
  passers with `m ≤ 5000`); and (S) on the 57.

**What in the statement rests on tested, not proved, facts.**
1. Class map on `E_08`: **proved here** (Lemma C1). On `E_LU`: derived by reviewer z15 (I did not re-derive it; in
   part C it is replaced by the partner symmetry, which is an identity). On `E_mix`: the constants `κ` were fitted
   and then tested. On the centre curves: the assignment of roots to factorisations is tested on 5,040 local
   points, not proved.
2. `Sel²` and the pairing are computed by `explore4`'s engine (sampled local images, numerical Cassels pairing);
   agreement with `rank_second` and with formula (2) is tested, see `note4`.
3. The local test at 2 has finite depth; the list of bad primes is taken to be sufficient (at a good prime every
   tuple with the right supports should be locally soluble; I did not find this written out).
4. "(S) for the residual set" is a statement about the computed set; a tuple wrongly kept only weakens the test.

---

# Part B. Mechanism

## B1. The curve of a ratio

Fix a non-exceptional ratio. `X = X_{m,n} ⊂ ℙ⁶` is the curve `y_j² = F_j(u, v)`, `j ∈ {0, 8, L, U, 4}`: five quadrics
in the coordinates `(u : v : y0 : y8 : yL : yU : y4)`. The ten roots of the `F_j` in `ℙ¹` are distinct (they are
`±i·m/n`, `±i·n/m`, the two pairs for `L, U`, and `±i`; two of them meet only modulo the bad primes of A1; I did not
re-derive the resultants), so `X` is a smooth complete intersection, geometrically connected, and `X → ℙ¹_t` is Galois with group
`G = μ_2⁵` (the sign changes), branched over ten points with index 2: `2g − 2 = 32·(−2) + 10·16`, `g = 49`.
`X(ℚ)` modulo `G` is the set of five-form solutions. The quotient of `X` by the subgroup fixing `y_j y_k` is
`C_jk`; `Jac(X)` is isogenous to the product of the Jacobians of `y² = ∏_{j∈S} F_j` over the 26 subsets `S` with
`|S| ≥ 2` (10 elliptic curves, 10 curves of genus 2, 5 of genus 3, 1 of genus 4: `10 + 20 + 15 + 4 = 49`; the brief's
count, not re-derived).

## B2. Which torsor the tuples are a descent for

On `X` put `h_j = 2(Re γ_j + y_j)` and `h_j′ = 2(Re γ_j − y_j)`, linear forms over `ℚ`. Then
`h_j·h_j′ = −4(Im γ_j)²`, and `h_j, h_j′` have no common zero (it would force `Re γ_j = Im γ_j = 0`, i.e. `u = v = 0`).
So the divisor of `h_j` is `2D_j` with `D_j` effective of degree 16, defined over `ℚ`, and `2D_j ~ H` (the
hyperplane class). Lemma S1 is the identity `γ_j·h_j = (γ_j + y_j)²`: at a point of `X(ℚ)`, `d_j = h_j` modulo
squares and sign.

- **The torsor.** `T → X`: `z_j² = h_j/h_0` (`j = 8, L, U, 4`), an unramified covering with group `μ_2⁴ ≅ (ℤ/2)⁴`,
  defined over `ℚ`; it corresponds to `Λ = ⟨[D_j − D_0]⟩ ⊂ Jac(X)[2](ℚ)`. `Λ` has order 16 and `T` is geometrically
  connected: over `ℚ(i)`, `h_j ≡ γ_j` modulo squares, and by Kummer theory in `ℚ̄(t)(√F_0, …, √F_4)` a product of
  some of the linear forms `γ_j` is a square only if it lies in the group generated by the `F_j = γ_j γ̄_j`.
- **Its Selmer set.** The twists are `T_e: e_j z_j² = h_j/h_0`, `e ∈ (ℚ^×/□)⁴`; `Sel(T/X) = {e : T_e(𝔸_ℚ) ≠ ∅}`, and
  `X(ℚ) = ∪_e π_e(T_e(ℚ))`.
- **Tuples = this Selmer set, modulo `G`.** A tuple gives `e_j = d_j/d_0`. Conversely, for `e ∈ Sel(T/X)` and local
  points with primitive `(u, v)`, `h_0 ∈ c_p·ℚ_p^{×2}` and then `h_j ∈ e_j c_p·□`; with `λ = ∏_p p^{v_p(c_p)}` (ℚ has class
  number 1) the tuple `(λ, λe_8, …)` satisfies the project's local condition, and `λ` is unique up to sign and
  squares. The sign group `G` replaces `h_j` by `h_j′ ≡ −h_j`; this is why classes are taken modulo `−1`. So the
  5-tuples with primitive normalisation are the elements of `Sel(T/X)` up to the action of `G`, no more and no less.
  (Derived here; not tested separately.)
- **Supports.** `T → X` is étale over `ℤ[1/N]`, `N = 2mn(m² − n²)(m² + n²)`; at the finer level, `d_j` is unramified
  outside 2 and the primes where `γ_j` and `γ̄_j` meet, which is A1's list.
- `T` is the pull-back of an isogeny: `d_j·d_k` (the class of `h_j h_k`) defines the double cover of `X` pulled back
  from a 2-isogeny onto `E_jk`. On `E_08` this is explicit: `C_08 ≅ E_08` (Lemma C1 gives the isomorphism), the
  tuple goes to `(1, δ, δ)`, and by note4 §4 the classes `(1, β, β)` are the image of the Selmer group of the
  2-isogeny with kernel `⟨(0, 0)⟩`.

## B3. What a pairing kill is

Let `f: X → E = E_jk` be the map through `C_jk` (after the choice of base point that the class map makes). A tuple
`τ` has a class `a(τ) ∈ Sel²(E)`: the twist `T_τ` maps to the 2-covering `D_a → E`. The radical of the Cassels–Tate
pairing on `Sel²(E)` is the image of `Sel⁴(E)`. So "`τ` is killed on `E`" says: no 4-covering of `E` lying over `D_a`
has points everywhere locally; hence `D_a(ℚ) = ∅` and `T_τ(ℚ) = ∅`.
In terms of `X`: pulling back `[4]: E → E` along `f` gives a torsor over `X` under `E[4]`; the adelic points of `X`
that lift to `T_τ` do not survive this torsor. A kill is therefore an obstruction from **finite abelian coverings
of `X` of exponent 4 that are pulled back from one elliptic quotient**. (S) says: the union of these ten
obstructions with the 2-covering `T` already empties `X(𝔸)`.

## B4. Relation to known theorems (M. Stoll, *Finite descent obstructions and rational points on curves*, Algebra & Number Theory 1 (2007), arXiv:math/0606465v3; read through a summarising fetch of the arXiv PDF, theorem numbers as reported by it)

- **Definition 6.1 / the text after Corollary 6.6.** `X(𝔸)^{f-ab}` is the set of adelic points surviving all finite
  abelian coverings; for a curve it is the intersection over `n` of the sets cut out by the `n`-coverings (pull-backs
  of multiplication by `n` on the Jacobian). `X` is "excellent with respect to abelian coverings" if this set
  equals `X(ℚ)`.
- **Corollary 7.3** (with Scharaschkin's thesis result recovered as Corollary 7.4, and Skorobogatov's descent
  theory behind Theorem 7.1): for a curve, the Brauer–Manin set equals the finite abelian descent set. So every
  pairing kill, and the tuple descent itself, is a piece of the Brauer–Manin obstruction on `X` (Theorem 7.5 and
  Corollary 7.7 identify the `n`-covering set with the part of the Brauer group killed by `n`; here `n = 4`).
- **Theorem 8.6** (with Proposition 8.5): if a curve maps non-constantly to an abelian variety `A` with `A(ℚ)` finite
  and `Ш(ℚ, A)` without non-trivial divisible elements, the curve is excellent with respect to abelian coverings;
  if it has no rational point, the Brauer–Manin obstruction explains that.
  **What it gives here, ratio by ratio.** If one of the 31 factors of `Jac(X)` (for instance `E_08` or `E_LU`, whose
  generic rank over the ratio line is 0) has analytic rank 0, then its Mordell–Weil group is finite and its Sha is
  finite (Kolyvagin, with modularity), Theorem 8.6 applies, and `X(ℚ) = X(𝔸)^{f-ab}`: for that ratio (W) is
  *equivalent* to the vanishing of the finite abelian descent set, so some finite abelian covering proves it.
  In that case one does not need the theorem to decide the ratio: `X(ℚ)` lies over the finitely many torsion
  points of that curve, a finite check (`explore3/rank0.py` is of this kind).
- **Conjecture 9.1** (Stoll's main conjecture): every curve over a number field is "very good"; it implies that the
  Brauer–Manin obstruction is the only one for curves. If true, (W) at each single ratio is detected by *some*
  finite abelian covering of `X`.

**What these do not give.**
1. No uniformity in the ratio: Theorem 8.6 needs a rank-0 factor at the given ratio; `E_mix` has a section of
   infinite order and the centre curves have the rational points coming from `t = ±1`, resp. `t = 0, ∞`, so only
   `E_08`, `E_LU` and the higher-genus factors can have rank 0, and no theorem says one of them does for every ratio.
2. No bound on the exponent: the theorem uses `n`-coverings for all `n`. Exponent 4 on a curve `E` sees
   `Ш(E)[2]` modulo `2Ш(E)[4]` only. A tuple whose class on `E` is the class of a point of `E(ℚ)` (torsion included)
   survives every descent on `E`; it can only be removed by another quotient or by the finite check above.
3. Nothing says that the ten elliptic quotients suffice; they are 10 of the 49 dimensions of `Jac(X)`.
4. Conjecture 9.1 is open, and even granted it gives no effective covering.
So known theorems imply neither (S) nor (W); for (W) they give a conditional equivalence at the ratios with a
rank-0 factor, and for (S) nothing.

## B5. Should (S) be expected? A heuristic, and the data per ratio

Kills are correlated inside a ratio (the first components of the classes are the same for all tuples of a ratio:
1 on `E_08`, `E_LU`; 2 on `E_mix`; `C` or `2C` on the centre curves; two tuples differ by classes `(1, β, β)`). So the
sample for (S) is the 57 ratios. From the stored outputs of `five_form_pairing` (one-off tabulation, not a script of
this folder):

- `E_c1` fails to kill some tuple at 5 of the 57 ratios, and then it kills none of them (4/4, 4/4, 4/4, 16/16, 4/4);
  all 5 have `dim Sel²(E_c1) = 5`, the smallest value seen (9 ratios have it).
- `E_c2` fails at 12 ratios (all tuples at 11 of them, 8 of 56 at one); 10 of the 12 have `dim Sel²(E_c2) = 5`
  (15 ratios have it).
- The six old curves fail at 1 ratio, (15409, 11440).
- No ratio has `(dim Sel²(E_c1), dim Sel²(E_c2)) = (5, 5)`; independence would predict `57·(9/57)(15/57) ≈ 2.4`
  (probability of seeing none about 0.09), and for "both centre curves fail" `57·(5/57)(12/57) ≈ 1.1` (probability
  of none about 0.35). Neither is significant.

*Reading.* Dimension 5 is "torsion (2) + the generic point + two classes spanned by the tuples". On a
2-dimensional complement the alternating pairing is either non-degenerate (all tuples die) or zero (none dies);
the heuristics of Delaunay and of Bhargava–Kane–Lenstra–Poonen–Rains give a positive constant for "zero" when
`Ш[2] = (ℤ/2)²` (my computation from the weights `|G|^{1−r}/|Sp(G)|`, from memory and not checked against the papers:
1/2 at rank 0, 1/8 at rank 1), and "zero" also occurs when the rank is larger than the generic one. The data have
5 of 9 and 10 of 15. In these models the distribution of Selmer ranks does not move with the height, so the
failure rate of each curve should not tend to 0.

*Estimate.* Per keeper ratio: `P(E_c1 fails) ≈ 0.09`, `P(E_c2 fails) ≈ 0.21`, `P(old six fail) ≈ 0.02` (one case).
Independent, that is about `3·10⁻⁴`: one full survivor per roughly 3,000 keeper ratios. Keepers are 57 of 3,272
tier-A passers and passers are about 1 in 2,000 coprime ratios, so about `3.5·10⁸` ratios, `m` of the order of
`3·10⁴` to `10⁵`: the same range as the coordinator's estimate. (15409, 11440) fails on the old six *and* on
`E_c2`, which hints at positive correlation and an earlier failure.

**Is there a structural reason why a tuple alive on `E_c1` must die elsewhere?** I found none. `C` enters the
classes only through the first component on the centre curves, but the old six, where `C` does not enter the
classes, do almost all the killing (528 of 532), also at tuples of non-solutions at exceptional ratios (14 of 24
in `five_form_pairing`). The only regularity in the data is the missing pair of dimensions (5, 5), which would be
structural if `dim Sel²(E_c1) + dim Sel²(E_c2) ≥ 11` held at keeper ratios; I have no argument for it.
**So I expect (S) to fail at some ratio of height `10⁴` to `10⁵`,** and (W) to hold there for another reason.

**Next tests, in order of cost.** (1) Search for a counter-example to (S) directly: run the ten pairings on tier-A
passers with `30000 < m < 60000` restricted to ratios not covered by Theorems E/G (those are 14% of passers).
(2) At a survivor: the finite check over a rank-0 factor if there is one; else a 4-descent pairing (the
Cassels–Tate pairing on `Sel⁴`, i.e. `Θ`-type pairings of the next level, Fisher 2017) on the curves where the tuple
survives with small Selmer group. (3) The genus-2 quotients `y² = F_i F_j F_k`: those containing `F4` with `{0, 8}` or
`{L, U}` split and give tests of the ratio only (noted in `five_form_pairing`); the mixed triples give new
2-Selmer conditions (a fake-2-Selmer computation), not attempted.

---

# Part C. Theorems

Throughout: coprime `m > n > 0`; H2: `4 | mn`, or `m, n` odd with `m ≡ ±n (mod 8)`. Outside H2 the four-form problem
has no 2-adic point (if `mn ≡ 2 (mod 4)`, say `n ≡ 2 (mod 4)`: for `u, v` odd `F0 ≡ 5 (mod 8)`, and for `u, v` of opposite
parity `L ≡ 2 (mod 4)`; odd `m, n` reduce to this by the partner). The *partner* of `(m, n)` is `(m+n, m−n)`,
divided by 2 if `m, n` are odd; `(u, v) ↦ (u+v, u−v)` carries four-form solutions of a ratio to those of its partner
(`F0 ↦ L`, `F8 ↦ U`, `L ↦ 16F0`, `U ↦ 16F8`), and the `E_08` of the partner is the `E_LU` of the ratio.

## C1. Two lemmas

**Lemma S1 (Hilbert 90, explicit).** If `z ∈ ℚ(i)^×` and `N(z) = s²` with `s ∈ ℚ`, `z ≠ −s`, then
`z·2(Re z + s) = (z + s)²`. (Expand: `(z+s)² = z² + 2sz + z z̄ = z(z + z̄ + 2s)`.) So `z ∈ ℚ^×·ℚ(i)^{×2}`, and its class in
`ℚ^×/±ℚ^{×2}` is that of `2(Re z + s)`. ∎

**Lemma C1 (the class map on `E_08`; proved, identities checked symbolically in `laws_check.py` part C).**
Let `(u, v)` be rational with `uv ≠ 0`, `F0 = f0²`, `F8 = f8²`, `f0, f8 > 0` rational. Put
`g = mn(u² + v²)`, `k = mn(u² − v²)`, `w = f0·f8`. Then `w² = g² + (Auv)² = k² + (Cuv)²`, and

    x = (w + g)(w + k)/(uv)²,    x − A² = (w + g)·2mn·u²/(uv)²,    x − C² = (w + k)·2mn·u²/(uv)²,
    (w + g)(w + k) = u²(m·f0 + n·f8)².

So `P = (x, y)` with `y² = x(x − A²)(x − C²)` is a rational point of `E_08` (`y ≠ 0`, since `w > |k|` and `g > 0`), and
its class is `(1, δ′, δ′)` with `δ′ = sqf(2mn(w + g))`. Since `γ0·γ8 = g − i·Auv` has norm `w²`, Lemma S1 gives
`d0·d8 ≡ ±2(g + w)`: **the class of `P` is `(1, δ08, δ08)` with `δ08 = sqf(mn·d0·d8)`.** ∎
(`(1, −1, −1)` is the class of the point `(0, 0)`, so the sign does not matter.) No parity assumption is used.

## C2. Theorem E (elementary)

**Definition.** For a ratio with H2, `Cand(m, n)` is the set of squarefree `δ > 0` with
- (1) `δ = sqf(2mn)·w` up to squares if `m, n` have opposite parity, `δ = sqf(mn)·w` up to squares and `δ ≡ ±1 (mod 8)` if
  `m, n` are odd, where `w` is a product of distinct odd primes `≡ ±1 (mod 8)` dividing `mn`;
- (2) `δ` is `±` a square modulo every odd prime `q | (m² − n²)(m² + n²)` (a condition only at `q ≡ 1 mod 4`).

**Theorem E.** Let `(d0, d8, dL, dU)` be the tuple of a four-form solution of a ratio with H2 (more generally: a tuple
of squarefree positive integers that is locally soluble at every prime). Then `δ08 = sqf(mn·d0·d8) ∈ Cand(m, n)`.
In particular, if `Cand(m, n) = ∅` or `Cand(partner) = ∅`, the ratio has no four-form solution.

*Proof.* `(u, v)` is primitive in `ℤ_p²` and every `d_jγ_j` is a square in `ℚ_p ⊗ ℚ(i)`. Notation of Theorem A of the
earlier note: `w` the valuation of `ℚ_p(i)` for `p ≡ 3 (4)`; two components `i ↦ ±ι` for `p ≡ 1 (4)`. A square has even
valuation(s); the norms `F_j` are squares in `ℚ_p`.

(i) *Odd `p ∤ mn`: `v_p(d0)`, `v_p(d8)` are even.* Inert: `p | γ0 = mv + i·nu` forces `p | u, v`. Split: the components
`mv ± ι·nu` are not both divisible by `p` (else `p | 2mv, 2nu`), and a unit component forces `v_p(d0)` even. Same for
`γ8`. So the odd primes of `δ08` divide `mn`.

(ii) *Odd `p | mn` and `v_p(d0 d8)` odd imply `p ≡ ±1 (mod 8)`.* Say `p | m`. If `u, v` are units, `γ0` has the unit part
`nu` (inert), resp. components `≡ ±ι·nu` (split), and `γ8` the unit part `nv`, resp. components `≡ nv`: `v_p(d0)`,
`v_p(d8)` even. So `p | u` or `p | v`, and then `L ≡ 2n²v²` or `2n²u² (mod p)` is a unit square: 2 is a square mod `p`.
(This is (a1) of Theorem A without its hypothesis on `v_p(mn)`, which its proof does not use.) Hence for
`p ≡ ±3 (mod 8)`, `p | mn`: `v_p(δ08) ≡ v_p(mn) (mod 2)`.

(iii) *The prime 2.* Facts on `ℚ_2(i)`: `ℚ_2 ∩ ℚ_2(i)^{×2} = ±ℚ_2^{×2}`; `2i = (1+i)²`; every `1 + 8x`, `x ∈ ℤ_2[i]`, is a square
(Hensel: `|8x| < |2|²`).
*Opposite parity, `4 | mn`.* If one of `u, v` is even, `L = 2C(u² + v²) − 8mn·uv ≡ 2 (mod 4)`; so `u, v` are odd.
`mn·γ0γ8 = m²n²(u² + v²) − i·mn·A·uv`; the first term has 2-adic valuation `2v₂(mn) + 1`, the second `v₂(mn) = e ≥ 2`, so
`mn·γ0γ8 = −i·mnAuv·(1 + 8x)`, and `−i·r = (1+i)²·(−r/2)`. As `d0d8·γ0γ8` is a square, `δ08·mnAuv/2 ∈ ±ℚ_2^{×2}`:
`v₂(δ08) ≡ e + 1 (mod 2)`, i.e. **`v₂(d0·d8)` is odd.**
*`m, n` odd.* `u, v` both odd would give `F0 ≡ 2 (mod 8)`. Say `u` is even: `F0 = m²(u² + v²) − A·u²` with `8 | A`, `4 | u²`,
so `u² + v² ≡ F0/m² ≡ 1 (mod 8)` is a square in `ℤ_2` (if `v` is even use `F8`). Then
`mn·γ0γ8 = m²n²(u² + v²)·(1 − i·Auv/(mn(u² + v²)))` with `16 | Auv`: a square. So `mn·d0d8` is a square in `ℚ_2(i)`:
**`δ08 ≡ ±1 (mod 8)`**, in particular odd.

(iv) *Odd `q | (m² − n²)(m² + n²)`: `δ08` is a unit and `±` a square at `q`.* Unit by (i). If `q ≡ 3 (4)` every unit is
`±□`. If `q ≡ 1 (4)`: for `q | m − n` the components are `γ0 ≡ n(v ± ιu)`, `γ8 ≡ n(v ∓ ιu)`; one of `v ± ιu` is a unit and
gives `d0 ≡ d8`, and `mn ≡ n²`. For `q | m + n`: `γ0 ≡ −n(v ∓ ιu)`, `γ8 ≡ n(v ± ιu)`; `d0d8 ≡ −1 ≡ □`, `mn ≡ −n² ≡ □`.
For `q | m² + n²`, `m ≡ ιn`: `γ0 ≡ ιn(u ± v)`, `γ8 ≡ n(v ± u)` (same sign in the same component); one of `u ± v` is a
unit: `d0d8 ≡ ι`, `mn ≡ ι·n²`, `δ08 ≡ ι² = −1 ≡ □`.

(i) to (iv) are the definition of `Cand`: by (i), (ii) the odd part of `δ08` is the product of the primes
`≡ ±3 (8)` of odd exponent in `mn`, times some primes `≡ ±1 (8)` of `mn`; (iii) fixes the power of 2 and the class
modulo 8; (iv) is (2). A rational solution gives a tuple by Lemma S1. ∎

Depends on: nothing outside this file. *Tested:* the laws (ii), (iii) and "`δ08 ∈ Cand(m, n)`, `δLU ∈ Cand(partner)`" on
all 6,904 residual tuples of the 937 ratios of EXPLORATION_4 (`laws_check.txt`; (ii): 9,770 + 13,562 (tuple, prime)
cases); "`Cand = ∅` on a side ⇒ the residual set is empty" by a live run of the repository's residual code on every
covered ratio in the populations of C6.
Remark: Theorem E is local. It describes when the Selmer set of B2 is empty for a reason visible on the `{0, 8}` or
`{L, U}` pair; it does not need H2 beyond the definition of the 2-adic case.

## C3. Explicit corollaries and an infinite family

Let `m, n` have opposite parity and `4 | mn` (for odd `m, n` apply to the partner).

**Corollary E1.** If every odd prime of `mn` is `≡ ±3 (mod 8)` and some prime `q ≡ 5 (mod 8)` divides `m² − n²`: no
four-form solution. *Proof.* (1) leaves `δ = sqf(2mn)` only; modulo `q`, `2mn ≡ ±2n²`, a non-residue. ∎

**Corollary E2.** If every prime of `m² − n²` is `≡ ±3 (mod 8)` and some prime `q ≡ 5 (mod 8)` divides `m² + n²` (to any
power): no four-form solution. *Proof.* Partner `(M, N) = (m+n, m−n)`, both odd: `MN = m² − n²`, `M² + N² = 2C`; (1)
leaves `δ = sqf(m² − n²)`; modulo `q`, `m² − n² ≡ −2n²`, a non-residue. ∎
(Tier A needs an *odd* power of `q` in `C`, and concerns the five-form problem only.)

**Corollary E3 (an infinite family, by Dirichlet).** For every prime `p ≡ ±3 (mod 8)` with `p ≡ ±1 (mod 5)` (eight
classes modulo 40; a quarter of all primes) the ratio `p : 4` has no four-form solution: E1 with `q = 5 | p² − 16`.
Likewise `4p : 1` when `5 | 16p² − 1`, i.e. `p ≡ ±1 (mod 5)`. Tested live for the 111 ratios `p : 4` with `p ≤ 3000` (`family_verify.txt`: every residual set is
empty); for `4p : 1` only the criterion was evaluated (111 of 111, one-off), no live run.

## C4. Theorem G (with the pairing)

`S′ = S′(E_08)` and `Θ` are those of note4 §4 (the triple `(A, B, C)` halved when `m, n` are odd); the *radical* is
`R = {δ ∈ S′ : Θ(δ, β) = 1 for all β ∈ S′}`.

**Theorem G (given formula (3) of note4, i.e. Cassels' formula T1–T4 and, when `m, n` have opposite parity, H2).**
If `Cand(m, n) ∩ R = ∅`, the ratio has no four-form solution. The same with the partner in place of `(m, n)`.

*Proof.* A solution has `u, v` odd in the opposite-parity case, so `uv ≠ 0`. By Lemma C1, `(1, δ08, δ08)` is the image
of a point of `E_08(ℚ)`, so it lies in `Sel²` and pairs trivially with `Sel²`. By note4 §4, `(1, β, β) ∈ Sel²` for
`β ∈ S′`, `δ08 ∈ S′`, and the pairing of the two is `Θ(δ08, β)`. So `δ08 ∈ R`, and `δ08 ∈ Cand(m, n)` by Theorem E.
For odd `m, n` (and for the partner of an opposite-parity ratio): if `uv = 0` then `γ0, γ8` are rational, `δ08 = 1`,
which is in `R`; Theorem E still gives `1 ∈ Cand`, so `Cand ∩ R ≠ ∅`. ∎

Status of each step: Lemma C1 proved here; "image of a rational point pairs trivially" standard; `S′ ⊂ Sel²` and
formula (3): note4 (tier C, tested there on 194,504 pairs); Theorem E proved here.
This contains Theorem F of the earlier note (`R = {±1}` and a prime `≡ ±3 (8)` of odd exponent in `mn`: then
`1 ∉ Cand`), and answers "radical larger than `±1`": the exact condition is that no radical element has the shape (1).
*Tested:* on the 937 ratios, G holds on a side at 608; all 3,520 tuples at the ratios with G on `E_08` and all 1,358
at those with G on `E_LU` are flagged killed on that curve in EXPLORATION_4's tables; more finely, every tuple whose
`δ` is not in `R` is flagged killed (4,250 of 4,250 on `E_08`, 2,594 of 2,594 on `E_LU`). Live run of the pairing
engine at the 54 of them that pass tier A: 536 of 536 tuples killed on the named curve.

**Corollary G1.** `m, n` of opposite parity, `mn ≡ 4 (mod 8)`, every odd prime of `mn` is `≡ ±3 (mod 8)`, every prime of
`m² + n²` is `≡ 1 (mod 8)`: no four-form solution.
*Proof.* If a prime `≡ 5 (8)` divides `A = m² − n²`, use E1. Otherwise `Cand ⊂ {δ0}`, `δ0 = sqf(2mn) = 2μ`, `μ` the product
of the primes of odd exponent in `mn`. Both `2` and `δ0` are in `S′`: `2` is `±□` modulo primes `≡ ±1, 3 (8)`; `2mn ≡ ±2n²`
modulo primes of `A`; and modulo `q | C`, `mn ≡ ι·n²` with `ι` a square because `q ≡ 1 (8)`. Evaluate `Θ(δ0, 2)` by (3).
First product (primes `p | 2mn` with `C ≡ −A`, i.e. `p | m`, and `p = 2` iff `m` is even): for odd `p | m`,
`(δ0, 2)_p = −1` iff `v_p(m)` is odd. Second product (odd `v | AC` with `(δ0/v) = −1`, `v ≡ 3 (4)`; factor `(2/v)^{v_v(AC)}`):
only `v ≡ 3 (8)` matter; for `v | m + n`, `(δ0/v) = (−2/v) = 1`, no factor; for `v | m − n`, `(δ0/v) = (2/v) = −1`: the product is
`(−1)^{N}`, `N` the number of primes `≡ 3 (8)` of odd exponent in `m − n`, which is the Jacobi symbol `(2/(m−n))` because
`m − n` has only primes `≡ ±1, 3 (8)`.
`m` odd, `n ≡ 4 (8)`: first product `(2/m)`; `m − n ≡ m + 4`, so `(2/(m−n)) = −(2/m)`: `Θ(δ0, 2) = −1`.
`m ≡ 4 (8)`, `n` odd: first product `(2/(m/4))·(δ0, 2)_2 = (2/(m/4))·(2/μ) = (2/n)`; `(2/(m−n)) = (2/(n−4)) = −(2/n)`: `−1`.
So `δ0 ∉ R` and Theorem G applies. ∎
With tier A: for such `m, n` a five-form solution can exist only if `q² | m² + n²` for a prime `q ≡ 5 (mod 8)`.
*Tested:* `Θ(2, sqf(mn)) = −1` exactly when `mn ≡ 4 (mod 8)` on all 4,661 opposite-parity ratios with `4 | mn`, `m ≤ 700`,
whose `C` has only primes `≡ 1 (8)` and whose `A` has none `≡ 5 (8)` (2,352 with `mn ≡ 4`; `laws_check.txt` D). For
`8 | mn` the sign is `+1` and the statement is false (the exceptional ratio `15 : 8` satisfies the other hypotheses).
The G1 family with `n = 4`: `p ≡ ±3 (8)` prime and every prime of `p² + 16` is `≡ 1 (8)`, e.g. `p² + 16` prime (510 primes
`p < 10⁵`); that it is infinite would follow from the Bateman–Horn conjecture; **not proved.**

## C5. Counts (`family_counts.txt`; `m ≤ 5000` means all 7,598,934 coprime non-degenerate ratios, 3,799,489 with H2)

| population | E1 | E2 | G1 | E1∪E2∪G1 | Theorem E | Theorems E or G |
|---|---|---|---|---|---|---|
| all, `m ≤ 5000` | 522,451 | 392,344 | 131,491 | 892,274 | not computed | not computed |
| pass both tier-A tests, `m ≤ 5000` (3,566) | 239 | 22 | 134 | 295 | 1,851 | 3,082 |
| pass both tier-A tests, `m ≤ 2000` (548) | | | | | 283 | 487 |
| all with H2, `m ≤ 1000` (151,846) | | | | | 103,113 | 130,356 |
| exceptional ratios, `m ≤ 3000` (910) | 0 | 0 | 0 | 0 | 0 | 0 |

So in the range `m ≤ 5000` tier A leaves 3,566 ratios, and Theorems E, G leave 484 of those (this 484 is a
coincidence with the number of tier-A classes). The explicit corollaries are thin among tier-A passers (295); the
general criteria are not (86%). For the ratios `p : 4`, `p < 10⁵` prime `≡ ±3 (8)` (4,807): E3 covers 2,403, E1 3,797,
E1 or G1 3,798; only one of the 4,807 passes tier A (`p = 63059`), and it is covered.
**What E and G leave (`leftover.txt`).** Of the 484 tier-A passers with `m ≤ 5000` covered by neither, 459 have an
empty residual four-form set all the same (computed; so Theorem E does not capture every local reason: conditions
that couple the two pairs, or come from the primes of `m⁸ + 14m⁴n⁴ + n⁸`, are not in it), 25 keep a residual four-form
tuple (136 tuples) and 8 of these keep a five-form tuple (56 tuples): (1488, 487), (1975, 1001), (2632, 727),
(3095, 336), (3359, 1905), (3431, 2759), (3656, 1071), (4727, 2585). For `m ≤ 5000` these 8 are the ratios where
the five-form problem is decided neither by tier A, nor by a proof given here, nor by the local computation, and
needs the pairings on the other curves.

Densities are not proved: E1, E2, G1 have density 0 among all ratios (prime factors in prescribed classes) but are
infinite; the proportion for the general criteria (68% and 86% of the ratios with H2 at `m ≤ 1000`) is an observation.

## C6. Verification with the repository's residual-tuple code and pairing engine (`family_verify.txt`)

"E on a side ⇒ residual set empty", "G on a side ⇒ every residual tuple killed on that curve", and "every residual
tuple has its two `δ` in the candidate sets", checked live (about 4 minutes):

| population | ratios | with a residual tuple (tuples) | E on a side: residual set empty | G, not E | their tuples killed on the named curve |
|---|---|---|---|---|---|
| pass both tier-A tests, `m ≤ 5000` | 3,566 | 91 (434) | 1,851 of 1,851 | 1,231 | 298 of 298 |
| all non-degenerate with H2, `m ≤ 150` | 3,370 | 72 (234) | 2,164 of 2,164 | 631 | 194 of 194 |
| `p : 4`, `p ≡ ±3 (8)`, `p ≡ ±1 (5)`, `p ≤ 3000` (E3) | 111 | 0 | 111 of 111 | 0 | – |
| `p : 4`, G1 hypotheses, `p ≤ 3000` | 61 | 0 | 60 of 60 | 1 | – (no tuple) |
| the tier-A passers among the 937 with G on a side | 54 | 54 (536) | 0 | 54 | 536 of 536 |

No residual tuple is outside the candidate sets in any row. The rows overlap (the last row's ratios with `m ≤ 5000`
are in the first, and the first two share the tier-A passers with `m ≤ 150`), so the columns are not added up.
The test of Theorem E is strong: at every ratio it covers, the residual set is empty as predicted. Theorem G is
tested by the engine only where residual tuples exist (the tuple counts of the last column, and the 3,520 + 1,358
flags of EXPLORATION_4's tables in C4); at most G-covered ratios the residual set is already empty, so there G
proves nothing that the local computation does not already show.

## C7. What was tried beyond `E_08`/`E_LU`, and where it stops

- **Classes with first component not 1 (formula (2) in full).** In the tables, 330 tuples on `E_08` and 528 on `E_LU`
  have `δ ∈ R` and are killed all the same, by a class `b` with `b_r ≠ 1`. Formula (2) evaluates such a pairing in
  closed form, but one needs to know which `b` with `b_r ≠ 1` are in `Sel²`, and that is a full 2-descent, not a
  symbol matrix. No theorem obtained.
- **Mixed and centre curves.** Lemmas 1 and 2 of note4 (local images) go through for any `y² = x(x − a)(x − b)`: they
  only use valuations of `a, b, b − a`. What does not go through is the evaluation of Cassels' formula: for `E_08`
  the three conics of `D_a`, `a = (1, δ, δ)`, are `u² − δu_m² = A²`, `u² − δu_*² = C²`, `δ(u_m² − u_*²) = B²`, with points
  independent of `δ` because `A², C², B²` are squares. On `E_c1` the roots differ by `2C(m−n)²`, `2C(m+n)²`, `8Cmn`: the
  conics `u² − βu_2² = 2C(m∓n)²` have a rational point only if `2C` is a norm from `ℚ(√β)`; on `E_c2` the same with `C`;
  on `E_mix` with `2(C² ∓ AB)`. So the closed formula needs, for each `β`, a solution of a norm equation, as in
  Theorem B of `explore5`. This is also where "`C` is not a square" enters. Not carried further; no Legendre-matrix
  description of the centre Selmer groups was derived or tested.
- **Theorem F's inputs, status.** Lemma 3 and Theorem A of the earlier note: proved there, used here only through
  (ii), re-proved above. The class map on `E_08`: proved here (Lemma C1). `S′ ⊂ Sel²` and formula (3): note4, tier C
  (depends on Cassels 1998 and Fisher–Schaefer–Stoll 2010, which nobody in the project has read in the journal
  version). The class map on `E_LU`: no longer needed (partner symmetry).

## C8. Not done

- No proof that infinitely many ratios covered by E or G pass tier A (it needs prime values of polynomials).
- Theorems E, G for all ratios with `m ≤ 5000` were not counted (only the explicit corollaries, and the general
  criteria for `m ≤ 1000` and for tier-A passers).
- The 484 tier-A passers with `m ≤ 5000` left uncovered were not examined one by one.
- The strong form was not tested on new ratios; B5 is a heuristic.
- Stoll's paper was read through a summarising tool, not line by line; the theorem numbers are as that tool
  reported them from arXiv v3 and should be checked against the journal version.
- No independent implementation of `Cand`, `S′`, `Θ` (note2's `Sprime`, `Theta` are used as they are); no Lean.
