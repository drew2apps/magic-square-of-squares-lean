Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (the "wall" session); source file `r27/item1/NOTE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph, except one path corrected by INT31b after the referee REF091 (item 30: `item1/check_law.py` is now `check_law.py`). Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Item 1: when the forced class (1, 2b, 2b) lies in Sel²(E′)

AI-written (Claude), 5 December 2026. **Unreviewed.** Not read by a person. No novelty claim (prior art: §5).

## 1. Setting

`m > n ≥ 1` coprime, `b = m² + n²`, `a = m² − n²`. `E′ = E_a` of the repository:

    E′: y² = (x − e1)(x − e2)(x − e3),  e1 = −2b m²n²,  e2 = −2b m⁴,  e3 = −2b n⁴.

With `x = 2b m²n²·X`: `x − e1 = m²n²·F4`, `x − e2 = 2b m²·F0`, `x − e3 = 2b n²·F8`, where, as functions of `X`,
`F0 = n²X + m²`, `F8 = m²X + n²`, `F4 = 2b(X + 1)`. A magic square of squares at the ratio `m : n` gives a rational
`X` with `F0, F8, F4` all squares, whose image under the descent map is the class `c = (1, 2b, 2b)`. The 2-covering
of `c` is

    D:  z0² = n²X + m²,   z1² = m²X + n²,   z2² = 2b(X + 1)          (X free; plus a point at infinity iff 2b is a square)

and `c ∈ Sel²(E′)` exactly when `D(ℚ_v) ≠ ∅` for every place `v`.

## 2. Theorem 1

`D` is everywhere locally soluble (equivalently `(1, 2b, 2b) ∈ Sel²(E′)`) **if and only if**

- **(P5)** every prime `p ≡ 5 (mod 8)` divides `b` to an even power, and
- **(P2)** if `m`, `n` have opposite parity then `4 | mn`; if both are odd then `b ≡ 2 (mod 16)`.

Hypotheses used: `gcd(m, n) = 1`, `m > n ≥ 1` (so `m ≠ n`, `mn ≠ 0`, and `E′` is non-singular). Nothing else.

**What this says about the conductor's expectation.** The class passes the local test exactly at (P5) ∧ (P2).
(P5) is the second clause of `IsMSS.edge_norm` (Kepler71's statement). The clauses "`b` is a square modulo 7, 17,
31, 47" of `edge_norm` are **not** seen by `D`: at a prime `p ∤ 2mnab` the class has unit components and `D` has
good reduction, so it is soluble there (§3.2). On the 425 census pairs (P5) and (P2) both hold (§4), which is why the
class passed at every admissible ratio in the earlier scans. So: the forced class re-proves the `p ≡ 5 (mod 8)`
clause (a magic square gives a point of `D`), and it gives the 2-adic law (P2), which the census already satisfies.

## 3. Proof

Write `ℓ0 = n²X + m²`, `ℓ1 = m²X + n²`, `ℓ2 = 2b(X + 1)`. "Square" means a square in `ℚ_p`, zero allowed.
Swapping `m` and `n` swaps `ℓ0` and `ℓ1` and fixes `ℓ2`, so the statement is symmetric.

### 3.1 The real place
`X > 0` makes all three positive.

### 3.2 Odd `p ∤ mnab`
The components of `c` are `p`-units and `p` is a prime of good reduction of `E′` (the differences `e_i − e_j` are
`2b m²a`, `−2b n²a`, `−2ab²` up to sign), so `c` lies in the image of the local Kummer map (unramified classes; T4
of the repository's `PAIRING_FORMULA_4.md`). Directly: `D` reduces to a smooth genus-1 curve over `𝔽_p`, which has a
point by Hasse–Weil (`p + 1 − 2√p > 0`), and the point lifts by Hensel.

### 3.3 Odd `p | mn`
Say `p | n`; then `p ∤ m`, `b ≡ m²`. Put `X = (w² − n²)/m²` with `w` a `p`-adic unit: `ℓ1 = w²`,
`ℓ0 ≡ m² (mod p)` is a unit square, and `ℓ2 ≡ 2(w² + m²)·(unit square) (mod p)`. The conic `2(w² + m²) = t²` has
`p ± 1 ≥ 4` points over `𝔽_p`, at most 2 with `w = 0` and at most 2 with `t = 0`; for `p = 3` take `w² ≡ m² ≡ 1`,
`2·2 ≡ 1`. So some unit `w` makes `ℓ2` a unit square. Hensel gives a point. (`p | m`: symmetric.)

### 3.4 Odd `p | a`
`p ∤ mnb` and `b ≡ 2m² (mod p)`. `X = 0`: `ℓ0 = m²`, `ℓ1 = n²`, `ℓ2 = 2b ≡ 4m²`, a unit square.

### 3.5 Odd `p | b`, `k = v_p(b) ≥ 1`
Then `p ≡ 1 (mod 4)`, `p ∤ mna`, and `m² ≡ −n² (mod p)`, so `ℓ0 ≡ n²(X − 1)`, `ℓ1 ≡ n²(1 − X) (mod p)` for
`X ∈ ℤ_p`; `−1` is a square, so `ℓ0` is a unit square iff `ℓ1` is. Write `b = p^k β`.

- *`k` even.* Want `x ∈ 𝔽_p`, `x ≠ ±1`, with `χ(x − 1) = 1` and `χ(2β(x + 1)) = 1`. With `s = χ(2β)` the count is
  `(p − 2 − χ(−2) − s·(χ(2) + 1))/4`, using `Σ_{x≠±1} χ(x−1) = −χ(−2)`, `Σ_{x≠±1} χ(x+1) = −χ(2)`,
  `Σ χ(x² − 1) = −1`. Since `χ(−2) = χ(2)`: if `p ≡ 1 (mod 8)` it is `≥ (p − 5)/4 ≥ 3`; if `p ≡ 5 (mod 8)` it is
  `(p − 1)/4 ≥ 1`. Lift `x` to `X`; `ℓ0, ℓ1` are unit squares and `ℓ2 = p^k·2β(X + 1)` is a square.
- *`k` odd, `p ≡ 1 (mod 8)`.* Take `X = −1 + p^j u` with `j ≥ 1`, `j ≡ k (mod 2)`, `u` a unit with `2βu` a square:
  `ℓ0 ≡ −2n²`, `ℓ1 ≡ 2n²` are unit squares (`χ(2) = χ(−2) = 1`) and `ℓ2 = p^{k+j}·2βu` is a square.
- *`k` odd, `p ≡ 5 (mod 8)`: no point.* (i) `X ∈ ℤ_p`, `X ≢ −1`: `v(ℓ2) = k` is odd. (ii) `X ≡ −1 (mod p)`
  (including `X = −1`): `ℓ0 ≡ −2n²` is a unit and `χ(−2) = −1`. (iii) `v(X) = −e < 0`: `v(ℓ0) = −e`,
  `v(ℓ2) = k − e`, of different parity. (iv) The point at infinity needs `2b` square: `v(2b) = k` odd.

### 3.6 `p = 2`
- *`4 | mn`, opposite parity.* `b ≡ 1 (mod 8)`. `X = 1`: `ℓ0 = ℓ1 = b`, `ℓ2 = 4b`, all squares.
- *Both odd, `b ≡ 2 (mod 16)`.* `X = 0`: `ℓ0 = m²`, `ℓ1 = n²`, `ℓ2 = 2b = 4·(b/2)` with `b/2 ≡ 1 (mod 8)`.
- *`n ≡ 2 (mod 4)`, `m` odd (no point).* `b ≡ 5 (mod 8)`. `X ∈ ℤ_2` odd: `ℓ0 = n²X + m² ≡ 4X + 1 ≡ 5 (mod 8)`.
  `X ∈ ℤ_2` even: `X + 1` is an odd unit, `v(ℓ2) = 1`. `X = u/2`: `ℓ0 = 2n′²u + m² ≡ 3 (mod 4)` (`n = 2n′`).
  `X = u/4`: `v(X + 1) = −2`, `v(ℓ2) = −1`. `v(X) = −e ≤ −3`: `v(ℓ0) = 2 − e`, `v(ℓ2) = 1 − e`. Infinity:
  `v(2b) = 1`. (`m ≡ 2 (mod 4)`: symmetric.)
- *Both odd, `b ≡ 10 (mod 16)` (no point).* Write `m² = 1 + 8A`, `n² = 1 + 8B`; `b/2 = 1 + 4(A + B) ≡ 5 (mod 8)` means
  `A + B` odd, so `A − B` odd and `v(a) = 3`. A point needs `ℓ2 = 4·(b/2)(X + 1)` square.
  `X ∈ ℤ_2`, `X ≠ −1`, `j = v(X + 1)`, `w = (X + 1)/2^j`: need `j` even and `w ≡ 5 (mod 8)`; `ℓ0 = n²2^j w + a`,
  `ℓ1 = m²2^j w − a`. `j = 0`: `ℓ0 ≡ w ≡ 5 (mod 8)`. `j = 2`: both unit parts `w ± a/4` must be `≡ 1 (mod 8)`, so
  `a/2 ≡ 0 (mod 8)`, contradicting `v(a) = 3`. `j ≥ 4`: `v(ℓ0) = v(a) = 3`. `X = −1`: `ℓ0 = a`, `v = 3`.
  `X = 2^{−e}u`: `e = 1`: `ℓ0 = (n²u + 2m²)/2` has `v = −1`. `e = 2`: `ℓ2` square forces `u + 4 ≡ 5`, `u ≡ 1`, and
  then `ℓ0 = (n²u + 4m²)/4` has unit part `≡ 5 (mod 8)`. `e ≥ 3`: `ℓ0`'s unit part `≡ u`, so `u ≡ 1`, and `ℓ2`'s unit
  part `≡ 5u ≡ 5 (mod 8)`. Infinity: `2b = 4·(b/2)`, `b/2 ≡ 5 (mod 8)`.

Every place is covered (§3.1 to §3.6), which proves Theorem 1. ∎

## 4. The second program (direct local solubility, no Selmer code)

`../els_D2.py` decides `D(ℚ_p) ≠ ∅` at every prime of `2mnab` by a search over `p`-adic balls in the two charts of
`ℙ¹` (exact rational arithmetic; residues outside the root residues of a ball are treated together, a ball holding
one root is decided exactly). It uses no descent or Selmer code. `els_D.py` is a slower first version (plain
subdivision); the two agree on all 1,101 coprime pairs with `m ≤ 60`. `check_law.py` compares the output with the
law and with the census.

Results: §6 below (the run on all coprime `n < m ≤ 2000`).

## 5. Prior art (searched in the repository's docs/NOVELTY.md and docs, not on arXiv for this item)

- (P5) for magic squares: Kepler71's statement, formalised as `IsMSS.edge_norm` (TOOL-02, CEN-01, Result 1b).
- Kepler71 (`RESULTS_FOR_CLAUDE_2026-09-12_G1.md` §4, as quoted in docs/NOVELTY.md LOC-10): the curve
  `u0² = F0, u4² = F4, u8² = F8` in `(u : v)` (so `X = (u/v)²` a square; a double cover of `D`) is soluble over `ℚ₂`
  exactly when the even parameter is divisible by 4, or for an odd pair when `b ≡ 2 (mod 16)`, and is empty at
  `p ≡ 5 (mod 8)` dividing `b` to an odd power. That is the same 2-adic law as (P2) and the same `p ≡ 5 (mod 8)`
  emptiness, for a covering of `D`. Theorem 1 is for `D` itself (`X` not required to be a square), so its
  sufficiency half is stronger only in that sense; the necessity halves follow from Kepler71's for `C` only in the
  other direction (`D` empty ⇒ `C` empty), so they are not implied by it.
- DES-17 is the analogue for `E_08`: `(1, 2mn, 2mn) ∈ Sel²(E_08)` exactly when `m, n` have opposite parity and no
  prime `≡ 5 (mod 8)` divides `m² − n²`.
- Not searched: arXiv, Fisher 2017/2022, Cassels 1998 for this specific statement. Expect it to be routine local
  bookkeeping.

## 6. Results of the run (5 December 2026)

`python3 -I els_D2.py lo hi` on all coprime `1 ≤ n < m ≤ 2000` (four parts, about 6 minutes each on one core),
then `python3 -I check_law.py <repo> els_a.txt els_b.txt els_c.txt els_d.txt` (`item1/check_law.out`):

- 1,216,587 ratios; direct local solubility agrees with (P5) ∧ (P2) on **all** of them (253,804 soluble,
  962,783 not; no undetermined case).
- The places where `D` fails are only `2` and primes `p ≡ 5 (mod 8)` dividing `b`, as the proof says.
- All 425 census pairs are soluble and satisfy the law.
- Among soluble ratios, `b` is a non-square modulo 7 (126,838 ratios), 17 (111,420), 31 (126,989), 47 (127,060):
  the mod-`p` clauses of `edge_norm` are independent of `D`.
