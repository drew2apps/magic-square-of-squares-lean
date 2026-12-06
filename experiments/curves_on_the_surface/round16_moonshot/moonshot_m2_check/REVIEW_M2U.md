# Hostile review of "Theorem M2-U" (section 11 of `moonshot_m2_surfaces/MOONSHOT_M2.md`)

Written by an AI model, not read by a person. Sub-agent "m2check", 29 November 2026. Nothing here changes the census.
Object: section 11 of `experiments/research-pairing/moonshot_m2_surfaces/MOONSHOT_M2.md` and its script
`M2c_uniform.py`. All scripts of this review are in this folder (`CK2_*.py`, outputs `CK2_*.txt`); none imports
`M2c_uniform.py`. Status words: "proved" = argument written out here; "computed" = exact computation;
"tested on N" = experiment on N distinct cases.

## Verdict

**I could not break the theorem. As stated (conditional on (H1) and (H2), resp. (H1′) and (H2′)), every step of
its proof was re-derived or recomputed independently and holds.** What does not hold up is a reading that goes
beyond the statement: (H1) is *not* "a rank certificate alone". It is rank 1 **and** torsion `E_a[2]` **and**
saturation of `G` (resp. `R`) at every prime. Section 11 certifies saturation only at primes `≤ 13` (I extended
this to `≤ 19`), so "1,559 of 2,930 pairs" counts the pairs where the theorem *would* apply, not pairs closed.
Fully certified (H1) exists only at the 24 ratios where `ea_dm.py` ran. Section 11 says this itself (hole 1); the
coordinator's summary of it does not.

| item | verdict | evidence |
|---|---|---|
| 1 algebra, descent classes, "odd, no torsion term" | **holds** | CK2-1, CK2-2, CK2-3 |
| 2 inequality, direction, normalisation, K | **holds** (given Silverman's theorem as quoted) | CK2-4 |
| 3 finite lists, 24 polynomials, roots | **holds** | CK2-5, CK2-6 |
| 4 direct attack on the conclusion | **no counterexample**; the test is weaker than it looks | CK2-7 |
| 5 (H1) in practice | **gap in the use, not in the theorem** | CK2-8 |

## Findings

**CK2-1 (step (1) of the proof; proved: sympy identities in `ℤ[m, n, t]`, `CK2_algebra.py`, 26 of 26 hold).**
From the definitions of `G1_FULL_SYSTEM.md` ("The system": `F0 = m² + n²t²`, `F8 = n² + m²t²`, `F4 = S(t² + 1)/2`,
each of which must be a square at a magic square, together with `L`, `U`) and of `ea_dm.py`:
`φ1`, `φ2` map `C` to `E_a`; `X(φ1)·X(φ2) = c²`; with `e = (−c, −2Sm⁴, −2Sn⁴)`:
`X(φ1) − e = (4m²n²·F4, 2Sm²·F0, 2Sn²·F8)` and `t²(X(φ2) − e) = (4m²n²·F4, 2Sm²·F8, 2Sn²·F0)`. So where the three
forms are non-zero squares, **both** points have the class `(1, 2S, 2S)` in **all three** coordinates: `(1, 2, 2)`
on the square type, trivial on the twice-square type. `G = (c, 2ck³)` has `X(G) − e = ((2kmn)², 2(k²m)², 2(k²n)²)`:
class `(1, 2, 2)`. `G_d = 2R` with `R = (s1s2 + s1s3 + s2s3, (s1 + s2)(s1 + s3)(s2 + s3))`,
`(s1, s2, s3) = (2kmn, 2km², 2kn²)`: a rational point at every twice-square ratio, not only over `ℚ(T)`.
The theorem's hypothesis is "the three forms are squares individually"; a magic square gives exactly that (and
more), so the theorem applies to magic squares. Under (H1), `2E(ℚ) = ⟨2G⟩`, hence `P = aG` with `a` odd and no
torsion term; under (H1′), `2E(ℚ) = ⟨G_d⟩`, hence `P = bG_d` with `b` **any** integer. That is why no parity
condition appears on the twice-square type: the parity is already spent (in units of `R` the multiples are
even). Scaling `(m, n) → (s²m, s²n)` acts by `X → s¹²X`, `c → s¹²c`, so specialising the family at `T = r/s` is
consistent with the integral ratio.

**CK2-2 (torsion; proved for order 4, computed for the rest).** `(e_i, 0) ∈ 2E_a(ℚ)` needs `e_i − e_j`, `e_i − e_k`
both squares. `e1 − e2 = 2Sm²(m² − n²)`, `e1 − e3 = −2Sn²(m² − n²)`, `e2 − e3 = −2S²(m² − n²)`: for `e1` the signs
differ; for `e2`, `e3` one needs `S` and `2|m² − n²|` squares, but on the twice-square type `S` is not a square and
on the square type `m² − n²` is odd. **So `E_a(ℚ)` has no point of order 4 at any exceptional ratio.** Points of
order 3 are not excluded by an argument: `elltors` gives `(ℤ/2)²` at all 5,860 ratios with `r ≤ 120`
(`CK2_table.txt`), and the gcd of `#E(F_q)` is 4 at all 1,835 ratios with rank bound 1 (`CK2_h1.txt`).

**CK2-3 (2-saturation on the square type is automatic; proved).** With `D = m² − n²` and `S` a square the classes
of the 2-torsion are `(−1, 2D, −2D)`, `(−2D, 1, −2D)`, `(2D, 2D, 1)`; the class `(1, 2, 2)` of `G` differs from each
(first, second, third coordinate) and from the trivial class. So at **every** square-type ratio
`G ∉ 2E_a(ℚ) + E_a[2]`; with CK2-2, `G` has infinite order there. On the twice-square type the same for `R` is
only computed: 986 of 986 ratios with rank bound 1.

**CK2-4 (step (2); direction proved, normalisation tested on 20 ratios, `K` recomputed at 5,860; `CK2_heights.py`,
`CK2_table.py`).** Direction: `ĥ(P) − ĥ(P′) ≤ (h(X(P)) + U) − (h(X(P′)) − B)` and `|h(c²/x) − h(x)| ≤ 2 log c`
(elementary; 0 violations on 2,000 random rationals). Normalisation: PARI's `ellheight` is
`lim h(X(2ᵏP))/4ᵏ` (`|h(X(64P))/4096 − ĥ(P)| ≤ max(B, U)/4096` at 20 of 20); `B`, `U` are Silverman's bounds
doubled, which is the matching normalisation. My own transcription of the formula agrees with
`exact_last_pair.height_bounds` to 0.01 at 20 of 20. `−U ≤ h(X(jP)) − j²ĥ(P) ≤ B` for `j = 1..12`: 240 of 240
(the difference reaches `0.39·B` above and `0.16·U` below, so the bounds are not vacuous, but this test alone
cannot exclude an error by a factor 2 in `B`). `K` recomputed independently: square type `[35.69, 37.06]` on 849
ratios, twice-square type `[17.09, 20.00]` on 986, **1,559 of 2,930 pairs**: identical to
`M2c_uniform_data.txt`. With the wrong normalisation `K` would be about 73 and 38, and the theorem would be empty;
it is not the case. Margins: 48 against 37.1, 24 against 20.0.
*Source check.* Silverman 1990 was not opened as a paper: the AMS page shows only the abstract; a scan read
through the fetch tool gave the constants 0.973 and 1.07, the integrality hypothesis, and "Silverman's `ĥ` is half
the limit" (so doubling is right), but the coefficients of `μ(E)` were garbled. The doubled constants 1.946 and
2.14 were reported by the same tool from Cremona–Prickett–Siksek, Section 10 (Theorem 15). The coefficients the
repository uses for `μ` (`1/12, 1/12, 1/2, 1/2`) are what I remember; memory is not a source.

**CK2-5 (step (4); computed by a second method, `CK2_polys.py`; and ratio by ratio, `CK2_h1.py` part D).**
- Lists regenerated from the inequalities over `a, b < 200`: 7 and 17 pairs, the same as section 11. Signs and
  `a′ = −a` are covered because `X(−P) = X(P)`; `|a| = |a′|` is step (3) (`X² = c²`, `t = ±1`); `b = 0` or `b′ = 0`
  is `t = ∞` or `0`.
- `X(aP)` from division polynomials evaluated at the section (not `ellmul`), checked against my own
  chord-and-tangent arithmetic with Fractions at `T0 = 3/2, 5/2, 7/4` (69 of 69 comparisons). All 24 polynomials
  are non-zero; **all 24 degrees equal those of `M2c_uniform_sections.txt`**.
- Roots by reduction mod `p` instead of `nfroots`: square type `F = T⁴(T − 1)⁴(T + 1)⁴·F1` with `F1` free of
  roots mod `p` (`p = 7, 19, 7, 43, 19, 7, 7`); twice-square type `F` free of roots mod 3 for all 17. So the
  rational roots are exactly `0, ±1` (bad fibres) and none: as claimed.
- Per ratio, exact rationals, all 1,835 ratios with rank bound 1: `X(aP)·X(a′P) = c²` in **0 of 22,705** tests;
  `X(aG)/c` is a square only for `a = 1` (849 of 849), and `X(bG_d)/c` never for `1 ≤ b ≤ 12`.
- Small completion of the written proof (not an error): `X_{aG}(T0)` is finite because `aG(T0) ≠ O` (`G(T0)` has
  infinite order under (H1)) and numerator and denominator are coprime in `ℚ[T]`.

**CK2-6 (a congruence section 11 does not use; proved given that reduction is a homomorphism on the points of
non-singular reduction of an integral Weierstrass model; tested on 11,832 cases, `CK2_extra.py` X2).** At every
twice-square ratio `m² ≡ n² ≡ 1`, `c ≡ 1 (mod 3)` and the model is `Y² ≡ (X + 1)³`; its non-singular points over
`F_3` are `O, (0, ±1)`, generated by `G_d`. So `v₃(X(bG_d)) ≥ 1` for `3 ∤ b` and `< 0` for `3 | b`, and
`X(bG_d)·X(b′G_d) = c²` forces exactly one of `b, b′` divisible by 3. This removes 7 of the 17 pairs without any
polynomial, and it is why all 17 polynomials have no root mod 3. Offered as a cross-check, not as a replacement.

**CK2-7 (direct attack; tested, `CK2_search.py`, `CK2_extra.py` X3).** Complete search of `t = u/v`, height
`≤ 10⁶` (asked: `10⁴`), at all 5,860 exceptional ratios with `r ≤ 120` (1.79·10⁹ candidates after the exact
reduction "`F4` square ⇔ `(u, v)` on a conic"; lists cross-checked against brute force to `10⁴`):
- rank bound 1 (849 + 986 ratios): **no non-degenerate `t` with `F0, F8, F4` squares**. The theorem survives.
- rank bound 2 and `≥ 3` (4,025 ratios): **none either**. So the requested positive control from nature does
  not exist in this range: I found no ratio at all, of any rank, with a non-degenerate `t`.
- The curve `C` itself: no non-degenerate point of height `≤ 3000` on 120 curves (`hyperellratpoints`), and none
  among 133,812 combinations of `ellrank`'s points on 117 curves of rank `≥ 2`.
- Controls that the tools find things: degenerate `t` at 5,860 of 5,860; C scan = Python scan on a box (4,574
  hits, 4 non-trivial); planted point on a twist found at 120 of 120.
Consequence, stated plainly: this search cannot tell M2-U from the bolder guess "no such `t` at any exceptional
ratio". It fails to refute; it does not confirm the role of the rank hypothesis.

**CK2-8 ((H1) in practice; the gap).** What is certified where:
- rank `≤ 1`: PARI's `ellrank` upper bound (not the repository's exact descent), 1,835 ratios;
- torsion: CK2-2;
- saturation: `ℓ = 2` (descent class) and `ℓ = 3, 5, 7, 11, 13, 17, 19` (a prime `q < 20000` with `ℓ ∥ #E(F_q)` and
  `(#E(F_q)/ℓ)·P ≠ O`), **1,835 of 1,835**, no exception (`CK2_h1.txt`, part S-all; the 30 asked for are part S);
- saturation at `ℓ > 19`: **nowhere outside `ea_dm.py`'s 24 ratios.** It needs a lower bound for the height of
  non-torsion points, which is the expensive part of `ea_dm.py` (its steps (5), (6)), not step (7).
So M2-U replaces `ea_dm.py`'s step (7) by two fixed lists; it does not remove the per-ratio height work. The
sentence "closes a ratio by a rank certificate alone" is not supported. If `G = N·G0` with `N ≥ 23`, the proof
gives only `|a² − a′²| ≤ N²K` for multiples of `G0`, and nothing was computed for that case, here or in section 11.

## Suggested corrections to section 11 (none changes the theorem)

1. State in the theorem that (H1) contains three certificates (rank, torsion, saturation at all primes), and in
   "Numbers" call the 1,559 "pairs where (H2) holds and (H1) is certified except saturation above 13 (19 here)".
2. Torsion can be weakened to "no point of order 3" (CK2-2), and 2-saturation dropped on the square type (CK2-3).
3. Add the finiteness remark of CK2-5 to step (4).
4. (H2) is checked in floating point; a certificate needs an enclosure of `ĥ(G)` (the margin is large).

## Not checked

The Shioda heights 2, 4, 1; Tate's limit and "`limsup K ≤ 41`"; the hand proof of `82·log M + C` (only tested: 0
violations at 5,860 ratios, slack `≥ 22`); the sample `120 < r ≤ 500`; `ea_dm.py` and the routines it imports;
the correctness of PARI's `ellrank` bounds; Lean's `partner_forms`; Silverman's paper beyond the fetch tool's
reading; injectivity of the 2-descent map and the reduction homomorphism (standard, quoted); ratios with
`r > 120`; Sage over a function field (not used; the second method was division polynomials plus Fractions).
