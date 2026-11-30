Written by an AI model, not read by a person.

# Seven squares with centre root M·q^l: an exact algorithm for a fixed cofactor M

Research session, 28 November 2026 (round 11), revision 3. Tier C for Theorem HC, tier D for (HC1), (HC2); nothing
here has been read by a person; read by two hostile AI agents (chkfc, z37), see §7. No priority is claimed for
anything in this note; §6 says what was searched and what overlaps.

## 0. Statement

A *seven-square configuration* (magic hourglass of squares) with centre root `e` is a set of seven distinct
positive squares `e²`, `e² ± a`, `e² ± b`, `e² ± c` with `0 < a < b`, `c = a + b`.

**Theorem HC (written proof below; tier C; hostile checks by two AI agents, chkfc and z37: holds).** Let `M ≥ 1` be an
integer all of whose prime factors are `≡ 1 (mod 4)`. Call a configuration with centre root `M·q^l` (`q ≡ 1 (mod 4)`
prime, `q ∤ M`, `l ≥ 1`) *`q`-reduced* if its three deviations are not all divisible by `q²`.
Then:
(a) the set of triples (`q`, `l ≥ 1`, `q`-reduced configuration with centre root `M·q^l`) is finite and is the output
of Steps A and B of §3;
(b) the configurations with centre root `M` are the output of Step 0;
(c) every configuration with centre root `M·q^l` is `q^{2j}` times (deviations) one of (a) or (b), for some `j ≥ 0`.
The procedure uses only: the Gaussian integers of norm `M²`, the prime factorisations of integers `≤ 4M²`, fourth
roots of integers `≤ 9M⁴`, and exact integer arithmetic. (So "no output" for `M` means: no configuration with centre
root `M·q^l` for any such `q` and any `l ≥ 0`.)

**Computed (exact scripts, run on 28 November 2026; counts in §5).**

- (HC1) For every integer `M ≤ 10⁷`, every prime `q` and every `l ≥ 0` there is no seven-square configuration with
  centre root `M·q^l`. Equivalently: if a seven-square configuration has centre root `e`, then `e / q^{v_q(e)} > 10⁷`
  for every prime `q` dividing `e`. (`hgm_sweep.c`, §5; the reduction from arbitrary `M` and `q` is in §1.)
- (HC2) Two primes: for every prime power `p^k ≤ 10⁹` (`p ≡ 1 mod 4`), every prime `q ≠ p` and every `l ≥ 1`, no
  configuration with centre root `p^k q^l`. So a configuration with centre root `p^k q^l` would need both `p^k` and
  `q^l` above that bound. (`../hourglass_fixed_prime_power/`: a separate implementation of the same argument for
  two primes, by the same session; its `NOTES.md` has the counts. For `p^k ≤ 10⁷` this is also contained in (HC1).)

A 3×3 magic square of nine distinct squares contains a seven-square configuration with the same centre, so (HC1)
also holds for the centre root of such a square. (HC2) says nothing new about nine squares, where two-prime
centres are already excluded (round 9, and earlier in the sources of §6).

What this is **not**: a proof that no configuration exists with a two-prime centre. The method fixes one factor of
the centre; it gives nothing uniform when both prime powers are large.

## 1. Lines

`x > 0` has `e² ± x` both squares iff `x = 2uv` with `u² + v² = e²`, `u > v > 0`; then `e² ± x = (u ± v)²`. With
`G = u + iv`: `N(G) = e²` and `x = Im(G²)`. `x` determines `{u, v}`, so it determines `G` up to units and conjugation.
Call such a class a *line* and `x` its *deviation*. A configuration is three distinct lines with deviations
satisfying `ε₁x₁ + ε₂x₂ + ε₃x₃ = 0` for some signs.

Reduction to primes `≡ 1 (mod 4)`: if a prime `r = 2` or `r ≡ 3 (mod 4)` divides `e`, then `r | G` for every `G` of norm
`e²` (for `r = 2`: `(1+i)² | G`), so every deviation is divisible by `r²` and dividing gives a configuration with centre
root `e/r`. So it is enough to treat `e = M q^l` with all primes of `M` and `q` congruent to `1 (mod 4)`, `q ∤ M`.
The remaining cases of "arbitrary integer `M ≤ B`, arbitrary prime `q`, `l ≥ 0`" reduce to these as follows.
(a) Replace `M` by its largest divisor `M₁` with all primes `≡ 1 (mod 4)` (dividing out the other primes as above);
`M₁ ≤ M ≤ B`. (b) If `q = 2` or `q ≡ 3 (mod 4)`, divide `q^l` out: centre root `M₁`, the case `l = 0`. (c) If `q ≡ 1 (mod 4)`
divides `M₁`, move the `q`-part of `M₁` into `q^l`: the new cofactor `M₁ / q^{v_q(M₁)}` is again `≤ B` and prime to `q`.
(d) If the cofactor is `1`, then `𝒲/±` has one element and Steps 0, A, B are empty: with centre root `q^l` every
line with `n = l` is the same line, so by Lemma 1 there is no configuration (this is the known prime-power case).
The sweep therefore starts at `M = 5`.

Fix `q = σσ̄`. Every `G` of norm `M²q^{2l}` is `unit · w · σ^{l+n} σ̄^{l−n}` with `N(w) = M²`, `−l ≤ n ≤ l`. Then
`G² = ± W · q^{2(l−|n|)} · σ^{4n}` (for `n ≥ 0`; `σ̄^{4|n|}` for `n < 0`), `W = w²`. Conjugating `G` replaces `(w, n)` by
`(w̄, −n)` and changes the sign of the deviation. So every line is `(W, n)` with `0 ≤ n ≤ l`,
`W ∈ 𝒲 = { w² : N(w) = M² }` taken up to sign (the set is closed under conjugation), with deviation

    x(W, n) = ± q^{2(l−n)} · Im(W σ^{4n}).

For `n ≥ 1` the lines `(W, n)`, `(W′, n)` are equal iff `W′ = ±W`; for `n = 0`, iff `W′ = ±W` or `±W̄`.

## 2. Three lemmas

**Lemma 1 (valuation).** If `n ≥ 1` then `Im(Wσ^{4n})` is prime to `q`. *Proof.* `2i·Im(Wσ^{4n}) = Wσ^{4n} − W̄σ̄^{4n} ≡
−W̄σ̄^{4n} (mod σ)`, a unit modulo `σ` because `N(W) = M⁴` is prime to `q`. A rational integer not divisible by `σ` is
not divisible by `q`. ∎

So `v_q(x(W, n)) = 2(l − n)` for `n ≥ 1` and `≥ 2l` for `n = 0`. In a relation the least valuation occurs at least
twice. Hence, with `n* = max nᵢ`: if `n* ≥ 1` then two lines have `n = n*`; and all three deviations are divisible by
`q^{2(l−n*)}`, so dividing by it gives a configuration with centre root `M q^{n*}`. **So every configuration with centre
root `M q^l` is `q^{l−n*}` times one with centre root `M q^{n*}` in which two lines have `n = n*` (or `n* = 0`).** It is
enough to find, for every `l ≥ 0`, the configurations with `n₁ = n₂ = l`.

**Lemma 2 (non-vanishing).** Three elements of `ℚ(i)` of the same absolute value, with any signs, do not sum to
zero. *Proof.* Three vectors of equal length summing to zero make angles `2π/3`; the ratio of two of them would be
a primitive cube root of unity, which is not in `ℚ(i)`. ∎

**Lemma 3 (direction).** If `X` is a primitive Gaussian integer (no rational integer `> 1` divides it), `g` is a
primitive Gaussian integer and `Xg ∈ ℚ`, then `g = ± X̄`. *Proof.* `g = t X̄` with `t ∈ ℚ`; both sides primitive gives
`t = ±1`. ∎ (`σ^{m}` is primitive for `m ≥ 1`, since `q ∤ σ^m`.)

## 3. The procedure

Let `𝒲/±` be listed as `W₁, …, W_τ` with square roots `wᵢ` (`wᵢ² = Wᵢ`); `τ = ∏(2kᵢ + 1)` for `M = ∏ rᵢ^{kᵢ}`.

**Step 0 (`l = 0`).** Lines are the `W` with `Im W ≠ 0` up to conjugation; deviations `|Im W|`. Test `x + x′ = x″`
over the distinct deviations.

**Step A (`n₁ = n₂ = n₃ = l ≥ 1`).** The lines are three distinct elements of `𝒲/±`. With `H = ε₁W₁ + ε₂W₂ + ε₃W₃`,

    relation  ⇔  Im(σ^{4l} H) = 0  ⇔  σ^{4l} H ∈ ℤ.

`H ≠ 0` (Lemma 2). Write `H = c·g`, `g` primitive. By Lemma 3, `g = ±σ̄^{4l}`, so **`N(g) = (q^l)⁴`**. Procedure: for
every triple and every sign pattern compute `N(g)`; if it is a fourth power `r⁴` with `r = q^l` a power of a prime
`q ≡ 1 (4)`, `q ∤ M`, test `Im(σ^{4l}H) = 0` for both `σ` above `q`. (For `l ≥ 1` a relation forces `N(g) = q^{4l} > 1`, so triples with `N(g) = 1`, in particular with `Im H = 0`, are
dropped; nothing is lost. Centre root `M` itself is Step 0, which works with lines up to conjugation.)

**Step B (`n₁ = n₂ = l`, `n₃ = l − h`, `1 ≤ h ≤ l`).** Put `κ = ε₁W₁ + ε₂W₂` (`≠ 0`: the lines are distinct) and
`ω = σ/σ̄`. The relation is `Im(σ^{4l}κ) + ε₃ q^{2h} Im(W₃ σ^{4(l−h)}) = 0`.

(i) *`σ̄^{2h}` divides `κ`.* The second term is divisible by `q^{2h}`, so `σ^{4l}κ − σ̄^{4l}κ̄ ≡ 0 (mod σ^{2h})`; since
`4l ≥ 2h` this gives `σ^{2h} | κ̄`, i.e. `σ̄^{2h} | κ`.

(ii) *Finitely many `q`.* `κ = ε₁ (w₁ + u w₂)(w₁ − u w₂)` with `u = 1` if `ε₁ε₂ = −1`, `u = i` if `ε₁ε₂ = +1`. A common
prime divisor of the two factors divides `2w₁`, which is prime to `σ̄`. So `σ̄^{2h}` divides one factor `f`, and
**`q² | N(f)`, `0 < N(f) ≤ 4M²`.** The candidates `q` are the primes `≡ 1 (4)`, not dividing `M`, whose square divides
`N(w₁ + u w₂)` or `N(w₁ − u w₂)`.

(iii) *`l` is determined.* By (i), `H′ := κ ω^{2h} + ε₃ W₃` is a Gaussian integer, and `H′ ≠ 0` by Lemma 2
(`H′ = ε₁W₁ω^{2h} + ε₂W₂ω^{2h} + ε₃W₃` is a sum of three elements of `ℚ(i)` of absolute value `M²`, since `|ω| = 1`). Since
`q^{2h} σ^{4(l−h)} = σ^{4l} ω^{−2h}`,

    relation  ⇔  Im( q^{2h} σ^{4(l−h)} · H′ ) = 0  ⇔  σ^{4(l−h)} H′ ∈ ℝ.

If `l − h = n ≥ 1`: by Lemma 3 the primitive part of `H′` is `±σ̄^{4n}`, so **`N(prim H′) = q^{4n}`**. If `l = h`: `H′`
is real, `N(prim H′) = 1` (and `Im W₃ ≠ 0`, else the third deviation is `0`).
Procedure: for every pair `W₁ ≠ ±W₂`, sign `ε₁ε₂`, candidate `q`, each `σ` above `q`, each `h ≥ 1` with `σ̄^{2h} | κ`, each
`W₃ ∈ 𝒲/±` and `ε₃`: compute `N(prim H′) = q^v · N′`; only if `N′ = 1` and `4 | v` set `l = h + v/4` and test the relation
exactly.

**Finiteness and completeness.** By Lemma 1 every configuration is a `q`-power multiple of one with `n₁ = n₂ = l ≥ 1`
(these are the `q`-reduced ones: a line with `n = l ≥ 1` has deviation prime to `q`) or of one with centre root `M`;
the former are in Step A or B, the latter in Step 0. Step A: finitely many triples, each fixes `(q, l)` through
`N(g)`. Step B: finitely many pairs, candidates `q`, `h ≤ v_q(N(f))/2`, third lines, and `l` is fixed by `v`. This proves
(a), (b), (c) of Theorem HC. The set of *all* configurations with centre root of the form `M·q^l` is of course
infinite as soon as one exists (multiply by powers of `q`; a configuration with centre root `M` counts for every `q`). ∎

*Remark (sharper form of Step B (ii); review z37).* For `f = w₁ ± uw₂` with `N(w₁) = N(uw₂) = M²` one has
`f̄ = M² f/(w₁·uw₂)`, so `v_σ(f) = v_σ̄(f)` for every `σ` above a prime `q ∤ M`. Hence `σ̄^{2h} | f` implies
`q^{2h} | f` in `ℤ[i]`; as `M` is odd, `(1 + i) | f`, so `2q^{4h} ≤ N(f) < 4M²`, i.e. `q^{2h} < √2·M`. In particular
"`q² | N(f)`" is the same as "`q | N(f)`, `q ∤ 2M`" (so the filter removes almost nothing, as the check observed).
This is the argument of eqs. (17)–(19) of `block-balance.md` (§6). The proof uses only finiteness; the programs
use the weaker test `q² | N(f)`. (z37 checked `v_σ(f) = v_σ̄(f)` and the bound on all 339 712 factors for eligible
`M ≤ 2·10⁴`.)

The two-prime case `M = p^k` is the same procedure with `w = π^{k+m} π̄^{k−m}`; it is written out and implemented
separately in `../hourglass_fixed_prime_power/` (there only configurations primitive at `p` are listed, in the
shapes (2a) and (2b) of round 10).

## 4. Why this does not settle two primes

For each `M` the procedure ends, but the work grows with `M`, and nothing bounds the number of steps uniformly.
In Step A the question "is `N(prim(ε₁W₁ + ε₂W₂ + ε₃W₃))` the fourth power of a prime power" for `M = p^k` is the
side-family problem of round 10 (Theorem M there, families with quotient `±3`), still open for the exponents
listed in `../hourglass_long_shots/`. In Step B the candidates `q` come from square factors of
`Re π^{2t}`, `Im π^{2t}`, `1 ≤ t ≤ 2k`, and there is no reason visible here why the final equality must fail; it
fails in every case computed.

## 5. Computations and controls

All scripts are exact (Python integers; 64/128-bit integers in C; the range count for `M ≤ 10⁷` is in the header
comment of `hgm_sweep.c` and was re-derived by the hostile check).

| script | what it does | result (28 Nov 2026) |
|---|---|---|
| `control_m.py` | 600 planted solutions (third line weighted by the rational number that makes the relation hold; 300 for Step A, 249 + 51 for Step B) must be returned by `hgm.solve_M`; brute force over 18 cofactors, 8 primes, `l ≤ 3` (this brute force builds its lines from the same lists `W` as `solve_M`, so it does not test §1) | 600 of 600 found; brute force 0 relations in 203 176 pairs; `# matches` |
| `../hourglass_fixed_cofactor_check/` (hostile sub-agent) | brute force without Gaussian factorisation (all `u² + v² = e²`): 88 cofactors `M ≤ 700`, 6 primes, `l ≤ 3`, and all `e ≤ 10⁵`; weighted relations with solutions compared with `solve_M`; a weighted copy of the C program to fire its event lines | weight 1: 0 relations; weighted: 89 of 89 and 937 of 937 expected configurations returned, none extra; C events: 70 lines printed, 70 confirmed, 32 configurations as `solve_M`; see `CHECK_FC.md` |
| `compare_c.py` | counters of `hgm_sweep.c` against `hgm.solve_M` for all `M ≤ 4000` (12 counters, including the sum of the `q`-adic valuations met in Step B) | all equal; `# matches` |
| `hgm_sweep.c` + `verify_flags.py` | the sweep (HC1) | see `sweep_*.txt` and the table below |

The first version of `hgm.py` had a bookkeeping error (the square root `w` was not kept in step with the sign of
`W`); the planted-solution control found it (469 of 600), and it was fixed before any sweep. The control is the
reason to believe Step B is implemented as written.

Sweep (HC1), from the `COUNTERS` lines (`verify_flags.py` adds the files and checks the ranges are contiguous):

| quantity | value |
|---|---|
| range of `M` | `1 ≤ M ≤ 10⁷` (ten files `sweep_*.txt`, contiguous) |
| eligible cofactors `M` (all prime factors `≡ 1 mod 4`, `M ≥ 5`) | 814 182 |
| elements of `𝒲/±` in total; largest `τ` | 8 926 048; 405 |
| Step 0: pairs of distinct deviations tested; relations found | 27 768 431; 0 |
| Step A: (triple, signs) tested; fourth-power norms (all with a prime of `M`); with root prime to `M` | 10 709 766 548; 23 628 780; 0 |
| Step B: (pair, sign); (pair, sign, candidate `q`); `H′` tested; `N(prim H′)` a power `q^{4n}` | 246 483 046; 259 453 906; 1 617 040 056; 0 |
| zero `H` or `H′` (Lemma 2 says none) | 0 |
| configurations | **0** |

Run time: 81 CPU-seconds for `M ≤ 10⁶`; about 30 CPU-minutes in all for `M ≤ 10⁷` (ten runs `./hgm_sweep a b`). The
ten stored files are from the final source. The sweep was run twice: an earlier build (before the two diagnostic
counters `vsum`, `pure` and the header comment were added) gave the same values for all shared counters in all ten
ranges, and no event line.

**(HC1), as computed: for every integer `M ≤ 10⁷`, every prime `q` and every `l ≥ 0`, there is no seven-square
configuration with centre root `M·q^l`.**

The event path of the C program (lines `A4`, `B`, `C0`) never fires on the real problem. It was exercised by two
weighted copies of the program: the hostile check's (70 event lines, all confirmed) and review z37's (62 weights,
`M ≤ 6000`: 884 `A4`, 652 `B`, 326 `C0` lines, each re-checked exactly; the confirmed relations with centre root
`≤ 3·10⁴` equal those of z37's own solver, which equal a brute force over all `u² + v² = e²`). The proof of §§1–3
has been read by two hostile AI reviews (the sub-agent chkfc: "holds with fixes", F1–F8 applied in revision 2;
review z37: holds, fixes R1–R7 applied in revision 3) and by no person.

## 6. Prior art (bounded search) and overlap

Searched on 28 November 2026: two web searches (magic hourglass + prime power / cofactor / Gaussian integers;
three Pythagorean triangles with a common hypotenuse and additive areas), which returned Cain (arXiv:1908.03236),
Woll (arXiv:1809.03067), MathPages kmath417, Hill (arXiv:2510.08286) and nothing on a fixed cofactor;
github.com/uwe-schwarz/magic-squares-of-squares at commit d35c18f (27 August 2026), where
`research/prime-support/dominant-identity-scan.md` was read in full, `block-balance.md` (statement and §§5–7),
`center-relation-scan.md` and `two-block-factor-scan.md` (status sections), and all `.md` files were searched for
"fixed", "finitely many", "linear in", "effective". Their code was not run. Not searched: MathSciNet, zbMATH;
Voronsbekher's PDF (Zenodo 10.5281/zenodo.21910218) was not opened.

- **Step A is in that repository.** `block-balance.md` §§5–7 has the identity (for three offsets that are units at a
  prime `p`: `Im(π^{4k}H) = 0`, `H ≠ 0`, with the cube-root-of-unity argument of Lemma 2), used there for a height
  bound in the nine-square problem; `dominant-identity-scan.md` reports a scan of `N(H) = ` fourth power over all
  `M ≤ 10⁶` for relations of type 111 and 211, with no hit. Their count of eligible `M` (87 882, with `M = 1`) and of
  values `G` (1 669 756) agree with this sweep (87 881 without `M = 1`; `2·834 877 + 2`).
- `center-relation-scan.md` reports an exhaustive scan of all centre roots `e ≤ 5·10⁸` with no relation of type 111
  (their statement; not re-run here). (HC1) and (HC2) concern centres far above that bound but of a special form.
- `hourglass-sunit.md` §2 has "the largest exponent occurs at least twice" (Lemma 1 here).
- **Step B (i)–(ii) is also in that repository**, in `block-balance.md` §9 ("Divisibility forced by the exceptional
  offset", eqs. (14)–(19)), for the nine-square problem: for the offset that is not a unit at `p`, with local index
  `j` and `h = k − |j|`, `π̄^{2h}` divides the signed sum `U` of two unit residual squares; `U = x² + y² =
  (x + iy)(x − iy)` with factors coprime at `π`; `p^{2h}` divides one factor, so `p^{2h} < √2·M`. (Revision 2 read only
  the statement and §§5–7 of that file; found by review z37.) Step B (iii)'s identity is eq. (23) of `block-balance.md` §9
  (`G₀ − π^{4h}U₀ = n₀π̄^{4|j|}`, `n₀ ∈ ℤ`), there for a given exponent; reading `l` off `N(prim H′)`, the use of Steps
  A and B as a finite procedure for a fixed cofactor, and (HC1), (HC2) were not found (review z44; review z37 had
  reported Step B (iii) as not found in the files it read). That is a bounded negative search, not a claim that they
  are new. The two-prime theorem of that repository (`two-block-exponent-one.md`) is for 3×3 squares only; for
  seven squares `hourglass-sunit.md` §5, (24), shows only that an intermediate local index is needed.

## 7. Revision history

- Revision 1 (28 Nov 2026): first version; reviewed by the hostile sub-agent `chkfc`
  (`../hourglass_fixed_cofactor_check/CHECK_FC.md`: "holds with fixes"; that file describes revision 1).
- Revision 2 (same day): F1 statement of Theorem HC and the finiteness paragraph restated for `q`-reduced
  configurations; F2 the cases `q | M` and cofactor `1` written in §1; F3 all ten sweep files regenerated from the
  final source (same counters as the first run); F4 integer ranges written in the header of `hgm_sweep.c`;
  F5–F8 wording in §0, §3 Step A, §5 and in `../hourglass_fixed_prime_power/NOTES.md`; the reviewer's remark on the
  square-factor condition added after §3. The two-prime sweep was extended to `10⁹` and the cofactor sweep to `10⁷`
  after the review; the reviewer did not see those runs.
- Revision 3 (run 15 integration, 28–29 Nov 2026): review z37 (`reviews/review_z37.md`: Theorem HC holds; (HC1),
  (HC2) and the nine-square corollary hold; the prior-art bullet failed as stated). R1 names: Theorem FC → Theorem HC,
  (C1) → (HC1), (C2) → (HC2), Step C0 → Step 0 (the old names clashed with Theorems F and C and with
  `UNIFORM_RANK.md` C2–C4; the event tag `C0` of the programs is unchanged); R2 §3 Step B (iii) wording; R3 the Remark
  after §3; R4 §6 Step-B bullet (Step B (i)–(ii) is in `block-balance.md` §9); R5 §5; R6 the status lines; R7
  `NOTES.md`. No program, output or count changed; z37's scripts are in `experiments/referee_z37/`.
