# Moonshot, 7 December 2026: the corner law for every edge ratio of one square

Written with Claude (an AI model), in a short timebox. A computation with a short argument; no person has read it;
nothing here is in Lean. Tier D at most.

## The observation

Write the edge roots of a magic square of squares (rows `z1 z2 z3 / z4 z5 z6 / z7 z8 z9`) as two Gaussian integers
`α = z2 + i·z8`, `β = z4 + i·z6`. Both have norm `2e²` (`e = z5`), so `α = (1+i)α′`, `β = (1+i)β′`, `N(α′) = N(β′) = e²`.

One square has several edge ratios: changing the sign of one root gives another magic square with the same entries.
Two of them are `(z2+z4) : (z8+z6)` and `(z2+z4) : (z8−z6)`; their `m² + n²` are, up to squares,
`|α+β|²` and `|α+β̄|²`, set by the angle between `α` and `β` and the angle between `α` and `β̄`.

Call **the corner law** the statement "every edge ratio `m : n` of a magic square of squares has `m² + n²` a square or
twice a square". In the repository it is a Lean theorem for `m ≤ 1000`
(`IsMSS.ratio_norm_sq_or_two_sq_of_le_1000`) and a computation, not a proof, for `m ≤ 15000` (`docs/COMPLETE.md`, §7).

[review_closure finding 4, applied by INT010; it replaces the original paragraph from "Reduction" to "So if the corner law holds for both ratios, then, after scaling,"]

> **Reduction.** Write alpha' = h rho, beta' = h u conj(rho) with h = gcd(alpha', beta') and u a unit (rho and
> conj(rho) are coprime because N(alpha') = N(beta')). The law at (z2+z4):(z8+z6) says N(h) is a square or twice a
> square, the law at (z2+z4):(z8-z6) says the same of N(rho); since N(h) N(rho) = e^2 these are the same condition
> (in the repository: `IsMSS.two_mul_norms_isSquare`), and it holds exactly when rho is a unit times a Gaussian square
> and h is a rational integer times a unit times a Gaussian square. Checked on 20,000 random pairs (`check2.py`, unit
> u = 1 only) and on 3,507 pairs of equal square norm with all units (`review/a_identities.py`). So if the corner law
> holds for one edge ratio of the square, then, after scaling,

(`review/a_identities.py` is `reviews/checks/closure/a_identities.py` in this repository.)

    z2 + i·z8 = (1+i)·u·(τσ)²,   z4 + i·z6 = (1+i)·u′·(τσ̄)²,   z5 = N(τ)·N(σ),

for Gaussian integers `τ, σ` and units `u, u′`. Every condition but the four corners is then automatic. With
`A = 4·arg τ` and `B = 4·arg σ`, the corners are `e²·(1 ± sin A·cos B)` and `e²·(1 ± cos A·sin B)`, so:

> **The corner law reduces the problem to the surface W:** rational angles `A, B`, each 4 times the angle of a
> Gaussian integer, with `1 ± sin A cos B` and `1 ± cos A sin B` all four rational squares.

`1 ± X` are both squares exactly when `X = sin 2ψ` for a rational angle `ψ`, so W is also:
`sin A cos B` and `cos A sin B` are both sines of twice a rational angle.

## Search of W

`search_W.py` (exact, int64) and `search_W3.py` (8-prime sieve, survivors checked exactly with Python integers):
all `τ = r + is`, `σ = p + iq` with `0 ≤ s ≤ r ≤ R`, `0 ≤ q ≤ p ≤ P` (units and conjugation cover the rest).

- Control: at `R = P = 40` all 131,200 points found rebuild as true magic squares of squares, and all are degenerate
  (3 or 1 distinct entries: the known conics). The sieve keeps exactly these 131,200.
- `R = P = 127` (68 million pairs; centre up to about `10⁹`, entries up to about `10¹⁸`): no non-degenerate point.
- `R = P = 300` (2,065,702,500 pairs, 287 s; centre up to about `3·10¹⁰`, entries up to about `10²¹`): no sieve survivor, so no
  non-degenerate point (`run_300.txt`).

This is a search of W only. It says nothing about squares outside W, and squares outside W exist only if the corner law fails.

## What it does and does not change

- It does not get past the wall. If the corner law were proved for all ratios, the problem would become: the rational
  points of W are degenerate. W is a `(ℤ/2)⁴` cover of `ℙ¹ × ℙ¹` branched along curves of bidegree (8, 8), almost
  certainly of general type, so that is again a Bombieri–Lang question, now on a smaller and more symmetric surface.
- It says where the hard part of the corner law is. A prime `≡ 5 (mod 8)` is handled for every ratio by Lean
  (`IsMSS.edge_norm`); the open case is a prime `≡ 1 (mod 8)` dividing `m² + n²` to an odd power, where the obstruction
  is global (it uses good primes that change from ratio to ratio; `COMPLETE.md` §7, test 6).
- Prior art to read before any claim: O. M. Cain, arXiv:1908.03236 (2019), studies the case where a related
  extension is the Gaussian integers, with a search method. The parametrization above may overlap with it; what
  would be new is the reason (the corner law forces the Gaussian case) and the angle form of W.

## Files

`check_reduction.py`, `check2.py` (the reduction), `search_W.py`, `search_W2.py`, `search_W3.py`, `search_W3ctl.py`,
`verify.py` (the searches and the control), `hits_40_40.json`, `run_300.txt`.
