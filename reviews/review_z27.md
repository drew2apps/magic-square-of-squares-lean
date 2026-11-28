Written by an AI model (z27), not read by a person.

# Review z27 — S-unit theorems S1, S2 (round 8, sunit_r1 / sunit_r2)

Started: Sat Nov 28 14:59:49 UTC 2026

## 0. Reruns of the bundle's fast scripts (copies in /home/claude/conductor/z27/bundle/, `nice -n 10 python3 -I -B`)

Read each script first (all only print; s2_* insert their own folder into sys.path for `s2lib`; `-B` used so no
`__pycache__` is written). Every output is byte-identical to the committed `.txt`, each ends `# matches`:
s1_check 0.4 s; p2q_identity 0.9 s; s2_setup_check 0.1 s; s2_patterns 0.6 s; s2_rule_checks 5.7 s; s2_p2q 4.5 s.
- [nit] `sunit_r2/s2_p2q.py:6` docstring says "about 1 minute"; it runs in 4.5 s here (NOTES says 3 s).
- [nit] Running any `s2_*.py` in place with plain `python3 -I` writes `sunit_r2/__pycache__/` into the tree (`-I`
  ignores PYTHONDONTWRITEBYTECODE). CI lines should use `python3 -I -B` or a .gitignore entry must cover it.

## 1. Theorem S1 (sunit_r1/SUNIT_R1.md), line by line

Restated: let a seven-square configuration (`e², e² ± x` squares for `x ∈ {a, b, a+b}`, `a, b, a+b ≠ 0`, primitive)
be given, `y_x = g_x²/(2e²)`. Claim: there is no `ξ ∈ ℤ[i]`, `N(ξ) > 1`, `gcd(ξ, ξ̄) = 1`, with `y_x ∈ ±i·⟨ξ/ξ̄⟩` for all
three `x`. Corollary: `e` (primitive) is not a prime power.

- l.16 `Re(ε i μ^n) = −ε(μ^n − μ^{−n})/(2i)`: correct (`Re(i w) = −Im w`, `|μ| = 1`). `n_x ≠ 0` since `x ≠ 0`: correct.
  The replacement `(ε, n) → (−ε, −n)` is complex conjugation of `y_x`; it keeps `Re y_x`, which is all that is used.
- l.20 `P(μ) = 0`: correct (multiply `Re y_a + Re y_b = Re y_c` by `−2i`).
- l.22 `P ≠ 0`: correct; shortest reason: the coefficients of positive degree sum to `ε_a + ε_b − ε_c`, odd.
- l.23-24 [nit] "its constant term `Q(0)` is a non-zero integer": true because `P(1/Z) = −P(Z)`, so the coefficient of
  `Z^{−N}` is minus that of `Z^N`; the antisymmetry is not said. Add it.
- l.25-26 Gauss's lemma: `ℤ[i]` is a UFD, `ξ̄Z − ξ` is primitive (content `gcd(ξ̄, ξ) = 1`), it divides `Q` in `ℚ(i)[Z]`,
  hence in `ℤ[i][Z]`, so `ξ | Q(0)`. Correct. (This is the rational-root theorem over `ℤ[i]`; one line shorter:
  `ξ | Q(0)` and `ξ̄ | Q(0)` with `ξ, ξ̄` coprime give `N(ξ) | Q(0)`, so `N(ξ) ≤ 3`.)
- l.27 `ξ` prime to `ξ̄` excludes inert primes and `1 + i` as factors, so `N(ξ)` is a product of primes `≡ 1 (4)`, `≥ 5`,
  and cannot divide `1, 4, 9`: correct.
- l.29-30 prime-power case: `g_x = unit·(1+i)·π^j π̄^{2k−j}`, `y_x = unit²·2i·π^{2j}π̄^{4k−2j}/(2π^{2k}π̄^{2k}) =
  ±i(π/π̄)^{2(j−k)}`: correct; `ξ = π` (or `π²`). [fix] "(round 7, step 1) `e = p^k`": round-7 step 1 as committed
  (`sunit_theorem/SUNIT_THEOREM.md` step 1) treats only primes `≡ 3 (mod 4)`; the prime 2 is the gap z22 already
  fixed in run 13 (`review_z22.md` §6, step-1 replacement). Cite the fixed step 1.
- Statement l.13-14 "e a prime power": fine in any integral scaling (the primitive root divides `e`, and `e' = 1` or a
  power of a prime `≢ 1 (4)` is impossible: `2 = 1 + 1` forces `x = 0`).
- Remark l.33-34 "rank at least 2" [fix]: true, but it needs a sentence the note does not give: every `y_x/i` lies in
  `±Γ₀`, `Γ₀ = ⟨π_j/π̄_j⟩` free abelian (fixed step 1); if `⟨y_a, y_b, y_c, i⟩` had rank ≤ 1, the image of the
  `y_x/i` in `Γ₀` would be a cyclic group `⟨μ⟩` (subgroups of free abelian groups are free), and `μ = ξ/ξ̄` with
  `ξ = ∏ π_j^{m_j}` (negative exponents written as `π̄_j`), prime to `ξ̄`; rank 0 gives `y_x = ±i`, `x = 0`. Without
  `y_x ∈ ±iΓ₀` the reduction fails as stated (a rank-one group can contain `±μ^n` and `±iμ^n`; S1 only treats
  the coset `±i`). "does not need primes" is loose: it needs the structure `y_x ∈ ±iΓ₀` of step 1.
- Remark l.35-37 (MathPages): consistent with what z22 and I found (§5 below).
- Remark l.38-39 (sines): correct as stated (non-zero integers `n`, `e^{iψ} = ξ/ξ̄`, `ε = ±1`).
- `s1_check.py`: consistency only (43 centres); my own check below covers `p^k`, `p < 200`, `k ≤ 6` by three methods.

Verdict S1: **holds** (written proof complete; one unstated antisymmetry; the rank-2 remark needs one sentence).

### S1 against Lemma R1 (run 13, `reviews/review_z22.md` §5)

Same statement for the corollary: R1 says no `c` with at most one prime `≡ 1 (4)` (any scaling, includes `c` with
none) has `c² ± a, c² ± b, c² ± (a+b)` squares; S1's corollary is the same after scaling to the primitive root.
R1's proof is a `p`-adic valuation count of the leg products (`v_p(Y_j) = 2j`, distinct), using only unique
factorisation in `ℤ[i]` and that a primitive triangle with hypotenuse `p^n` is unique; z22 also gave it in the
note's language (leading coefficients `±i` at `π̄`, a sum of ≤ 3 units divisible by `π̄`). S1's proof is Gauss's
lemma in `ℤ[i][Z]` (rational-root theorem). Dependencies are the same (unique factorisation in `ℤ[i]`); S1 is
shorter and proves more: the rank-one statement for an arbitrary `ξ/ξ̄` (several primes allowed, e.g. `ξ = π_1π_2`),
which R1 does not state. R1 is more elementary to formalise (integer valuations, no polynomial rings). The z22
"note's language" version is in substance the same argument as S1 (look at the extreme exponent; the extreme
coefficient is a sum of ≤ 3 signs, too small to be divisible by a split prime). So: **S1 = Lemma R1 + the rank-one
generalisation**; SUNIT_R1.md must cite R1 (text in §7).

## 2. Independent computations (own code from the prose; scratch /home/claude/conductor/z27/)

- `indep_two_primes.py` → `indep_two_primes.txt` (173 s, ends `# matches`). Deviation sets `X = {x > 0 : e² ± x squares}`
  by three methods: (A) Gaussian factorisation; (B) without the Gaussian primes of `p, q`: every representation of
  `2e²` is `d·(a, b)` with `(a, b)` primitive for `2e²/d²`, obtained from the roots of `r² ≡ −1` (sympy `sqrt_mod`) by
  the Hermite–Serret/Cornacchia step (own Euclid); (C) direct enumeration of `s` for small `e`. A = B and
  `|X| = ((2k+1)(2l+1) − 1)/2` in every case; C = A wherever run. Relations searched in signed form (`x1 + x2 = x3`,
  `x`'s in `X ∪ −X`, `|x|`'s pairwise distinct) and degenerate `(x, 2x)` separately. Planted controls (adding
  `x1 + x2`, or `2x1`, to `X` for `e = 65`) are found.
  - `e = pq`, `p < q < 3000` (211 primes `≡ 1 mod 4`): 22,155 centre roots (brute force C on 4,594 with `e ≤ 3·10⁵`):
    **0** relations, 0 degenerate.
  - `e = p²q`, `p ≠ q < 500` (covers `pq²`): 1,892 centre roots (C on 256): **0**, 0 degenerate.
  - extra: `e = p^k`, `p < 200`, `k ≤ 6`: 126 (C on 55): 0. `e = p^k q^l`, `p ≠ q < 100`, `k, l ≤ 3`: 990 (C on 298): 0.
- Consistency with L4 (`experiments/l4-few-primes/l4_runs.txt`): L4's `twop 10⁶ 4 4` run covers every `pq`, `p²q`, `pq²`
  with `p < q < 10⁶` (767,320,725 prime pairs; 0 relations after exact checks), and `one 1.3·10⁶ 64` every `p^a`,
  `a ≤ 64`: consistent with S1 and S2(d) (no hit where the theorems say none, and none at `p²q` where S2 says open).
  The bundle's own search (`s2_search.py`, rerun here: 56 s, byte-identical output) and `s2_p2q.py` (all `π` with
  `|Re|, |Im| ≤ 1500`, any `q`) also find 0. No range contradicts another. Primes `≡ 1 (4)` below 2000: 147, so
  10,731 = C(147, 2) pairs, as stated.
- `supports_indep.py` → `supports_indep.txt` (1.3 s): own enumeration of supports with rules U, C, L, F, I, P, Q, E from
  the prose. Reproduces every count of `s2_patterns.txt`: 102,228 supports, 96,306 U-excluded, 2,268 with two equal
  vectors, 1,654 not closed, and the per-`(k, l)` open counts (0, 2, 6, 8, …, 162). **Counted per distinct case up to
  `β → −β` (σ ↔ σ̄, which on vectors modulo sign is the same as π ↔ π̄): 845 open supports**; `(2,1)`: 1, `(3,1)`: 3,
  `(2,2)`: 4. The table's 1,654 counts most open supports twice. [fix] say so in SUNIT_R2.md §3 and ROUND8 §1.
- `rules_PQ_indep.py` → `rules_PQ_indep.txt` (31 s): rule P — for 147 primes `p < 2000`: `π⁴ ≡ 1 (mod 8)`,
  `λ = v₂(x₂) ≥ 3`, `x₁ ≡ p² (mod 2^{2λ−1})` (stronger than mod 32); `Im(π^{4n}) = n x₁^{n−1}x₂(1 + 2^{2λ}ρ)` for
  `n ≤ 40` (5,880 cases); `Re(π^{4n}) ≡ p^{2n} (mod 32)` (5,880); the consequence `R/(2k/α) ≡ 1 (mod 32)` in `ℤ₂`
  for `R = 2Im(π^{4k})Re(σ^{4l})p^{2α}/(Im(π^{4α})p^{2k}q^{2l})`, 2,119,320 cases (`p ≠ q < 300`, `α < k ≤ 30`,
  `l ≤ 6`), never `R = ±1`. Rule Q — gcd 1 in all 19,404 cases with `α/gcd(k, α)` odd (`p < 2000`, `k ≤ 20`); when it
  is even the gcd is `> 1` in **all** 8,526 cases (reason: `Re π^{4d}` divides both), so the hypothesis is sharp.
- `rank_check.py` → `rank_check.txt` (< 1 s): Jacobians by PARI `ellfromeqn` (a different route from the bundle's
  `I, J` formula). Rule E: minimal model `[1,0,0,−43,105]`, conductor 34, torsion `ℤ/6`, `ellrank = [0, 0, 0]`.
  E21a (and `c → −c`): `[0,1,0,−5,4]`, conductor 1132, torsion trivial, `ellrank = [2, 2, 0]`; E21b (both signs):
  `[0,−1,0,−27,64]`, conductor 1832, `[2, 2, 0]`. Analytic ranks (numerical, a guide only) 0, 2, 2.
  **Rank 0 for rule E is certified, not only bounded**: `ellrank`'s `R` is the 2-Selmer bound (exact algebra), so
  `0 ≤ rank ≤ R = 0`; the only trust is in PARI's implementation (cross-check: the isogeny class 34a has rank 0 in
  Cremona's tables, from memory, and `L(E,1) ≈ 0.749 ≠ 0` numerically). With `C(ℚ) ≠ ∅`, `|C(ℚ)| = |E(ℚ)| = 6`: the
  points `(±1, ±1)` and the two at infinity, as stated. For E21a/b the rank 2 is exact (`r = R = 2`).
- `p2q_reduction.py` → `p2q_reduction.txt` (1 s), §4 below.

## 3. Theorem S2 (sunit_r2/SUNIT_R2.md), line by line

Set-up §0 (l.13-32): `y_x = ±i z^{α}w^{β}`, `α = j − k`, `β = h − l`: correct (`y_x = ±iζ/ζ̄`, `ζ = π^jπ̄^{2k−j}σ^hσ̄^{2l−h}`).
`G_x²/e² = G_x/Ḡ_x = z^αw^β` and `e² sin t_x = Im(G_x²)`: correct. Valuations (l.27): `v_p(x) = 2(k − |α|)` for `α ≠ 0`
(the two terms of `G² − Ḡ²` have different `π`-valuations), `≥ 2k` for `α = 0`: correct; "primitive ⇔ max|α| = k and
max|β| = l" is in fact an equivalence (a common square factor of the seven numbers divides `e²`). The generalisation
(l.31-32, `ξ, η` of coprime norms, each prime to its conjugate) goes through: work at one prime `π | ξ`; numerators
stay prime to their conjugates, denominators odd. Signs `ε`, vectors modulo sign, `σ ↔ σ̄`: handled correctly.

**Step U** (l.80-85). Conclusion correct, one sentence wrong. At `π`: `v_π(G_x²) = 2(k+α_x)`, `v_π(Ḡ_x²) = 2(k−α_x)`,
`α_x ≥ 0`; for `A > 0` the minimum `2(k−A)` is taken only by the `Ḡ_x²` with `α_x = A`; a vanishing sum has ≥ 2 terms of
minimal valuation; so ≥ 2 `x` with `α_x = A`. Correct. At `σ`, l.83: [fix] "at least two have `β_x = B` or two have
`β_x = −B`" is false as written — shape (2a) itself has `β_a = l`, `β_b = −l`. The terms of minimal `σ`-valuation
`2(l − B)` are the `Ḡ_x²` with `β_x = B` and the `G_x²` with `β_x = −B`; one `x` contributes at most one of them
(`B > 0`), so at least two `x` have `|β_x| = B`, which is the conclusion used. `A = 0` or `B = 0`: then all
`y_x/i ∈ ±⟨w⟩` (or `±⟨z⟩`), excluded by S1 with `ξ = σ²` (resp. `π²`): correct. Primitive ⇒ `A = k`, `B = l`: correct.
**Step U is the same fact as Lemma 3 of `experiments/l4-few-primes/NOTES_L4.md`** in the primitive scaling: "at most one
of `x_1, x_2, x_3` is divisible by `p`" ⇔ (by `v_p(x) = 0 ⇔ |α_x| = k`) "at least two have `|α_x| = k`". L4's proof is
shorter and elementary (if `p` divides two `x`'s it divides the third and all seven numbers, which are squares, so
`p²` divides them); Step U's valuation proof also gives "the maximum is attained twice" in any scaling. Cite each in
the other (text in §7). Note: z22's run-13 remark (`review_z22.md` §5, "r = 2") states the same fact a third time.

**Shape** (l.87-90): correct (two 2-subsets of three vectors meet; a second corner is `(k, ±l)`; otherwise the two
other vectors are distinct). My enumeration asserts it on all 102,228 supports too.

**First step, quantitative** (l.92-100): correct. Modulo `π^{2g}` the survivors are `−ε_aḠ_a² − ε_bḠ_b²`
`= −π̄^{4k}σ̄^{2(l+β_b)}σ^{2(l−β_a)}(ε_aσ̄^{2u} + ε_bσ^{2u})` (`β_a ≥ β_b`, prefactor a `π`-unit). `σ^{2u} + σ̄^{2u} =
2Re σ^{2u} ∈ ℤ` and `σ^{2u} − σ̄^{2u} = 2i·Im σ^{2u}`; [nit] the step "rational integers, so `p^{2g}` divides" needs:
`π^{2g} | n ∈ ℤ` ⇒ (conjugate) `π̄^{2g} | n` ⇒ `p^{2g} | n` (`π, π̄` coprime), and `p` odd removes the 2. Non-zero and
`< q^u`: correct (`Re σ^{2u} = 0` or `Im = 0` would make `σ^{2u} = ±σ̄^{2u}`). For (2b) at `σ`, `u' = k ∓ α_c`: correct.

**(b), (2a)** (l.45-51, 102-105): identity, `σ' = σ̄` for `β < 0`, `p ∤ X₂`, `q ∤ Y₁`, `p^{2g} | Y₁`, `q^{2h} | X₂`,
`2rs = ±Im(·)`, `p^{2g} < q^{2l}`, `q^{2h} < p^{2k}`: all correct. **(2b)**: `p^{2g} < q^u`, `q^{2h} < p^{u'}` ⇒
`4gh < uu'` (all of `g, h, u, u' ≥ 1`), and `v_c = (α_c, l)` with `β_b ≥ 0` gives `u = h`, `u' = g`: correct.
**Sizes** (l.107-113): correct, including `g = 0`: `X₁ | 2Y₁ ∓ q^{2h}b₁ ≠ 0`, `X₂ | q^{2h}b₂`, `p^{4k} < 10q^{4l}`,
`10^{1/4} = 1.778`. [nit] l.113 "`u ≤ 2`": for `l = 1`, `u = 1 − β_b = 1`; the conclusion `p < q` stands. The bounds hold
for supports not closed by C and F (the text says so implicitly).

**Rule C** (l.115-118): correct. Classical theorem used: *there are no four distinct squares in arithmetic
progression* (stated by Fermat, proved by Euler). It applies to `e² − x, e², e² + x, e² + 2x`, difference `x ≠ 0`
(`e² ± x` from `v_a`, `e² + 2x ∈ {e² ± e² sin t_c}` from `v_c`, using that `e² ± Im(G²) = (u ± v)²` for `G = u + iv` of norm
`e²`, which holds for every lattice point of the box). Five terms are not needed.
**Rule L** (l.120-124): the four product formulas are correct (rederived by hand); a factor vanishes only when some
`e^{it_x} = ±1`, i.e. `v_x = 0`. No Fermat. Correct.
**Rule F** (l.126-133): correct. `ε_i = ε_j` gives `cos d = ±1/2`, impossible (odd denominator). `ε_i = −ε_j`:
`2x₁d₂ = ±x₂n₂²`; `gcd(n₂, 2d₂) = 1` because `d₁ + id₂` is prime to its conjugate (a prime dividing `n₂` and `d₂`
divides `d₁`), so `n₂² | x₁`; `x₁ | n₂²`; `n₁⁴ − n₂⁴ = x₂²`. Classical theorem used: *`X⁴ − Y⁴ = Z²` has no solution in
positive integers* (Fermat, infinite descent; equivalently 1 is not a congruent number). It applies with
`X = n₁ = p^{|α|}q^{|β|} ≥ 5`, `Y = n₂ ≥ 5`, `Z = x₂ ≠ 0`; no coprimality is needed (the theorem holds for all positive
integers; here `gcd(n₁, n₂)` can be `> 1`).
**Rule I**: correct. **Rule P** (l.137-143): correct; the 2-adic expansion (`j ≥ 3` odd terms divided by the first are
`(1/j)C(n−1, j−1)(−1)^{(j−1)/2}(x₂/x₁)^{j−1} ∈ 2^{2λ}ℤ₂`), `x₁ ≡ p² (mod 2^{2λ−1})`, `Re σ^{4l} ≡ q^{2l} (mod 32)`, and the
conclusion `2k/α ∈ ±(1 + 32ℤ₂)`. Smallest `k`: `2k/α = N/D` with `N, D` odd forces `k = Nt`, `α = 2Dt`, `k ≥ N`; the
least `N > 2D` with `N ≡ ±D (32)` is `N = 23`, `D = 9`: `k = 23`, `α = 18`. Correct.
**Rule Q** (l.145-151): correct; the order argument (`ρ^m = 1`, `ρ^{2n} = 1`, `gcd(m, 2n) = 1` as `gcd(m, n) = 1` and `m`
odd) is sound in `(ℤ[i]/ℓ)^×` also for split `ℓ`; then `Re π^{4k} = ±q^{2l}` and Fermat as in F (`X = p^k`, `Y = q^l`,
`Z = Im π^{4k} ≠ 0`). The hypothesis is sharp (§2).
**Rule E** (l.153-157): algebra correct (`cos 3θ = c(4c² − 3)`, `c ≠ 0`, `(4c²−3)² − (1−c²) = 16c⁴ − 23c² + 8`);
the rank is certified by PARI's 2-descent (`R = 0`), see §2. Holds given PARI.

**Corollaries.** `e = pq` (l.159-160): correct (2a: `(1,0)`, `(0,1)` by F; 2b: L). [fix] its dependency line omits rule
C: two equal vectors (`|a| = |b|`, or `|a + b| = |a|`, allowed by the hypotheses of the seven-square configuration)
are closed only by Euler's four-squares theorem. `l = 1` (l.162-164): correct (checked by hand and by my enumeration:
for `(3,1)` the open supports are exactly `(3,±1),(α,±1)`, `α = 1, 2`, and `(3,1),(3,0),(2,−1)` with its mirror).
`p²q` (l.166-170): exactly one support up to `σ ↔ σ̄` (two in the table's count); sin–cos reduction correct.
[nit] (d) l.75-76, cos–sin direction: "`(2(x₁² − x₂²) ∓ x₁p²) + ix₂p²`" is wrong for the lower sign; the solution of the
linear equation is `(2(x₁² − x₂²) − E·x₁p²) + i·E·x₂p²` (sympy, `p2q_reduction.txt`); harmless for `s2_p2q.py`, which
compares absolute values only. §2 l.170 (`tan φ = ±…/(…∓…)`, linked signs) is correct.

Verdict S2: **holds** for (a), (b), (c) C, L, F, I, P, Q and the corollaries; rule E **holds given PARI** (exact
2-descent); text fixes as listed. Tier C if the fixes are made (rule E: tier C with "rests on PARI's ellrank").

## 4. The p²q reduction (ROUND8_NOTES §1; `sunit_r1/p2q_identity.py`; S2(d))

Support `(2,1), (2,−1), (1,1)`, `e^{iθ} = π⁴/p²`, `e^{iφ} = σ⁴/q²`, `π⁴ = x₁ + ix₂`, `σ⁴ = Y₁ + iY₂`.
By hand, sin–cos type (`ε_a = ε_b`): `2 sin 2θ cos φ = E sin(θ + φ)`, i.e. `4x₁x₂Y₁ = E p²(x₁Y₂ + x₂Y₁)`, linear and
homogeneous in `(Y₁, Y₂)` and not identically zero, so `σ⁴ ∈ ℚ·S` with
`S = (p²x₁) + i·x₂(4Ex₁ − p²) = E π⁸ + π²π̄⁶ − E π̄⁸` (`π²π̄⁶ = p²π̄⁴`, `E(π⁸ − π̄⁸) = 4iEx₁x₂`). `S` is primitive:
`gcd(x₁, x₂) = 1`, `gcd(x₁, 4Ex₁ − p²) = gcd(x₁, p²) = 1`, `p ∤ x₂`, `gcd(p², 4Ex₁ − p²) = 1`. `σ⁴` is primitive too,
so **`σ⁴ = ±S` with `s = E`: the coordinator's formula is right**, and this proof (direction + primitivity) is a line
shorter than the sub-agent's (`x₁ | r`, `x₂ | Y₂`, `r' = ±1`), which is also correct. sympy (`p2q_reduction.py`): `S`
satisfies the equation identically for both `E`; exactly, `gcd(Re S, Im S) = 1` for all 2,250 Gaussian primes of
norm `< 20000` and both signs. `p2q_identity.py` checks only sufficiency (the identity), not the forcing; the
forcing is the by-hand step above. Rerun: identical output, 0.9 s.

**"The other sign case was not reduced" is not accurate.** S2(d)/§2 already give its direction (`tan φ`), and the same
two lines finish it. Cos–sin type (`ε_a = −ε_b`): `2 cos 2θ sin φ = E sin(θ + φ)`, i.e.
`Y₂(2Re π⁸ − Ep²x₁) = Ep²x₂Y₁`, so `σ⁴ ∈ ℚ·T`, `T = (2(x₁² − x₂²) − Ex₁p²) + i·Ex₂p² = π⁸ + π̄⁸ − E π²π̄⁶`.
`δ := gcd(Re T, Im T)`: prime to `p` (`Re π⁸` is), and `gcd(Re T, x₂) = gcd(2x₁ − Ep², x₂)`; since
`(2x₁ − Ep²)(2x₁ + Ep²) = 4x₁² − p⁴ = 3x₁² − x₂²`, a common prime is 3, and `v₃(3x₁² − x₂²) = 1` when `3 | x₂`; so
`δ ∈ {1, 3}`. As `3 | x₂` always (`x₂ = 4mn(m² − n²)`), `δ = 3` exactly when `x₁ ≡ −E (mod 3)`, i.e. for one of the two
signs. Hence **`σ⁴ = ±(π⁸ + π̄⁸ − E π²π̄⁶)/δ`, `δ = 3` if `x₁ ≡ −E (mod 3)`, else `δ = 1`**. Checked: sympy identity for
both `E`; exact gcds over 2,250 Gaussian primes: `δ = 1` in 2,250 and `δ = 3` in 2,250 cases, always as predicted.
So both sign cases reduce to "an explicit Gaussian integer built from `π` is ± a fourth power (times 3 in one case)";
neither is decided. `s2_p2q.py` tests a necessary condition (norm a perfect square) for both, with 0 passes for
`|Re π|, |Im π| ≤ 1500` and any `q`: consistent (my reruns identical, 4.5 s).

## 5. Prior art (WebSearch 8 queries, WebFetch 6 pages, 28 Nov 2026; pages read through a summarising fetch tool)

Queries: (1) magic square of squares 3x3 centre prime factors 4k+1; (2) MathPages kmath417 magic square of squares;
(3) "three Pythagorean triangles" common hypotenuse "product of the legs"; (4) Brunori formal-conjectures 8274
(twice); (5) S-unit equation, sums of sines, rational points on the unit circle; (6) Amoroso–Viada bound;
(7) Pythagorean triangles with the same hypotenuse, one area the sum of the other two; (8) Weisenberg, prime signature.
Pages opened: kmath417 (new and plain-text versions), Wikipedia "Magic square of squares", Rose-Hulman UMJ 24(1) art. 7
(Weisenberg 2023; abstract page; the PDF failed at the site), arXiv:2609.09351 (Auel–Singer, Sept 2026), the Basel
copy of Amoroso–Viada (Duke 150, 2009). formal-conjectures issue #8274 itself: not reachable (GitHub API refused for
this repository; no search hit).

Found:
- **MathPages kmath417** (plain-text version): Proposition 1, centre "expressible as a sum of two squares in no more
  than four distinct ways" fails the outer rows and columns (uses the full nine-square square); the last three
  arrangements "can be ruled out similarly" (outline). Its conclusion that the root of the centre needs "more than two
  distinct primes of the form 4k+1" is stated generally but follows only for ≤ 4 representations; the page never
  mentions prime powers or repeated factors. So for nine squares: `pq` and `p^k`, `k ≤ 4` are covered in outline; for
  the seven-square configuration nothing. Same reading as PRIOR_ART_S §2.1 and z22.
- **Wikipedia**: lists only "all prime divisors of the middle element" are `≡ 1 (mod 4)` (Rabern 2017) and divisibility
  facts; nothing on the number of primes or prime powers.
- **Weisenberg (RHUMJ 2023)**: prime factors of entries and a *suggested* computational approach by the prime
  signature of the centre; abstract claims no theorem on the centre's signature (full text not read).
- **Auel–Singer, arXiv:2609.09351**: geometry of the surface; no result on the factorisation of the centre; nothing
  on unit equations or the norm-one torus (as read).
- **Amoroso–Viada, Theorem 6.2**: `(8n)^{4n⁴(n+r+1)}` non-degenerate solutions, `K` algebraically closed of
  characteristic 0, `Γ ⊂ G_m^n` of rank `r`, "no subsum vanishes" — matches PRIOR_ART_S §1.2; so ROUND8's
  `2·40^{2500(3r+6)} = 2·40^{7500r+15000}` (n = 5, rank `3r`) is arithmetic I confirm (`log₁₀ ≈ 12015r + 24031`).
- Nothing found on: three Pythagorean triangles with a common hypotenuse and `Δ₁ + Δ₂ = Δ₃` (equivalently leg
  products), prime-power hypotenuses, sums of three sines at points of a rank-one or rank-two subgroup of the
  circle; the classical "Pythagorean triangles of equal area" literature (Guy D21, Baica 1988) is a different question.

Assessment: S1 (= Lemma R1 plus the rank-one form) and S2 (the `pq` corollary for seven squares, the two-shape
classification, the rules, the `p²q` reduction) were found nowhere, as far as these searches went. The prime-power
case is easy enough that it may be folklore; `pq` for nine squares is in kmath417 in outline. No "first" claims.

### Rule E: what "PARI" means here (added)
`ellrank`'s 2-descent uses `bnfinit` of the factors of the 2-division polynomial, which PARI computes under GRH
unless certified. For the rule-E curve the 2-division polynomial is `(4x − 15)(x² + 4x − 28)`; the quadratic factor
defines `ℚ(√2)`, class group trivial, `bnfcertify = 1` (`certify_ruleE.py` → `certify_ruleE.txt`, < 1 s). So rank 0 is
**unconditional, resting only on PARI's implementation of the 2-descent**, not an upper bound and not GRH-conditional.
Suggested wording for SUNIT_R2.md l.157: see §7.

## 6. Verdicts

| claim | verdict | gaps |
|---|---|---|
| Theorem S1 (rank-one statement, prime-power corollary) | **holds** | [nit] antisymmetry `P(1/Z) = −P(Z)` unstated (why `Q(0) ≠ 0`); [fix] cite the run-13 step 1 (prime 2) |
| S1 remark "rank ≥ 2" | holds with a gap | [fix] needs `y_x ∈ ±iΓ₀` and "a rank-1 subgroup of free `Γ₀` is cyclic, generated by some `ξ/ξ̄`, `ξ` prime to `ξ̄`" (text §7) |
| S1 vs Lemma R1 | same corollary; S1 more general and shorter | [fix] SUNIT_R1.md must cite Lemma R1 (z22, run 13) |
| Step U | **holds** | [fix] l.83 intermediate sentence false as written (2a has `β = ±l`); conclusion right. Same fact as L4 Lemma 3 |
| Shapes 2a, 2b | **holds** | — |
| S2(b) divisibilities, first step, `p^{2g} | Re/Im σ^{2u}` | **holds** | [nit] say why a rational integer divisible by `π^{2g}` is divisible by `p^{2g}` |
| S2(b) inequalities (`p < 2q^l`, `q < 2p^k`, `p < q` for `l = 1`, `4gh < uu'`, `1.78`) | **holds** | [nit] l.113 "`u ≤ 2`" is `u = 1` |
| Rule C | **holds** (Fermat–Euler: no four distinct squares in AP) | [nit] say "four", name the four terms |
| Rule L | **holds** | — |
| Rule F | **holds** (Fermat: `X⁴ − Y⁴ = Z²` no positive solution; applies, all three non-zero; no coprimality needed) | — |
| Rule I | **holds** | — |
| Rule P | **holds** (2-adic expansion checked by hand and on 2.1 M cases; smallest `k = 23` right) | — |
| Rule Q | **holds** (gcd claim proved; hypothesis sharp) | — |
| Rule E | **holds given PARI's 2-descent** (rank 0 certified: `R = 0`, class group of `ℚ(√2)` certified) | [fix] say so (§7) |
| Corollary `e = pq` (and the `ξ, η` generalisation) | **holds** | [fix] dependency line omits rule C (four squares) |
| Corollary `e = p^k q` list | **holds** | — |
| Corollary `p²q`: one support | **holds** (one up to `σ ↔ σ̄`, two in the table's count) | [fix] count convention |
| `p²q` sin–cos reduction `σ⁴ = ±(sπ⁸ + π²π̄⁶ − sπ̄⁸)` | **holds** (by hand + sympy + exact gcds) | `p2q_identity.py` checks sufficiency only |
| "other sign case not reduced" (ROUND8 l.38) | **inaccurate** | it reduces the same way: `σ⁴ = ±(π⁸ + π̄⁸ − sπ²π̄⁶)/δ`, `δ ∈ {1, 3}` (§4); S2(d)'s printed cos–sin direction has a sign slip [nit] |
| Table counts (102,228 / 96,306 / 2,268 / 1,654) | **reproduced** by own code | [fix] 845 up to `σ ↔ σ̄`; state the convention |
| Constants (Amoroso–Viada `2·40^{7500r+15000}`) | arithmetic **holds**; statement matches a third reading (Basel PDF, summarising tool) | — |
| Prior-art statements | **hold** as far as searched | ROUND8 must add Lemma R1 as in-repository prior art for S1 |

Tier recommendation: **S1 tier C; S2 tier C** (written proofs whose computational steps I reran exactly; rule E
additionally rests on PARI's `ellrank`, to be said in the row). Neither is counted; no census number changes.

## 7. Exact replacement text

### `sunit_r1/SUNIT_R1.md`
Lines 3-4 (header), replace by:
> Written by an AI model, not read by a person. Tier C: a written proof, reviewed by a separate AI agent (z27, run 14:
> holds; one unstated step and one remark completed below). Derived by the coordinator on 27 November 2026. Its
> corollary for prime-power centre roots is Lemma R1 of run 13 (review z22, `reviews/review_z22.md` §5, recorded in
> `sunit_theorem/SUNIT_THEOREM.md`), proved there by a `p`-adic valuation count; the proof below is different (Gauss's
> lemma in `ℤ[i][Z]`) and gives the statement for any `ξ/ξ̄`. The only ingredient is unique factorisation in `ℤ[i]`.

Lines 23-24, from "Let `N` be" to "three terms `±1`).", replace by:
> Let `N` be the largest exponent that survives. Since `P(1/Z) = −P(Z)`, the coefficient of `Z^{−N}` is minus that of
> `Z^N`, so `Q(Z) = Z^N·P(Z)` is a polynomial with integer coefficients whose constant term `Q(0)` is a non-zero
> integer of absolute value at most 3 (a sum of at most three terms `±1`).

Line 29, replace "(round 7, step 1)" by:
> (step 1 of `sunit_theorem/SUNIT_THEOREM.md` as completed in run 13: `e` is odd and all its primes are `≡ 1 (mod 4)`)

Lines 33-34 (first remark), replace by:
> - The rank form. By step 1, every `y_x/i` lies in `±Γ₀`, `Γ₀ = ⟨π_j/π̄_j⟩` (`π_j` above the primes of `e`), a free
>   abelian group. If `y_a, y_b, y_c` and `i` generated a group of rank at most 1, the images of the `y_x/i` in `Γ₀`
>   would lie in one cyclic subgroup `⟨μ⟩`, and `μ = ξ/ξ̄` with `ξ = ∏ π_j^{m_j}` (a negative exponent written as a
>   power of `π̄_j`), prime to `ξ̄`; rank 0 would give `y_x = ±i`, `x = 0`. So the three circle points generate, modulo
>   torsion, a group of rank at least 2. This uses `y_x ∈ ±iΓ₀`; the theorem as stated treats the coset `±i` only.

Lines 35-37 (second remark), replace by:
> - Prior art: the prime-power statement is Lemma R1 of run 13 (review z22), with a valuation proof; z22 and z27 found
>   no outside source. MathPages kmath417 argues, by a case analysis given partly in outline, that the centre of a
>   nine-square magic square is not a sum of two squares in at most four ways; that covers `p^k` for `k ≤ 4` and `pq`
>   for nine squares, not `p^k` in general and not the seven-square configuration.

After line 42 (Check), add:
> Independent check (review z27, `z27/indep_two_primes.py`): for `e = p^k`, `p < 200`, `k ≤ 6`, the deviation sets by
> Gaussian factorisation, by Cornacchia's algorithm and (for `e ≤ 3·10⁵`) by brute force agree and have no relation.

### `sunit_r1/NOTES.md`
Line 5: replace "Coordinator; not reviewed." by "Coordinator; reviewed by z27 (run 14): holds. Its corollary is Lemma R1 of run 13 (z22)."
Line 7: replace "Proved: Theorem S1 as written." by "Written proof (tier C, reviewed by z27): Theorem S1."
Line 8: replace "(one sign case)" by "(sign case `ε_a = ε_b`; it checks that the expression solves the relation; that the relation forces it is the by-hand step in ROUND8 §1)".

### `sunit_r2/SUNIT_R2.md`
Line 3, replace by:
> Written by an AI model, not read by a person. Tier C: written proofs, reviewed by a separate AI agent (z27, run 14:
> they hold; rule E rests on PARI's `ellrank`; text fixes applied). Sub-agent `s2`, 27 November 2026.

Lines 74-76 (`e = p²q` bullet of (d)), replace by:
> - **`e = p²q`**: up to `σ ↔ σ̄` the only possible support is `(2, 1), (2, −1), (1, 1)`. With `π⁴ = x_1 + ix_2` and `E = ±1`
>   the sign of the equation: `σ⁴ = ±(Eπ⁸ + π²π̄⁶ − Eπ̄⁸) = ±(p²x_1 + i x_2(4Ex_1 − p²))` (sin–cos type), or
>   `σ⁴ = ±(π⁸ + π̄⁸ − Eπ²π̄⁶)/δ = ±((2(x_1² − x_2²) − Ex_1p²) + i·Ex_2p²)/δ` with `δ = 3` if `x_1 ≡ −E (mod 3)` and
>   `δ = 1` otherwise (cos–sin type; review z27). **Open** (§4).

Lines 83-84, from "The same at `σ` and `σ̄`:" to "at least two have `|β_x| = B`.", replace by:
> At `σ`, with `B = max|β_x| > 0`: the terms of smallest valuation `2(l − B)` are the `Ḡ_x²` with `β_x = B` and the
> `G_x²` with `β_x = −B`; one `x` gives at most one of them, so at least two `x` have `|β_x| = B`.

After line 85 add:
> In the primitive scaling this is the statement "at most one of `x_1, x_2, x_3` is divisible by `p`" (`v_p(x) = 0` iff
> `|α_x| = k`), which Lemma 3 of `experiments/l4-few-primes/NOTES_L4.md` proves directly: if `p` divides two of them it
> divides the third and all seven numbers, which are squares, so `p²` divides all seven.

Lines 94-95, replace "these are rational integers, so `p^{2g}` divides" by:
> these are a rational integer and `i` times one; a rational integer divisible by `π^{2g}` is divisible by `π̄^{2g}`
> (conjugate) and so by `p^{2g}`, and `p` is odd, so `p^{2g}` divides

Line 113, replace "and `u ≤ 2`" by "and `u = 1`".

Lines 117-118, from "the numbers" to the end of the sentence before "Depends on", replace by:
> the four numbers `e² − x, e², e² + x, e² + 2x` are squares (`e² ± Im(G²) = (u ± v)²` for every `G = u + iv` of norm `e²`,
> so every lattice point of the box gives squares `e² ± e² sin t`), in arithmetic progression with difference `x ≠ 0`.
> Four distinct squares in arithmetic progression do not exist (stated by Fermat, proved by Euler).

Line 157, replace "Depends on: PARI's 2-descent for this curve (`s2_rule_checks.py` 4)." by:
> Depends on: PARI's 2-descent for this curve (`s2_rule_checks.py` 4): `ellrank` returns `0 ≤ rank ≤ 0`; the upper
> bound is the 2-Selmer rank, an exact computation whose only number field, `ℚ(√2)`, has a certified trivial class
> group (`bnfcertify`, review z27); so the rank is 0 unconditionally, given PARI's implementation.

Line 160, replace "Depends on: unique factorisation and Fermat's `X⁴ − Y⁴ = Z²`." by:
> Depends on: unique factorisation, Fermat's `X⁴ − Y⁴ = Z²` (rule F) and Fermat–Euler's four squares (rule C, for two
> equal vectors, which the hypotheses `a, b, a + b ≠ 0` allow).

Line 170, after "The cos–sin type: `tan φ = ± x_2p²/(2(x_1² − x_2²) ∓ x_1p²)`." add:
> So `σ⁴ ∈ ℚ·T`, `T = (2(x_1² − x_2²) − Ex_1p²) + iEx_2p² = π⁸ + π̄⁸ − Eπ²π̄⁶`. `gcd(Re T, Im T)` is prime to `p` and
> equals `gcd(2x_1 − Ep², x_2)`, which divides 3 because `(2x_1 − Ep²)(2x_1 + Ep²) = 3x_1² − x_2²` and
> `v_3(3x_1² − x_2²) = 1` when `3 | x_2`; as `3 | x_2` always, it is 3 exactly when `x_1 ≡ −E (mod 3)`. Hence
> `σ⁴ = ±T/δ` (review z27, `p2q_reduction.py`). In the sin–cos type the same argument is shorter than the one above:
> `S = p²x_1 + ix_2(4Ex_1 − p²)` is primitive, so `σ⁴ = ±S`.

Lines 189-190, replace "Counts for `k, l ≤ 6`: … 162 for `(6, 6)`." by:
> Counts for `k, l ≤ 6`: 1654 supports are not closed (per `(k, l)` in `s2_patterns.txt`): 0 for `(1, 1)`; 2 each for
> `(2, 1)` and `(1, 2)`; 6 for `(3, 1)`; 8 for `(2, 2)`; 162 for `(6, 6)`. These counts list a support and its image under
> `β → −β` (`σ ↔ σ̄`; on vectors modulo sign this is also `π ↔ π̄`) separately: up to that symmetry 845 are not closed
> (1 for `(2, 1)`, 3 for `(3, 1)`, 4 for `(2, 2)`; review z27, `supports_indep.py`).

Line 233, replace "The proofs were not checked by a second agent or in Lean." by
> The proofs were checked by a second AI agent (review z27, run 14), not in Lean.

### `sunit_r2/NOTES.md`
Line 3: append "Reviewed by z27 (run 14): the proofs hold (tier C), with text fixes."
Line 29: replace "[unique factorisation, Fermat]" by "[unique factorisation, Fermat's `X⁴ − Y⁴ = Z²`, Fermat–Euler's four squares]".
Line 30: append "(up to `σ ↔ σ̄`), and both sign types reduce to an explicit `σ⁴` (review z27)".
Line 37: replace "1654 not closed by the rules." by "1654 not closed by the rules (845 up to `σ ↔ σ̄`)."
`s2_p2q.py:5`: replace "(about 1 minute)" by "(a few seconds)".

### `ROUND8_NOTES_2026-11-27.md` §1
Lines 24-28, replace by:
> - **Theorem S1 (`sunit_r1/`, written proof; reviewed by z27 in run 14: holds; only unique factorisation in `ℤ[i]`).**
>   No seven-square configuration has a centre root `e` that is a prime power; this corollary is Lemma R1 of run 13
>   (review z22), proved there by a valuation count. S1 proves more: the three circle points never lie in `±i·⟨ξ/ξ̄⟩`
>   for one `ξ` prime to `ξ̄`, so (as `y_x ∈ ±i⟨π_j/π̄_j⟩` by step 1 of round 7) they generate a group of rank at least
>   2. Proof: the relation is a Laurent polynomial with at most six terms `±Z^n`, antisymmetric under `Z → 1/Z`,
>   vanishing at `ξ/ξ̄`; by Gauss's lemma `ξ` divides a non-zero integer of absolute value at most 3.

Lines 29-30, replace by:
> - **Theorem S2 (`sunit_r2/`, written proof by the sub-agent; reviewed by z27: holds; unique factorisation in `ℤ[i]`,
>   Fermat's `X⁴ − Y⁴ = Z²`, Fermat–Euler's four squares, and for rule E PARI's 2-descent).** No seven-square
>   configuration has centre root `e = pq`.

Lines 31-34, replace by:
> - **The two-prime theorem is not proved.** Proved for `e = p^k q^l`: every solution has one of two shapes (the
>   coordinator's bounding-box argument; its first step is Lemma 3 of `experiments/l4-few-primes/NOTES_L4.md`);
>   explicit divisibilities and inequalities (`p < 2q^l`, `q < 2p^k`, and more); seven closing rules, one of which uses
>   a rank computed by PARI. With `k, l ≤ 6`, 1,654 of the 102,228 supports stay open, 845 up to `σ ↔ σ̄`.

Lines 35-39, replace by:
> - **First open case `e = p²q`: exactly one support survives** up to `σ ↔ σ̄`, `(2,1), (2,−1), (1,1)`, in two sign
>   types. Sign case `ε_a = ε_b` (`2 sin 2θ cos φ = s·sin(θ + φ)`): the relation fixes the direction of `σ⁴`, and
>   `s·π⁸ + π²π̄⁶ − s·π̄⁸` is primitive, so `σ⁴ = ±(s·π⁸ + π²π̄⁶ − s·π̄⁸)` (coordinator; the identity is checked in
>   `sunit_r1/p2q_identity.py`). Sign case `ε_a = −ε_b` (`2 cos 2θ sin φ = s·sin(θ + φ)`): in the same way
>   `σ⁴ = ±(π⁸ + π̄⁸ − s·π²π̄⁶)/δ`, `δ = 3` if `Re π⁴ ≡ −s (mod 3)`, else `δ = 1` (review z27). The sub-agent finds two
>   genus-one quotients of rank 2 (PARI), so the case is undecided; no solution with `|Re π|, |Im π| ≤ 1500`, any `q`.

Lines 45-46, replace by:
> - Prior art: MathPages kmath417 argues in outline for centres with at most four representations (`pq` and `p^k`,
>   `k ≤ 4`, for nine squares). The prime-power case is Lemma R1 of run 13 (review z22). No outside source found for
>   S1, S2 or the `p²q` reduction (searches listed in `sunit_r2/PRIOR_ART_S.md` and in review z27 §5).

Lines 48-49, replace by:
> So the unconditional statement today is: **the centre root of a 3×3 magic square of nine distinct squares is not a
> prime power and not a product of two primes** (written proofs, reviewed by z27 in run 14; the `pq` case does not use
> rule E or PARI).

Line 103 (§5 item 1), replace "reduce the second sign case; then the equation `σ⁴ = ±(sπ⁸ + π²π̄⁶ − sπ̄⁸)`" by
"both sign cases are reduced (review z27); treat the equations `σ⁴ = ±(sπ⁸ + π²π̄⁶ − sπ̄⁸)` and `σ⁴ = ±(π⁸ + π̄⁸ − sπ²π̄⁶)/δ`".

## 8. CI lines (job `research`; times measured here, 2 shared cores, `nice -n 10`)

```
RP=experiments/research-pairing
python3 -I -B $RP/sunit_r1/s1_check.py      | diff - $RP/sunit_r1/s1_check.txt         # 0.4 s
python3 -I -B $RP/sunit_r1/p2q_identity.py  | diff - $RP/sunit_r1/p2q_identity.txt     # 0.9 s
python3 -I -B $RP/sunit_r2/s2_setup_check.py | diff - $RP/sunit_r2/s2_setup_check.txt  # 0.1 s
python3 -I -B $RP/sunit_r2/s2_patterns.py   | diff - $RP/sunit_r2/s2_patterns.txt      # 0.6 s
python3 -I -B $RP/sunit_r2/s2_rule_checks.py | diff - $RP/sunit_r2/s2_rule_checks.txt  # 5.7 s (cypari2)
python3 -I -B $RP/sunit_r2/s2_p2q.py        | diff - $RP/sunit_r2/s2_p2q.txt           # 4.5 s
python3 -I -B $RP/sunit_r2/s2_search.py     | diff - $RP/sunit_r2/s2_search.txt        # 56 s
```
If review z27's scripts are copied to `$RP/sunit_r2/z27/` with their outputs (all deterministic, each ends `# matches`):
```
Z=$RP/sunit_r2/z27
python3 -I -B $Z/p2q_reduction.py    | diff - $Z/p2q_reduction.txt     # 1 s (sympy)
python3 -I -B $Z/supports_indep.py   | diff - $Z/supports_indep.txt    # 0.8 s
python3 -I -B $Z/rank_check.py 2>/dev/null | diff - $Z/rank_check.txt  # 0.3 s (cypari2)
python3 -I -B $Z/certify_ruleE.py 2>/dev/null | diff - $Z/certify_ruleE.txt  # < 1 s (cypari2)
python3 -I -B $Z/rules_PQ_indep.py   | diff - $Z/rules_PQ_indep.txt    # 31 s
python3 -I -B $Z/indep_two_primes.py 2>/dev/null | diff - $Z/indep_two_primes.txt   # 170 s (sympy sqrt_mod)
```
(`-B` keeps `__pycache__` out of the tree; it is gitignored anyway, so this is a [nit].)

## 9. LEDGER rows (tier C)

> | **Theorem S1: the three circle points of a seven-square configuration never lie in `±i·⟨ξ/ξ̄⟩` for one Gaussian
> integer `ξ` prime to `ξ̄`, `N(ξ) > 1`; so they generate a group of rank at least 2, and the primitive centre root is
> not a prime power (the last is Lemma R1 of run 13, z22)** (run 14, research round 8, the coordinator's; reviewed by a
> separate AI agent, z27: holds) | `experiments/research-pairing/sunit_r1/` | `s1_check.py` (0.4 s); z27's three-method
> check of `p^k`, `p < 200`, `k ≤ 6`. Unique factorisation in `ℤ[i]` only. Not read by a person |

> | **Theorem S2: in a primitive seven-square configuration with centre root `p^k q^l` (`p ≠ q`, both `≡ 1 mod 4`) the
> exponent vectors of the three circle points have one of two shapes, with explicit divisibilities and
> `p < 2q^l`, `q < 2p^k`; seven rules close families of shapes; no seven-square configuration, hence no magic square of
> nine distinct squares, has centre root `pq`; for `p²q` one support remains (up to `σ ↔ σ̄`), reduced in both sign
> types to `σ⁴` equal to an explicit Gaussian integer in `π`** (run 14, research round 8, sub-agent s2, the `p²q`
> reductions by the coordinator and z27; reviewed by z27: holds, text fixes) | `experiments/research-pairing/sunit_r2/` |
> `s2_*.py` (about 70 s in all); z27: 22,155 `pq` with `q < 3000` and 1,892 `p²q` with `p, q < 500` by three methods,
> 0 relations; support counts reproduced (1,654; 845 up to `σ ↔ σ̄`). Rests on Fermat's `X⁴ − Y⁴ = Z²`, Fermat–Euler's
> four squares and, for rule E only, PARI's `ellrank` (class group certified). Not read by a person |

## 10. Not checked

- `seven_search.txt`'s claim (ROUND8 l.41) that no three-full-line configuration exists to centre root `10⁹`
  (I did not read `seven.c`; z22's independent search to `10⁶` is the run-13 evidence).
- PRIOR_ART_S §1.1/§1.3 (ESS and Evertse constants) beyond the arithmetic; the Beukers–Schlickewei and Evertse forms
  remain unresolved, as the file says. formal-conjectures #8274 itself (GitHub access refused here).
- Weisenberg's full text (PDF fetch failed); Hill arXiv:2510.08286 (not reopened).
- No Lean; nothing about `good_prime_mechanism/` or `xexc_curves/` (other reviewers).


## Final

Written 15:32 UTC. Bottom line: **S1 holds; S2 holds** (rule E given PARI's 2-descent, which is certified
here: R = 0, class group of ℚ(√2) certified). Tier C for both after the text fixes of §7. S1's corollary is Lemma R1
of run 13 (z22) with a different, shorter, more general proof; it must cite R1. Step U is L4's Lemma 3 (same fact,
L4's proof more elementary). Fixes: Step U's sentence on ±B is false as written (conclusion right); S1's rank-≥2
remark needs one sentence; the `pq` corollary's dependency line omits rule C (Euler's four squares); the table counts
both σ-orientations (845 open up to σ ↔ σ̄, not 1,654); "the other sign case was not reduced" is inaccurate — it
reduces to σ⁴ = ±(π⁸ + π̄⁸ − sπ²π̄⁶)/δ, δ ∈ {1, 3} (new here, sympy + exact gcds); S2(d)'s printed cos–sin direction
has a sign slip. Independent exact checks: 22,155 `pq` (q < 3000), 1,892 `p²q` (< 500), 126 `p^k`, 990 `p^kq^l`, by
Gaussian factorisation, Cornacchia and brute force: 0 relations; consistent with L4's runs. All bundle scripts
rerun byte-identical. Prior art: nothing beyond kmath417 (outline, nine squares, ≤ 4 representations) and R1.
Scratch: /home/claude/conductor/z27/.
