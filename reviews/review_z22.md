Written by an AI model (z22), not read by a person.

# z22 report: review of experiments/research-pairing/sunit_theorem/ (Theorem S)

Started: Sat Nov 28 05:42:27 UTC 2026

## 1. Re-run of the bundle's check

- `python3 -I experiments/research-pairing/sunit_theorem/sunit_check.py` (only prints; read first): 1.8 s here,
  output identical to the committed `sunit_check.txt`, ends `# matches`.
- [nit] `sunit_check.py:3`: the docstring announces check "(2) The six-term equation is the Lucas condition"; no
  code checks it and no line (2) is printed. (It is a one-line identity: `y + 1/y = 2x/e²`.)
- [nit] `sunit_check.py:23-34`, `SUNIT_THEOREM.md:77-78`: check (3) cannot fail. `den = 2e²`, so `den // gcd(...)`
  divides `2e²` and its primes are primes of `2e` by construction. The support claim itself is a triviality
  (`N(g) = 2e²`), so nothing is lost, but the line should not be presented as evidence. The count 160 is right
  (recomputed independently, below).
- Independent search (my code `z22/indep_search.py`: representations of `2e²` built from the Gaussian
  factorisation of `e`, cross-checked against brute force for `e ≤ 1500`): 0 seven-square configurations
  `e², e² ± a, e² ± b, e² ± (a+b)` (a, b, a+b ≠ 0, primitive or not) for `e ≤ 300000` (21 s). Agrees with the
  bundle's 0 for `e ≤ 3000`. The completeness of the bundle's search is right: if `|a|, |b|, |a+b|` lie in the set
  `X` of positive `x` with `e² ± x` squares, one of the three is the sum of the other two, so searching
  `x1 ≤ x2`, `x1 + x2 ∈ X` in positive values (with `x1 = x2` allowed) is complete.

## 2. Step-by-step check of the proof (my derivation first, then compared with the note)

Restated claim (Theorem S). `S` finite set of primes, `r = #{p ∈ S : p ≡ 1 mod 4}`. Count, up to multiplication by
`λ² ∈ ℚ^{×2}`, the rational triples `(c, a, b)` with `a, b, a + b ≠ 0`, the seven numbers `c, c ± a, c ± b,
c ± (a + b)` rational squares, and every prime of `e = √c` in the primitive scaling in `S`. Claim: at most
`2·exp(30^15(3r + 1))`.

**Primitive scaling.** For `λ ∈ ℚ_{>0}`, `λ²v` is integral with no common square factor iff for every `p`,
`2v_p(λ) ∈ {−m_p, −m_p + 1}` (`m_p` = least valuation of the seven numbers); exactly one even value: the scaling is
unique. Since the seven numbers are squares, "no common square factor" = "gcd 1". `c ≠ 0` (else `±a` both squares,
`a = 0`). Holds.

**Step 1.** `p ≡ 3 (mod 4)`, `p | e` ⇒ `p | s_x, t_x` for all `x` ⇒ `p²` divides the seven: correct.
- [fix] `SUNIT_THEOREM.md:35`, `:27`: the prime 2 is not treated, yet line 27 says "every prime dividing `e` is
  `≡ 1 (mod 4)` (step 1)". Missing argument: if `2 | e`, `s_x² + t_x² = 2e² ≡ 0 (mod 8)` forces `s_x, t_x` even
  for all three `x`, so `4` divides the seven. So `e` is odd, `s_x, t_x` odd.
- The group. `N(g_x) = 2e²` with `e` odd gives `g_x = (1 + i)h_x`, `N(h_x) = e²`, and
  `y_x = g_x²/(2e²) = i·(h_x/e)²`. With `h_x = u·∏ π_j^{α_j} π̄_j^{2k_j − α_j}` (`p_j^{k_j} ‖ e`, `u` a unit):
  `y_x = ±i·∏ (π_j/π̄_j)^{2(α_j − k_j)}`. So `y_x` lies in `Γ_S = {z ∈ ℚ(i)^× : |z| = 1, z an S-unit}`, and in fact
  in the coset `i·Γ_S²` (exponents even, torsion part `±i`). `Γ_S = ⟨i⟩ × ∏⟨π_j/π̄_j⟩ ≅ ℤ/4 × ℤ^r`: a norm-one
  S-unit has `v_π = −v_π̄` at split primes, `v = 0` at inert ones and at `1 + i`; the `π_j/π̄_j` are independent by
  unique factorisation. Rank exactly `r`; the torsion `μ₄` does not count in ESS's rank (below). The note's
  "Γ has rank r" holds; its "Not done" item "the rank ... is taken as r" can be removed. Tested:
  `z22/r1_check.py` (iii), `y = ±i·ρ^{even}` on 282 points.
- `Re y_x = (t² − s²)/(2e²) = x/e²`: correct. `y_x` does not depend on the scaling; the primitive scaling is used
  only to fix the prime set of `e`.

**Step 2, (U).** `y + y⁻¹ = y + ȳ = 2x/e²`; (U) is `2(a + b − (a + b))/e² = 0`. Correct (an identity).

**Step 3.** Terms `T1..T6 = y_a, y_a⁻¹, y_b, y_b⁻¹, −y_c, −y_c⁻¹`, all of modulus 1; conjugation permutes them in
pairs. Since the total vanishes, a vanishing proper subsum of size 4 or 5 has a vanishing complement of size 2 or 1,
so sizes 1, 2, 3 suffice; and "non-degenerate" for `X1 + … − X5 = 1` (no non-empty subset of the five vanishes)
is exactly "no proper non-empty vanishing subsum of the six".
- Size 1: modulus 1.
- Size 2, all 15 pairs: `T_i = −T_j` gives, on real parts, `a = 0` (T1,T2), `b = 0` (T3,T4), `a + b = 0` (T5,T6),
  `a = −b` (any of T1,T2 with T3,T4), `b = 0` (T1,T2 with T5,T6), `a = 0` (T3,T4 with T5,T6). All excluded by
  `a, b, a + b ≠ 0`. The note's grouping covers the same 15 pairs. Holds.
- Size 3, any three terms, mixed `y`/`y⁻¹` of different `x` included: `u + v + w = 0`, `|u| = |v| = |w| = 1` ⇒
  `|1 + v/u| = 1` ⇒ `v/u = e^{±2πi/3}`; `v/u ∈ ℚ(i)`, `ζ₃ ∉ ℚ(i)`. Holds.
- Coinciding terms (`y_a = y_b`, i.e. `a = b`; or `y_c = −y_a`, i.e. `b = −2a`) create no vanishing subsum
  (`2y ≠ 0`) and ESS counts tuples, not distinct terms, so they are simply counted. These are the five-squares-in-AP
  configurations `c, c ± a, c ± 2a`, impossible anyway (Euler/Fermat), so they cost nothing.
- Which hypotheses: only `a, b, a + b ≠ 0`. For a magic square of nine distinct squares in Lucas form these follow
  from `c ≠ c + x`, `c ≠ c + y`, `c ≠ c + (x + y)`. Holds.

**Step 4.** `X = (y_a y_c, y_c/y_a, y_b y_c, y_c/y_b, y_c²)` with `X1 + X2 + X3 + X4 − X5 = 1`: correct algebra.
- [fix] `SUNIT_THEOREM.md:55`: the group must be fixed before counting: `G = φ(Γ_S³)` with
  `φ(y_a, y_b, y_c) = (y_a y_c, y_c/y_a, y_b y_c, y_c/y_b, y_c²)`, a homomorphic image of `Γ_S³`, so
  `rank G ≤ 3r` (torsion contributes nothing; `ker φ` is finite, so the rank is exactly `3r`). As written ("a
  point of a subgroup ... of rank at most 3r") a reader can take the group to depend on the solution.
- ESS applies with `K = ℚ̄ ⊃ ℚ(i)` (the theorem asks `K` algebraically closed of characteristic 0), `n = 5`,
  coefficients `(1, 1, 1, 1, −1)`; `(6·5)^{15} = 30^{15}`; the bound is increasing in the rank. Holds.
- Back-passage: `X5` gives `y_c` up to sign, then `y_a = X1/y_c`, `y_b = X3/y_c`; the two choices give
  `(a, b)/e²` and `−(a, b)/e²`, and `(c, a, b)` up to scaling is determined by `(a/c, b/c)`. Every triple yields at
  least one non-degenerate `X ∈ G` (any choice of the signs of `s_x`), and each `X` comes from at most two triples.
  So `#triples ≤ 2·#X`. Holds. (The count is of ordered triples: one configuration gives 12 triples
  `(a, b)`, `(b, a)`, `(a + b, −a)`, …, with signs; an upper bound, so harmless.)
- Corollary for magic squares: square ↦ `(c, x, y)` is injective; primitivity of the nine entries and of the seven
  coincide (if `p` divides the seven it divides `a, b`, so all nine). Holds.

**Verdict on Theorem S: holds, given ESS Theorem 1.1 (tier E), with two presentation gaps ([fix] above: the prime
2 in step 1; the fixed group in step 4).** No mathematical error found.

Other sentences of `SUNIT_THEOREM.md`:
- [nit] `:65-69` "each `y` in a fixed coset of the squares of `T(ℚ)`; the cosets are what the repository calls
  tuples": for the `y` of step 1 all four `y_x` lie in the same coset `i·T(ℚ)²` (shown above), so the cosets cannot
  distinguish anything in this normalisation; the identification with the repository's tuples is not argued and I
  did not check it. Replace by: "each `y_x` lies in `i·T(ℚ)²` (`y_x = i(h_x/e)²`, `h_x = g_x/(1 + i)`); the relation
  with the tuples of the repository is not worked out here."
- [nit] `:28-29` (G1 coordinates, `F4 = 2(m² + n²)(u² + v²)`): plausible (primes of the primitive `e` are among the
  odd primes of `F4`), not checked here.
- [fix] `:70-73` and `ROUND7_NOTES:126-128`: the "smallest case" `r = 1` is settled below (none at all, for seven
  squares, any exponent); the count of representations (`∏(2k_j + 1) ≥ 9`, so two primes or `p⁴`) is right for
  nine distinct squares (classes with `s ≠ t`: `(∏(2k_j + 1) − 1)/2`, four needed); for seven squares three are
  needed (`p³` or two primes). Both classical in substance (MathPages kmath417: `2e²` a sum of two squares in four
  ways).
- [fix] `:4-6`, NOTES.md:11 "Proved here: steps 1 to 4": under the brief's rule this is a written proof resting on a
  quoted theorem, i.e. tier C after review, not "proved"; the header "Tier D" is too low for the proof and too high a
  word ("proved") for the status. Replacement below.

## 3. The quoted theorem (Evertse–Schlickewei–Schmidt)

Read through summarising fetch tools only (a direct `curl` of arxiv.org was refused by the proxy, 403; not retried),
twice by me (arXiv:math/0409604v1 PDF; the copy `00-equation.pdf` on Evertse's Leiden home page) and once by the
prior-art agent; the three readings agree:
- `K` algebraically closed of characteristic 0; `Γ ⊂ (K^×)^n` of finite rank `r`, meaning a finitely generated
  `Γ₀ ⊂ Γ` of rank `r` with `Γ/Γ₀` torsion (so torsion is allowed and free);
- non-degenerate: `Σ_{i∈I} a_i x_i ≠ 0` for every non-empty `I ⊂ {1..n}` (the abstract says "proper subsum"; same
  thing, the full sum is 1);
- Theorem 1.1: at most `A(n, r) = exp((6n)^{3n}(r + 1))` non-degenerate solutions, for any `a ∈ (K^×)^n`;
- the paper's remark: for `Γ′ ⊂ K^×` of rank `r′`, `(Γ′)^n` has rank `nr′` (so the note could also have used rank
  `5r`; its `3r` is sharper and correct); a remark (David–Philippon) improves the bound to `exp((r+1)exp(c₁n))`.
- Journal: the files carry no journal line ("Received August 8, 2000"); "Ann. of Math. 155 (2002)" is from the
  prior-art agent's search results, not from a page read. Page numbers not confirmed.
- [nit] A sharper published bound exists: Amoroso–Viada, Duke Math. J. 150 (2009), Theorem 6.2,
  `(8n)^{4n⁴(n + ρ + 1)}` (as quoted by arXiv:2502.07100 and arXiv:2610.07227, search snippets only; the paper not
  opened). With `n = 5`, `ρ = 3r`: `40^{2500(3r + 6)}`. Optional; the referee would expect it.

## 4. Prior art: what is new, what is classical, what is weaker

Searches (WebSearch, 7 queries; pages fetched: MathPages kmath417 twice, Wikipedia "Magic square of squares",
Cilleruelo–Granville arXiv:math/0608109, ESS twice), plus the Kepler71 notes read locally
(`/home/claude/indep_review/kepler71/`).
- **Classical, should be cited:** step 1's fact (in a primitive square every prime of the centre's root is `≡ 1
  mod 4`): MathPages kmath417 (primes `4k − 1`), Rabern 2017 as listed on Wikipedia, Woll arXiv:1809.03067
  Theorem 3.1 (snippet), OEIS A375361 comment (snippet; also for seven squares). The parametrisation of three-term
  progressions of squares by rational points of `x² + y² = 2` (Conrad's notes; Cilleruelo–Granville §8). The
  reduction of S-points of the norm-one torus of `ℚ(i)` to S-units, and ESS itself.
- **The configuration is Brunori's question.** For each integer `e`, configurations `e², e² ± x` (x ∈ {a, b, a+b})
  are exactly triples of Pythagorean triangles with hypotenuse `e` and `P₁Q₁ + P₂Q₂ = P₃Q₃` (legs
  `P, Q = (t ± s)/2`, `x = 2PQ`): formal-conjectures #8274 as encoded in `brunori/search.py` and run 13's
  `Brunori.lean` (report `l1.md`; the issue page itself not readable here: GitHub API access to that repository is not
  enabled in this session). So Theorem S says: for each `S`, Brunori's statement fails for at most
  `2·exp(30^15(3r + 1))` primitive hypotenuses composed of primes of `S`. It is also the pattern "seven squares on
  three lines through the centre" of a 3×3 magic square; the one known seven-square magic square (centre `425²`)
  has only two full lines through the centre (checked exactly here), so it is not of this pattern. My search: no such
  configuration for `e ≤ 10⁶` (72 s, `z22/search_1e6.txt`); run 13's `l1` found none for `c ≤ 20000`.
- **Not found anywhere (same as the note):** a unit equation with more than two terms applied to magic squares of
  squares or to Brunori's question; finiteness for a centre (hypotenuse) supported on a fixed `S`; a bound uniform in
  `r`. Cilleruelo–Granville use Faltings, Bombieri–Lang and abc, not unit equations (as read). The closest:
  Kepler71's cell statements (FABLE Lemma 1, effective, one cell over the centre an S-unit, the same Gaussian
  element of norm 2; Theorem 1 and THEOREM_INFINITY §3 C, Faltings, ineffective, not uniform). Neither implies the
  other formally: Kepler71's hypothesis is on `u/e` for a cell root `u` (a prime of `e` can be invisible there when it
  divides that cell's pair, which primitivity allows for one line), Theorem S's is on `e` alone, needs only seven
  squares, and is uniform in `r`; in the common case (primes of `e` and of the cell roots in `S`) Theorem S gives the
  stronger conclusion. It is a direct application of ESS; a number theorist would call it routine but I found it
  nowhere. No "first" claim.
- **Weaker than / beside it:** MathPages kmath417 (unrefereed) states, as a consequence of its Proposition 1 (a
  centre "expressible as a sum of two squares in no more than four distinct ways" fails the outer sums), that the
  centre's root of a nine-square magic square has more than two distinct primes `≡ 1 (mod 4)`; that would be
  non-existence for `r ≤ 2` for nine squares, far stronger than Theorem S there. As read (tool summary, proof text
  not returned), the proposition covers only `≤ 4` representations, which does not cover e.g. `e = p²q`; so the
  consequence as stated does not follow from the proposition as stated. Cite it, with that caveat; do not rely on it.
  Theorem S is ineffective (except `r ≤ 1`, section 5) and says nothing about all squares.

## 5. Sharpening: the case r ≤ 1 is empty (written proof, elementary, effective)

**Lemma R1.** Let `c ≥ 1` be an integer with at most one prime factor `≡ 1 (mod 4)`. There are no integers `a, b`
with `a, b, a + b ≠ 0` such that `c² ± a`, `c² ± b`, `c² ± (a + b)` are all squares. Equivalently: no three
Pythagorean triangles with hypotenuse `c` (legs positive, two of them may coincide) have leg products with
`P₁Q₁ + P₂Q₂ = P₃Q₃`; Brunori's statement (#8274) holds for every such hypotenuse.
**Corollary.** Theorem S holds with bound 0 when `r ≤ 1`: no rational seven-square configuration (so no magic
square of squares) has a primitive centre `e²` with `e` a prime power or 1.

*Equivalence.* For each `x ∈ {|a|, |b|, |a + b|}` write `c² − x = s²`, `c² + x = t²`, `0 ≤ s < t`; `s ≡ t (mod 2)`;
`P = (t + s)/2`, `Q = (t − s)/2` are positive integers with `P² + Q² = c²`, `2PQ = x`; and one of `|a|, |b|,
|a + b|` is the sum of the other two. Conversely triangles give such `x`.

*Proof.* Write `c = m·p^k` with `m` free of primes `≡ 1 (mod 4)` (if `c` has none there is no triangle at all).
(1) In any triangle `(P, Q, c)`, `m | P` and `m | Q`: a prime `q ≡ 3 (mod 4)` dividing `P² + Q²` divides `P` and
`Q`; `4 | P² + Q²` forces `P, Q` even; induct. So `(P/m, Q/m, p^k)` is a triangle.
(2) A triangle with hypotenuse `p^k` is `p^j` times a primitive one with hypotenuse `p^{k−j}`, `0 ≤ j < k`. A
primitive triangle with hypotenuse `p^n` (`n ≥ 1`) is unique up to swapping the legs: `P + iQ` has norm `p^{2n}`
and is not divisible by `p = ππ̄`, so it is a unit times `π^{2n}` or `π̄^{2n}`. And `p ∤ PQ` (if `p | P` then
`p | Q`).
(3) So the leg products of the triangles with hypotenuse `c` are `Y_j = m²p^{2j}w_{k−j}`, `0 ≤ j < k`, with
`p ∤ w_n`: `v_p(Y_j) = 2j`, and `Y_j` depends only on `j`.
(4) `Y_{j1} + Y_{j2} = Y_{j3}`: if `j1 < j2`, the left side has valuation `2j1`, so `j3 = j1`, `Y_{j3} = Y_{j1}`,
`Y_{j2} = 0`; if `j1 = j2 = j`, `v_p(2Y_j) = 2j` (`p` odd), so `j3 = j` and `Y_j = 2Y_j`. Both impossible. ∎

*The same proof in the note's language* (the valuation argument of item 6 of the brief, with the extra fact that
makes it close): for `e = p^k`, `y_x = ±i·ρ^{n_x}`, `ρ = π/π̄`, `n_x` even (section 2). Not all `n_x = 0` (else
`Re y_x = 0`, `x = 0`). Let `M = max |n_x| ≥ 2`. At `π̄`, `v(ρ) = −1`; the terms of (U) of valuation `−M` are one
term `±i·ρ^M` for each `x` with `|n_x| = M`, all others have valuation `≥ −M + 2`. So their coefficient sum
`i·m'`, `m' ∈ ℤ`, `|m'| ≤ 3`, is divisible by `π̄`, so `p | m'`, so `m' = 0` (`p ≥ 5`), which is a vanishing subsum of
two terms, excluded by step 3. "The minimum is attained twice" alone does not suffice; what closes it is that, with
one prime, the leading coefficients are Gaussian units (here `±i`), whose short sums have norm `≤ 9`.

Status: a written proof with no computational step; classical ingredients only (unique factorisation in `ℤ[i]`).
Tier C if accepted. Tests (`z22/r1_check.py`, exact, 2.1 s, ends `# matches`, output `z22/r1_check.txt`):
(i)-(ii) 2,840 hypotenuses `m·p^k` (`p ≡ 1 mod 4` below 400, `k ≤ 14/8/5`, ten multipliers `m`): every triangle
of the Gaussian form with `v_p = 2j`, `k` distinct leg products, no sum relation; (iii) the unit-circle form on 282
points; (iv) brute force over legs for the 2,659 hypotenuses `c ≤ 3000` with at most one prime `≡ 1 (mod 4)`: no
relation; (v) hypotenuses with two such primes have more products (65: 4, 5525: 22), not covered. No source found
for Lemma R1 (no search hit on prime-power hypotenuses); it is easy enough that it may be known. No "first" claim.

**r = 2 (did not close; spent about 25 minutes).** For each prime `p_j` of a primitive `e`, the maximum
`|n_{x,j}| = 2k_j` is attained by at least two `x` (equivalently: `p_j` divides `gcd(s_x, t_x)` for at most one
`x`; elementary: two such `x` give `p_j² | x` for both, hence for the third). With two primes the leading terms at
`π̄_1` are `±i·ρ_1^{M}ρ_2^{m}`, which differ by powers of `ρ_2`; two of them must satisfy `ρ_2^d ≡ ±1 (mod π̄_1)`
for an even `d ≠ 0`, a congruence that can hold. So the valuation argument gives conditions, not a contradiction, and
a proof for `r = 2` needs more (per pair `(p, q)` a Skolem-type `p`-adic argument might work; nothing uniform seen).

## 6. Exact replacement text

`SUNIT_THEOREM.md` lines 3-10 (header):
> Written by an AI model, not read by a person. Tier C: a written proof resting on a quoted theorem (tier E); not
> counted. Derived by the coordinator on 27 November 2026; reviewed by a separate AI agent (z22, run 13): holds
> given the quoted theorem; two gaps of presentation fixed (the prime 2 in step 1, the fixed group in step 4); the
> case `r ≤ 1` added by the review (Lemma R1, elementary). The theorem of Evertse, Schlickewei and Schmidt was read
> only through summarising fetch tools (arXiv:math/0409604 twice, the copy on Evertse's home page once; the three
> readings agree on the hypotheses and the constant). No source was found for Theorem S (the prior-art agent's
> searches and seven more by z22). The seven-square configuration is that of Brunori's question
> (formal-conjectures #8274): three Pythagorean triangles with hypotenuse `e` and leg products
> `P₁Q₁ + P₂Q₂ = P₃Q₃` (`x = 2PQ`). Closest prior art: [keep the Kepler71 sentence of lines 7-10].

Statement, append after line 20:
> When `r ≤ 1` there are none (Lemma R1).

Line 27:
> - In a primitive solution `e` is odd and every prime dividing `e` is `≡ 1 (mod 4)` (step 1; classical:
>   MathPages kmath417, Woll arXiv:1809.03067 Theorem 3.1), so nothing is lost by the condition on `S`.

Step 1, from "A prime `p ≡ 3 (mod 4)`" to the end of the step:
> A prime `p ≡ 3 (mod 4)` dividing `e` divides `s_x` and `t_x` for all three `x`, so `p²` divides all seven
> numbers: excluded. If `2 | e`, then `s_x² + t_x² ≡ 0 (mod 8)` forces `s_x, t_x` even for all three `x`, and `4`
> divides all seven: excluded. So `e` is odd and its primes are `≡ 1 (mod 4)`. Put `g_x = t_x + i·s_x` and
> `y_x = g_x²/(2e²)`. Then `|y_x| = 1` and `Re y_x = (t_x² − s_x²)/(2e²) = x/e²` (`sunit_check.py`, part 1).
> Since `N(g_x) = 2e²` with `e` odd, `g_x = (1 + i)h_x` with `N(h_x) = e²`, and
> `y_x = i·(h_x/e)² = ±i·∏_j (π_j/π̄_j)^{2(α_j − k_j)}` (`p_j^{k_j} ‖ e`, `p_j = π_jπ̄_j`, `α_j = v_{π_j}(h_x)`).
> So `y_x` lies in the group `Γ` of norm-one `S`-units of `ℚ(i)`,
> `Γ = ⟨i⟩ × ∏_{p_j ∈ S, p_j ≡ 1 (4)} ⟨π_j/π̄_j⟩ ≅ ℤ/4 × ℤ^r` (a norm-one `S`-unit has opposite valuations at `π`
> and `π̄` and valuation 0 at inert primes and at `1 + i`; the `π_j/π̄_j` are independent by unique
> factorisation). `Γ` has rank `r` and does not depend on the solution.

Step 4, whole:
> Step 4 (count). Multiply (U) by `y_c`: `X1 + X2 + X3 + X4 − X5 = 1` with
> `(X1, …, X5) = φ(y_a, y_b, y_c) = (y_a y_c, y_c/y_a, y_b y_c, y_c/y_b, y_c²)`. `φ` is a homomorphism
> `Γ³ → (ℚ(i)^×)^5` with finite kernel, so every solution lies in the fixed group `G = φ(Γ³)` of rank `3r`
> (torsion does not count: the rank in the theorem is that of a finitely generated subgroup with torsion quotient).
> By step 3 the solution is non-degenerate. Theorem 1.1 of Evertse, Schlickewei and Schmidt (for `K` algebraically
> closed of characteristic 0, `Γ ⊂ (K^×)^n` of rank `ρ` and `a ∈ (K^×)^n`, the equation
> `a_1X_1 + … + a_nX_n = 1` has at most `exp((6n)^{3n}(ρ + 1))` solutions in `Γ` with no vanishing non-empty
> subsum), with `K = ℚ̄`, `n = 5`, gives at most `exp(30^15(3r + 1))` values of `(X1, …, X5)`. Each determines
> `y_c` up to sign, then `y_a = X1/y_c`, `y_b = X3/y_c`, hence `±(a/e², b/e²)`; every triple gives at least one
> such value. So at most two triples up to scaling per value. ∎ (Amoroso–Viada, Duke Math. J. 150 (2009),
> Theorem 6.2, as quoted by later papers and not read here, would give `40^{2500(3r + 6)}`.)

Lines 65-69, the sentence on cosets: replace "each `y` in a fixed coset of the squares of `T(ℚ)`; the cosets are
what the repository calls tuples" by
> each `y_x` in `i·T(ℚ)²` (`y_x = i(h_x/e)²`); the relation with the tuples of the repository is not worked out here

Lines 70-73 (possible sharpening), whole bullet:
> - The case `r ≤ 1` is empty (Lemma R1): no seven-square configuration, hence no magic square of squares, has a
>   primitive centre `e²` with `e` a prime power. For `r = 2` the same valuation argument gives only congruence
>   conditions. For nine distinct squares `2e² = s² + t²` needs at least four classes with `s ≠ t`, i.e.
>   `∏(2k_j + 1) ≥ 9` (two primes `≡ 1 (mod 4)` or `p⁴`; classical, MathPages kmath417). MathPages states, as a
>   consequence of its Proposition 1, that the root of the centre has more than two such primes; as read through a
>   tool summary, the proposition covers only centres with at most four representations, so this does not follow
>   as stated; not relied on.

New section after the proof: Lemma R1, its equivalence and proof, exactly as in section 5 of this report (both
paragraphs), with "Tests: `r1_check.py`".

Lines 77-79 (Check): replace "no prime outside `2e` occurs in the denominator of `y`" by
> the support claim (true by construction, `N(g) = 2e²`; this line cannot fail and is a consistency check only)

and add
> An independent search (z22, Gaussian enumeration of the representations, cross-checked by brute force for
> `e ≤ 1500`) finds 0 configurations for `e ≤ 10⁶` (72 s).

Lines 83-86 (Not done), whole:
> - Evertse–Schlickewei–Schmidt read through summarising tools only (three readings agree).
> - The case `r = 2`; an effective bound for any `r ≥ 2`.
> - The relation between the coset `i·T(ℚ)²` and the repository's tuples; the remark on the G1 coordinates.

`NOTES.md` lines 11-12:
> - Written proof (tier C; reviewed by z22: holds given the quoted theorem): steps 1 to 4, and Lemma R1 (the case
>   `r ≤ 1`, elementary). Quoted (tier E): Evertse–Schlickewei–Schmidt, Theorem 1.1, read through summarising tools.
> - Not done: `r = 2`; a direct reading of the paper; the relation with the repository's tuples.

`sunit_check.py:3`: delete "(2) The six-term equation is the Lucas condition." (or add the one-line check
`y + ȳ = 2(t² − s²)/(2e²) = 2x/e²`).

`ROUND7_NOTES_2026-11-27.md:126-128`, item 3: replace by
> 3. For Theorem S: `r ≤ 1` is done (no configuration; review z22, elementary). Next: `r = 2`, where the valuation
>    argument leaves congruence conditions.

## 7. LEDGER rows

Tier C:
> | **Theorem S: for a finite set `S` of primes with `r` primes `≡ 1 (mod 4)`, at most `2·exp(30^15(3r + 1))`
> seven-square configurations `c, c ± a, c ± b, c ± (a + b)` (`a, b, a + b ≠ 0`), up to scaling, have the root of
> the primitive centre composed of primes of `S`, and none when `r ≤ 1`; so for each `S` only finitely many
> primitive magic squares of nine distinct squares have their centre composed of primes of `S`. Equivalently,
> Brunori's statement (formal-conjectures #8274) fails for at most that many primitive hypotenuses composed of
> primes of `S`, and holds for every hypotenuse with at most one prime `≡ 1 (mod 4)`** (run 13, research round 7,
> after release 0.7.0, not released; the coordinator's, the case `r ≤ 1` from review z22; reviewed by a separate
> AI agent, z22: holds given the quoted theorem, two gaps of presentation fixed) | `experiments/research-pairing/sunit_theorem/` | `sunit_check.py` (2 s: the identities; 0 configurations for `e ≤ 3000`); z22's independent enumeration, 0 for `e ≤ 10⁶`; `r1_check.py` (2 s) for `r ≤ 1`. Rests on Evertse–Schlickewei–Schmidt, Theorem 1.1 (tier E). Ineffective for `r ≥ 2`. Not read by a person |

Tier E:
> | Evertse, Schlickewei, Schmidt, *Linear equations in variables which lie in a multiplicative group*,
> Theorem 1.1: for `K` algebraically closed of characteristic 0 and `Γ ⊂ (K^×)^n` of rank `r`, at most
> `exp((6n)^{3n}(r + 1))` non-degenerate solutions of `a_1x_1 + … + a_nx_n = 1` | arXiv:math/0409604 (Ann. of
> Math. 155 (2002); the journal line was not in the files read) | By AI models through summarising fetch tools,
> three readings (arXiv PDF twice, the author's home-page copy once), which agree; the PDF not read directly |

CI (job `research`): `python3 -I experiments/research-pairing/sunit_theorem/sunit_check.py | tail -1 | grep -qx '# matches'`
(1.8 s here); if `r1_check.py` is copied into the folder: `python3 -I .../r1_check.py | tail -1 | grep -qx '# matches'` (2.1 s).

## 8. What a number theorist would ask

1. Why ESS's constant and not Amoroso–Viada's; and say what "rank" means (torsion free).
2. Is the finiteness effective for `r ≥ 2`, and is there non-existence for `r = 2`? (Six-term unit equations have no
   general effective method; per pair `(p, q)` a `p`-adic Skolem argument might work.)
3. The full magic square adds the fourth line: a system of two unit equations in four circle points. Does the
   system give more (Laurent on the surface in `T⁴`, or Vojta-type results on systems for small `|S|`)?
4. Given Laurent and ESS, the only new input is the absence of vanishing subsums, which is short. Is this
   application recorded anywhere (Evertse–Győry's book, applications to lattice points on circles)? I found nothing.
5. Is Lemma R1 (prime-power hypotenuse) in the literature on Pythagorean triangles? I found nothing; it is easy.
6. How the MathPages claim (more than two primes `≡ 1 (mod 4)` for nine squares) stands: proved, or only for at most
   four representations?

## Final

Written 06:10 UTC. Bottom line: Theorem S holds given ESS Theorem 1.1 (whose statement and constant three tool
readings confirm), with two gaps of presentation (the prime 2 in step 1; the group in step 4 must be the fixed
`φ(Γ_S³)`), and wrong or unsupported side remarks (cosets/tuples; "Proved"/"Tier D" wording; check (3) tautological;
docstring item (2) unimplemented). Step 3 is complete (all 15 pairs, any triple, coincident terms harmless; the
hypotheses follow from nine distinct squares). Sharpening: the case `r ≤ 1` is empty, by an elementary written proof
(Lemma R1; equivalently Brunori's statement holds for hypotenuses with at most one prime `≡ 1 mod 4`), tested
exactly on 2,840 + 2,659 hypotenuses. `r = 2` not closed. Searches: no source for Theorem S or Lemma R1; step 1 and
the representation count are classical (cite MathPages, Woll, Rabern). Independent search: no configuration for
`e ≤ 10⁶`. Not checked: the paper itself (PDF download refused by the proxy), issue #8274's page (no API access),
the G1-coordinate remark, the tuple relation. Scratch: `/home/claude/conductor/z22/`.
