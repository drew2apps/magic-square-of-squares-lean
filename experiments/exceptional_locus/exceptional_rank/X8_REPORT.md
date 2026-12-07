> Integrator's note (I16a, run 16): this is X8's report, copied from the conductor's folder with review z45's replacement texts applied (Theorem B's prior art, Najman, the Hypothesis-H line, Theorem P's further checks, Theorem U′'s wording, the final paragraph). Paths `<workspace>/x8/` are this folder; the scripts' `sys.path` lines were changed to paths relative to the file. Written by an AI model, not read by a person.

Written with Claude (an AI model) for this project (agent X8).

# X8 report — exceptional locus, uniform subfamily

Started: Sun Nov 29 01:55:37 UTC 2026


## Bottom line (02:58, updated 03:03)

- **(B) is a law (Theorem B, tier C; review z45: holds, own 2-descent agrees on 2,370 curves). Its content is published for exactly this family: Z. Wang (arXiv:1703.05909, 2017) and Z. Wang–S. Zhang (arXiv:2303.05058, 2023), Lemma 3.5 at n = 1, write Sel₂′ of y² = x(x − a²)(x + b²), 2(a² + b²) a square (our E(b, a)), as the kernel of a Legendre-symbol matrix. The form below (only the primes ≡ 1 (mod 8) of a; a constant 2-adic block) is a specialisation; no novelty is claimed.** For every square-type pair `(r, s)`, the 2-Selmer group of the main
  second-descent curve `E: y² = x(x + a²)(x − b²)` (`a = m + n`, `b = |m − n|`, `k = r² + s²`) and of its twist has dimension
  `2 + dim ker M`, with `M` an alternating Rédei matrix of Legendre symbols between the primes ≡ 1 (8) of `a`, the primes of `b` and
  the primes of `k` (Theorem B, R1; tier C; four programs agree on all 3,312 curves with r ≤ 90, and PARI agrees on 400 random curves with r ≤ 2000). The 2-adic block is constant (an explicit point
  `x = −4`). In the prime case (`a, b, k` prime) this becomes congruences: rank `E = 0` if `s` is odd and `(2/k)(2/(r+s)) = −1`
  (R2), and (still s odd), one level further, by an explicit Cassels–Tate computation, unless `(4 | r, r+s ≡ ±1 mod 16)` or `(r ≡ 2 mod 4,
  r+s ≡ 3, 5 mod 16)` (Theorem P, R8; tier C with the pairing formula quoted; exact repository pairing code agrees on 572 curves).
- **Step C is uniform** for all `(r, s)` (R3): rank 0 of either summand forces `t ∈ {0, ±1, ∞}`.
- **(A) holds by a law only through Theorem E** (`Cand(m, n) = {sqf(2mn)}`, R4), or Theorem G (`Cand ∩ R`, R5). It is the bottleneck: 7 always divides
  `mn(m² − n²)`, so with `a, b, k` prime the prime 7 must be "detected" (by `b ≡ 1 (8)` with `7 | s(r+s)`, or `a ≡ 1 (8)` with
  `7 | r(r+s)`); twists by the other Theorem-E classes never have a rank-0 summand on the data (R9).
- **Theorem U** (R5): on the explicit family F = {(A) and (B)} no magic square of nine distinct squares has ratio `m : n` or its
  twice-square partner. **Theorem U′** (R5, conditional on the repository's Theorem G): the same with `Cand ∩ R` in place of `Cand`;
  it covers 1,695 of 5,356 ratios to 30000 and **gives (195,28) and (223,167) a further route with no class-step computation**. F contains 157 of the 534 square-type ratios with `m ≤ 3000` and 1,162 of 5,356 with `m ≤ 30000`; none of
  the 9 open census ratios under Theorem U (R10: each fails (A) or (B)). **Infinitude of F is not proved**; it holds under Schinzel's Hypothesis H for
  an explicit one-parameter line (R6), for which no member was found by computation. Nothing changes the census.

## Log
- 01:56 read briefs; reading SECOND_DESCENT_CHAIN.md, SECOND_DESCENT.md, LAST_PAIR.md.
- ~02:00 data script `x8/sel_data.py` (full 2-descent of indep_rank.py on E_b: y²=x(x+a²)(x−b²) and its −1 twist, a=m+n, b=|m−n|, k=r²+s²); 535 square-type ratios m≤3000 in 3 s (`sel_m3000.jsonl`).
- Observations (by hand, to be checked): E_b^(−1)(r,s) = E_b(r,−s) (twist = swap a↔b). Torsion image in Q*/□ is {(1,1),(−1,1),(−1,2),(1,2)} for every (r,s). Odd bad primes are all multiplicative; local images: p|b: {(x,1,x)}; p|k: {(1,x,x)}; p|a, p≡1(8): {(x,x,1)}; p|a, p≡7(8): unramified. So Sel₂ is cut out by Legendre symbols between the primes of a, b, k plus a 2-adic block (a Monsky-type matrix).
- (A) via Theorem E: if no prime ≡ ±1 (mod 8) divides mn = 2rs(r²−s²), then P₁ = ∅ and Cand(m,n) = {sqf(2mn)}, so the class of Q_b at any solution is a square (d = 1). To be written carefully.
- ~02:08 **W_2 found** (explicit point): for all odd a, b the 2-adic image of E(a,b) is ⟨(−1,1),(1,2),(1,5)⟩ (coords (x, x+a²)); x = −4 is a 2-adic point with image (−1, a²−4) ≡ (−1,5), order 8 = #E(Q₂)/2E(Q₂). Checked by sampling on 16 classes mod 8 and 3000 random (a,b).
- `explicit_selmer.py`: Sel₂ from these local images (Legendre symbols + W_2) equals the sampled full 2-descent on all 534 curves E and 534 twists (m ≤ 3000): 0 mismatches.
- Simplification (by hand): Sel₂(E)/E[2] ≅ ker M, M the alternating F₂ matrix of Legendre symbols between the primes ≡1 (8) of a, the primes of b, the primes of k (zero diagonal blocks). Parity: dim ≡ size of M (mod 2). Prime case: if a, b, k are prime and a ≡ 7 (8) (⇔ s odd), rank E = 0 iff... Sel trivial iff (b/k) = −1; (b/k) = (2/k)^{1+v₂(s)}(2/(r+s)) by Jacobi reciprocity.
- Step C (torsion equation) looks uniform: g(x) = a²b²/x, equations give x = ±ab (t = 0, ∞) and x = ±iab (t = ∓1) only. To verify in sympy.
- ~02:15 `redei.py`: Rédei-matrix dimension = local-image linear algebra = sampled full 2-descent (indep_rank) = PARI ellrank R+s on all 662 curves (E and E^(−1)) with r ≤ 40: 0 mismatches (r ≤ 90 running).
- `step_c.py` (sympy, symbolic in r, s): Frey map identity; σ acts as x ↦ a²b²/x; for T = O the equation gives t ∈ {0, ∞}; T = (0,0) gives a nonzero constant (no root); T = (−a²,0), (b²,0) give t = ±1; special points give t ∈ {±i, non-real}. So step C is uniform.
- `family.py` (m ≤ 3000, 534 square-type ratios): Theorem-E singleton (A) holds for 352, A0 (no prime ±1 mod 8 in mn) for 84; Rédei rank 0 for E 145, for E^(−1) 131, either 238; (A)∧(B) 157; A0∧B 37. Prime-case laws B1/B2 are exact (iff) on the 64 prime cases.
- Obstruction found (by hand, elementary): 7 | mn(m²−n²) for every Pythagorean pair (squares mod 7). So A0 forces 7 | ab, and "a, b, k prime" with A0 is impossible beyond a or b = 7.
- 02:22 (clock checked; earlier times approximate). Outputs saved: `x8/redei_full_r90.txt` (3,312 curves r ≤ 90: Rédei = local-image algebra = sampled descent = PARI ellrank R+s, 0 mismatches), `family_m3000.txt`, `family_m30000.txt` (5,356 ratios: (A)∧(B) for 1,162), `prime_law_family_m30000.txt` (11 members of the prime-law families PF_E/PF_T, all satisfy (A) and (B)), `step_c.txt`. Cross-check with the repository: Rédei bounds consistent with the recorded PARI bounds of curve 1356 at all 74 square-type ratios of `second_123.jsonl`; all 118 F-ratios present in the repository's lists are recorded closed. None of the 9 open census ratios is in F.
- 2-isogeny descents (`isog_data.py`, all three kernels, E and E^(−1), 534 ratios): never better than the Rédei bound; so (B) by 2-isogeny descent on E = (B) by the Rédei matrix. Next: isogenous curves E/⟨T_i⟩ (PARI's isogeny-class minimum closes 50 of the 74 vs Rédei's 35) and twists for |Cand| > 1.
- ~02:26 isogeny class (`isog_class.py`, PARI R+s on E and its three 2-isogenous curves, both sides, 534 ratios): pure 2-Selmer rank 0 somewhere in the class for 246 (vs 238 on E, E^(−1) themselves); PARI's bound after its Cassels pairing reaches 0 for 326. So the next level is the pairing, not other isogenies.
- ~02:27 prime case, s odd, (b/k) = +1 (Sel/E[2] = ⟨(b,1),(1,k)⟩, dim 2): 66 curves (`sha_data.py`). For k ≡ 1 (mod 8): PARI's pairing gives bound 0 exactly when the quartic symbol (b/k)₄ = −1 (16/16), bound 2 when (b/k)₄ = +1 (21/21). For k ≡ 5 (mod 8): mixed; collecting more data. (Pattern, not a theorem; the pairing is PARI's, single program.)
- ~02:29 **Pairing pattern (conjectural law), prime case, s odd, (b/k) = +1** (291 curves r < 420, `sha_data_420.jsonl`): PARI's pairing bound is 0 exactly when r + s ≡ 7, 9, 11, 13 (mod 16), i.e. ⌊(r+s+1)/8⌋ odd, and 2 otherwise (no exception). (k ≡ 1 mod 8: equivalent to (b/k)₄ = −1.) Running the repository's exact Cassels–Tate code (`rank_second.py`, as in rank0_ct.py) on all 291 as a second program (`ct_check.py`, ~1 s/curve).

## Results (as of 02:32; status words per LEDGER tiers; nothing here changes the census)

Notation throughout: `r > s > 0` coprime of opposite parity, `(m, n) = (r² − s², 2rs)` (the census writes the larger
first; nothing below depends on the order), `a = m + n = r² + 2rs − s²`, `b0 = r² − 2rs − s²`, `b = |b0| = |m − n|`,
`k = r² + s²`. Then `a, b, k` are odd and pairwise coprime, `a² + b² = 2k²`, every prime of `a` or `b` is `≡ ±1 (mod 8)`
(`a = (r+s)² − 2s²`, `b0 = (r−s)² − 2s²` are values of `X² − 2Y²` with `gcd(X, Y) = 1`), every prime of `k` is `≡ 1 (mod 4)`.
`E = E(a, b): y² = x(x + a²)(x − b²)` is the Jacobian of `Y² = Q_b(s)`, `Q_b = L1·L3·L5·L6` (the main curve of the
second descent, class `d = 1` for the square type), and `E^(−1) ≅ E(b, a)` (substitute `x → −x`), so `E^(−1)(r, s) = E(r, −s)`.

### R1. Theorem B (2-Selmer group of the summands as a Rédei matrix) — tier C (written proof here, read by no person) + tier D checks

**Statement.** Let `P_a⁺` = primes `≡ 1 (mod 8)` dividing `a`, `P_b` = primes of `b`, `P_k` = primes of `k`, and `M(a, b, k)`
the symmetric `F₂`-matrix indexed by `P_a⁺ ⊔ P_b ⊔ P_k` with entry `[q/p]` (`= 1` iff the Legendre symbol `(q/p) = −1`)
when `p, q` lie in different blocks and `0` inside a block. Then `dim_F₂ Sel₂(E/ℚ) = 2 + dim ker M(a, b, k)`;
explicitly `Sel₂(E)/κ(E[2])` is the set of `(A, B₁, K₂)`, `A | ∏P_a⁺`, `B₁ | b`, `K₂ | k` squarefree, with
`(A·K₂ / p) = 1` for all `p | b`, `(A·B₁ / p) = 1` for all `p | k`, `(B₁·K₂ / p) = 1` for all `p ∈ P_a⁺`
(the class is `(x, x + a²) ≡ (±A·B₁, 2^f·A·K₂)`). In particular **if `M(a, b, k)` is invertible then rank `E(ℚ) = 0`**
(and `Ш(E)[2] = 0`); for `E^(−1)` use `M(b, a, k)`. `M` is alternating (symmetric, zero diagonal), so `dim ker M ≡ |P_a⁺| + |P_b| + |P_k| (mod 2)`.

**Proof.** Kummer map `κ(P) = (x − e₁, x − e₂)`, `e = (0, −a², b²)`, into `(ℚ*/ℚ*²)²` (Silverman AEC X.1.4 [quoted, standard]);
`|E(ℚ_p)/2E(ℚ_p)| = 4` (p odd), `8` (p = 2), `2` (ℝ, three real roots) [quoted, standard]. Local images `W_v`:
- *`p ∤ 2abk`*: good reduction, `W_p` = unramified classes [standard].
- *`p` odd, bad*: exactly two roots `e_i ≡ e_j (mod p)` (pairwise coprimality), `v_p(e_i − e_j) = 2v ≥ 2`. If the value
  `e_i − e_l` at the third root is a square mod `p` ("split"), the points `x = e_i + p·w` (`w` a unit) are local points
  (`f(x) = p²w²(1 + O(p))·(e_i − e_l)`, Hensel) with images `(c_i, c_j, c_l) = (pw, pw, 1)`; two choices of `w` give
  a subgroup `{c_i = c_j, c_l = 1}` of order 4, so it is `W_p`. If `e_i − e_l` is a non-square unit, every local point
  has unit classes (case analysis on `v_p(x − e_i)` versus `2v`: below `2v` the point needs `e_i − e_l` square; above
  `2v` or at `2v` all classes are units since `2v` is even), so `W_p` = unramified. Applied: `p | b`: node `e₁ = e₃`, third value `e₁ − e₂ = a²` (split) → `c₂ = 1`;
  `p | k`: node `e₂ = e₃`, value `e₂ − e₁ = −a²`, a square as `p ≡ 1 (4)` → `c₁ = 1`; `p | a`: node `e₁ = e₂`, value
  `e₁ − e₃ = −b²`: split iff `p ≡ 1 (8)` → `c₃ = 1`, i.e. `c₁ = c₂`; for `p ≡ 7 (8)` unramified.
- *`p = 2`*: `W₂ = ⟨(−1, 1), (1, 2), (1, 5)⟩`, for all odd `a, b`: `κ(T₁) = (−a²b², a²) ≡ (−1, 1)`, `κ(T₃) = (b², 2k²) ≡ (1, 2)`,
  and `x = −4` is a 2-adic point (`f(−4) = 4(a² − 4)(b² + 4)`, `(a² − 4)(b² + 4) ≡ 5·5 ≡ 1 mod 8`) with image `(−1, a² − 4) ≡ (−1, 5)`;
  three independent classes, order 8 = `|W₂|`.
- *`ℝ`*: `W_∞ = ⟨(−1, 1)⟩` (`κ(T₁)`), i.e. `d₂ > 0`.
Writing `d₁ = ε·A₁·B₁` (no prime of `k`, none `≡ 7 (8)` of `a`; `2 ∤ d₁` from `W₂`) and `d₂ = 2^f·A₂·K₂` (`d₂ > 0`; no prime of `b`,
none `≡ 7 (8)` of `a`), the condition at `p ∈ P_a⁺` forces `A₁ = A₂ = A`; the remaining 2-adic conditions (`d₁ ≡ ±1 (8)`,
odd part of `d₂ ≡ 1 (4)`) hold automatically because all primes involved are `≡ ±1 (8)` or `≡ 1 (4)`; the residue
conditions reduce to the three displayed ones using `(2/p) = 1` for `p | ab` and `(−1/p) = 1` for `p | k` and `p ∈ P_a⁺`.
The four classes with `A = B₁ = K₂ = 1` are `κ(E[2])`. Symmetry of `M` is quadratic reciprocity (no pair of primes `≡ 3 (4)`
meets in `M`). ∎ (For the rank bound only the inclusions `W_v ⊆` (stated set) are used; these have elementary proofs over `ℤ`
for global points — see R7.)

**Checks [tier D, four programs agree].** `redei.py 90 1`: for all 3,312 curves (`E` and `E^(−1)`, every `(r, s)` with
`r ≤ 90`) the Rédei dimension equals the local-image linear algebra of `explicit_selmer.py`, the sampled full 2-descent of the
repository's `indep_rank.full_two_descent` (all local images generated by local points) and PARI's `ellrank` `R + s`;
0 mismatches (`redei_full_r90.txt`). `W₂` sampled on all 16 classes of `(a, b) mod 8` and 3,000 random pairs: always the
same group. Against the repository: at the 74 square-type ratios of `second_123.jsonl` the Rédei bounds are never below the
recorded PARI bounds of curve `1356`, and every Rédei 0 is a recorded 0.

### R2. Prime-case laws (Corollaries B1, B2) — tier C (proof by Jacobi reciprocity) + tier D

If `a, b, k` are prime (`b > 1`): `a ≡ 7 (8) ⇔ s` odd; `M` has size 2 or 3, and
- **B1.** `s` odd ⇒ (`Sel₂(E) = E[2]` ⇔ `(b/k) = −1`), and `(b/k) = (2/k)·(2/(r+s))`, `(2/k) = 1 ⇔ 4 | r`.
  If `s` is even, `|M| = 3` is odd, so `Sel₂(E) ≠ E[2]` always.
- **B2.** `b ≡ 7 (8)` (⇔ `s` odd and `b0 > 0`, or `s` even and `b0 < 0`) ⇒ (`Sel₂(E^(−1)) = E[2]` ⇔ `(a/k) = −1`),
  `(a/k) = (2/k)^{1+v₂(s)}·(2/|r − s|)`.
*Proof of the symbol formulas.* `b0 ≡ −2s(r + s) (mod k)`, `(−1/k) = 1`; `(s/k) = (2/k)^{v₂(s)}` because `(s₀/k) = (k/s₀) = (r²/s₀) = 1`
for the odd part `s₀`; `((r+s)/k) = (k/(r+s)) = (2s²/(r+s)) = (2/(r+s))` (Jacobi reciprocity, `k ≡ 1 (4)`); likewise
`a ≡ 2s(r − s)`. ∎ `family.py` asserts both "iff"s on all 296 prime cases with `m ≤ 30000`: no failure.

### R3. Step C is uniform — tier C/D

For every `(r, s)`: if rank `E(ℚ) = 0` or rank `E^(−1)(ℚ) = 0`, every rational `t₀` giving a `K`-point of `Y² = Q_b(−i t)`
(`K = ℚ(i)`) has `t₀ ∈ {0, ±1, ∞}`. *Proof.* `E(ℚ)_tors = E[2]` and `E^(−1)(ℚ)_tors = E^(−1)[2]`: no point of order 4
(halving criterion: `(e_i, 0) ∈ 2E(ℚ)` iff `e_i − e_j`, `e_i − e_l` are squares; the pairs are `(a², −b²)`, `(−a², −2k²)`,
`(b², 2k²)`), and no point of order 3, because `T₁ ∈ 2E(K)` (`a²`, `−b²` are squares in `K`) gives `ℤ/2 × ℤ/4 ⊆ E(K)` and
`ℤ/2 × ℤ/12` is not a torsion group over `ℚ(i)` [quoted: F. Najman, *Torsion of elliptic curves over quadratic cyclotomic fields*, arXiv:1005.0558v1, Theorem 1(i): for E with rational coefficients, E(ℚ(i))_tors is one of Mazur's groups or ℤ/4 × ℤ/4; read in the arXiv PDF by review z45; journal reference not checked. If 5 ∤ k or 13 ∤ k (always when k is prime), Najman is not needed: p ∈ {5, 13} does not divide ab, #E(F_p) ∈ {8, 16} for every (r, s) mod p with p ∤ k (z45 `tors_reduction.py`), and prime-to-p torsion injects into E(F_p) [Silverman VII.3.1, quoted]]; Mazur [quoted] leaves only `ℤ/2 × ℤ/2`. So `σP = ∓P + T`, `T ∈ E[2]` (for the
twist: `P − σP` lies in the `−1`-part of `E(K)`, whose torsion is the image of `E^(−1)(ℚ)_tors = E[2]`), and since `T = −T`
both cases give `g(x(P)) = x(P + T)` with `g(x) = a²b²/x` (the action of `s ↦ −s`). `step_c.py` (sympy, symbolic in `r, s`):
the Frey map identity; `g`; for `T = O`: `x = ±ab` → `t ∈ {0, ∞}`; `T = (0, 0)`: the equation is the nonzero constant
`2a²b²` (no root); `T = (−a², 0)`, `(b², 0)`: `x² + a²b² = 0` (the coefficient `2k² − a² − b²` vanishes) → `x = ±iab` → `t = ∓1`;
the special points `x ∈ {∞, 0, −a², b²}` give `t ∈ {i, −i}` or `t ∈ iℚ*`. ∎ `t = 0, ∞` are not solutions (`2S(u² + v²) = 2k²` is
not a square); `t = ±1` are the degenerate solutions (repeated entries). (`step_c.txt`.)

### R4. The class step (A) by a law — tier C (Theorem E of the repository, z29: holds) + one line here

By Theorem E (integer form, `THEOREM_E_LEAN_READY.md`), a solution has `mn·X0·X8 = δ·□` with `δ ∈ Cand(m, n)`; with the
identities `2X0·α0 = (X0 + inu)²`, `2X8·ᾱ8 = (X8 − imu)²` (ibid.), `v⁴Q_b(s₀) = α0·ᾱ8·N(γ4)` [Lean, `quartic_b`] and
`N(γ4) ≡ 2S` (step 1), the class of `Q_b(s₀)` in `K*/K*²` is `2S·mn·δ ≡ 2mn·δ` [by hand, one line]. At the degenerate
solution it is 1 [Lean, `quartic_b_degenerate`], so `sqf(2mn) ∈ Cand`; **if `Cand(m, n) = {sqf(2mn)}` the class at every
solution is 1**, i.e. the solution is a `K`-point of `Y² = Q_b(s)`. Laws:
- **A0**: if no prime `≡ ±1 (mod 8)` divides `mn = 2rs(r − s)(r + s)`, then `P₁ = ∅` and `Cand ⊆ {base} = {sqf(2mn)}`.
- **Detection (a, b prime, k prime)**: for `p ≡ ±1 (8)`, `p | mn`, the symbols `(p/q)`, `q ∈ Q ⊆ {a, b, k}`, are:
  `(p/k) = 1` always; `(p/a) = (−1/p)` if `p | r(r + s)`, `1` if `p | s(r − s)`; `(p/b) = (−1/p)` if `p | r(r − s)` and `b0 > 0`,
  or `p | s(r + s)` and `b0 < 0`; else `1` (reduce `a`, `b0` mod `p`). `a ∈ Q ⇔ s` even; `b ∈ Q ⇔ b ≡ 1 (8)`.
- **Obstruction (elementary):** `7 | mn(m² − n²)` for every Pythagorean pair (squares mod 7 are `0, 1, 2, 4`; `m² + n²` a square
  forces `7 | mn` or `m² ≡ n²`). Since `7 ≡ 7 (mod 8)`, A0 forces `7 | ab`; with `a, b, k` prime (> 7) A0 never holds, and
  (A) needs 7 detected: by `b` (`b ≡ 1 (8)`, `7 | s(r + s)` when `b0 < 0`) or by `a` (`s` even, `7 | r(r + s)`).

## Log (continued)
- 02:36 resumed after an API error (conductor: same brief, hard stop extended to 07:00 UTC). State checked: all files in x8/ intact, ct_check running.
- 02:43 exact Cassels–Tate check (`ct_check.py`, the repository's `rank_second.py`): all 291 prime-case curves (s odd, (b/k)=+1) agree with PARI and with the law r+s ≡ 7,9,11,13 (mod 16) (`ct_check_420.txt`). Twist side running (`ct_check_T.py`; 203 done, all agree; 2 curves refused by the repository's sampler at the real place, caught and counted as refusals).
- **Pairing law derived by hand** (`pairing_formula.py`, `closed_form.py`, `law_identity.py`): for ξ=(b,1), η=(1,k), D_ξ is V² = bλ⁴ + 2(b²+2a²)λ² + b³ and the pairing formula of rank_second.py's header reduces to ∏_v (k, V − 2aλ)_v; local factors: (b/k)₄ at k, 1 at b, (k/a) at a iff (b/a) = −1, 1 at 2 and at good primes. Product = exact pairing on 291/291; closed forms of (b/a), (k/a), (b/k)₄ (quartic supplementary law at the primary associate of r+is) hold on 291/291; the closed form equals the congruence law on all 256 residue classes (r, s mod 32, sign of b0).
- 02:52 twist side: exact Cassels–Tate check 281 of 283 agree with PARI and with the law (2 refused by the repository's sampler: (182,75), (193,80), real place); hand formula = exact on 281/281 (`pairing_formula_T.py`); closed forms 281/281 (`closed_form_T.py`). `law_identity2.py`: on all 151,526 E-side and 151,250 twist-side (r, s, sign) cases with r ≤ 1100 (all 1,152 residue patterns the closed forms depend on) the closed forms equal the congruence laws. `prime_law_family2.py`: with the pairing law, 173 of 296 prime cases (m ≤ 30000) have a summand of rank 0 (each confirmed by PARI's bound 0), and 17 also satisfy (A).

## Results (continued, 02:52)

### R5. Theorem U (uniform closure on an explicit family) — tier C as a whole (every step is Lean, a written proof, or quoted; read by no person)

**Statement.** Let `r > s > 0` be coprime of opposite parity, `(m, n)` as above (either order), and suppose
- **(A)** `Cand(m, n) = {sqf(2mn)}` (Theorem E's set; a finite Legendre-symbol condition on the primes of `mn` and of
  `(m² − n²)(m² + n²)`; holds e.g. under A0), and
- **(B)** `M(a, b, k)` or `M(b, a, k)` is invertible over `F₂` (R1), or one of the prime-case pairing laws of R8 applies.

Then there is no 3×3 magic square of nine distinct integer squares (`h + f ≠ 0`, `b ≠ d`, the hypotheses of every census
statement) with ratio `m : n`, nor with the twice-square ratio `(m + n) : |m − n|` (its partner).

**Proof (chain, with what each step rests on).** (1) A square gives coprime `(u, v)` with `F0, F8, F4, L, U` squares [Lean:
`IsMSS.fullSquares`, `forms_of_fullSquares`]. (2) Theorem E [tier C; z29: holds] + R4 [one line by hand]: the class of
`Q_b(s₀)` is 1, so `(s₀, Y₀)`, `s₀ = −i t₀`, is a `K`-point of `Y² = Q_b(s)`. (3) Frey map to `E` [Lean `quartic_b_frey`;
`step_c.py`]. (4) rank `E(ℚ) = 0` or rank `E^(−1)(ℚ) = 0` [R1/R8, tier C]. (5) R3: `t₀ ∈ {0, ±1, ∞}` [tier C: sympy
identities + Najman quoted]. (6) `t₀ = 0, ∞` fail `F4`; `t₀ = ±1` give repeated entries [by hand, as in step 11 of the chain].
(7) Partner: a solution `t ≠ 1` of `(m+n) : (m−n)` gives one of `m : n` [Lean `partner_forms`]; `t = ±1` is not a solution of
the twice-square ratio (`2S·N(γ4) = 8k²` is not a square) [by hand]. ∎

Not used: the local step 3 of `SECOND_DESCENT_CHAIN.md` (the five implementations of the class step), any rank program,
any torsion computation per ratio. **Used and not in Lean:** Theorem E, R1's local images, R3's torsion argument (Najman,
Mazur quoted), R8's pairing formula (quoted).

**Coverage** (`family.py`, `prime_law_family2.py`; tier D): of the 534 square-type ratios with `m ≤ 3000`, (A) holds for 352,
(B) by R1 for 238, both for 157; of 5,356 with `m ≤ 30000`, (A) 3,051, (B) 2,030, both 1,162 (21.7 %). With PARI's pairing
bound in place of R1 the "both" count at `m ≤ 3000` would be 216 (this is not a law; R8 makes it a law only in the prime case).
None of the 9 open census ratios is covered by Theorem U; (195,28) and (223,167) are covered by Theorem U′ below (R10). Consistency: all 118 covered ratios that appear in the repository's lists
(those passing tier A, `m ≤ 3000`) are recorded there as closed.


**Theorem U′ (03:02; tier C, conditional as Theorem G is).** The same conclusion with (A) replaced by
**(A′)** `Cand(m, n) ∩ R = {sqf(2mn)}`, `R` the radical of `Θ` on `S′(E_08)` (Theorem G of the repository,
`PAIRING_CONJECTURE.md` C4: a solution has `δ08 ∈ Cand ∩ R`; tier C, conditional on formula (3) of note4 = Cassels' formula
T1–T4; reviewed by z23: the logic holds). Proof: as Theorem U, with Theorem G's conclusion `δ08 ∈ Cand ∩ R` in step (2).
`family_G.py` (using the repository's `famlib.crit_side` unchanged; it also checks that `sqf(2mn)` always lies in `Cand ∩ R` and that
`famlib.candidates` = `theorem_e.cand`): (A′) holds for 466 of 534 (m ≤ 3000) and 4,412 of 5,356 (m ≤ 30000); (A′)∧(B) for
212 and 1,695 (31.6 %), against 157 and 1,162 with (A) (`family_G_m3000.txt`, `family_G_m30000.txt`).
**(195,28) and its partner (223,167) are covered by Theorem U′**: `Cand = {390, 2730}`, `Θ(390, −10) = Θ(390, −26) = −1`, so
`Cand ∩ R = {2730} = {sqf(2mn)}`; and `Sel₂(E) = E[2]` by the 2×2 Rédei matrix (`(167/197) = −1`; B1). This is a further route for
these two (the census is not changed; they are already closed in the chain's tier and by Demjanenko–Manin, run 13) that uses no local class step (step 3); in its place, Theorem G's Θ at two pairs (Θ(390, −10) = Θ(390, −26) = −1; repository `famlib`/`note2`, re-run by z45), conditional on formula (3) of note4, and no rank program: Theorems E and G, R1, R3, Lean. Its weakest links: formula (3) behind Theorem G,
and that nobody has read any of it. (440,279) also satisfies (A′) (`Cand ∩ R = {1705}`), but there no 2-descent gives rank 0
(its `E^(−1)` has rank 0 by `L(E, 1)` in the repository, which is outside this report's laws).

### R6. Explicit subfamilies and infinitude — what is and is not shown

- **F** = {(r, s): (A) and (B)} is explicitly described by Legendre-symbol conditions on the primes of `rs(r² − s²)`, `a`, `b`, `k`.
  Its infinitude is **not proved**. The density among square-type ratios falls slowly (29 % at `m ≤ 3000`, 22 % at `m ≤ 30000`).
- **Heuristic: why no unconditional infinite family here.** When `a, b, k` are composite, the entries of `M` are symbols between
  individual prime factors (e.g. `(q/p)`, `q | k`, `p | b`); reciprocity determines only their products (Jacobi symbols) by
  congruences in `(r, s)`, not the individual entries, so no congruence condition alone forces `M` invertible (except for `|M| ≤ 2`
  blocks of single primes). A law in congruences therefore needs `a, b, k` (essentially) prime, and simultaneous primality of
  three binary quadratic forms is out of reach unconditionally.
- **Prime-law families (congruences + primality; tier C for the implication, tier D for the counts).**
  `PF_E`: `a, b, k` prime, `s` odd, `b0 < 0` (so `b ≡ 1 (8)`), `(2/k)(2/(r+s)) = −1`, the odd primes of `rs(r² − s²)` other than 7 all
  `≡ ±3 (8)`, `7 | s(r + s)`. `PF_T`: `a, b, k` prime, `s` even, `b0 < 0` (`b ≡ 7 (8)`), `(2/k)^{1+v₂(s)}(2/(r − s)) = −1`, same condition on
  `rs(r² − s²)`, `7 | r(r + s)`. Then (A) holds by the detection law of R4 and (B) by R2, so Theorem U applies.
  11 members with `m ≤ 30000` (`prime_law_family_m30000.txt`; e.g. (168,95), (208,105), (2960,231), (29088,10535)), all checked
  against `cand` and the Rédei matrix. With R8's pairing law 17 (`prime_law_family2.py`).
- **A one-parameter subfamily of PF_E** (`hyp_h_family.py`): `r = 20(24w + 5)`, `s = 21(16w + 3)`; the seven polynomials
  `24w+5, 16w+3, r−s, r+s, a, b, k` are irreducible with positive leading coefficients and their product has no fixed prime
  divisor (checked for all primes ≤ 10; total degree 10). **Under Schinzel's Hypothesis H** infinitely many `w` make all seven prime,
  and each such `w` is in PF_E (the congruence conditions hold identically: `r ≡ 4 (8)`, `s ≡ ±1 (8)`, `r ± s ≡ ±3 (8)`, `7 | s`, the
  other odd primes of `rs(r²−s²)` are 3, 5 and the four linear values). So: *conditional on Hypothesis H*, Theorem U holds on an
  infinite, explicitly described family. The line is not empty: for w ≤ 2·10⁷ exactly nine w make all seven values prime (PARI isprime): 228766, 4014598, 8336594, 9238051, 9765701, 15067403, 16635304, 17278771, 18905104 (review z45, `hyp_h.py`, 2 s). At each, Cand = {sqf(2mn)} and M(a, b, k) is invertible, computed directly. Infinitude still needs Hypothesis H.

### R7. Lean-friendliness

Everything in R1–R4, R8 is stated with Legendre/Jacobi symbols, valuations and quadratic reciprocity (Mathlib:
`legendreSym`, `jacobiSym`, `ZMod.exists_sq_eq_two_iff`, `ZMod.exists_sq_eq_neg_one_iff`, `jacobiSym.quadratic_reciprocity*`;
names from memory). For the **rank bound** only the inclusions (image of a rational point) ⊆ (stated local set) are needed, and
these have elementary proofs over `ℤ` for global points, in the style of `THEOREM_E_LEAN_READY.md`: write `x = d₁z₁²`,
`x + a² = d₂z₂²`, `x − b² = d₃z₃²` with squarefree `d_i`, `d₁d₂d₃ = □`; then (i) `v₂(x)` is even (else `v₂(f(x))` is odd), so
`2 ∤ d₁`; (ii) `x ≥ −a²` on real points, so `d₂ > 0`; (iii) at `p | k`: `p ∤ d₁` and `(d₁/p) = 1` (three cases: `p ∤ x(x + a²)`, where
`(x + a²)(x − b²) ≡ (x + a²)² (mod p)`; `p | x + a²`, where `d₁ ≡ −a²·□`; `p | x`, where `x ≡ −□`); the same shape at `p | b` (for
`d₂`) and at `p | a`, `p ≡ 1 (8)` (for `d₁d₂`); at `p | a`, `p ≡ 7 (8)`, every valuation is even. In the prime case B1 this gives
`κ(P) ∈ κ(E[2])`, hence `E(ℚ) = E[2] + 2E(ℚ)` and rank 0 with the repository's `lean_rank` framework (`[E : 2E] = 2^{rank+2}`
for full 2-torsion). These inclusions were tested on genuine rational points (`global_points_check.py`): 4,208 points (sums of PARI's generators and torsion) on 128 curves with r ≤ 30 all satisfy every condition; as a negative control 851 of 879 random rationals `x` violate one (`global_points_check_r30.txt`). R3 needs, in Lean, `sigma_equation` (exists) and the torsion statement; the Najman input could be
replaced per ratio by reduction at one prime (as the repository does for its six Lean closures), but not uniformly.
The pairing law (R8) is not Lean-friendly (Brauer–Manin / Cassels–Tate).

### R8. Theorem P: the Cassels–Tate pairing in the prime case is a congruence law — tier C (hand derivation; the pairing formula quoted) + tier D (two programs)

**Statement.** Let `a, b, k` be prime.
- (E side) If `s` is odd and `(b/k) = +1`, then `Sel₂(E)/E[2] = ⟨ξ, η⟩`, `ξ = (b, 1)`, `η = (1, k)`, and the Cassels–Tate pairing
  `⟨ξ, η⟩ = (b/k)₄ · (k/a)^{[(b/a) = −1]}`, which equals `−1` **iff `r + s ≡ 7, 9, 11, 13 (mod 16)`**. Hence:
  **rank `E(ℚ) = 0` for all such `(r, s)` with `s` odd, except when (`4 | r` and `r + s ≡ ±1 (mod 16)`) or (`r ≡ 2 (mod 4)` and
  `r + s ≡ 3, 5 (mod 16)`)**; in the non-exceptional classes with `(b/k) = +1`, `Ш(E)[2] ≅ (ℤ/2)²`.
- (twist) If `b ≡ 7 (mod 8)` and `(a/k) = +1`: the pairing on `Sel₂(E^(−1))/E[2]` is `(a/k)₄·(k/b)^{[(a/b) = −1]}`, `= −1` iff
  `X ≡ 7, 9, 11, 13 (mod 16)` with `X = r − s` (`s` odd) or `X = r + s` (`s` even); so rank `E^(−1)(ℚ) = 0` unless `(a/k) = +1` and
  `X ≡ 1, 3, 5, 15 (mod 16)`.

**Derivation.** The formula of `rank_second.py`'s header (Cassels 1998; Skorobogatov §6.2 [quoted]): on the covering
`D_ξ: x = b u², x + a² = v², x − b² = b w²`, `⟨η, ξ⟩ = ∏_v (k, l_v/l_w (P_v))_v` with `l_v`, `l_w` tangent lines of the conics
`u² − w² = b` (point `((b+1)/2, (b−1)/2)`) and `v² − b u² = a²` (point `(a, 0)`); which Kummer coordinate pairs with which
quotient follows the convention of that header and is confirmed by the agreement below. Parametrising the first conic by
`u = (λ² + b)/(2λ)`, `w = (b − λ²)/(2λ)` gives `D_ξ: V² = bλ⁴ + 2(b² + 2a²)λ² + b³` (`V = 2λv`) and
`l_v/l_w = b(λ − 1)²/(a(V − 2aλ))`, so (constants drop out by the product formula) `⟨η, ξ⟩ = ∏_v (k, h(P_v))_v`, `h = V − 2aλ`,
with `(V − 2aλ)(V + 2aλ) = b(λ² + b)²`. Local factors: `v = k`: the point `λ = 0`, `V² = b³` (a `k`-adic square as `(b/k) = 1`),
gives `(h/k) = (√b/k) = (b/k)₄`; `v = b`: `(k/b) = (b/k) = 1`; `v = a`: if `(b/a) = 1`, `λ = 0` gives a unit `h`; if `(b/a) = −1`, mod `a`
`q(λ) ≡ b(λ² + b)²`, so every `a`-adic point has `λ² ≡ −b`, and then `v_a(h)` is odd (`v_a(λ² + b) = j`: `j ≥ 2` gives `V ≈ ±2aλ`,
`v_a(h) ∈ {1, 2j − 1}`; `j = 1` gives `v_a(h) = 1`), so the factor is `(k/a)`; `v = 2`: `b ≡ 1 (8)`: `λ = 0`, `h` a unit; `b ≡ 7 (8)`:
`λ = 1`, `q(1) = 4a²(1 + b(b+1)²/4a²)` with the bracket `≡ 1 (16)`, `v₂(h) ∈ {2v₂(b+1) − 2, 2}` even; with `k ≡ 1 (4)` the factor is 1;
`v = ∞`: `k > 0`; good `p`: 1 [standard; checked numerically at 3–13]. Closed forms: `(b/a) = −(−1/s)·sgn(b0)`,
`(k/a) = −(−1/s)(−2/(r − s))` (Jacobi reciprocity, as in R2), `(b/k)₄ = [sgn(b0)/π]₄·[(1+i)/π]₄^{−1}` with `π = r + is`
(`b0 ≡ 2s²(i − 1) mod π`), `[−1/π]₄ = (−1)^{(k−1)/4}`, `[(1+i)/π]₄ = i^{(A − B − B² − 1)/4}` at the primary associate `A + Bi`
[supplementary law, quoted]. These depend only on `(r, s) mod 32`, the odd parts mod 4 and `sgn(b0)`; `law_identity2.py`
checks over every such pattern that the product is the stated congruence law. The twist side is the same computation with
`a ↔ b` (`a ≡ −2s²(1+i) mod π`). ∎

**Checks [tier D].** Exact Cassels–Tate computation of the repository (`rank_second.py`, reviewed z7) on 291 + 281 curves:
equal to PARI's `ellrank` and to the law on all (2 twist curves refused by that program's real-place sampler). The local factors
computed numerically from `p`-adic points (`pairing_formula*.py`, several points and both signs of `V` per place, so independence
of the point is tested): each equals the stated value, and the product equals the exact pairing on 291/291 and 281/281.
Review z45: on 800 further curves (420 ≤ r ≤ 778) PARI = law 800/800 and the exact pairing of `rank_second.py` = law
80/80. Without any pairing, on the 29 smallest curves: non-exceptional ⇒ analytic rank 0 and #Ш_an with 2-part exactly
4 (12/12); exceptional ⇒ rank 2 (5) or analytic rank 0 with 2-part ≥ 16 (12). The exceptional classes contain rank-0
curves. Review z51: on all prime triples with `r < 700` (1,189 curves in the pairing case, 605 with `k ≡ 5 (mod 8)`) P
equals XF-4 of research round 14 (another derivation, other local factors), PARI's `ellrank` on all, the exact pairing
on 497 of 500 (3 refused at the real place).
Outside these hypotheses (composite `a, b, k`) no law is claimed.

### R9. Dead ends and negative results

- **2-isogeny descents are no better than R1 on this family** (`isog_data.py`, all three kernels, both summands, 534 ratios):
  the bound from `Sel^φ × Sel^φ̂` is never below the Rédei bound, and is 0 exactly when it is. The 2-Selmer groups of the three
  2-isogenous curves add 8 ratios (238 → 246, `isog_class.py`); PARI's pairing adds 88 (→ 326). So the next level after R1 is the
  pairing (R8), not other curves of the class.
- **A0 is incompatible with `a, b, k` prime** (7 always divides `mn(m² − n²)`, R4).
- **Theorem E cannot replace the local step for (195,28).** Its second class `δ = 390` gives the twist `d = 7`, and `E^(±7)` have
  rank ≥ 1 (PARI finds a point; `[lo, R] = [1, 1]` on both), so the second descent with Theorem E alone fails there; the
  repository's full local step (which removes that class) is needed. The same for (861,620) (`d = ±41`: rank ≥ 1) and (440,279)
  (`d = 31`: rank ≥ 1).
- **No law for composite `a, b, k`** (R6).
- My first version of the detection law for (A) ignored the sign of `b0` (`b = |b0|`); `prime_law_family.py`'s assertion caught it
  at `(r, s) = (14, 11)`; corrected in R4 and the script.

### R10. The nine open census ratios (the census is not changed)

| ratio | (r, s) | a, b, k | Cand (Theorem E) | Sel₂ rank E / E^(−1) | why Theorem U fails |
|---|---|---|---|---|---|
| (195,28), partner (223,167) | (14, 1) | 223, 167, 197 (prime) | {390, 2730}: 7 ∣ r undetected (a, b ≡ 7 mod 8); Cand ∩ R = {2730} | 0 / 2 | (A) fails, but (A′) holds: **covered by Theorem U′** (conditional on Theorem G); (B) holds (B1: s odd, (2/197)(2/15) = −1) |
| (609,200), partner (809,409) | (25, 4) | 809, 409, 641 (prime) | {609} ✓ | 1 / 1 | (B): s even, |M| = 3 odd on both sides |
| (861,620), partner (1481,241) | (31, 10) | 1481, 241, 1061 (prime) | {6510, 266910} | 1 / 1 | (A) and (B) |
| (440,279), partner (719,161) | (20, 11) | 719, 7·23, 521 | {55, 1705}; Cand ∩ R = {1705} | 1 / 2 | (A) fails, (A′) holds; (B) fails (E^(−1) has rank 0 by L(E,1) in the repository, not by any 2-descent) |
| (627,364), partner (991,263) | (26, 7) | 991, 263, 5²·29 | {114114} ✓ | 1 / 3 | (B) |

### R11. Files (all in `<workspace>/x8/`; scripts start "Written by an AI model (X8)")

`sel_data.py` → `sel_m3000.jsonl`; `explicit_selmer.py` (local-image Selmer, W₂ by sampling); `w2_stability.py`; `redei.py` →
`redei_full_r40.txt`, `redei_full_r90.txt`; `step_c.py` → `step_c.txt`; `family.py` → `family_m3000.txt`, `family_m30000.txt`;
`prime_law_family.py` → `prime_law_family_m30000.txt`; `prime_law_family2.py`; `hyp_h_family.py`; `isog_data.py` → `isog_m3000.jsonl`;
`isog_class.py` → `isog_class_m3000.jsonl`; `sha_data.py`, `sha_data_T.py` → `sha_data*.jsonl`; `ct_check.py`, `ct_check_T.py` →
`ct_check_420.txt`, `ct_check_T_420.txt`; `pairing_formula.py`, `pairing_formula_T.py` → `pairing_formula_420.txt`;
`closed_form.py`, `closed_form_T.py`, `law_identity.py`, `law_identity2.py`. Repository code imported read-only:
`scripts/census/second_descent/indep_rank.py`, `scripts/census/g1_full/rank_second.py`, `experiments/local_laws_and_pairings/good_prime_mechanism/theorem_e.py`.
Nothing in int16 was edited.
- 02:54 `redei_random.py`: Theorem B against PARI's `ellrank` R + s on 400 random curves with 100 ≤ r ≤ 2000 (a, b, k up to ~10⁷): 0 mismatches (`redei_random_400.txt`). Contents of the three quadratic polynomials of `hyp_h_family.py` are 1 (so no fixed prime divisor above 10).
- 02:56 **Twists do not rescue |Cand| > 1** (`twist_cand.py` and an inline count; m ≤ 3000): a solution of Theorem-E class δ ≠ sqf(2mn) is a K-point of Y² = d·Q_b(s), d = sqf(2mnδ), with Jacobian E^(d); if E^(d) or E^(−d) had rank 0 (and no 3-torsion), R3's equations would leave only t ∈ {0, ±1, ∞}, none of class d ≠ 1, closing that class without the local step. But for all 250 extra classes of the 182 ratios with |Cand| > 1, min(Sel-rank E^(d), Sel-rank E^(−d)) ≥ 1 (distribution 1: 74, 2: 113, 3: 58, 4: 4, 5: 1), and PARI finds a point of infinite order on one of the two for 95 of them. So none of the 81 ratios with (B) and |Cand| > 1 gains; (A) cannot be weakened this way on the data. No explanation is offered.
- 03:00 `global_points_check.py`: the local conditions of Theorem B hold at 4,208 genuine rational points on 128 curves (r ≤ 30); negative control 851/879 random x rejected. Najman's theorem confirmed from the arXiv abstract/snippet (arXiv:1005.0558), R3 updated.
- 03:02 **(A′) via Theorem G** (`family_G.py`): Cand ∩ R = {sqf(2mn)} for 466/534 (m ≤ 3000), 4,412/5,356 (m ≤ 30000); with (B) 212 and 1,695. Covers (195,28)/(223,167) (R5, Theorem U′). Not computed: the brief's "prime of last change" of the local class step — replaced here by the laws of Theorems E and G, which need no local computation.

## Final (03:03)

Bottom line: see the top. In one paragraph: on the square type, step (B) of the second descent is a Rédei-matrix law for every
`(r, s)` (Theorem B, tier C, four programs agree), which becomes a pure congruence law when `a, b, k` are prime — at the level of
2-descent (R2) and, one level further, of the Cassels–Tate pairing (Theorem P, tier C with Cassels' formula quoted; the
repository's exact pairing code agrees on 572 curves); step C is uniform (R3); step (A) is a law only through Theorems E/G
(Legendre conditions on the primes of `mn`), and it is the bottleneck (7 always divides `mn(m² − n²)`; twists by the extra classes
never help on the data). Theorem U (and U′, conditional on Theorem G) closes every ratio of the explicit family F (resp. F′) and its
twice-square partner — about 22 % (resp. 32 %) of square-type ratios to 30000; U′ covers (195,28)/(223,167) without the local
class step. Infinitude of F is proved only under Schinzel's Hypothesis H (explicit line; nine members with w ≤ 2·10⁷, review z45). Nothing here is read
by a person; no novelty is claimed (Rédei/Monsky matrices and Cassels' pairing are classical; prior art, review z45: Wang–Zhang 2023 (arXiv:2303.05058; revision dated 24 Apr 2026) and Wang 2017 (arXiv:1703.05909) study exactly this family, y² = x(x − a²)(x + b²) with 2(a² + b²) a square, and write Sel₂ of E⁽ⁿ⁾ (n = 1 included) as the kernel of a Monsky-type matrix (Lemmas 3.1, 3.3, 3.5 / Prop. 3.6); they take Sel₂(E) = E[2] as a hypothesis, give no closed criterion and compute the Cassels pairing only for twists n > 1, n ≡ 1 (8); the common-brief sources (uwe-schwarz, MagicNumbers, MathPages kmath417) have nothing for ratio curves). The census is unchanged.
