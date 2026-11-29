> Integrator's note (I15c, run 15): the names of this review's §8 R1 are applied: Theorem FC is Theorem HC, (C1) is (HC1), (C2) is (HC2) and Step C0 is Step 0 in `experiments/research-pairing/hourglass_fixed_cofactor/`, `hourglass_fixed_prime_power/`, `hourglass_fixed_cofactor_check/` and `ROUND11_NOTES_2026-11-28.md` (`CHECK_FC.md` stays a record of revision 1, with one added line); R2–R7 are applied there (`FIXED_COFACTOR.md` revision 3). Paths under `/home/claude/conductor/z37/` are the reviewer's working copy; `fc_mine.py`, `compare_hgm.py`, `c2_spot.py`, `sharpen.py`, `lines.c`, `brute_and_control.py`, `planted.py`, `hgm_sweep_w.c`, `verify_w.py` and their outputs are committed in `experiments/referee_z37/` (only edit: the absolute paths of `compare_hgm.py` and `c2_spot.py` made relative to the file); the counter files of §9 are `hourglass_fixed_cofactor/ci_0_100000.txt` and `hourglass_fixed_prime_power/ci_sweep_0_1e6.txt`; the lines of §9 are in `.github/workflows/ci.yml` (job `research`, run-15 block). Written by an AI model, not read by a person.

Written by an AI model (z37), not read by a person.

# z37 — review of hourglass_fixed_cofactor / hourglass_fixed_prime_power (round 11)

Started: Sat Nov 28 22:52:30 UTC 2026

## Progress log
- 22:55 read BRIEF (incl. 22:55 update), FIXED_COFACTOR.md (rev 2), NOTES.md, hgm.py, hgm_sweep.c, verify_flags.py,
  compare_c.py, sweep_*.txt, CHECK_FC.md. First pass of the proof: no error found yet in §1–§3 (details in §1 below
  when written). Next: own implementation (z37/fc_mine.py) + brute force (z37/brute_lines.c).
- 23:00 own implementation z37/fc_mine.py (w by brute force over a²+b²=M²; Step-B candidates from q | N(κ) and the
  σ̄-adic valuation of κ, not from the factorisation κ=(w₁+uw₂)(w₁−uw₂)). Against hgm.solve_M per M on all 2071
  eligible M ≤ 20000: 0 solutions either side, 0 counter differences (11 counters), 13 s
  (z37/compare_hgm_20000.txt). My count of q | N(κ) equals their q² | N(f) count (121 934): confirms the Remark.
- 23:00 brute force z37/lines.c (two-pointer, all u>v>0, u²+v²=e²) for all e ≤ 3·10⁴: 42 686 lines = Euclid's
  parametrisation; §1 reduction checked on 50 744 pairs (e, r); weight 1: 74 348 pairs, 0 relations.
  Weighted controls (z37/brute_and_control.py): 6 natural weights + 60 weights planted from brute-force lines only
  (z37/planted.py): for every (e, q), e = M q^L ≤ 3·10⁴, the brute-force weighted relations = the relations predicted by
  my Steps C0/A/B on M (scaled by q^{2j}); 0 missing, 0 extra; 2 589 planted-run relations incl. shapes A 60,
  B (n₃ ≥ 1) 26, B (n₃ = 0) 71, C0 405, identities 2 027 (z37/planted_control_30000.txt, 54 s).
- 23:05 C program: rebuilt from the committed source; `./hgm_sweep 0 4000` + compare_c.py: `# matches` (0.03 s + 0.5 s).
  verify_flags.py on the ten committed files: 0..10⁷ contiguous, 814 182 cofactors, no event line, `# matches`.
  sweep_0_1000000.txt is byte-identical to the check's rerun. Own sieve (z37/counts.c): eligible M, Σ τ, max τ,
  Σ 4·C(τ,3), Σ 2·C(τ,2) equal the C counters in all ten ranges (814 182; 8 926 048; 405; 10 709 766 548;
  246 483 046). Top slice (9 999 000, 10⁷] (70 cofactors, where 128-bit matters most): all 12 counters of the C
  equal my Python's (z37/top_slice_9999000.txt, 72 s).
- 23:08 event path: own weighted copy z37/hgm_sweep_w.c (weights d, d, n; three placements in Step A; weighted C0),
  43 weights (2 natural + 41 planted from brute-force lines), M ≤ 6000: 428 A4, 120 B, 29 C0 lines printed; every
  confirmed relation with centre root ≤ 3·10⁴ equals my solver's set (94 relations; z37/verify_w_B.txt). So the event
  path is reachable and correct on positives; on real (weight-1) data it never fires.
- 23:15 (C2): read NOTES.md, sweep.py, hgfix.py; re-derived the shape reduction (2a)/(2b) and the candidate list
  (q^{2h} | Re/Im π^{2t}, t ≤ 2k): complete. Reran brute_check.py (0.5 s), control.py (0.7 s), control_e2e.py
  (1.4 s), control_m.py (9 s): all `# matches`. Spot check with my own solver (z37/c2_spot.py, M = p^k): all 11 910
  primes p ≡ 1 (4) in (999 500 000, 10⁹] and all 1 133 prime powers p^k, k ≥ 2, in (10⁸, 10⁹]: 0 configurations,
  and per p^k the number of q with σ̄² | κ equals solve_fixed's candidate count (3 632 in all), 83 s.
- 23:14 prior art (clone of uwe-schwarz/magic-squares-of-squares at d35c18f in /home/claude/untrusted/z37/repo; nothing
  run): Step A = block-balance.md §§5–7 (eqs. (3)–(9)) + dominant-identity-scan.md (their scan tests N(H) itself in
  the window M⁴ < N(H) ≤ 9M⁴, i.e. only dominant q^l > M and content 1; FC's Step A allows any content and any q^l).
  **Step B (i)–(ii) is in block-balance.md §9, eqs. (14)–(19)** ("Divisibility forced by the exceptional offset":
  π̄^{2h} | U for U the signed sum of the two unit offsets, U = x² + y² = (x+iy)(x−iy), coprime at π, and, via the
  equal-norm identity, the rational p^{2h} divides one linear factor, so p^{2h} < √2·M) — a section FC §6 did not
  read (it read "statement and §§5–7"). Step B (iii) (H′, l read from N(prim H′)) and the fixed-cofactor finite
  procedure / (C1) / (C2) were not found in what I read (block-balance §§1–9, dominant-identity-scan, center-relation-scan
  status, hourglass-sunit §§2, 5, 6, two-block-exponent-one and two-block-factor-scan status). Their two-prime
  theorem is for 3×3 squares only; for hourglasses hourglass-sunit §5 (24) only needs an intermediate index.
- 23:25 sharpening checked (z37/sharpen.py, all eligible M ≤ 20000, 339 712 factors f = w₁ ± u w₂): v_σ(f) = v_σ̄(f)
  always (f̄ = M² f /(w₁ u w₂)), so q^{v} | f in ℤ[i]; with (1+i) | f this gives q^{2h} < √2·M (max ratio 0.9968).
  This explains the Remark after §3 and is block-balance (18)–(19) in FC notation.
- 23:30 timings for CI: `./hgm_sweep 0 100000` 3.2 s (counters in z37/c1e5.txt), `0 300000` 15 s; `sweep.py 1000000`
  2.9 s (z37/c2_1e6.txt). verify_flags.py ignores a header line (tested), so sweep files can carry the
  "Written by" line. Rerun of (9·10⁶, 10⁷] from the committed source: 271 s, byte-identical to the committed file.

## 1. Claims restated, with every hypothesis

- **FC.** `M ≥ 1`, every prime factor of `M` is `≡ 1 (mod 4)`. Seven-square configuration with centre root `e`:
  seven distinct positive squares `e², e² ± a, e² ± b, e² ± (a + b)`, `0 < a < b`. For `q ≡ 1 (mod 4)` prime, `q ∤ M`,
  `l ≥ 1`, a configuration with centre root `M q^l` is `q`-reduced if its three deviations are not all divisible by
  `q²`. Then (a) the triples (`q`, `l`, `q`-reduced configuration) are finitely many and are exactly the output of
  Steps A and B; (b) the configurations with centre root `M` are exactly the output of Step C0; (c) every
  configuration with centre root `M q^l` is `q^{2j}` times (deviations) one of (a) or (b).
- **(C1).** For every integer `M ≤ 10⁷` (any primes), every prime `q` (any residue), every `l ≥ 0`: no seven-square
  configuration has centre root `M q^l`. Equivalently `e / q^{v_q(e)} > 10⁷` for every prime `q | e` of every centre root.
- **(C2).** For every prime power `p^k ≤ 10⁹`, `p ≡ 1 (mod 4)`, every prime `q ≠ p`, every `l ≥ 1`: no configuration
  with centre root `p^k q^l` (the restriction `p ≡ 1 (4)` is harmless: other `p` divide out).
- **Nine squares.** The centre root of a 3×3 magic square of nine distinct squares satisfies (C1).

## 2. The proof, line by line (§1–§3)

| item | verdict | note (z37) |
|---|---|---|
| `e² ± x` squares ⇔ `x = 2uv`, `u² + v² = e²`, `u > v > 0`; `x` fixes `{u, v}` (`u ± v = √(e² ± x)`), so `G` up to units and conjugation | holds | brute force: the 42 686 lines with `e ≤ 3·10⁴` equal Euclid's list; no two lines of one centre share a deviation |
| reduction for `r = 2` (`(1+i)² \| G`) and `r ≡ 3 (4)` (inert, `r \| G`) | holds | deviations of `e` = `r²` × those of `e/r`: checked on 50 744 pairs `(e, r)`, `e ≤ 3·10⁴` |
| cases (a)–(d) of §1 | holds | (c): `M₁/q^{v} ≤ B`, prime to `q`; (d): `𝒲/± = {1}`, one line per `n`, `n = 0` has deviation 0, Lemma 1 needs two lines at `n*` |
| `G = unit·w·σ^{l+n}σ̄^{l−n}`, `G² = ±W q^{2(l−n)}σ^{4n}`; lines `(W, n)`, `0 ≤ n ≤ l`; equality rules | holds | `v_σ(G) = l + n`, conjugation swaps `l ± n`, so `\|n\|` is an invariant; exactly one real `W` (`M²`), so `τl + (τ−1)/2` lines |
| Lemma 1 | holds | `W̄σ̄^{4n}` and `2` are units mod `σ` |
| least valuation at least twice; division by `q^{2(l−n*)}` | holds | signs irrelevant (one term of strictly smaller valuation cannot cancel); `n = 0` lines have `v ≥ 2l > 2(l − n*)`; `q`-reduced ⇔ `n* = l` |
| Lemma 2 | holds | needs only a common absolute value `≠ 0` and terms in `ℚ(i)` |
| Lemma 3 | holds | `g = tX̄`, `t = a/b` reduced: `b \| content(X̄) = 1`, then `a \| content(g) = 1` |
| Step C0 | holds | `x + x′ = x″` over distinct `\|Im W\|` is exhaustive |
| Step A: relation ⇔ `σ^{4l}H ∈ ℤ`; `g = ±σ̄^{4l}` | holds | Lemma 3 with `X = σ^{4l}` (primitive: `σ̄ ∤ σ^m`); `±iσ̄^{4l}` would make `Xg` imaginary; dropping `Im H = 0` / `N(g) = 1` loses nothing for `l ≥ 1` |
| Step B (i) `σ̄^{2h} \| κ` | holds | `σ^{4l}κ − σ̄^{4l}κ̄ ≡ 0 (mod σ^{2h})` and `σ^{2h} \| σ^{4l}` |
| Step B (ii) `κ = ε₁(w₁ + uw₂)(w₁ − uw₂)` | holds | `ε₁W₁ + ε₂W₂ = ε₁(w₁² + ε₁ε₂w₂²)`; `ε₁ε₂ = −1`: `u = 1`; `+1`: `w₁² − (iw₂)²`, `u = i`. Needs `wᵢ² = Wᵢ` exactly, not up to sign (both codes keep it). A common divisor divides `2w₁`, prime to `σ̄` |
| Step B (ii) `q² \| N(f) ≤ 4M²` | holds; can be sharpened | `f̄ = M²f/(w₁·uw₂)` ⇒ `v_σ(f) = v_σ̄(f)` ⇒ `q^{2h} \| f` in `ℤ[i]`; `(1+i) \| f`; so `q^{2h} < √2·M` (checked on 339 712 factors, `M ≤ 2·10⁴`, max ratio 0.9968). This explains the Remark and is block-balance (18)–(19) |
| Step B (iii) | holds | **Lemma 2 question:** `H′ = ε₁W₁ω^{2h} + ε₂W₂ω^{2h} + ε₃W₃` is a sum of THREE elements of `ℚ(i)` of absolute value `M²` (`\|ω\| = 1`): Lemma 2 applies and that is all that is needed; the clause "`\|κω^{2h}\| = \|κ\|`" is true but irrelevant (R2). `q^{2h}σ^{4(l−h)} = σ^{4l}ω^{−2h}` checked; `n ≥ 1`: Lemma 3 with `X = σ^{4n}`; `n = 0`: `H′` real, prim `±1` |
| completeness | holds | the two lines with `n = n*` are relabelled 1, 2 (unordered pair, relative sign); `W₃ ∈ {W₁, W₂}` allowed (another line); `ε₁ = 1` fixes the global sign; three lines at `n = l` are Step A |
| finiteness; (a)–(c) | holds | |
| "Equivalently" in (C1) | holds | |
| nine squares | holds | offsets `a, b, a+b, \|a−b\|`; with `a′ = \|a\|`, `b′ = \|b\|` the seven squares `e², e² ± a′, e² ± b′, e² ± (a′+b′)` are distinct and positive (`e² − x = 0` is impossible: `2e²` is not a square) |

## 3. Independent implementation and brute force (z37's own code, `/home/claude/conductor/z37/`)

`fc_mine.py`, written from the prose, not from `hgm.py`: `w` by brute force over `a² + b² = M²`; Step-B candidates
`q | N(κ)` with the `σ̄`-adic valuation of `κ` computed directly (the factorisation `w₁ ± uw₂` only for a counter);
relations confirmed on explicit deviations and on `e² ± x` being squares; a general weighted mode (weights on
ordered positions, all placements, identities `H = 0`, `H′ = 0` expanded).

| check | result | time |
|---|---|---|
| `compare_hgm.py 20000`: mine vs `hgm.solve_M` on all 2 071 eligible `M ≤ 20000` (all 235 with `M ≤ 2000` included), 11 counters per `M` | 0 solutions either side, 0 differences | 13 s (`M ≤ 2000`: 0.7 s) |
| `lines.c` + `brute_and_control.py`, every centre root `e ≤ 3·10⁴` (any primes), weight 1 | 20 045 centres with lines, 74 348 pairs, **0 relations** | 0.4 s + 3 s |
| weighted, 6 natural weights (`x₁ + x₂ = (7/2)x₃`, …) | for every `(e, q)` (4 612 per weight) brute force = my Steps 0/A/B scaled by `q^{2j}`: 527 relations, 0 missing, 0 extra | 8 s |
| 60 weights planted from brute-force lines only (`planted.py`; Step-A, Step-B, Step-B-`n₃ = 0` valuation shapes) | 2 589 relations, 0 missing, 0 extra; shapes A 60, B (`n₃ ≥ 1`) 26, B (`n₃ = 0`) 71, C0 405, identities 2 027 | 54 s |
| both together, final code (`brute_and_control_all_30000.txt`) | 66 weights, 3 116 relations, 0 missing, 0 extra | 56 s |
| `top_slice.py`: mine vs C on all 70 eligible `M ∈ (9 999 000, 10⁷]` (the 128-bit range) | 12 counters equal | 72 s |

## 4. `hgm_sweep.c`

Read in full. Same algorithm as the prose; differences from `hgm.py`: order of `W` (all counters are
order-independent: swapping a pair changes `κ` by the sign `s`) and the square-factor search (trial division to
`pr³ > n` leaves 1, a prime, a prime square or two distinct primes; the perfect-square test is then exact).
`is_fourth` (residues mod 16, 5, 13 right; starts 2 below the long-double root, exact compare) holds; `rot` (×σ², ÷q,
exact iff `σ̄ |`) holds. Ranges for `M ≤ 10⁷`: `|w| ≤ M`, `|W| ≤ 10¹⁴`, `|H|, |H′| ≤ 3·10¹⁴` (i64); `N(f) ≤ 4·10¹⁴`,
`pr³ ≲ 4·10¹⁴` (u64); in `rot` `|κσ²| ≤ 2M²q ≤ 4·10²¹` (i128); `N(prim) ≤ 9M⁴ = 9·10²⁸ < 2¹²⁷` (u128; the header's
`18M⁴` is a safe overestimate). Safe. The event filters (`gcd(root, M) = 1`, `Im H ≠ 0`, `N ≠ 1`, `N′ = 1 ∧ 4 | v`,
third deviation `≠ 0`) are necessary conditions, so a genuine configuration would print.

Reruns: `./hgm_sweep 0 4000` + `compare_c.py` `# matches` (0.03 s + 0.5 s); `verify_flags.py` on the ten committed
files: contiguous 0..10⁷, 814 182 cofactors, no event, `# matches` (0.05 s). Own sieve `counts.c` (0.6 s): eligible
`M`, `Σ τ`, `max τ`, `Σ 4·C(τ,3)`, `Σ 2·C(τ,2)` equal in all ten ranges (814 182; 8 926 048; 405; 10 709 766 548;
246 483 046). **All ten committed ranges rerun from the committed source, one at a time: every output byte-identical
to the committed `sweep_*.txt`** (82 + 136 + 168 + 186 + 208 + 228 + 243 + 248 + 264 + 271 s = 2 034 s; `z37/rerun_all.log`).

Event path: own weighted copy `hgm_sweep_w.c` (relation `d·x₁ ± d·x₂ ± n·x₃`, three placements in Step A, weighted
C0; `./hgm_sweep_w 0 6000 d n`), 62 weights (2 natural, 60 planted): 884 `A4`, 652 `B`, 326 `C0` lines printed, each
re-checked exactly (`verify_w.py`, 179 s, `z37/verify_w_all.txt`); the confirmed relations with centre root `≤ 3·10⁴`
(418: A 57, B 35, C0 326) equal my solver's (restricted to the placements the C covers) for every weight. So the event path is reachable and correct on positives; on the
real problem it never fires.

## 5. (C2)

`hgfix.solve_fixed` re-derived: both primes `≡ 1 (4)`; primitivity at `p` and at `q` forces `|m| = k` twice and
`|n| = l` twice, so a line `(k, ±l)` exists and the lines are (2a) `(k,l), (k,−l), (m,n)` or (2b) `(k,l), (k,n₂), (m₃,l)`
(the other orientation is the other `σ`; fixing `π` is harmless as `m₃` runs over `|m₃| < k`). The Step-A element `C`,
the Step-B elements `Cp` (relation ⇔ `σ^{4l−2h}Cp ∈ ℝ`, `l = (v + 2h)/4`) and the candidates `q^{2h} | Re/Im π^{2t}`
(`t = 2k`, `k − m₃` or `k + |m₃|`) are right; `n = 0` cases (`l = h`) tested directly; non-primitive configurations
divide down within the sweep or to a one-prime centre. Reran `brute_check.py` 0.5 s, `control.py` 0.7 s,
`control_e2e.py` 1.4 s (and `control_m.py` 9 s): `# matches`. Own count `ppcount.c` (5.7 s): 2 881 182 prime powers in
`(0, 10⁸]`, 22 544 120 in `(10⁸, 10⁹]`, as stated. Own spot check `c2_spot.py` (83 s): all 11 910 primes `≡ 1 (4)` in
`(999 500 000, 10⁹]` and all 1 133 `p^k`, `k ≥ 2`, in `(10⁸, 10⁹]`: my solver and `solve_fixed` 0 configurations each,
and per `p^k` my number of `q` with `σ̄² | κ` equals `solve_fixed`'s candidate count (3 632 in all).
Independence: `sweep.py` is a separate code path (two-prime indices `(m, n)`, candidates from `Re/Im π^{2t}`, not
`N(w₁ ± uw₂)`) but same session, same lemmas, same `gauss_prime` code: "a separate implementation of the same
argument", as rev. 2 says. Not rerun: the 6- and 63-CPU-minute sweeps.

## 6. Prior art (clone at d35c18f in `/home/claude/untrusted/z37/repo`; nothing run)

- Step A: `block-balance.md` §§5–7 (eqs. (3)–(9)) and `dominant-identity-scan.md` (all eligible `M ≤ 10⁶`; it tests
  `N(H) = q⁴` for `H` itself in the window `M⁴ < N(H) ≤ 9M⁴`, i.e. content 1 and dominant `q^l > M` only; FC's Step A
  allows any content and any `q^l`). Their 87 882 and 1 669 756 = 2·(834 877 + 1) are consistent with the sweep.
- **Step B (i)–(ii) is in `block-balance.md` §9, eqs. (14)–(19)** (nine-square setting: the unique offset that is not a
  `p`-unit, local index `j`, `h = k − |j|`; `π̄^{2h} | U`, `U` the signed sum of the two other unit residual squares;
  `U = x² + y² = (x+iy)(x−iy)`, coprime at `π`; equal-norm identity ⇒ `p^{2h}` divides one factor in `ℤ[i]`;
  `p^{2h} < √2·M`). FC §6 read only "statement and §§5–7" of that file.
- Not found in what I read (block-balance §§5–9 text and all headings, dominant-identity-scan in full,
  center-relation-scan status, hourglass-sunit status, §2, §5, start of §6, two-block-exponent-one and
  two-block-factor-scan status): Step B (iii), the fixed-cofactor finite procedure, (C1), (C2). Bounded negative
  search. Their two-prime theorem is for 3×3 squares only; for hourglasses `hourglass-sunit.md` §5 (24) only forces an
  intermediate index, so (C2) is not superseded there. `center-relation-scan.md`: all `e ≤ 5·10⁸`, no 111 relation
  (their claim). `hourglass-sunit.md` §2 (max denominator valuation attained twice): confirmed.

## 7. Verdicts and tiers

| claim | verdict | tier (LEDGER words) |
|---|---|---|
| Theorem FC (rename, R1) | **holds** (R2, R3 are wording) | C: written proof, two hostile AI reviews (chkfc, z37), read by no person |
| (C1) | **holds** | D: exact computation, rules proved in tier C; all ten ranges rerun by z37, byte-identical (§4) |
| (C2) | **holds** (the 10⁸–10⁹ sweep not rerun; spot check and controls agree) | D |
| nine-square corollary of (C1) | **holds** | D |
| §5 "event path never triggered by real data" | holds; now also exercised by a second weighted copy (R5) | — |
| §6 / ROUND11 §1.1 "Step B … not found" | **fails as stated** about the prior art (true only of the sections read) (R4) | — |
| NOTES.md "no header line, because the check scripts count every other line as an event" | fails for `verify_flags.py`, `compare_c.py` (they ignore unknown lines; tested) (R7) | — |
| ROUND11 §1.1 "`q² \| N(w₁ ± u w₂) ≤ 4M²`" | holds (could say `q^{2h} \| w₁ ± uw₂`, `q^{2h} < √2·M`) | — |

No census change. No "first" claim anywhere.

## 8. Exact replacement text

**R1 (names).** "Theorem FC" clashes with Theorems F (`LAST_PAIR.md`, LEDGER) and C (`CLASS.md`), and "(C1)", "(C2)"
with `UNIFORM_RANK.md` C2–C4 cited in LEDGER. Replace everywhere in `hourglass_fixed_cofactor/`,
`hourglass_fixed_prime_power/`, `hourglass_fixed_cofactor_check/` and `ROUND11_NOTES_2026-11-28.md`:
"Theorem FC" → "Theorem HC" (hourglass, fixed cofactor; no "Theorem HC" or "HC" exists in the tree); "(C1)" → "(HC1)";
"(C2)" → "(HC2)"; "Step C0" → "Step 0" (CHECK_FC.md is a record of revision 1: leave it, add one line "Theorem FC
of this record is Theorem HC of FIXED_COFACTOR.md revision 3").

**R2 (§3 Step B (iii)).** Replace
"(`|κω^{2h}| = |κ|`, and `κω^{2h} = ε₁W₁ω^{2h} + ε₂W₂ω^{2h}` is a sum of two numbers of absolute value `M²`)"
by
"(`H′ = ε₁W₁ω^{2h} + ε₂W₂ω^{2h} + ε₃W₃` is a sum of three elements of `ℚ(i)` of absolute value `M²`, since `|ω| = 1`)".

**R3 (Remark after §3).** Replace the paragraph "*Remark (from the hostile check).* … Only `q ≤ 2M` and finiteness are
used." by
"*Remark (sharper form of Step B (ii); review z37).* For `f = w₁ ± uw₂` with `N(w₁) = N(uw₂) = M²` one has
`f̄ = M² f/(w₁·uw₂)`, so `v_σ(f) = v_σ̄(f)` for every `σ` above a prime `q ∤ M`. Hence `σ̄^{2h} | f` implies
`q^{2h} | f` in `ℤ[i]`; as `M` is odd, `(1 + i) | f`, so `2q^{4h} ≤ N(f) < 4M²`, i.e. `q^{2h} < √2·M`. In particular
"`q² | N(f)`" is the same as "`q | N(f)`, `q ∤ 2M`" (so the filter removes almost nothing, as the check observed).
This is the argument of eqs. (17)–(19) of `block-balance.md` (§6). The proof uses only finiteness; the programs
use the weaker test `q² | N(f)`. (z37 checked `v_σ(f) = v_σ̄(f)` and the bound on all 339 712 factors for eligible
`M ≤ 2·10⁴`.)"

**R4 (§6, the Step-B bullet).** Replace "- **Step B** (a line that is not a `q`-unit: … not a claim that they are new."
by
"- **Step B (i)–(ii) is also in that repository**, in `block-balance.md` §9 ("Divisibility forced by the exceptional
  offset", eqs. (14)–(19)), for the nine-square problem: for the offset that is not a unit at `p`, with local index
  `j` and `h = k − |j|`, `π̄^{2h}` divides the signed sum `U` of two unit residual squares; `U = x² + y² =
  (x + iy)(x − iy)` with factors coprime at `π`; `p^{2h}` divides one factor, so `p^{2h} < √2·M`. (Revision 2 read only
  the statement and §§5–7 of that file; found by review z37.) Not found in the files read by z37 (block-balance
  §§5–9, dominant-identity-scan, center-relation-scan status, hourglass-sunit §§2, 5, two-block-exponent-one and
  two-block-factor-scan status): Step B (iii) (`H′`, and `l` read off `N(prim H′)`), the use of Steps A and B as a
  finite procedure for a fixed cofactor, and (HC1), (HC2). That is a bounded negative search, not a claim that they
  are new. The two-prime theorem of that repository (`two-block-exponent-one.md`) is for 3×3 squares only; for
  seven squares `hourglass-sunit.md` §5, (24), shows only that an intermediate local index is needed."
And in `ROUND11_NOTES_2026-11-28.md` §1.1 replace "Step B and the statements (C1), (C2) were not found in the files
read." by "Step B (i)–(ii) is there too (`block-balance.md` §9, eqs. (14)–(19), found by review z37); Step B (iii),
the fixed-cofactor procedure and the statements (HC1), (HC2) were not found in the files read."

**R5 (§5, "Not done").** Replace "Not done: the event path of the C program (lines `A4`, `B`, `C0`) was never
triggered by real data; it was exercised only by the hostile check's weighted copy of the program (70 event lines,
all confirmed by `verify_flags.py`). The proof of §§1–3 has been read by one hostile sub-agent (an AI model, same
day; verdict "holds with fixes", fixes F1–F8 applied in this revision) and by no person." by
"The event path of the C program (lines `A4`, `B`, `C0`) never fires on the real problem. It was exercised by two
weighted copies of the program: the hostile check's (70 event lines, all confirmed) and review z37's (62 weights,
`M ≤ 6000`: 884 `A4`, 652 `B`, 326 `C0` lines, each re-checked exactly; the confirmed relations with centre root
`≤ 3·10⁴` equal those of z37's own solver, which equal a brute force over all `u² + v² = e²`). The proof of §§1–3
has been read by two hostile AI reviews (the sub-agent chkfc: "holds with fixes", F1–F8 applied in revision 2;
review z37: holds, fixes R1–R5 applied in revision 3) and by no person."

**R6 (§0 status line of the theorem).** Replace "**Theorem FC (written proof below; tier D; hostile check by a
sub-agent: "holds with fixes", applied here as revision 2).**" by "**Theorem HC (written proof below; tier C;
hostile checks by two AI agents, chkfc and z37: holds).**" and in line 5 "Tier D: nothing here has been read by a
person; revision 1 was read by one hostile sub-agent" by "Tier C for Theorem HC, tier D for (HC1), (HC2); nothing
here has been read by a person; read by two hostile AI agents".

**R7 (NOTES.md, table row `sweep_*.txt`).** Replace "(… there are no event lines; no header line, because the check
scripts count every other line as an event)" by "(… there are no event lines; no header line, so that the files
stay byte-identical to the program's output; `verify_flags.py` and `compare_c.py` would ignore one)".

## 9. CI lines (times measured here, `nice -n 10`, shared 2 cores)

The `M ≤ 10⁶` sweep (81 s) is too long; use `M ≤ 10⁵` against a committed one-line counter file. Name it outside the
`sweep_*` pattern, or `verify_flags.py sweep_*.txt` reports the ranges NOT contiguous ((0,10⁵) next to (0,10⁶)).
`ci_0_100000.txt` must contain exactly the line of `/home/claude/conductor/z37/c1e5.txt`:
`COUNTERS lo=0 hi=100000 M=9622 tau=77396 maxtau=81 pairs0=119707 sol0=0 triples=21258364 fourth=131644 pairs=1160978 cand=943823 testsB=2775796 flagged=0 zero=0 vsum=548120 pure=0`

    D=experiments/research-pairing/hourglass_fixed_cofactor; P=experiments/research-pairing/hourglass_fixed_prime_power
    python3 -I $D/control_m.py                                                   # 9 s
    gcc -O2 -o /tmp/hgm_sweep $D/hgm_sweep.c -lm                                 # 1 s
    /tmp/hgm_sweep 0 4000 > /tmp/c4000.txt && python3 -I $D/compare_c.py /tmp/c4000.txt 4000   # 0.6 s
    /tmp/hgm_sweep 0 100000 | cmp - $D/ci_0_100000.txt                           # 3.2 s (new committed file)
    python3 -I $D/verify_flags.py $D/sweep_*.txt                                 # 0.05 s
    python3 -I $P/brute_check.py                                                 # 0.5 s
    python3 -I $P/control.py                                                     # 0.7 s
    python3 -I $P/control_e2e.py                                                 # 1.4 s
    python3 -I $P/sweep.py 1000000 | cmp - $P/ci_sweep_0_1e6.txt                 # 2.9 s (new file = z37/c2_1e6.txt)

Optional, if z37's scripts are committed (they need the int15 path in `compare_hgm.py`/`c2_spot.py` made relative):
`python3 -I compare_hgm.py 2000` (0.7 s); `gcc -O2 -o /tmp/lines lines.c && /tmp/lines 30000 > /tmp/l.txt &&
python3 -I brute_and_control.py /tmp/l.txt 30000 2,2,7 3,3,7 1,1,6 7,7,11 4,4,11 3,3,4` (9 s; weight-1 brute force to
3·10⁴ plus 527 weighted relations both ways).

## 10. Not checked

The 10⁸–10⁹ (and 0–10⁸) runs of `sweep.py`; round-10 files and Theorem M cited in §4; other compilers; any Lean;
Voronsbekher's PDF; parts of the other repository not listed in §6. This review is itself unreviewed.

## Progress log (cont.)
- 23:51 all ten `hgm_sweep` ranges rerun (one at a time, 2 034 s): byte-identical to the committed files.
- 23:54 final reruns with the final `fc_mine.py`: brute force + 66 weights, 3 116 relations, 0 missing/extra (56 s);
  C event path on 62 weights: 884 A4, 652 B, 326 C0 lines, 418 confirmed relations, all equal (179 s). These supersede
  the 23:08 entry (43 weights).

## Final

Bottom line: **Theorem FC holds; (C1), (C2) and the nine-square corollary hold; the prior-art section must be
corrected (Step B (i)–(ii) is in `block-balance.md` §9 of uwe-schwarz/magic-squares-of-squares).**
- Proof re-derived line by line: no gap. Lemma 2 applies to `H′` as three terms of absolute value `M²` in `ℚ(i)`;
  the clause `|κω^{2h}| = |κ|` is irrelevant (R2). Step B (ii) can be sharpened to `q^{2h} | w₁ ± uw₂`, `q^{2h} < √2·M`
  (R3; checked numerically).
- Own implementation agrees with `hgm.solve_M` on all eligible `M ≤ 20000` (0 counter differences) and with the C on
  `(9 999 000, 10⁷]`; brute force without Gaussian integers: no relation for any `e ≤ 3·10⁴`; 66 weighted controls
  (60 planted) agree both ways (3 116 relations).
- C program: ranges safe to `10⁷`; event path fires and is correct on 62 weighted copies; all ten committed sweep
  files reproduced byte-identically; 814 182 eligible cofactors recounted.
- (C2): reduction re-derived, controls rerun, 13 043 prime powers near `10⁹` re-solved with my code, counts of prime
  powers recomputed; the full `10⁸–10⁹` sweep not rerun.
- Rename Theorem FC → Theorem HC, (C1)/(C2) → (HC1)/(HC2) (clashes). Tiers: HC C; HC1, HC2 D. No census change.
- CI: §9 (about 20 s in all, with a new committed `ci_0_100000.txt` counter line).
Stopped at 23:56 UTC.
