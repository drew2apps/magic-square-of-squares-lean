Written by an AI model, not read by a person.

# REVIEW_G2: hostile review of `round17_m2u_families` (M2U_FAMILIES.md, G2-1 ... G2-11, G2-K, G2-K1, G2-F)

**Verdict: NOT BROKEN, with 11 corrections** (0 errors affecting a theorem; 1 error not affecting a theorem;
2 gaps; 8 wording). Reviewer: sub-agent "g2check", round 17, 30 November 2026. I did not see how the work was
produced. Own code only (cypari2; `G2_lib` not imported); the reviewed files were not edited. Nothing was sent or
published. Everything below that is not marked "by hand" is floating point or a finite test, with its count.

No inequality of G2-K, G2-6, G2-7, G2-8, G2-9 was violated in any test, no planted case was wrongly excluded,
and the two quoted lemmas (CS1), (CS2) agree with the source as far as I could read it. What is wrong is the
strength of several status words and four places where a statement says more than its proof.

## A. What was checked and holds

| claim | how checked here | result |
|---|---|---|
| G2-K numerator: `B + U + 2 log c ≤ 37 log k + 7.896` (sq), `+ 20.72` (tw) | by hand from `Δ`, `b₂`, `j`, `jsize` (all four re-derived: `Δ = 2¹⁰S⁸m⁴n⁴D₀⁶`, `c₄ = 64S²D₀²Q₄`, `j = 256Q₄³/(S²m⁴n⁴) ≥ 1728`); constants `7.8959`, `20.719`; `check_K.py` at 1,500 + 1,500 curves (all pairs `r ≤ 40`; `s ∈ {1, 2, r−1, r−3}` to `r = 300`; composite and prime-power `r`; all ratios with `m` or `n` a square or twice a square, `r ≤ 300`; random), `check_big.py` at 90 + 90 curves to `r = 10⁶` | holds; least slack 2.928 (sq), 2.582 (tw) |
| G2-6: `ĥ(G) ≥ log k − (2.640 + ¼ log j)/16 ≥ (31/32) log k − 0.295`, same with `2 log k`, `31/16` | by hand (every step: `¼ log j ≤ 2 log 2 + log(S/|mn|)`, `|m|n ≥ 2r(r²−1) ≥ 0.53 k^{3/2}`, `|mn| > k`, `ρ ≤ 0`, lowest terms, `N₁₆ ≥ k¹⁶`); same curves | holds; least slack 0.281, 0.288; second inequality slack ≥ 0.060, 0.022 |
| `2σ′`, `4σ′ ∈ E⁰(ℚ_p)` for every `p` (used by G2-6, G2-8) | by hand, directly from the reduction of `E^(D)` (no local-height formula needed: see finding 8); exact test at every bad prime of the minimal model, 3,000 curves | holds, 0 failures |
| numerator of `x′(4σ′)` in lowest terms `≥ k¹⁶`, resp. `k³²` | exact, 3,000 curves; `P(μ) ≥ 1/256` on 10,001 exact grid points | holds |
| thresholds `k ≥ 11`, `k ≥ 19`; the four small curves | by hand (`L > 2.322`, `L > 2.926`); `K = 36.900; 19.270, 19.999, 19.566` (`check_misc.py` D) | holds |
| `K < 48`, `K < 24` | 3,180 curves, `r` up to `10⁶`: `K ∈ [35.29, 37.08]`, `[16.71, 20.03]` | holds |
| "every exceptional ratio" covers all parametrised ratios | `E_a`, `G`, `N`, `Den` are symmetric in `m ↔ n` and depend on `m², n²` only; both types, `m < n` (e.g. `(2,1)`), `n < 0` included in the tests; smallest `k` are 5, 13, 17, 25 | holds |
| `B`, `U`, `c`, `ĥ` are the quantities of `MOONSHOT_M2.md` §11 | `exact_last_pair.height_bounds` read; re-implemented from its formula; PARI's `ĥ` is `lim h(x(2ⁿP))/4ⁿ` (6 + 6 curves, `n = 7`, difference `≤ 4·10⁻⁴`, inside `(B+U)/4⁷`) | same quantities |
| (CS1), (CS2) as quoted | Cremona–Prickett–Siksek 2006 opened (author's PDF, through the fetch tool, two separate questions): eq. (1) `h − ĥ = Σ Ψ_v`; Theorem 2; `Ψ_v = 0` on `E⁰` for a model minimal at `v`; Table 1 (`I_m`, `m` even: `m/4`; `m` odd: `(m²−1)/(4m)`); Theorem 15 (Silverman) with `¼ log⁺|j|`, `log⁺|b₂/12|`, `log 2*`, `1.946`; their `ĥ` is twice Silverman's and `h = Σ_v log max(1, |x|_v)` | correct up to one omitted term that is zero here (finding 7) |
| (CS2) numerically, not through rational points | `Ψ_∞` from the series (eq. (10)), 292 curves × 400 real points on both components (`check_cs2.py`) | largest `Ψ_∞ = 3.35`; largest `Ψ_∞ − B_∞ = −3.81` |
| G2-4 (finite part of the height) | own route: `2λ̃_∞` from the series, not from the σ-function; 182 + 182 curves (`check_g24.py`) | agrees to `1.1·10⁻¹⁴` |
| G2-5 range | 761 + 761 curves incl. `s = 1` to `r = 3000` and the convergents of `1 + √2`; 57-digit run to `r = 10⁶` | inside; `max α = 0.231049` (equal to `(log 2)/3` to the digits shown; not proved); `log 2 − α′ > 0` (least `3.7·10⁻²²`) |
| G2-7 | 426 curves (every 5th pair, `46 ≤ r ≤ 85`), 29 with points beyond the section (`check_lower.py` part 1); own table of component exponents (Kodaira symbol + Tamagawa number of PARI's minimal model, 2 and additive primes included) | no height below `λ`; least ratio 2.51 |
| G2-8, the term `W_p` | all 71 curves with `r ≤ 120` where an odd `p` divides a Tamagawa number (the note's count 38 + 33 = 71 is reproduced); 86 (point, `p`) cases, 9 of them with `qP ∉ E⁰` at such a prime (`ℓ`-adic arithmetic) | holds, least slack 11.1 |
| G2-8 on the section, and planted `pσ` | 990 curves (every 37th pair, `r ≤ 300`): 2,966 of 2,970 (curve, `p ∈ {3,5,7}`) excluded, the other 4 at `(2,1)`; `ellisdivisible` on `σ + T` never contradicts; `q₀²ĥ(σ)/(log e₃ − B_∞) ≥ 1.153`, so the criterion can never exclude `p` for the planted `pσ` | holds |
| G2-8 proof | read for a hidden use of saturation or of G2-5 | none found; it uses only `q₀σ ∈ E⁰` everywhere, `2T = O`, `p ∤ c_ℓ ⇒` multiplication by `p` is bijective on the component group |
| G2-9 arithmetic | by hand: `e₃ ≥ |d|k²/6 − 5/12`; `−5.93`, `−6.62`; `log k > 6.32 ⇒ r ≥ 24`; `log k > 9.90 ⇒ r ≥ 142`; `1025`; `420`; `check_cs2.py` part 2 at 3,000 curves (slack ≥ 1.50, 2.19) | holds given G2-5 and the caveats (findings 3, 4) |
| G2-2 | re-derived by hand (the four cases, both quotient maps, torsion points); exact classes at 8,156 ratios (`r ≤ 200`) | holds |
| G2-3 | lemma re-derived by hand (`(λ′+1)³(λ′−3)`, the conic, `X = −2t`); converse on 1,919 `(c, t)`; `elltors` at 5,224 curves (`r ≤ 300`) | holds |
| the auxiliary curves | `Y² = X(X²−6X+1)`: conductor 32, torsion `ℤ/2`; `Y² = W(W²+6W+1)`: 32, `ℤ/4`; `Y² = X³+2X²−X`: 128, `ℤ/2`; `Y² = X(X−1)(X−4)`: 48, `(ℤ/2)²`. PARI `ellrank` upper bound 0 at all four (a 2-descent bound: unconditional), and `L(E,1) = 0.6555, 0.6555, 1.4271, 0.8429 ≠ 0` (rank 0 then also by Kolyvagin with modularity) | rank 0 is unconditional |
| G2-K1 | 60 curves (30 per type: the 12 with the largest `N` of each type, the 4 with the smallest margin, the small curves, a spread): own `e`, `e₃`, `B_∞`, `λ`, `N`; `ellisdivisible` on `σ + T` for every prime `≤ max(N, 7)` (a method different from the auxiliary primes) | 60 of 60; `N` and `e` equal to the table at 60 of 60; `N` up to 13 (sq), 15 (tw) |
| "the section is divisible by no prime" (computed claims) | PARI `ellisdivisible` on `σ + T`, exact, no height bound (`check_div.py`): `p = 3` at all 5,860 curves with `r ≤ 120`, `p = 5` at every 3rd; and at all 1,661 curves with `r ≤ 500` where an odd `p ≤ 7` divides a Tamagawa number (the note's count 38 + 33 + 1,085 + 505 is reproduced), for each such `p`; control: 24 planted `pσ` reported divisible | never divisible; G2-8 (own code) excludes `p` at 1,661 of 1,661 |
| reduction at 2 of `E^(D)` | all pairs `r ≤ 400`, 64,990 curves | sq: `I_8^*` (`rs ≡ 2 mod 4`), `I_{4v}^*` (`4 | rs`), `c₂ = 4`; tw: `III` (`c₂ = 2`, 21,629) and `I_2^*` (`c₂ = 4`, 10,866); never multiplicative; `u = 1` always |
| the note's numbers | tables of G2-K1, sample to 500, criterion counts, `K` ranges against the folder's outputs; `G2_heights.py` rerun (12 s): `# matches`, same output | agree (one label: finding 10) |

## B. Findings

**1. (error not affecting a theorem) §5, G2-K, last paragraph: "Given G2-5, `K → 37`, resp. `18.5`, as `k → ∞`".**
False as a limit. The numerator is `37 log k + C(μ)` and `C(μ)` contains `2 log(2μν) + 2 log|μ − ν|` (sq), resp.
`2 log(16μν) + …` (tw), which are not bounded below: along `s = 1` (sq) `2μν ≈ 8/k`, so `K → 35`; along the
convergents of `1 + √2` (tw, `n = ±1`) `16μν ≈ 8/k²`, so `K → 16.5`. Observed: `K = 35.29` and `16.71` at
`r ≈ 10⁶` (`check_big.txt`). Replace by: "Given G2-5, `limsup K = 37`, resp. `18.5`; along thin sequences
(`s` fixed; `r/s → 1 + √2`) `K` tends to smaller values, down to 35, resp. 16.5." Nothing depends on it.

**2. (wording: status word "38-digit computation") header of the note, G2-K step (3) "PARI, 38 digits", §10
item 3 "38 or 50 digits", `G2_index.py` line 15, NOTES "floating point (38 or 50 digits)".** A cypari2 call made
from Python (`pari.ellheight(E, P)`, as in `G2_lib`, `G2_index.py`, `G2_criterion.py`, `G2_heights.py` part C)
works at 64-bit precision whatever `realprecision` is: at `(33461, 13860)` tw the Python-level value is
`42.68238498985726065`, the value inside a GP closure at 38 digits `42.682384989857260642518…`; my first
57-digit run "found" `log 2 − α′ = −4.6·10⁻¹⁸`, pure noise of this kind. So `ĥ`, `λ`, `N`, `K` are 19-digit
values rounded to doubles; only the grid of G2-5 (GP closures in `G2_heights.py` part B) is at 50 digits. No
margin is affected (the smallest is `1.2·10⁻³`). Replace "38 digits" by "64-bit precision (about 19 digits)"
in the five places, and the definition of "computed" by "exact, or floating point at the precision stated".

**3. (gap) G2-9, G2-F (sq), (tw), and three summaries: the uniform corollaries rest on G2-5, a range read off a
grid, and through G2-4 on two formulas quoted from memory.** G2-9's and G2-F's own headers say so; the opening
paragraph ("the odd primes proved given the quoted theorems for `r ≥ 24`"), the table of §8 ("proved for
`r ≥ 24`") and NOTES ("What is proved: … G2-9") do not. Replace "proved" there by "proved given (CS1), (CS2)
**and the computed range G2-5**". The dependence can be removed (reviewer's sketch, not a proof): for
`Q = 4σ′ ∈ E⁰` everywhere the *other* side of Theorem 15 gives
`16·ĥ(σ′) ≤ h(x′(Q)) + (1/6)·log|Δ_min| + (1/6)·log j + log 2 + 2.14`, and every term is explicit in `m, n, k`.
Numerically (`check_upper.py`, 1,600 + 1,600 curves, `r` up to `10⁵`) this is `≤ 1.28·log k + 0.40` (sq),
`≤ 2.30·log k + 0.52` (tw). With such bounds G2-9 holds from about `r ≥ 40` (sq) and `r ≥ 205` (tw, `p ≥ 5`);
both are below 500, where everything is computed, so G2-F would no longer need G2-5 at all. The constants have
to be proved; I only measured them.

**4. (gap) the caveat at 2. G2-9 (sq) is stated for `r ≥ 24`, but for `p = 3` and `rs ≡ 2 (mod 4)` its proof
covers `r ≤ 500` only ("computed otherwise"); G2-F (sq), second alternative ("or more generally with `P_p < …`")
carries no hypothesis at 2; G2-9 (tw) for `p ≥ 5` uses "additive at 2", which is only "computed types".**
The caveat is mentioned, not handled. It can be handled:
(i) *Additive at 2 at every ratio, both types (by hand).* An equation integral at 2 has `c₄` odd or
`8 | c₄` (`a₁` even gives `4 | b₂`, `16 | b₂²`, `8 | 24b₄`). `E^(D)` has `v₂(c₄) = 6` (sq) and `4 + 2v₂(d)` (tw),
`v₂(Δ) = 10 + 4v₂(n)` (sq), `6 + 6v₂(d)` (tw). A model smaller by `u = 2` would have `v₂(c₄) = 2` (impossible) or
`v₂(c₄) = 0` with `v₂(Δ) = −6` (impossible). So `E^(D)` is minimal at 2 with `v₂(c₄) > 0`: additive, `c₂ ≤ 4`,
and no `I_n` at 2 ever enters `W_p`. This settles every `p ≥ 5` on both types.
(ii) *`p = 3`, square type (sketch; Ogg's formula at 2 and `f₂ ≤ 8` quoted from memory, not opened).* `3 | c₂`
needs type `IV` or `IV^*`, i.e. `f₂ = v₂(Δ_min) − 2` or `− 6`; here `v₂(Δ_min) ≥ 18`, so `f₂ ≥ 12 > 8`:
impossible. Then the caveat of G2-9 (sq) and the parenthesis in G2-F (sq) can be dropped.
(iii) *`p = 3`, twice-square type:* `v₂(Δ_min) ∈ {6, 12}` leaves `IV` (`f₂ = 4`) and `IV^*` (`f₂ = 6`) open; it
stays a hypothesis (it is one in G2-9 and, through `F`, in G2-F). Computed here: `III` or `I_2^*` at all 32,495
twice-square curves with `r ≤ 400`.
Until (ii) is written out, add to G2-9 (sq) after "For `r ≥ 24`": "(for `p = 3` and `rs ≡ 2 mod 4`: provided the
Tamagawa number at 2 is prime to 3, computed for `r ≤ 500`)", and to the second alternative of G2-F (sq):
"and the Tamagawa number at 2 is prime to 3".

**5. (wording) opening, "What this does to Theorem M2-U": "(H1) … is reduced to 'rank exactly 1'".** True as
stated only for `r ≤ 500` (computed). Beyond, it needs: the pair in `F` or the inequality with `P_p`; on the
twice-square type `r ≥ 142`, and for `p = 3` the side condition `|d|·|n|·k^{1/9} > 1025` and the type at 2;
G2-5 (finding 3). Replace the bold phrase by: "is reduced to 'rank exactly 1' for every `r ≤ 500` (computed),
and for `r > 500` under the explicit conditions of G2-F (a sieve condition on `mnk`; on the twice-square type
one more inequality for `p = 3`), given the computed range G2-5".

**6. (wording) G2-K1 and NOTES: "index 1 certified at all 5,860 curves".** At 4,025 of them PARI's rank bound is
`≥ 2` and "index" has no meaning; what is certified is that `σ = jP + T` forces `j = ±1` (`σ` is not divisible
by any prime modulo torsion). The first paragraph has "(index 1 wherever the rank is 1)"; the table header and
NOTES do not. Replace the column title by "section indivisible modulo torsion (index 1 if rank 1)". The rank
bound is PARI's `ellrank` upper bound; that is said.

**7. (wording) §6, (CS2) and the sources.** Theorem 15 of Cremona–Prickett–Siksek has one more term on the
upper side, `(1/6)·log⁺|Δ⁻¹|`; it vanishes for an integral model, so write "(CS2), for an integral equation".
(CS1): the bound `(n/4)·log p` at `I_n` is Table 1 of the same paper (not "from memory" any more), and the
vanishing on `E⁰` needs the model minimal at `p`, which the reduced minimal model is. §9 says the paper was
"not opened"; it is readable at `samirsiksek.github.io/siksek.github.io/papers/cps7.pdf`. The lemma numbers
"Lemma 1, Lemma 3" of Cremona–Siksek are as the note says, but that paper's Lemma 3 bounds `Ψ_∞` by `log α`
with their own `α`, not by Silverman's constant: (CS2) is Theorem 15 of the three-author paper only.

**8. (wording, removes a dependency) G2-6, G2-K, G2-8 cite G2-4 for "`2σ′ ∈ E⁰(ℚ_p)` for every `p`", and G2-4
is "proved given two formulas from memory".** The membership does not need them. Suggested separate statement:
"*G2-4′ (proved).* `2G`, resp. `2G_d = 4R`, reduces to a non-singular point of the minimal model at every prime.
On `E^(D)` (minimal at every odd prime): at odd `p | mn` the node is `x ≡ 0` and `x(2G) = k⁴/(4w²)` is a unit,
resp. `x(2G_d) = q²/(2mnw)²` has a pole; at `p | k` the node is `x ≡ −Dm²` (a unit) and `x(2G) ≡ 0`, resp.
`x(2G_d) ≡ −9m⁴/(4w²)`, which equals `−Dm²` only if `p | m`; at odd `p | d` the cusp is `(0, 0)` and
`x(2σ′)` is a unit or has a pole; at 2, `x(2σ′)` has a pole (`w` odd on the square type; `2mnw` even), and a
pole remains a pole on the minimal model." Then G2-6, G2-K, G2-8 are "proved given (CS1), (CS2)" with no
formula from memory behind them; only G2-4 itself (hence G2-5, G2-9) keeps that dependence.

**9. (wording) G2-2 header: "two elliptic curves of conductor 32 and 128".** Three curves are used: two of
conductor 32 (torsion `ℤ/2` and `ℤ/4`) and one of conductor 128. §10 item 3 counts them correctly.

**10. (wording) labels.** `G2_lib.py` docstring: "statement G2-3" is G2-7; `G2_criterion.py` docstring:
"criterion G2-6" is G2-8. In `G2_index.txt` and in §3 "max `N/e`" is the maximum of the unrounded
`(ĥ/λ)^½/e` (sample to 500: 0.677 printed, the largest `N/e` in the table is 0.583); "`N ≤ 0.77·e`" stays true.

**11. (wording) G2-9 (tw): "`8 log k + 2.77`".** `4 log 2 = 2.7726`: rounded the wrong way. The threshold
`r ≥ 142` has room (`log k > 9.90` is needed, `r = 142` gives `9.91`). Write `2.78`.

## C. Answers to the questions of the task

1. *G2-K, G2-6.* Every inequality and constant re-derived by hand and tested; (CS1), (CS2) agree with the
   source; right model (reduced minimal model, integral, minimal at every prime); the factor 2 is consistent
   (PARI's `ĥ`, the paper's `ĥ`, and `h` of `x`); `B`, `U`, `c` are round 16's. No violation found.
2. *G2-7, G2-8, G2-9.* Exponents from the minimal model at every bad prime, 2 and additive primes included,
   the real component through "lcm with 2". G2-8's proof uses neither saturation nor G2-5. G2-9 names G2-5 in
   its statement; the caveat at 2 is mentioned, not handled (finding 4). Not falsified.
3. *G2-2, G2-3.* Re-derived; rank 0 of the four curves is unconditional (2-descent bound 0; also
   `L(E, 1) ≠ 0`).
4. *G2-K1.* Certificate = bound `N` from G2-7 (floating point) + saturation at every prime `≤ N` by auxiliary
   primes, with every prime `≤ 47` tested as well, so the margin 0.0012 cannot matter. Rank 1 is an assumption
   for the word "index" (finding 6). Re-certified at 60 of 60 curves by another method.
5. *G2-F.* "rank exactly 1" is in each statement; G2-5 and the type at 2 are in the header and in the
   definition of `F`, not in the summaries (findings 3, 4, 5). For `r > 500` the twice-square type at `p = 3`
   needs the side condition and the type at 2: a gap between the summary and the theorem, not in the theorem.
6. *Status words.* Findings 2, 3, 7, 8.

## D. What I did not check

- G2-10, G2-11: only the Riemann–Hurwitz arithmetic (`g = 3(p−1)²` from the stated orbit structure) and the
  commutator argument were read; the specialisation data of parts E, E2, G were not recomputed.
- The sympy identities of `G2_heights.py` part A were not re-derived symbolically; they were tested through
  their consequences (numerators, `E⁰`) on 3,000 curves, and the script was rerun.
- G2-8 on all 101,530 curves was not rerun (990-curve sample here); rank bounds were recomputed at 60 curves only;
  `G2_index.py`, `G2_criterion.py`, `G2_lowerbound_test.py` were read, not rerun.
- Sources: Silverman 1990 (the AMS PDF could not be fetched; the landing page has no constants), Silverman's
  *Advanced Topics* VI, Siksek 1995, Tate 1983, Ono: not opened. Cremona–Prickett–Siksek and Cremona–Siksek
  were read through the fetch tool's answers to questions, not as full text; the normalisation of `λ` in
  Theorem 15 is inferred from the doubled constants (`2 × 0.973`, `2 × 1.07`) and from my numerical test.
- Theorem M2-U itself and round 16's `B`, `U` (Silverman's Theorem 1.1) were not re-reviewed.
- The sketches in findings 3 and 4(ii) are mine and unproved; Ogg's formula at 2 and `f₂ ≤ 8` are from memory.
- `PARI ellsaturation` overflowed a 600 MB stack on these curves and was not used; part 1 of `check_lower.py`
  therefore has few curves with extra points (29 of 426).

## E. Files of this folder (this section stands in for NOTES.md; the task allowed only this file and scripts)

Run from anywhere with `python3 -I <script>`; all need cypari2 only; deterministic; last line `# matches`.

| file | what | time (two shared cores) |
|---|---|---|
| `check_common.py` | own routines (curve, sections, `B`, `U`, minimal model, `E⁰` test, exponents, `λ`) | imported |
| `check_K.py`, `.txt` | G2-K, G2-6, `E⁰`, lowest terms, (CS1)+(CS2) on `2σ′`, `4σ′`: 1,500 + 1,500 curves | under 1 min |
| `check_big.py`, `.txt` | the same inequalities, G2-5 and the `p = 3` criterion to `r = 10⁶`: 90 + 90 curves, 57 digits | 20 s |
| `check_misc.py`, `.txt` | auxiliary curves; G2-2 classes (8,156); torsion (5,224); small `K`; G2-5 at extremes; type at 2 (64,990) | 15 s |
| `check_cs2.py`, `.txt` | (CS2) on 116,800 real points; the inequalities behind G2-9 (3,000 curves) | under 1 min |
| `check_g24.py`, `.txt` | G2-4 by another route (182 + 182 curves) | 10 s |
| `check_lower.py`, `.txt` | G2-7 (426 curves), the `W_p` term of G2-8 (71 curves; the output line says "time-capped", the cap was not reached), G2-8 against `ellisdivisible` (990 curves) | about 5 min |
| `check_div.py`, `.txt` | direct divisibility tests: 5,860 curves (`p = 3`), 1,954 (`p = 5`), 1,661 curves with an odd prime in a Tamagawa number (`r ≤ 500`) | under 1 min |
| `check_index.py`, `.txt` | G2-K1 at 60 curves (argument: path of `G2_index.jsonl`, read only to compare) | 10 s |
| `check_upper.py`, `.txt` | the proposed replacement for the upper half of G2-5 (1,600 + 1,600 curves) | 1 min |

Tested, not proved: every numerical line above. Proved by hand in this review: the constants of G2-K and G2-6,
the reductions of G2-2 and G2-3, finding 4(i), finding 8. Failed: `ellsaturation` (stack). Not done: section D.
