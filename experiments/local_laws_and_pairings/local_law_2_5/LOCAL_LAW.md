# Local laws at 2 and 5 (and 3, 7) for the tuples τ⁺ = (2,1,1,7) and τ⁻ = (2,1,14,2), and for every tuple

Written by an AI model, not read by a person. Sub-agent `loc`, 28 November 2026. Tier D (experiment) with written
proofs (tier C, read by no person; reviewed by an AI agent, z42, run 16: LL-2, LL-5, LL-S, LL-3, LL-7, LL-T hold). No count of the census changes; no existing file was edited;
nothing was sent or published. No novelty is claimed (§9). Status words: **proved** = written out step by step here,
or decided by an exact finite enumeration whose completeness is argued here (the dependencies are named);
**tested on N cases** = experiment.

## 0. Result in short

For coprime integers `m, n` (no sign or size condition is needed) and both tuples `τ⁺ = (2,1,1,7)`, `τ⁻ = (2,1,14,2)`:

- **LL-2 (proved, by hand and by enumeration).** The exact local test at 2 passes **iff `4 | m`**. Claim (a) is
  right as stated; no normalisation is hidden in it (`4 | n` gives the mirror tuples `(1,2,·,·)`, §3).
- **LL-5 (proved, by hand and by enumeration).** The exact local test at 5 passes **iff `25 | m² + n²`**. Claim (b)
  is right as stated.
- **LL-3, LL-7 (proved by enumeration).** At 3 both tuples pass at every ratio. At 7 both pass **iff `7 | m² − n²`**.
- **LL-S (proved).** `(u, v) ↦ (−u, v)` carries `τ⁺` to `τ⁻`: the two tuples pass or fail together at every prime.
- **All tuples (proved by enumeration, Theorem LL-T).** At 2, 3, 5, 7 the full set of classes allowed at `p` depends
  only on `(m : n)` modulo 8, 1, 25, 7; the four tables are in §6. So a law of this kind holds for every tuple at
  these primes. Conjecture LL-U: at every odd prime the allowed set depends only on `(m : n)` modulo `p²`
  (tested at 13, 17, 29, 37; §6).
- **Weak form (§7).** `τ^±` pass at 2, 3, 5 and 7 exactly on the ratios with `4 | m`, `25 | m² + n²`,
  `7 | m² − n²`: density `1/6 · 1/15 · 1/4 = 1/360` of the coprime pairs. At 2, 5 and 7 the exact
  passing set is a union of classes modulo `2²·5²·7` and contains Proposition N's class modulo `2³·5³·7²`; it says nothing about the other bad primes.

## 1. The exact local test (the repository's definition, and the conventions used)

Source: `scripts/census/cover_descent/tuple_descent.py` (docstring and `Local`), `experiments/census_extended/stress_test_and_degenerate_types/g1/exact_local.py`,
`good_prime_mechanism/GOOD_PRIME.md` §1, §3.

- Forms over `ℤ[i]`: `γ0 = mv + i·nu`, `γ8 = nv − i·mu`, `γL = (m+n)(u−v) + i(m−n)(u+v)`,
  `γU = (m−n)(u−v) + i(m+n)(u+v)`; their norms are `F0, F8, L, U`.
- A tuple `(d0, d8, dL, dU)` of squarefree positive integers **passes at `p`** for the ratio `m:n` when there is a
  primitive `(u, v) ∈ ℤ_p²` with `d_j·γ_j(u, v)` a square of `(ℚ_p ⊗ ℚ(i))^*` for `j = 0, 8, L, U`. (So a point where
  a component of a form vanishes is not a witness; points near it are.) This is finer than "`F_j = d_j·square`":
  it prescribes the class of the Gaussian form, and then `F_j` is a square.
- **Centre.** The four-form test does not contain `γ4`; nothing here concerns the five-form test.
- **Content.** `m, n` are coprime integers and `(u, v)` is primitive in `ℤ_p²`; no common factor is removed from the
  values of the forms. `(u, v) ↦ (cu, cv)`, `c ∈ ℤ_p^*`, multiplies the four classes by the class of `c`; so the set
  of allowed tuples of classes is closed under that, and it depends only on `(m : n) ∈ ℙ¹(ℤ_p)` (replace `(m, n)` by
  `(cm, cn)`).
- **Labels.** Only the classes of the `d_j` in `(ℚ_p ⊗ ℚ(i))^*/squares` matter. `p = 2`: `ℚ_2(i)`, the classes of
  rational numbers are `{1, 2, 3, 6}` (`−1` is a square, `5 ~ 3`, `7 ~ 1`, `2 ~ i`). `p ≡ 1 (4)`: `ℚ_p × ℚ_p`
  (`i ↦ (ι, −ι)`), class `(v_p(d) mod 2, χ)`, written `1, r, p, pr` (`r` a non-square unit). `p ≡ 3 (4)`: every unit
  of `ℤ_p` is a square in `ℚ_p(i)`, classes `1, p`.
  At 2: `τ⁺ ~ (2,1,1,1)`, `τ⁻ ~ (2,1,2,2)`. At 5: `τ⁺ ~ τ⁻ ~ (r,1,1,r)`. At 7: `τ⁺ ~ (1,1,1,p)`, `τ⁻ ~ (1,1,p,1)`.
  At 3: both `(1,1,1,1)`.
- "Admissible" (supports, `tuple_descent.magic`): `d0, d8 | 2mn`-primes, `dL, dU | 2(m² − n²)`-primes. For `τ^±`
  that is `7 | m² − n²`. The local statements below do not need it.
- The repository's test at 2 is `Local(forms, 2, 12)` (depth 12, sound, possibly too large); at odd `p` it is exact.
  The depth-4 search of `ll_lib` at 2 is
  exact (Theorem LL-T). That the repository's depth-12 test equals the exact set is tested, not proved: 840 of 840
  ratios (§8) and, for `τ^±`, the 1,322 L6 survivor pairs (review z42).

## 2. Lemmas

**LL-A2 (classes at 2; proved).** Let `z = 2^b(x + iy) ≠ 0` with `x, y ∈ ℤ_2` not both even.
(i) If `x, y` are both odd, or one is odd and the other is `≡ 2 (mod 4)`, then `z` is not a rational number times a
square of `ℚ_2(i)`. (ii) If one is odd (call it `o`) and the other (`e`) is `≡ 0 (mod 4)`, then
`z ~ 2^{b+ε}·[o]·[1 + e]`, where `ε = 0` if `x` is odd, `1` if `y` is odd, and `[r] = 1` for `r ≡ ±1`, `3` for
`r ≡ ±3 (mod 8)`. (iii) So the class of `z` is decided by `b` and by `x, y` modulo 8: if `z` is known modulo `2^k` and
`b + 3 ≤ k`, the class is decided.
*Proof.* A rational number times a square has a norm that is a square of `ℚ_2`; in (i) the norm is `4^b` times a
number `≡ 2 (mod 4)` or `≡ 5 (mod 8)`. (ii) `1 + 4πR` consists of squares, `R = ℤ_2[i]`, `π = 1 + i`: for `β ∈ R` the
polynomial `X² + X − πβ` has the simple root `0` modulo `π`, so a root `x ∈ R` (Hensel), and `(1 + 2x)² = 1 + 4πβ`.
If `x` is odd and `4 | y`: `x + iy = x(1 + 4iσ)`, `σ = y/4x`, and `(1 + 4iσ)/(1 + 4σ) = 1 + 4σ(i − 1)/(1 + 4σ) ∈
1 + 4πR`; so `z ~ 2^b·x·(1 + 4σ)` and `1 + 4σ ≡ 1 + y (mod 8)`. If `y` is odd and `4 | x`: `x + iy = i·y·(1 − ix/y)`
and `i = (1 + i)²/2 ~ 2`. A unit `r` of `ℤ_2` is a square in `ℚ_2(i)` iff `r ≡ ±1 (mod 8)` (`r` or `−r` is a square of
`ℚ_2`; conversely `√r ∈ ℚ_2(i)` forces `r ∈ ±ℚ_2^{*2}`). ∎
(Checked: 6,120 Gaussian integers against a list of all squares modulo `2⁷`, `ll_crosscheck.txt`.)

**LL-A5 (classes at odd `p`; proved).** If `a ∈ ℤ_p` is known modulo `p^k` and `v_p(a) < k`, its class in
`ℚ_p^*/squares` is decided (valuation, and the unit part modulo `p`; Hensel). For `p ≡ 3 (4)` and `z ∈ ℤ_p[i]` known
modulo `p^k` with `v_p(z) < k`: `z` is a rational number times a square iff the norm of its unit part is a square
modulo `p`, and then its class is `p^{v(z)}` (a unit of the unramified ring `ℤ_p[i]` is a square iff its image in
`F_{p²}` is, iff its norm is a square in `F_p`).

**LL-S (symmetries; proved by expanding).**
`γ0(−u,v) = conj γ0`, `γ8(−u,v) = conj γ8`, `γL(−u,v) = −i·conj γU`, `γU(−u,v) = −i·conj γL`; conjugation keeps
rational classes and `−i ~ 2`. So `(d0, d8, dL, dU)` passes at `p` iff `(d0, d8, 2dU, 2dL)` does: **`τ⁺` passes iff
`τ⁻` passes**, at every prime and every ratio. Also `γ0(n,m;u,v) = conj γ8(m,n;u,v)`, `γ8(n,m) = conj γ0(m,n)`,
`γL(n,m) = conj γL(m,n)`, `γU(n,m) = −conj γU(m,n)`: exchanging `m` and `n` exchanges `d0` and `d8`.

## 3. Theorem LL-2 (proved)

**Theorem LL-2.** Let `m, n` be coprime integers and `τ` a tuple with `τ ~ (2,1,1,1)` or `(2,1,2,2)` in
`ℚ_2(i)^*/squares` (for instance `τ⁺`, `τ⁻`). Then `τ` passes at 2 iff `4 | m`. If `4 | m`, every primitive `(u, v)`
with `u ≡ v (mod 8)` (resp. `u ≡ −v (mod 8)`) is a witness for `(2,1,1,1)` (resp. `(2,1,2,2)`).

*Proof.* Notation of LL-A2; a witness needs every `γ_j` in case (ii). Write `ε_j ∈ {0,1}` for the exponent of 2 of
the class and `θ_j ∈ {1,3}` for `[o][1+e]`. The targets are `ε = (1,0,0,0)` or `(1,0,1,1)` and `θ0 = θ8 = θL = θU`.

*`m, n` odd.* `γ0 = (mv, nu)`: (ii) forces one of `u, v` odd and the other `≡ 0 (mod 4)`. If `u` is odd, `γ0` and
`γ8 = (nv, −mu)` both have odd imaginary part: `ε0 = ε8 = 1`; if `v` is odd, `ε0 = ε8 = 0`. The targets need
`ε0 ≠ ε8`. Fail.

*`m` even, `n` odd* (the case `n` even is the same with `m, n` exchanged). `m ± n` are odd. If `u, v` are not both
odd, `u ± v` are odd and `γL` has two odd components: (i). So `u, v` are odd; then `γ0 = (mv, nu)` with `nu` odd
needs `4 | mv`, i.e. `4 | m`, and then `ε0 = 1`, `ε8 = 0` (`γ8 = (nv, −mu)`, real part odd). If instead `n` is even
and `m` odd, the same argument gives `4 | n` and `ε0 = 0`, `ε8 = 1`: fail. So a witness forces **`4 | m`**.

*Converse, `4 | m`, `n` odd.* Scale to `v = 1` (this multiplies all `θ_j` by `[v]`). Let `u = 1 + 8k`.
`γ0 = (m, nu)`: `θ0 = [n][1 + m]`. `γ8 = (n, −mu)`: `θ8 = [n][1 + m]`.
`γL = 2·((m+n)·4k, (m−n)(1+4k))`: `b = 1`, real part even, so `ε_L = 0`, and
`θ_L = [m−n][1+4k][1+4k(m+n)] = [m−n]` (as `m + n` is odd). In the same way `ε_U = 0`, `θ_U = [m+n]`.
If `8 | m`: `[1+m] = 1`, `[m ± n] = [n]`. If `m ≡ 4 (mod 8)`: `[1+m] = 3` and `[n ± 4] = 3[n]`. In both cases
`θ0 = θ8 = θL = θU`: the class is `(2,1,1,1)·c`. For `u = −1 + 8k`: `θ0 = θ8 = [n][1+m]` as before, and
`γL = 2·((m+n)(−1+4k), (m−n)·4k)`: real part odd, `ε_L = 1`, `θ_L = [m+n][1−4k][1+4k] = [m+n]`; likewise `ε_U = 1`,
`θ_U = [m−n]`: the class is `(2,1,2,2)·c`. ∎

Depends on: LL-A2. Independent second proof: Theorem LL-T at 2 (enumeration modulo 16, `ll_enum.txt`). Explicit
points `(1,1)`, `(−1,1)` (those of Proposition N): 16,324 of 16,324 cases with `m ≤ 400` (`ll_witness.txt`).

## 4. Theorem LL-5 (proved)

**Theorem LL-5.** Let `m, n` be coprime integers and `τ` a tuple of 5-adic units with
`(χ(d0), χ(d8), χ(dL), χ(dU)) = ±(−1, +1, +1, −1)` (`χ` the Legendre symbol modulo 5; for instance `τ⁺`, `τ⁻`).
Then `τ` passes at 5 iff `25 | m² + n²`.

*Proof.* Fix `ι ∈ ℤ_5`, `ι² = −1`; `γ^±` are the two components (`i ↦ ±ι`). `χ(−1) = 1`, `χ(2) = χ(ι) = −1`. For
`a ≠ 0` write `χ*(a) = χ(a/5^{v(a)})` when `v(a)` is even. A witness is a primitive `(u, v)` and a sign `s` with

    χ*(γ0^±) = −s,   χ*(γ8^±) = s,   χ*(γL^±) = s,   χ*(γU^±) = −s      (all eight valuations even).

Every ratio satisfies exactly one of `5 | m`, `5 | n`, `5 | m² − n²`, `5 | m² + n²` (Fermat).

**A. `5 | m`.** Modulo 5: `γ0^± ≡ ±ιnu`, `γ8^± ≡ nv`, `γL^± ≡ n[(u−v) ∓ ι(u+v)]`, `γU^± ≡ n[−(u−v) ± ι(u+v)]`.
`u, v` units: `γ0, γ8` give `χ(nu) = χ(nv) = s`, so `u ≡ ±v`. If `u ≡ v`: `γU^± ≡ ±2ιnu`, `χ = χ(nu) = s ≠ −s`. If
`u ≡ −v`: `γL^± ≡ 2nu`, `χ = −s ≠ s`. `5 | u`: `γL^± ≡ −nv(1 ± ι)`, and `χ(1+ι)χ(1−ι) = χ(2) = −1`: the two
components differ. `5 | v`: `γL^± ≡ nu(1 ∓ ι)`: the same. Fail.

**B. `5 | n`.** `γL^± ≡ γU^± ≡ m[(u−v) ± ι(u+v)]`. `u, v` units: `γ0^± ≡ mv`, `γ8^± ≡ ∓ιmu` give `u ≡ ±v`, where
`(u−v) ± ι(u+v)` is a unit; then `χ(γL^±) = χ(γU^±)`, against `s ≠ −s`. `5 | u` or `5 | v`: `γL^±` is a unit times
`1 ∓ ι` resp. `1 ± ι`: the components differ. Fail.

**C. `m ≡ en (mod 5)`, `e = ±1`.** `γ0^± ≡ n(ev ± ιu)` and `γ8^± = nv ∓ ιmu ≡ e·n(ev ∓ ιu) ≡ e·γ0^∓`. If `γ0^+,
γ0^-` are both units, `χ(γ8^±) = χ(γ0^∓)`: against `−s ≠ s`. Otherwise exactly one of them, say `γ0^σ`, is `≡ 0`
(`u/v ≡ ±ι`, both units), and then `γ0^{−σ} ≡ 2nev` and `γ8^{σ} ≡ e·γ0^{−σ}` are units with the same character.
Fail.

**D. `5 | m² + n²`.** Choose `ι` with `m ≡ ιn (mod 5)`; `m = ιn + 5^c·w`, `w` a unit, `c = v_5(m² + n²) ≥ 1`
(`m + ιn ≡ 2ιn` is a unit). Put `η = χ(1 + ι)`, so `χ(ι − 1) = −η` (`η = +1` iff `m/n ≡ 3 (mod 5)`). Modulo 5:

    γ0^± ≡ ιn(v ± u),  γ8^± ≡ n(v ± u),  γL^+ ≡ −2n(1+ι)v,  γL^- ≡ 2n(1+ι)u,  γU^+ ≡ 2n(ι−1)u,  γU^- ≡ −2n(ι−1)v.

*D1: `u, v` units.* `γL^±` give `χ(u) = χ(v)` and `s = −ηχ(nv)`; then `γU^±` hold. So `u ≡ ρv`, `ρ = ±1`;
`γ0^ρ ≡ 2ιnv` has `χ = χ(nv)`, which must be `−s = ηχ(nv)`: **`η = 1`**, `s = −χ(nv)` (and `γ8^ρ ≡ 2nv` agrees).
With `δ = v − ρu` (`5 | δ`): `γ0^{−ρ} = X + Y` and `ι·γ8^{−ρ} = X − Y(1 − δ/v)`, `X = ιnδ`, `Y = 5^c·wv`, and both
must have `χ* = χ(nv)`. If `c = 1`: for `v(δ) ≥ 2`, `v(X + Y) = 1`; for `v(δ) = 1`, `X + Y = 5(A + B)` and
`X − Y(1 − δ/v) = 5(A − B + 5(…))` with units `A, B`, and one of `A ± B` is a unit (`2A` is): a valuation is 1.
**Fail when `c = 1`.** If `c ≥ 2` (take `ρ = 1`, `v = 1`): for `c ≥ 3`, `δ = 50`: both are `25(2ιn + 5(…))`,
`χ* = χ(2ιn) = χ(n)`: witness `(−49, 1)`. For `c = 2` and `χ(w) = χ(n)`, `δ = 125`: both are `25(±w + 5(…))`:
witness `(−124, 1)`. For `c = 2` and `χ(w) = −χ(n)`: `δ = 25δ'` with `δ' ≡ ιw/n + 50 (mod 125)`: then
`X + Y = 25(ιnδ' + w) = 25·(50ιn + 125(…))` has `χ* = χ(2ιn) = χ(n)`, and `X − Y(1 − δ) ≡ 25·2ιnδ'`,
`χ(2ιnδ') = χ(n)χ(ιw/n) = χ(n)`. **Pass when `c ≥ 2` and `η = 1`.**

*D2: `5 | v`, `u` a unit.* `γ0^± ≡ ±ιnu`, `γ8^± ≡ ±nu`: `s = χ(nu)`. `γL^-` has `χ = −ηχ(nu)`: **`η = −1`** (and
`γU^+` agrees). Exactly, `γL^+ = (1+ι)·P` and `γU^- = (1−ι)·Q` with

    P = −2nv + 5^c·wu − 5^c·wv(1−ι)/(1+ι),     Q = 2nv + 5^c·wu − 5^c·wv(1+ι)/(1−ι),

and both need `χ* = −χ(nu)`. If `c = 1`: for `v(v) ≥ 2` both have valuation 1; for `v(v) = 1`,
`P = 5(−A + B + 5(…))`, `Q = 5(A + B + 5(…))` with units `A, B`: a valuation is 1. **Fail when `c = 1`.** If
`c ≥ 3`: `(u, v) = (1, 25)`: `P, Q = 25(∓2n + 5(…))`, `χ* = χ(2n) = −χ(n)`. If `c = 2`, `χ(w) = −χ(n)`:
`(1, 125)`: `P, Q = 25(w + 5(…))`. If `c = 2` and `χ(w) = χ(n)`: `(u, v) = (1, 25v′)` with `v′ ≡ w/(2n) + 50 (mod 125)`. Here
`(1 − ι)/(1 + ι) = −ι`, so `P = 25(w − 2nv′ + 25ιwv′)` and `Q = 25(w + 2nv′ − 25ιwv′)`. Write
`v′ = w/(2n) + 50 + 125k`: then `w − 2nv′ = −25(4n + 10nk)` and `25ιwv′ = 25(ιw²/(2n) + 5(…))`, so
`P = 5⁴(−4n + ιw²/(2n) + 5(…))`. As `χ(w) = χ(n)`, `w ≡ ±n` and `w² ≡ n² (mod 5)`; `η = −1` means `ι ≡ 2 (mod 5)`;
so `−4n + ιw²/(2n) ≡ −4n + 3ιn ≡ 2n (mod 5)` and `χ*(P) = χ(2n) = −χ(n)`. And `Q = 25(2w + 5(…))`,
`χ*(Q) = χ(2w) = −χ(n)`. Valuations 4 and 2 are even, both characters are `−χ(nu)` (`u = 1`): a witness. The term
`25ιwv′` (order `5^{c+2}`) is not negligible: it supplies the summand `ιw²/(2n)` of the leading digit of `P/5⁴`;
without it the character would be `χ(−4n) = χ(n)`, the wrong one. (Checked on 7,942 ratios, review z42.) **Pass when `c ≥ 2` and `η = −1`.**

*D3: `5 | u`, `v` a unit.* By LL-S-type symmetry `(u, v) ↦ (v, u)` (`γ0(v,u) = iγ8`, `γ8(v,u) = −iγ0`,
`γL(v,u) = −conj γL`, `γU(v,u) = −conj γU`; `χ(±ι) = −1` exchanges and flips the first two characters: the label
`±(−,+,+,−)` is fixed), D3 is D2.

So: `c = 1` fails in D1, D2, D3; `c ≥ 2` passes (D1 if `η = 1`, D2 if `η = −1`). With A, B, C: pass iff `c ≥ 2`. ∎

Depends on: LL-A5 and the identities above. **Second, independent proof**: the enumeration of `ℙ¹(ℤ/5⁵)`
(`ll_enum.txt`: 3,750 classes, pass 250 = the classes with `25 | m² + n²`, fail 3,500, undecided 0), which proves
both directions for every coprime `(m, n)` by LL-A5 and the completeness argument of §5. The explicit points:
1,930 of 1,930 ratios `m ≤ 400` in the four cases with a fixed point (`ll_witness.txt`).

## 5. The enumeration and why it is a proof (`ll_lib.joint`, `ll_enum.py`)

For a class of `(m : n)` modulo `p^N` (representative `(m₀, n₀)`), discs of `(u : v)`: `(t₀ + p^k ℤ_p, 1)` and
`(1, t₀ + p^k ℤ_p)` with `p | t₀`, `1 ≤ k ≤ N`. For `(m, n) ≡ (m₀, n₀) (mod p^N)` and `(u, v)` in the disc, each
`γ_j(m, n; u, v)` is congruent modulo `p^k` to its value at the representatives. A class of a form is used only
when LL-A2(iii) (content `b` with `b + 3 ≤ k`) or LL-A5 (valuation `< k`, for both components when `p ≡ 1 (4)`)
decides it from that congruence. A disc is **dropped** when a decided class is not rational or (with a target) not
the wanted one; it is a **witness** when all four are decided; otherwise it is cut into `p` discs, down to `k = N`.
The discs of depth 1 cover the primitive pairs up to a unit, and the answer is closed under units. So for the whole
class: "some witness" proves that the tuple passes at every ratio of the class; "every disc dropped" proves that
it fails at every ratio of the class; the rest is reported as undecided and the class is refined. No class is
decided by sampling.

| prime | level at which every class is decided | classes | result for `τ^±` |
|---|---|---|---|
| 2 | 4 (modulo 16); levels 1, 2, 3 leave 3, 4, 6 classes undecided | 24 | pass on the 4 classes with `4 | m` |
| 5 | 5 (levels 1 to 4 leave 2, 2, 4, 20) | 3,750 | pass on the 250 classes with `25 | m² + n²` |
| 3 | 1 | 4 | pass everywhere |
| 7 | 2 (level 1 leaves `m ≡ ±n`) | 56 | pass on the 14 classes with `7 | m² − n²` |

## 6. Every tuple: the tables at 2, 3, 5, 7, and the general pattern

**Theorem LL-T (proved by the enumeration of §5 run for all label tuples; `ll_general.txt`, G1 and G1b).** For
coprime `m, n` the set of tuples of classes allowed at `p` (one tuple per orbit of the unit; `r` = non-square unit):

- `p = 2`, depends on `(m : n)` modulo 8 (decided modulo 16):
  `4 | m`: `(2,1,1,1), (2,1,2,2)`; `4 | n`: `(1,2,1,1), (1,2,2,2)`; `m ≡ n (8)`, odd: `(1,1,2,1), (2,2,2,1)`;
  `m ≡ −n (8)`, odd: `(1,1,1,2), (2,2,1,2)`; otherwise (12 of 24 classes modulo 16) nothing. The non-empty cases are
  exactly condition `H2` of Theorem E.
- `p = 3`: `(1,1,1,1)` only, at every ratio: a tuple passes at 3 iff no `d_j` is divisible by 3.
- `p = 5`, depends on `(m : n)` modulo 25 (decided modulo `5⁵`); no class of odd valuation is ever allowed:
  `25 | mn`: `(1,1,1,1), (1,1,r,r), (1,r,1,1), (1,r,r,r)`; `5 ‖ mn`: `(1,r,1,1), (1,r,r,r)`;
  `25 | m² − n²`: `(1,1,1,1), (1,1,1,r), (1,1,r,1), (1,1,r,r)`; `5 ‖ m² − n²`: `(1,1,1,r), (1,1,r,1)`;
  `25 | m² + n²`: `(1,r,1,r), (1,r,r,1)`; `5 ‖ m² + n²`: nothing (the ratio fails at 5).
- `p = 7`, depends on `(m : n)` modulo 7: `7 | mn`: `(1,1,1,1), (1,7,1,1), (7,1,1,1)`; `7 | m² − n²`:
  `(1,1,1,1), (1,1,1,7), (1,1,7,1)`; otherwise nothing.

So at these four primes the answer for **every** tuple is uniform: it depends on `(m : n)` modulo a fixed power.

**The census tuples (`ll_general.txt`, G2).** The stored residual tuples of `explore4/out_997.jsonl`,
`out_15000_0.jsonl`, `out_15000_1.jsonl`: 937 distinct ratios, 6,904 distinct (ratio, tuple) pairs, 6,504 distinct
tuples. Their labels fall in 8 orbits at 2, 1 at 3, 8 at 5, 5 at 7; these are exactly the orbits the tables allow
somewhere (8, 1, 8, 5). 6,904 of 6,904 labels lie in the allowed set of their ratio at each of 2, 3, 5, 7 (as they
must: the stored tuples passed the repository's test). Every orbit met is uniform.

**Near the degenerate points at other primes (tested; G3 and `ll_octic.txt`).** With my exact test for an integer
ratio (`ll_lib.exact_allowed`):
- `p = 3, 5, 7, 13, 17`, ratios with `m/n`, `n/m`, `(m ∓ n)/n` or `(m ∓ ιn)/n` equal to `p^a·w`, `a = 1..6`, both
  characters of `w`, 5 random completions: 1,560 ratios in 312 groups; the allowed set is the same inside every
  group, does not depend on `χ(w)`, and for `a ≥ 2` does not depend on `a`; `a = 1` differs from `a ≥ 2` at 5 (all
  six points), 13 (`±i`), 17 (all six points). At 13 and 5 a ratio with `p ‖ m² + n²` has an empty allowed set.
- `p = 13, 17, 29, 37`, residues off the six degenerate points (including the 8 roots of the octic
  `m⁸ + 14m⁴n⁴ + n⁸` modulo 13 and modulo 37, all `p` lifts each): 2,320 ratios in 580 classes modulo `p²`: the
  allowed set is constant on every class modulo `p²`, and in this sample even on every class modulo `p`.

**Conjecture LL-U (tested as above; for `p = 3, 5, 7` it is Theorem LL-T).** For every odd prime `p` the set of
tuples of classes allowed at `p` depends only on `(m : n)` modulo `p²`, and only on `(m : n)` modulo `p` away from
the residues `0, ∞, ±1, ±i`. At 2 the analogue is Theorem LL-T
(modulo 8). Not tested: ratios 13-adically or 37-adically
close to a root of the octic beyond `p²`; primes above 37; nothing is proved for `p > 7`.

**Relation to Theorem E.** `Cand(m, n)` constrains `δ08 = sqf(mn·d0·d8)` only. Read off the tables (by hand, not
machine-checked against `theorem_e.py`): at 2 the non-empty rows are `H2`, and for `mn` odd `d0·d8 ~ 1`
(condition (a)); at 5, for `5 | m⁴ − n⁴` every allowed tuple has `χ(d0·d8) = χ(mn)` (`+1` at `m ≡ ±n`, `−1` at
`m ≡ ±2n`), which is condition (b) `(δ/5) = 1`; for `5 | mn`, `d0·d8` is a unit, so `5 | δ` iff `v_5(mn)` is odd
(the set `P₃`). The tables are finer: they also constrain `d0`, `d8` separately and `(dL, dU)`, and they exclude the
ratios with `5 ‖ m² + n²` altogether. LL-2/LL-5 are the statement that the label of `τ^±` occurs in one row only.

**Relation to Proposition N.** Its congruence `(m, n) ≡ (4, 3)` modulo `2³·5³·7²` is contained in
`4 | m`, `25 | m² + n²`, `7 | m² − n²`, which by LL-2, LL-5, LL-7 is the exact set of ratios where `τ^±` pass at 2,
5 and 7 (and no condition at 3). The proposition's method (stay close to the point `t = ±1` of the ratio 4:3)
therefore loses nothing at 2 beyond a factor 2 of the modulus, and at 5 and 7 it uses one of the 2 (resp. 2)
passing residues modulo 25 (resp. 7) and one extra power.

## 7. What this gives for the weak form (do not read more into it)

- The coprime pairs are equidistributed over the classes of `ℙ¹(ℤ/M)`. So the ratios at which `τ⁺` (equivalently
  `τ⁻`, LL-S) passes at 2, 3, 5 and 7 have density `(1/6)·1·(2/30)·(2/8) = 1/360`; on the other `359/360` of the
  ratios `τ^±` die at 2, 5 or 7. (`τ^±` are admissible only when `7 | m² − n²`, density 1/4; inside the
  admissible ratios the fraction is 1/90.)
- At 7 there is a law and it combines independently with LL-2 and LL-5: `7 | m² − n²` (LL-7), nothing finer:
  neither the parity of `v_7(m ± n)` nor the sign matters.
- Nothing here bears on the other bad primes (those of `mn(m⁴ − n⁴)(m⁸ + 14m⁴n⁴ + n⁸)` above 7) or on the good
  primes; Proposition N already shows that infinitely many ratios pass every local test up to any bound. The laws
  only remove the primes 2, 3, 5, 7 from the list of primes that can kill `τ^±` on the 1/360.

## 8. Checks against the repository's code (`ll_crosscheck.txt`)

`ll_lib.exact_allowed` (own code) against `exact_local.allowed_at` (and `tuple_descent.Local` depth 12 at 2): the
full allowed sets are equal at `p = 2, 3, 5, 7, 13` for 840 of 840 distinct ratios (489 with `m ≤ 40`, 300 random
with `m < 10⁶`, 51 near 4:3): 4,200 of 4,200 comparisons. `τ^±` against "`4 | m`" and "`25 | m² + n²`": 1,680 of
1,680 and 1,680 of 1,680.

## 9. Prior art searched; no novelty claimed

- The repository: `GOOD_PRIME.md` (Proposition N), `PAIRING_CONJECTURE.md` and `THEOREM_E_LEAN_READY.md`
  (Theorem E: `H2`, `Cand`), `COMPLETE.md` §4 (classes of the product at `p = 5` when `25 | m`), `LAST_PAIR.md`
  §14 (brute force modulo 8, 16, 25), `LEDGER.md`. Statements LL-2, LL-5, LL-7 and the tables of §6 were not found
  there in this form (search by `grep` for "mod 25", "25 |", "4 | m"; not an exhaustive reading). Tier-A tests and
  `H2` already contain the 2-adic emptiness and, presumably, the emptiness at `5 ‖ m² + n²`; not traced.
- Web (two searches, 28 Nov 2026: local solubility / 2-adic, 5-adic obstruction / Brauer–Manin for the 3×3 magic
  square of squares): the hits were general papers on the problem (arXiv 1908.03236, 2609.09351, 2310.12164,
  1506.06621, 2510.08286; MathPages kmath417); none was opened, so nothing is asserted about their content.
  Zenodo, GitHub (uwe-schwarz) and the Voronsbekher note were **not** searched for these local laws in round 12.
- **Found later (review z44, run 16):** Kepler71 (GitHub, public by 26 Sep 2026; `RESULTS_FOR_CLAUDE_2026-09-12_G1.md` §4,
  `EVEN_N_2ADIC_2026-09-12.md` §3) has, for the trivial-class G1 system with the centre form (a different system), the
  2-adic criterion "even parameter divisible by 4 / both odd with `m ≡ ±n (8)`", the witnesses `t ≡ ±1 (mod 8)`, the same
  disc-refinement procedure, and "`p ≡ 5 (8)` with odd valuation in `m² + n²` ⇒ no `ℚ_p` point" (review z44's check:
  Kepler71's 2-adic set = the set where LL-T at 2 allows a tuple, 39,895 pairs). LL-2/LL-5 for `τ^±` (Gaussian classes,
  no centre) were not found. uwe-schwarz (d35c18f): no statement of these local laws (review z42, a grep).
- These are routine local computations (Hensel, square classes); they are presented as bookkeeping for the
  project, not as new mathematics.

## 10. Not done

- No person read the proofs; review z42 (run 16, an AI agent) read them: LL-2 holds; LL-5 holds. The hand proof of LL-5 is
  complete since review z42 (the case D2, c = 2, χ(w) = χ(n) written out there).
- LL-3, LL-7 and LL-T have no hand proof; they rest on `ll_lib.joint` and LL-A2, LL-A5.
- Conjecture LL-U is not proved for any `p > 7`; the octic primes were only sampled to `p²`.
- The five-form test (centre `γ4`) was not treated. The partner map `(m+n, m−n)` was not used.
- The Legendre-type conditions at the large bad primes (GOOD_PRIME §3.2) were not examined.
- Nothing in Lean.
