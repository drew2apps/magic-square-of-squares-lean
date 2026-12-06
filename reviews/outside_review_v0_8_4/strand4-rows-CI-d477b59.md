# Strand 4 — Hard rows / hardening + CI and tag verification, pin d477b59

**Written by an AI model, not read by a person. Tier D throughout** (repository `LEDGER.md`
tier language: AI-written, no person has reviewed it). Nothing here is kernel-checked:
no Lean build was run, no Magma/PARI/Sage computation is claimed, and every result
below is labelled by the sort of evidence behind it.

**Evidence sort (kept visible).** **Computed** = exact integer/rational arithmetic run
in this strand (scripts in §6; no floating point anywhere). **In-tree** = a file,
program, or output present in the repository at the pin, read at the pin.
**Doc-only** = stated only in the unreleased notes bundle (`~/workspace/user/files/`,
AI-written, tier D) or the wall doc, with no in-tree program or output found.
**Magma-only / unverified-here** = rests on a Magma run whose transcript is absent
here; no Magma result is claimed in this report.

**Pin: `d477b59b11c12ac936e94116062c0e4964ad58eb`** (Release 0.8.4, `origin/main`
HEAD). All repo facts are at this pin, read from a read-only `/tmp` extraction
(`git archive d477b59 | tar -x`), never from the live checkout. The live checkout
`~/workspace/mssq3-v6-claims` was left untouched at `44bf07b` (it is 5 commits
behind the pin; `44bf07b` is an ancestor of `d477b59`). Nothing was pushed,
committed, tagged, emailed, or messaged. No code quoted inside the notes bundle
was executed; scripts referenced in the notes were checked for presence in the
repo at the pin before any claim about them.

**Authorization.** Code and git work authorized by the owner Dec 3, 2026;
that authorization does not cover pushes, commits, tags, emails, or messages —
none were done. Environment actually present: Python 3.12.3, SymPy 1.12.
`gp`, `magma`, `sage`, `singular`, `msolve`, `lean`/`lake`, `cypari2`, `flint`:
**all absent** (checked with `command -v`). Every descent/rank claim that needs
one of those toolchains is therefore blocked here, as recorded per row.

**Established corrections (not relitigated).** All six hard extended-census rows
already have tier-D closures in the "another closure" column since 0.8.2 (three
via X9's second descent at twice-square partners, three via the run-7
Demjanenko–Manin chain), "hold with gaps". Recent row work, including row-3
Chabauty, is a **second proof / hardening, not a new closure**. Row work is
deprioritised.

## 0. Verdicts in one line each

- **Row-3 curve correction: CONFIRMED (computed).** The ROUND23 printed sextic
  `2(t²+1)·F₀·Q₃` is the quadratic twist by 2 of the correct quotient
  `(t²+1)·F₀·Q₃`; the factor 2 is spurious.
- **Row-3 known points as printed: WRONG MODEL (computed).** `t = 0, ±1` and the
  two points at infinity are points of the **correct** curve, not of the twist
  as printed; `t = m/n` is a point of the twist only.
- **Row-3 lift condition: CONFIRMED (computed).** Only the twist class
  `(2,1,2)` mod squares — the class of `t = ±1` — lifts to the fibre curve;
  `t = 0, ∞` (class `(1,1,1)`) do not, since `F_L(0) = 2h²` is not a square.
- **Row-3 descent must be redone: CONFIRMED (independent).** Every
  curve-dependent ROUND23 row-3 step was run on the twist as printed and does
  not transfer; only the six-roots data (shared by both models) survives.
- **Row-1 E_08 model and bad primes: CONFIRMED (computed).** `A², C²` and the
  bad-prime list check out exactly; torsion `ℤ/4 × ℤ/2` is **unverified**.
- **Row-1 rank ≤ 2 (2-descent + Cassels–Tate): DOC-ONLY here.** Program
  `rank_second.py` exists in-tree but is PARI-dependent; no committed output
  for this row was found; the ROUND23 scripts/outputs are absent.
- **Row-1 rank 0 or 2 undecided: CONFIRMED OPEN (second proof).** No in-tree
  certificate decides it; the Magma 2-power bound 2 is Magma-only.
- **Row-2 E_τ1 model: CONFIRMED (computed, doc-vs-doc).** The MS.md §17.2 cubic
  and the ROUND23 shifted model are the same curve via the exact change of
  variables `X = 4x − c₀, Y = 8y`; equal j-invariants.
- **Row-2 4-descent bound 3: DOC-ONLY here.** Fisher code exists in-tree but
  covers five other curves only; the ROUND23 Fisher copy and outputs are absent.
- **Row-2 rank ≤ 1 (`TwoPowerIsogenyDescentRankBound = 1`): MAGMA-ONLY /
  UNVERIFIED-HERE.** No Magma script or transcript for this curve exists in
  the tree or the bundle; the only sources are MS.md §17.2 and the wall doc.
- **Row-3 genus-2 claims (involution, Richelot, point search): DOC-ONLY /
  PROSE-ONLY.** No program or output for this curve exists in-tree; the point
  search was run on the wrong model as printed.
- **Hard-rows reconciliation (§4 of the Selmer report): CONFIRMED, with the
  corrections in §3.2.** All six rows are OPEN in the main table and closed
  with gaps in the "another closure" column; tier D, not counted.
- **Tag v0.8.4: EXISTS (verified).** Lightweight tag, local and remote,
  pointing at `d477b59`. No newer commit exists on remote `main`.
- **CI on d477b59: run-level Success on both workflows (read directly),
  job-level CONCLUSION-UNKNOWN.** CI #112 and research #16 show explicit
  `Status Success` signed-out; per-job results and logs are behind sign-in
  and were not read. Do not infer job success from duration or run-level
  Success alone.
- **Fisher "34 of 34" rerun: DOCUMENTED IN-TREE (correcting the prior
  report).** `scripts/g1_full/rerun_0_8_4/README.md` records it; it covers
  the five Fisher curves only, not E_08 or E_τ1, and its CI job-level
  rerun on d477b59 is still unverified (see §4.3).

## 1. Task (a) — Row-3 correction, exact arithmetic

Script: `reviews/strand4-row3-check.py` (NEW; §6). 44 checks, 0 failures.
All arithmetic is Python integers, `fractions.Fraction`, and SymPy
polynomials over `ℤ`. No floating point is constructed or used for any
decision. Companion script `reviews/strand4-row2-j.py` (NEW) checks the
row-2 j-invariants.

### 1.1 The forms (LEMMA_F_NOTE.md §1)

`m = 13899`, `n = 1180`, `h = 13949`, `m² + n² = h²` (checked exactly),
`gcd(m,n) = 1`. The fibre forms:

```
F₀ = m² + n²t²        = 193182201 + 1392400·t²
F₈ = n² + m²t²
F_L = (m+n)²(t−1)² + (m−n)²(t+1)² = 389149202·t² − 131206560·t + 389149202
F_U = (m−n)²(t−1)² + (m+n)²(t+1)²
F₄ = 2h²(t² + 1)      = 389149202·t² + 389149202
```

Key identities, all checked exactly:

```
F_L = 2·Q₃,   Q₃ = h²t² − 4mnt + h² = 194574601·t² − 65603280·t + 194574601
F_U = 2·(h²t² + 4mnt + h²)
4mn = 65603280,  n² = 1392400,  m² = 193182201,  h² = 194574601
```

Note on the ROW3 note's phrasing: it writes the ROUND23 curve as
"`y² = 2(t²+1)·F₀·F_L`". Taken literally with `F_L` as defined above, that
would be `2(t²+1)·F₀·2Q₃`. The note's own displayed polynomial uses
`Q₃ = F_L/2` as the third factor, and it is the displayed polynomial that
is checked here. With that reading, everything in the note checks out
(see §1.2). The "spurious factor 2" is the leading 2 in the displayed
polynomial, not a factor inside `F_L`.

### 1.2 The correct model vs the ROUND23 model

The genus-2 quotient for the triple `T = {0, L, 4}` is `w² = F₀·F_L·F₄`.
Up to squares (dividing by the square `(2h)²`, checked exactly):

```
F₀·F_L·F₄ = (2h)² · G,
G = (t²+1)·F₀·Q₃
  = 270925674432400·t⁶ − 91346007072000·t⁵ + 38130201028741601·t⁴
    − 12764732030291280·t³ + 75447625034186002·t² − 12673386023219280·t
    + 37588349679876801        (coefficients high → low)
```

The ROUND23 printed polynomial
`f = 2(t²+1)(1392400t²+193182201)(194574601t²−65603280t+194574601)`
satisfies, exactly:

```
f = 2·G,   middle factor = F₀,   third factor = Q₃ = F_L/2.
```

So `f` is the **quadratic twist by 2** of the correct curve `G`, and the
leading 2 is spurious relative to `F₀·F_L·F₄` (the two factors of 2, one
in `F_L = 2Q₃` and one in `F₄ = 2h²(t²+1)`, multiply to the square `4h²`).
**Computed verdict: the correction is confirmed.**

Boundary of this verification: the identification of `y² = F₀·F_L·F₄`
(up to squares) as the relevant genus-2 quotient is LEMMA_F_NOTE.md §3
prose (the `|T| = 3` pieces; tier D, bundle-only). The arithmetic here
verifies only the polynomial identity and the twist relation, not the
Jacobian-decomposition claim. Likewise the wall-doc/MS.md claim that
every elliptic quotient of this fibre has rank at least its number of
maps is prose/doc-only and was not re-verified.

### 1.3 Known points: the printed list belongs to the wrong model

Exact evaluations (square = square in `ℚ`, decided by exact
numerator/denominator perfect-square tests):

| `t` | `G(t)` square? | `f = 2G`, `f(t)` square? |
|---|---|---|
| `0` | yes: `(m·h)²` | **no**: `2·(m·h)²`, square-class 2 |
| `1` | yes | **no**: square-class 2 |
| `−1` | yes | **no**: square-class 2 |
| `m/n = 13899/1180` | **no**: square-class 2 | yes |

Concretely, `G(0) = 37588349679876801 = (m·h)²`,
`f(0) = 75176699359753602 = 2·(m·h)²`, and
`G(m/n) = 1382624586518807674412434712776401/969388880000` is not a
square while `f(m/n)` is the same numerator over `484694440000` and is
a square. The ROW3 note's "exact check: `t = 13899/1180` is a point of
the twist only" is confirmed.

Points at infinity: the leading coefficient of `G` is
`270925674432400 = (n·h)²`, a square, so `G` has **two** rational points
at infinity. The leading coefficient of `f` is `541851348864800 =
2·(n·h)²`, not a square, so `f` has **no** rational point at infinity
(the point at infinity would require `√2 ∈ ℚ`). ROUND23's report of
"the two points at infinity (leading coefficient a square)" therefore
describes the correct curve, not the twist it printed — the same
model confusion as the finite points. **Computed verdict: ROUND23's
point list, as printed alongside its polynomial, is inconsistent with
that polynomial; it is the point list of the correct curve.**

### 1.4 Twist classes and the lift condition

For a point of `G`, write the triple `(t²+1, F₀, Q₃)` modulo squares
(`Q₃ = F_L/2`; the square-class of a rational is its squarefree part,
computed exactly):

| `t` | class `(t²+1, F₀, Q₃)` mod squares |
|---|---|
| `0` | `(1, 1, 1)` |
| `1` | `(2, 1, 2)` |
| `−1` | `(2, 1, 2)` |
| `∞` | `(1, 1, 1)` (leading terms `t², n²t², h²t²`) |

A magic square needs all five forms square at the same `t`. Checked
exactly:

| `t` | `F₀` | `F₈` | `F_L` | `F_U` | `F₄` | lifts? |
|---|---|---|---|---|---|---|
| `1` | `194574601 = h²` ✓ | `h²` ✓ | `647091844` ✓ | `909504964` ✓ | `778298404` ✓ | yes (degenerate) |
| `−1` | `h²` ✓ | `h²` ✓ | `909504964` ✓ | `647091844` ✓ | `778298404` ✓ | yes (degenerate) |
| `0` | `m²` ✓ | `n²` ✓ | `389149202 = 2h²` ✗ | `2h²` ✗ | `2h²` ✗ | **no** |

So only the class `(2,1,2)` — the class of `t = ±1` — lifts to the
fibre curve, and `t = 0, ∞` do not, because `F_L(0) = 2h²` is not a
square. **Computed verdict: the lift condition in the ROW3 note is
confirmed exactly**, including the twist class `(2,1,2)` mod squares.
It suffices to show the rational points of the `(2,1,2)` 2-cover are
those over `t = ±1` (additionally imposing `F₈, F_U` square, as the
note allows — both hold at `t = ±1` above).

### 1.5 Bad primes

The discriminant of `G` was computed without floating point via the
three-quadratics factorisation
`disc(G) = ∏ disc(qᵢ) · ∏ res(qᵢ,qⱼ)²`, `q₁ = t²+1, q₂ = F₀, q₃ = Q₃`:

```
disc(t²+1) = −4
disc(F₀) = −4·m²·n²
disc(Q₃) = −4·(m²−n²)²
res(t²+1, F₀) = (m²−n²)²
res(t²+1, Q₃) = 16·m²·n²
res(F₀, Q₃) = 1393747797611421215422776250408801
            = 373 · 38713 · 2186174989 · 44150295362382841
```

Odd prime divisors of `disc(G)`:
`3, 5, 7, 17, 23, 41, 59, 79, 113, 373, 887, 38713, 2186174989,
44150295362382841` — **exactly** the ROUND23 bad-prime list as printed.
`2` also divides `disc(G)`; ROUND23's list omits 2 (it lists the odd bad
primes). **Computed verdict: the bad-prime list is confirmed** as the
odd discriminant primes of the correct curve. (The twist `f = 2G` has
the same odd discriminant primes; the list does not distinguish the
two models.)

### 1.6 Does the ROUND23 descent work need redoing? Yes — confirmed independently

ROUND23 row 3 as reported (`ROUND23_LR_NOTES.md`, L4 row 3) consists of:
the polynomial `f` (the twist), the bad-prime list, the point search
(height ≤ 2000), the no-extra-involution search (numeric, 80 digits),
and the uncomputed Richelot isogeny. Every curve-dependent item refers
to `f` as printed:

- The point search found points of the **correct** curve, not of `f` —
  so as a search of `f` it is wrong, and as a search of `G` it is
  unattributed (it was run, if at all, from the `row3_basic.gp` program,
  which is absent — see §2.3).
- Any rank bound, descent, Chabauty, or sieve computation on `f`
  concerns a different curve over `ℚ` (twist by the non-square 2; the
  two curves are not `ℚ`-isomorphic and have different rational-point
  sets, §1.3). It does not transfer to `G`.
- What survives unchanged: the six roots are identical (scaling a
  polynomial by 2 does not move its roots), so the root-permutation /
  no-Möbius-involution observation is model-independent data — but it
  was obtained numerically (80 digits, ROUND23-reported), so it still
  needs an exact recheck on `G` before it is cited. The odd bad-prime
  set is also shared (§1.5).

**Verdict: redo the descent on the correct model `G`.** The cost is
limited because ROUND23 row 3 was "started only: not closed" — but none
of its started steps may be cited for `G` as they stand. The redo needs
exactly the steps in §2.3: a genus-2 rank bound on `G`, then
Chabauty–Coleman plus a Mordell–Weil sieve (or the rank 2–3 fallback
there).

## 2. Task (b) — ROUND23 L4 rows 1–3 against the repo at the pin

General finding first: **none** of the ROUND23 L4 scripts or outputs
(`row1_es.gp`, `row1_cassels.py`, `row1_search.txt`, `row1_class.txt`,
`row1_isog_c*.txt`, `row2_shift.gp`, `row2_isog_E.txt`,
`row2_fisher.txt`, `row2_theta4.py`, `row2_findE_V/U*.txt`,
`row2_xi/`, `row3_basic.gp`, `row3_invol.gp`, the private Fisher copy
`fisher_work/`, or the `l4/` directory) exists in the repo at the pin.
The bundle delivered to this workspace contains only the notes `.md`
files, not the `l1/`–`l4/` code and outputs. Every ROUND23-specific
number below is therefore **doc-only** unless this report verifies it
by independent exact arithmetic (as in §1 and §2.2).

### 2.1 Row 1 — (11165, 7548), E_08

| Claim (ROUND23) | Verdict here | Evidence |
|---|---|---|
| Model `y² = x(x − A²)(x − C²)`, `A² = 4581248530776241`, `C² = 32989285804761841` | **CONFIRMED (computed)** | §2.1.1 below. In-tree, the pair `(A², C²)` as an E_08 record was not found; `A²` occurs in-tree only as the coefficient of a different curve (see below). |
| Torsion `ℤ/4 × ℤ/2` | **UNVERIFIED** | Full rational 2-torsion gives only `(ℤ/2)²`. No order-4 point is exhibited in any file checked; no torsion record for this row was found in-tree. |
| `dim Sel² = 6`, bad primes `[2,3,5,7,11,17,29,37,3617,13477,18713]`, pairing rank 2 ⇒ rank ≤ 2 (exact, `rank_second`) | **Bad primes CONFIRMED (computed); Selmer/pairing DOC-ONLY** | Bad primes = primes dividing `2ABC` (§2.1.1). Program exists in-tree (below) but is PARI-dependent and no committed output for this row was found. |
| PARI `ellrank` gives `[0,2,2]`, consistent | **DOC-ONLY** | No PARI here; no transcript in-tree for this row. |
| Θ₄ route does not apply (`rank_indep` refuses full 2-torsion curves) | **DOC-ONLY (program exists)** | `scripts/second_descent/indep_rank.py` exists; it requires `cypari2` at import (line 47) and could not be run here. The refusal behaviour for this curve is ROUND23-reported. |
| Point search on six 2-covers, height ≤ 10⁶: points only on torsion covers | **DOC-ONLY** | No search program or output in-tree or in the bundle. |
| Rank 0 or 2 not decided | **CONFIRMED OPEN (second proof)** | No deciding certificate exists in-tree (see "what a clean second proof needs"). |

§2.1.1 — computed check. For `(11165, 7548)` (opposite parity):
`A = m²−n² = 67684921`, `B = 2mn = 168546840`, `C = m²+n² = 181629529`,
`A² + B² = C²`. `A² = 4581248530776241` ✓ and
`C² = 32989285804761841` ✓ exactly. Prime divisors of `2ABC` are
exactly the ROUND23 bad-prime list. In-tree occurrence: the literal
`4581248530776241` occurs in
`experiments/census-extended/routes/routes_open.jsonl:13–14` as the
coefficient of `E: [0,0,0,−4581248530776241,0]`, i.e. the curve
`y² = x³ − A²x` (a quartic-route curve for this row), **not** E_08;
`32989285804761841` does not occur in `routes_open.jsonl` at all
(whole-tree grep over `.py`/`.txt`/`.jsonl`/`.md`).

In-tree programs: `scripts/g1_full/rank_second.py` (complete 2-descent
+ Cassels–Tate pairing) exists, but it imports `rank_indep`
(`rank_second.py:74`), which imports `cypari2` (`indep_rank.py:47`), and
its docstring records PARI `qfsolve` hints (`rank_second.py:24,157`).
It cannot run in this environment, and rerunning it was not attempted
(no PARI/cypari2). `scripts/second_descent/indep_rank.py` (exact
2-isogeny descent, docstring lines 33–36: point counts by Legendre
sums, PARI only for factorisation/roots, each result checked) likewise
requires `cypari2` at import.

**What a clean second proof needs (row 1).** Exactly one of:
(i) an exact rank-0 certificate for E_08 — a 4- or 8-descent (full
Magma, or new Θ₄ code extended to curves with full 2-torsion, which
does not exist in-tree: `rank_fisher_theta4_gen.py` covers the five
Fisher curves only), or `L(E_08,1) ≠ 0` plus Kolyvagin (conductor
≈ 3.8·10¹⁹ per the wall doc — unverified here; ≈ 6·10⁹ coefficients
per the wall doc); or (ii) if the rank is 2, a certified rank-3 result
on E_0L (four maps) plus a general-rank Demjanenko–Manin program
(neither exists in-tree: the general-rank program is unwritten per
MS.md §16). The height-10⁶ point search is evidence, not a proof
step, and is moot once rank 0 is proved. **Blocked by:** no Magma
(licence decision), no PARI/cypari2 in this environment, no Θ₄ code
for full-2-torsion curves, no general-rank DM program. The
Cassels–Tate computation itself (`rank_second.py`) is blocked here
only by the missing PARI toolchain, not by Magma.

### 2.2 Row 2 — (12204, 9853), E_τ1

| Claim (ROUND23) | Verdict here | Evidence |
|---|---|---|
| Shifted model `y² = x(x² + ax + b)`, `a = 52990557155399077923391196`, `b = 849246382863159465224166907044776854046988224402500` | **CONFIRMED (computed, doc-vs-doc)** | §2.2.1: exact change of variables from the MS.md §17.2 model. No E_τ1 definition, program, or output exists in-tree. |
| `rank_indep` bound 3 | **DOC-ONLY** | `indep_rank.py` exists (cypari2-dependent); output `row2_isog_E.txt` absent. |
| Fisher 4-descent bound exactly 3: E side `dim S′₁ ≤ 3`, `S′₂=S′₃=S′₄=3`, open class `y1 = 2`; E′ side `dim S₁ ≤ 4`, `S₂=S₃=S₄=2`, open class `y0 = −959`; Θ₂ pairing `+1` | **DOC-ONLY** | `scripts/g1_full/rank_fisher.py:464` (`analyse`) exists, but `rank_fisher_curves.json` lists only the five curves `760,39 E+`, `945,248 E+`, `72,65 E+`, `920,129 E+`, `631,71 D1` — no E_τ1, no `12204`. The ROUND23 private Fisher copy (`fisher_work/`, new JSON entry index 5) is absent from tree and bundle. `rank_fisher.py:89–90` imports `rank_indep`/`rank_second`, so it is cypari2-dependent at import despite its docstring (lines 96–97) saying a run needs no PARI for hints. |
| Θ₄ not obtained (no level-4 twist; finder failures) | **DOC-ONLY** | `rank_fisher_theta4_gen.py` exists in-tree but only for the five Fisher curves. `row2_theta4.py`, `row2_findE_*.txt`, `row2_xi/` are absent. |
| Magma `TwoPowerIsogenyDescentRankBound = 1` (only certifier of rank ≤ 1) | **MAGMA-ONLY / UNVERIFIED-HERE** | No Magma script (`ms_14.m`) or answer (`ms_14_answer.txt`, cited in MS.md §17.2) exists in-tree or in the bundle. Only sources: MS.md §17.2 (bundle, tier D) and the wall doc. The `TwoPowerIsogenyDescentRankBound` string occurs in-tree only in `scripts/second_descent/rank0_ct.py:18` (docstring) and `scripts/second_descent/magma_second_raw.txt` (different ratios: e.g. `(572,555)`, `(609,200)`), never for this curve. |
| DM₁ closure otherwise complete (height bounds, two-program enumeration, point set `t ∈ {0,±1}`) | **DOC-ONLY** | MS.md §17.1–17.2 (bundle). In-tree, `experiments/census2000/dm_pari.py` is the generic DM program (requires `cypari2`, line 13; height bounds in floats + margin per its docstring); no row-specific run, generator, or enumeration output for (12204, 9853) exists in-tree. |

§2.2.1 — computed cross-check (both sources tier D; agreement is
doc-vs-doc, not tree verification). MS.md §17.2 gives
`E: Y² = X³ + c₂X² + c₁c₃X + c₀c₃²` with
`c₃ = 117785266752999111999722500`,
`c₂ = 215976665156335779422772284`,
`c₁ = 120223751459894377990657916`,
`c₀ = 1338145511579822576402500`, and `m²+n² = 246019225 = 15685²`
(checked exactly). The cubic has the rational root `e₀ = −c₀`
(factorisation over `ℚ` checked exactly; the other factor is an
irreducible quadratic). The change of variables `X = 4x + e₀`,
`Y = 8y` transforms the MS.md model **exactly** into the ROUND23 model:
the polynomial identity `64·(y² − (x³+ax²+bx)) = Y² − f(X)` holds
with `a = (3e₀+c₂)/4` and `b = (3e₀²+2c₂e₀+c₁c₃)/16`, both exact
divisions. The j-invariants are exactly equal (companion script
`strand4-row2-j.py`): `c₄` ratio `1/16`, `c₆` ratio `1/64`, `Δ` ratio
`1/4096` — the `u = 2` scaling. ROUND23's word "shifted" understates
the change of variables (shift **plus** scale); the models agree.
This cross-check does **not** verify the rank claim, the DM₁
hypotheses, or the generator/saturation claims in MS.md §17.2, none
of which were recomputed.

**What a clean second proof needs (row 2).** An independent,
non-Magma certificate of `rank E_τ1(ℚ) ≤ 1`: either a complete
2-descent with Cassels–Tate pairing giving bound 1 (the existing
`rank_second.py` machinery, extended/checked on this curve, in a
PARI environment), or an exact 4-descent / Θ₄ computation for this
curve in repo code (the Fisher code would need a new entry and a
successful Θ₄ lift — the open classes `y0 = −959`, `y1 = 2` and the
trivial Θ₂ pairing are exactly the obstruction ROUND23 reports), or
a second descent program. The DM₁ enumeration/height-bound part then
needs rerunning with that bound in the pinned environment; the
generic `dm_pari.py` exists but is PARI-dependent and its height
bounds use floats. **Blocked by:** Magma is the only current
certifier; the ROUND23 Fisher copy and its JSON entries are missing;
no PARI/cypari2 here; no Θ₄ lift was found for this curve.

### 2.3 Row 3 — (13899, 1180), genus-2 piece

| Claim (ROUND23) | Verdict here | Evidence |
|---|---|---|
| Curve `f = 2(t²+1)·F₀·F_L` as printed (third factor `Q₃`) | **TWIST BY 2 OF THE CORRECT CURVE (computed)** | §1.2. Correct model `G = (t²+1)·F₀·Q₃`. The full sextic occurs nowhere in-tree: the coefficient `193182201` (= `m²`) occurs in **no** file of the pin tree (searched `.py`/`.md`/`.txt`/`.jsonl`). |
| Bad primes `[3,5,7,17,23,41,59,79,113,373,887,38713,2186174989,44150295362382841]` | **CONFIRMED (computed)** | §1.5: odd discriminant primes of `G` (2 also divides the discriminant and is omitted from the list). |
| Rational points height ≤ 2000: `t = −1, 0, 1`, two at infinity | **WRONG MODEL (computed)** | §1.3: those are points of `G`, not of `f` as printed; `f` has no rational point at infinity and none at `t = 0, ±1`. Program `row3_basic.gp` absent. |
| No Möbius involution permuting the six roots (numeric, 80 digits); reduced automorphism group trivial; no elliptic quotient through an involution | **PROSE/NUMERIC-ONLY; root data shared** | Program `row3_invol.gp` absent. The six roots are the same for `f` and `G`, so the observation is model-independent, but it was obtained numerically and needs an exact recheck on `G`. The "no elliptic quotient through an involution" inference is prose. |
| `f` is a product of three quadratics over `ℚ`, so a Richelot isogeny over `ℚ` exists; not computed | **FACTORISATION CONFIRMED (computed); isogeny PROSE-ONLY** | `G` (and `f`) factor over `ℚ` into the three quadratics of §1.1. No Richelot program or output for this curve exists in-tree: the only Richelot material is H6's `h6_richelot.py` for `(627,364)`/`(991,263)` (reviewed in `reviews/review_z9.md:67–98,161`). |
| No genus-2 2-descent in PARI 2.15.4; Chabauty/sieve needs a rank bound first, needs Magma or new code | **UNVERIFIABLE HERE** | No PARI in this environment; no genus-2 descent program in-tree for this curve. The claim about PARI 2.15.4's capabilities was not checked. |
| Not closed | **CONFIRMED** | No closure certificate for the genus-2 route exists in-tree; the row's tier-D closure is the X9 partner route (§3), not this route. |
| (Wall doc) A separate session cut the row to two covers through `t = ±1` by descent over `ℚ(i)`, needing elliptic Chabauty over `ℚ(i)` | **DOC-ONLY / ABSENT FROM TREE** | No application to `(13899,1180)` exists in-tree: `scripts/second_descent/kdescent.py` is a general 2-descent over `ℚ(i)` for elliptic curves with full 2-torsion over `ℚ(i)` (no `13899` or genus-2 mention in it), and `grep 13899 scripts/second_descent/` returns nothing. |

**What a clean second proof needs (row 3).** On the **correct** model
`G`: (i) a genus-2 rank bound `rank J(G)(ℚ) ≤ 1` — Richelot descent
(the sextic is a product of three rational quadratics) or a 2-descent,
e.g. Magma `RankBounds` (tried Dec 4 per the wall doc; the calculator
was unreachable — three timeouts, per the wall doc and the ROW3 note);
then (ii) Chabauty–Coleman plus a Mordell–Weil sieve to list `G(ℚ)`
and show only the `(2,1,2)`-class points over `t = ±1` occur; or, if
the rank is 2–3, the wall-doc fallback: four-map Demjanenko–Manin on
the Jacobian, or quadratic Chabauty if `J(G)` has real multiplication
(neither program exists in-tree for this curve). **Blocked by:** no
Magma (calculator unreachable Dec 4, per the notes; full Magma is a
licence decision), no PARI/Sage here, no Richelot/Chabauty code for
this curve in-tree, ROUND23 scripts absent, and the started work must
be redone on `G` (§1.6).

## 3. Task (c) — Hardening status at the pin

### 3.1 Reconciliation table

Main table: `experiments/census-extended/CENSUS_EXTENDED.tsv` (21,600
lines; header line 2). All six rows have step `open`, label `OPEN`, and
a non-empty "another closure" column. Ledger:
`LEDGER.md:185` (degenerate types, `11000 < m ≤ 14000`). Review:
`reviews/review_refx9k.md:167` ("holds with gaps"). Summary:
`experiments/census-extended/README.md:74–90` (table quoted in §3.3).

| Row | Main-table status | "Another closure" entry (route) | X9/H7 route detail | Gaps as recorded |
|---|---|---|---|---|
| (11165, 7548) — TSV:20736 | open / OPEN | X9 partner (18713, 3617) | Case-split second descent; rank 0 by Magma `MordellWeilShaInformation` + 2-descent + Cassels–Tate on quartics 1235 (t=0), 1346 (t=∞), d=3617, twist −1 (x9k_76, x9k_77; `routes/ct_curves_18713.json`, 10 curves) | Step 3 by `indep_class.py` only (two degenerate tuples); step 8 by `verify_eq.py` only; PARI finds roots/torsion over `ℚ(i)`; rank 0 needs Cassels–Tate (no plain 2-descent certificate); not reviewed. Tier D, not counted. |
| (12204, 9853) — TSV:21052 | open / OPEN | X9 partner (22057, 2351) | Case-split second descent; rank 0 by Magma `TwoPowerIsogenyDescentRankBound` 0 on quartics +45 (t=0), +15 (t=∞), d=4702, twist −1, and +26/+36 (x9k_74; `routes/route_curves.json`, 22 curves; README also lists d=44114 for some route curves — see §3.2.6) | Step 3 by one program; step 8 by `verify_eq.py` only; not reviewed. Tier D, not counted. |
| (13899, 1180) — TSV:21563 | open / OPEN | X9 partner (15079, 12719) | Case-split second descent; rank 0 by `#TwoSelmerGroup = #E[2]` or TPID 0 on quartics 1235/1345/1236/1346 and +16/+26/+36/+46 (x9k_73, x9k_74; `routes/route_curves.json`); full-2-torsion curves among them | Step 3 by one program; step 8 by `verify_eq.py` only; not reviewed. Tier D, not counted. |
| (12201, 7360) — TSV:21051 | open / OPEN | Run-7 DM chain (H7) | F4's Demjanenko–Manin chain on `g4·K`, rank 1 exactly by complete 2-descent + Cassels–Tate (`rank_second.py`), reviewed z7 (`reviews/review_z7.md`), not rechecked in run 18 | Tier D, not counted. H7 output `experiments/roadmap-h/h7/h7_g4k_rank1.txt` records rank 1 for this row. |
| (13348, 3795) — TSV:21398 | open / OPEN | Run-7 DM chain (H7) | Same H7 step as above | Tier D, not counted. H7 output `h7_b13000_rank1.txt:11` records rank 1 for this row; the same file's line 7 gives the (13899,1180) `g4·K` curve (bound 2 per review_z9) — H7 does not close row 3. |
| (12703, 2767) — TSV:21201 | open / OPEN | Run-7 DM chain through partner (7735, 4968) | Partner excluded by the same H7 step | Tier D, not counted. H7 output records rank 1 for (7735, 4968). |

Route machinery present in-tree: `scripts/second_descent/indep_class.py`
(exact integer arithmetic, no PARI imports — independent re-implementation
of the class step over `ℚ(i)`); `experiments/research-pairing/
x9_plain_descent_routes/verify_eq.py` (step 8/9; requires `cypari2`),
`routes.py`, `close_all.py` in the same directory; `experiments/
census-extended/routes/close_ct.py` (PARI variant for (18713,3617));
Magma transcripts `experiments/census-extended/magma_x9k_raw.txt`
(8,839 lines; sections x9k_73 at line 5416, x9k_74 at 5452, x9k_76 at
5768, x9k_77 at 5778, with the procedures described in the table);
`experiments/census-extended/build_table.py:33–52` (`_R1`, `_H7`,
`OTHER_CLOSURES` dict generating the TSV text); `experiments/
census-extended/other_closures.json` (same text as JSON).
`experiments/census-extended/census_extended.txt`: "open — open
(closure elsewhere) 6".

### 3.2 Confirm / correct the prior §4 reconciliation

The prior §4 reconciliation (Selmer report §4) is **confirmed in
substance**: all six rows are OPEN in the main census route and
simultaneously closed-with-gaps in the "another closure" column; the
extended census is an experiment and none of the six is counted; recent
row work is second proof/hardening. Corrections and precisions:

1. **Citation correction — `routes_open.jsonl:341–355`.** The prior
   report cited these lines' Legendre data (`[1392400, −191789801]`,
   `[65603280, −161772961]`) as "partial coefficient corroboration" for
   the row-3 sextic without stating the pair. Those lines are route
   records for the **partner (15079, 12719)**, quartics 1256/3456, not
   for (13899, 1180) itself. The numbers are partner-route data; the
   appearance of `191789801` there is the value `A` of (13899, 1180)'s
   E_08 (see `experiments/referee_z13/indep_b.jsonl:52`, record
   `(13899,1180)` cv `08`: `A = 191789801, B = 32801640,
   C = 194574601, dim = 3`; LU record line 53: `dim = 3`). The
   corroboration is indirect only.
2. **Strengthened absence.** The prior report said the full sextic was
   not found in-tree. Stronger: the coefficient `193182201` (`m²`)
   occurs in **no** file of the pin tree. The genus-2 polynomial as a
   whole, and every ROUND23 row-3 program/output, are absent.
3. **`verify_eq.py` location.** The TSV/`build_table.py` text cites
   "`routes.py`, `verify_eq.py`, `close_all.py`" without a directory.
   They live in `experiments/research-pairing/x9_plain_descent_routes/`,
   **not** in `scripts/second_descent/` (where only `indep_class.py`
   lives). No contradiction — a path precision for future citations.
4. **Two `d` values for (12204, 9853).** `build_table.py:45–47` and the
   TSV cite `d = 4702` only; `experiments/census-extended/README.md:79`
   lists `d = 4702, 44114`. `d = 44114` is real in-tree
   (`routes/route_curves.json`, e.g. lines 247, 264; `routes_open.jsonl`
   records with `d: 44114`). The README is fuller; the TSV is
   abbreviated. No contradiction.
5. **Fisher "34 of 34" (prior §3.2/§5).** The prior report said no
   theta/fisher file changed in `0f3cc52..d477b59` (confirmed: `git diff
   --name-only` shows no theta/fisher file) and "no '34 of 34' text
   exists in-tree" — **that last clause is wrong**. The rerun is
   documented in-tree at `scripts/g1_full/rerun_0_8_4/README.md:9`
   ("34 of 34 steps `SAME`, exit 0, 'ALL SAME', 512 s") with `run.sh`,
   `steps.tsv`, `recount.py`/`recount.tsv`, `curve_match.py`,
   `pari_bounds.py` in the same directory. See §4.3 for what it does
   and does not establish. (Minor internal inconsistency in that
   README: the integrator's note says 512 s; the "What was run" section
   says 564 s in all.)
6. **No other discrepancy found** between the prior §4 table and the
   tree at the pin. `LEDGER.md:185` reads as quoted in substance in the
   prior report (verified by direct read); `review_refx9k.md:167`
   ("the three G3 closures hold with gaps (tier D; step 3 one program…
   rank 0 Magma + PARI, Cassels–Tate at (18713,3617))") verified.

### 3.3 Discrepancies between ROUND23 / wall-doc row claims and the tree

- **Wall doc, row (13899, 1180).** Its genus-2 polynomial
  `y² = (t²+1)(1392400t²+193182201)(194574601t²−65603280t+194574601)`
  ("up to squares") **is** the correct model `G` (§1.2), and its
  warning that ROUND23's printed curve carries an extra factor 2 is
  confirmed. Its claim that "a separate session cut (13899,1180) down
  to two covers through `t = ±1` by a descent over `ℚ(i)`, needing
  elliptic Chabauty over `ℚ(i)`" is **doc-only**: no such descent or
  cover list exists in-tree (§2.3). Its claim that "every elliptic
  quotient has certified rank ≥ its number of maps" matches MS.md §16
  (bundle) and was not re-verified.
- **Wall doc, row (11165, 7548).** "Magma's 2-power isogeny bound is 2
  from all three 2-torsion points; root number +1; torsion `ℤ/4 ×
  ℤ/2`" — **no in-tree transcript or torsion record** for this row was
  found; doc-only. The root-number claim was not checked.
- **Wall doc, row (12204, 9853).** "Closed through E_τ1 (two
  independent maps, two closing programs, full point set), on
  condition that rank ≤ 1" — matches MS.md §17.2 (bundle) and ROUND23
  (bundle); **in-tree there is no E_τ1 program, model, or output at
  all** (§2.2). The wall doc's "only Magma's
  `TwoPowerIsogenyDescentRankBound` gives 1" is consistent with the
  tree (no alternative certifier exists in-tree for this curve).
- **ROUND23 vs tree, general.** ROUND23's L4 numbers (Selmer dims,
  pairing ranks, search bounds) have **no** in-tree corroboration
  beyond the arithmetic checks in §1/§2.1.1/§2.2.1 and the generic
  programs named there. In particular, ROUND23's row-1 claim "dim
  Sel² = 6" for E_08 at (11165, 7548) is not corroborated by any
  committed output found; the `indep_b.jsonl` referee data covers
  other ratios (the (13899, 1180) records are lines 52–53).

## 4. Task (d) — CI / tag verification for the pin (read-only)

### 4.1 Tag v0.8.4

Verified with read-only git commands (`tag -l`, `for-each-ref`,
`cat-file`, `ls-remote` against the explicit repository URL):

- Tag **`v0.8.4` exists**, locally and remotely.
  Remote `ls-remote --tags` shows
  `d477b59b11c12ac936e94116062c0e4964ad58eb  refs/tags/v0.8.4` with
  **no `^{}` peeled line** — it is a **lightweight** tag.
- Locally, `git cat-file -t v0.8.4` returns `commit` (not `tag`),
  and `for-each-ref` gives object type `commit`, object
  `d477b59b11c12ac936e94116062c0e4964ad58eb`. It points at the pin
  commit, whose message is "Release 0.8.4: verification and labelling
  only … [full ci]" (Dec 3, 2026, 07:56:38 −0800).
- **No tag was created by this strand.** (The task brief's premise
  that tagging was still pending is superseded: the tag already
  exists at the pin, lightweight, remote. Whether the owner's "go-ahead"
  covered it is a matter for the coordinator or the owner, not established
  by the git state.)
- `release_0_8_4.sh` **does not exist** in the repo tree at the pin
  (searched the full `/tmp` extraction by name; confirmed absent).
  The directory `scripts/g1_full/rerun_0_8_4/` exists instead (see
  §4.3).
- Remote HEAD: `ls-remote HEAD` and `refs/heads/main` both return
  `d477b59b11c12ac936e94116062c0e4964ad58eb`. **No run or commit
  exists on a newer commit than the pin**: the local checkout's HEAD
  `44bf07b` is an ancestor, 5 commits behind the pin (the five commits
  after `44bf07b`, oldest first: `e3c8fb6`, `be84e3c`, `8035e76`,
  `0f3cc52`, `d477b59`),
  and the GitHub Actions list for `main` (read directly, §4.2) shows
  no run newer than the two Dec 3 runs on `d477b59`.

### 4.2 CI run pages (read directly, signed-out, via browser.open)

| Workflow | Run | Commit / branch | Trigger / date | Conclusion as literally shown | Duration as shown |
|---|---|---|---|---|---|
| CI (`ci.yml`) | **#112**, id 47144648861 | `d477b59`, `main` | push, Dec 3, 2026, 15:56 UTC | **Status Success** | 37m 4s |
| research (`research.yml`) | **#16**, id 47144715162 | `d477b59`, `main` | manually triggered, Dec 3, 2026, 15:57 UTC | **Status Success** | 1h 36m 46s |
| lean-ci (`lean-ci.yml`) | none on `d477b59` | — | — | — (by design: triggers are `lean-ci/**` branches + manual dispatch only; see `.github/workflows/lean-ci.yml:43–46` and its header comment) | — |

CI #112's page shows exactly one annotation: **"Axiom audit —
AUDIT OK: 2835 theorems (including auxiliary ones), standard axioms
only"**. The research #16 page shows no annotations in the fetched
text. The Actions list page for branch `main` (103 runs) shows the
same two runs newest, in the same order, with the same durations
(and no conclusions on the list page itself — conclusions above come
only from the individual run pages).

**Job-level caveat (explicit).** Both run pages show "Sign in to view
logs" and no per-job breakdown in the signed-out fetch. The `ci.yml`
jobs at the pin are `build`, `rank`, `quick`, `four-points`,
`census-support`, `twist-search`; the header comment
(`ci.yml:15–16`) says the last three run on pull requests, tags, by
hand, and pushes whose message contains `[full ci]` (the d477b59
message does contain `[full ci]`). **Whether those three jobs ran and
passed individually, vs. showing as skipped, cannot be determined
from the fetched text, and is not inferred here from the 37m
duration.** What run-level `Status Success` establishes: GitHub's
overall conclusion for the run was Success as displayed. What it
does **not** establish, on this evidence: any individual job's
conclusion, any log contents, or that the Fisher rerun steps ran
inside CI on this commit. A logged-in read of CI #112's jobs would
close this; it is the remaining CI detail before any stronger
"green" claim.

### 4.3 The Fisher Θ₄ "34 of 34" claim — corrected status

`scripts/g1_full/rerun_0_8_4/README.md` (run 21, agent ft; integrator
i21) documents a rerun of every committed `rank_fisher_theta4*.py`
output plus the Fisher descents they build on, in the pinned
environment (Python 3.13.18, cypari2 2.2.9 / PARI 2.17.4, SymPy
1.14.0): "34 of 34 steps `SAME`, exit 0, 'ALL SAME'". The directory
contains `run.sh`, `steps.tsv`, `recount.py`/`recount.tsv`
(Magma-tier recount: 8 ratios rest on TPID + Θ₄ only, 0 on Magma
alone *if Θ₄ is accepted*), `curve_match.py`, `pari_bounds.py`/
`pari_bounds.txt` (PARI bounds, **not** rerun per the README).
Limits, as the README itself states: a rerun does not show the
programs compute what Fisher's paper defines, the written steps, or
that PARI is right; and the rerun covers **only the five Fisher
curves** — it says nothing about E_08 or E_τ1. The commit message's
"34 of 34" is therefore **documented in-tree as a tier-D rerun
record**, not verified by any CI evidence read here. `git diff
0f3cc52..d477b59` (102 files) contains no theta/fisher file change,
consistent with the rerun being a record added in `rerun_0_8_4/`
rather than a change to the Fisher code.

**Tagging precondition, as far as this strand can state it:** both
workflows that run on a `main` push/manual trigger for this commit
show explicit run-level Success. `lean-ci` never runs on `main`
commits, so it cannot gate the tag on this commit. The remaining
gaps are the job-level caveat above and the owner's go-ahead (the tag
already exists; see §4.1).

## 5. What remains blocked

1. **Magma.** Full Magma is a licence decision for the owner; the 60-second
   calculator was the only access and was unreachable Dec 4 (per the
   notes). Blocks: row-1 rank decision, row-2 rank ≤ 1 (only
   certifier), row-3 genus-2 rank bound/Chabauty, and any rerun of
   the X9 rank-0 Magma steps. Nothing here changes that.
2. **PARI/GP + cypari2 (+ Sage/Singular/msolve/Lean).** All absent in
   this environment. Blocks rerunning `rank_second.py`,
   `indep_rank.py`, `verify_eq.py`, `dm_pari.py`, the H7 scripts, and
   the Fisher code; blocks any PARI/Sage genus-2 work and any Lean
   build check. The exact SymPy/Fractions work in §1/§2 does not
   depend on them.
3. **ROUND23 bundle code/outputs.** The `l1/`–`l4/` scripts and
   outputs (including the private Fisher copy, `row*_*.gp`,
   `row*_*.txt`, `ms_14.m`) were never delivered to this workspace;
   only the notes `.md` files exist here. Blocks independent
   re-execution of every ROUND23-specific number. The owner or the conductor
   would need to supply the bundle.
4. **Row-3 redo on the correct model.** Needs Magma (or new
   Richelot/2-descent code) + Chabauty/sieve code for `G`; the
   started ROUND23 work cannot be reused as printed (§1.6).
5. **Row-2 second rank certificate.** Needs a non-Magma rank ≤ 1
   proof for E_τ1 (see §2.2) — the single most consequential
   missing certificate among the three rows, since everything else
   in the DM₁ closure is doc-reported complete.
6. **CI job-level detail.** Signed-out view only; per-job conclusions
   and logs unread. A logged-in read of CI #112 (and research #16)
   would close this.
7. **Unreleased-notes verification (context).** Lemma F / G1E / G2 /
   PRIOR material now exists in this workspace as `.md` files
   (`~/workspace/user/files/`), but the underlying `ms/item16/` and
   `item17/` scripts/outputs cited in them do not; the Jacobian
   decomposition, generic-rank, and DM₁-hypothesis claims resting on
   them remain doc-only. (This strand used LEMMA_F_NOTE.md §1 and
   MS.md §17.1–17.2 only as stated; it did not execute any bundle
   code.)

## 6. Files, scripts, reproducibility

Deliverable (this file):
`reviews/strand4-rows-CI-d477b59.md` in the workspace checkout
(untracked; no commit made).

New scripts (labelled NEW, AI-written, not read by a person; exact
arithmetic only, no floating point):

| Script | Location | md5 |
|---|---|---|
| `strand4-row3-check.py` (44 checks: §1 forms/twist/points/classes/bad primes; §2.1.1 row-1 model; §2.2.1 row-2 change of variables) | `reviews/strand4-row3-check.py` (copy of `/tmp/strand4-row3-check.py`) | `09b2e570b742c58d3b213fde09af99f2` |
| `strand4-row2-j.py` (j-invariants, c₄/c₆/Δ ratios, `ℚ`-factorisations of both E_τ1 models) | `reviews/strand4-row2-j.py` (copy of `/tmp/strand4-row2-j.py`) | `e6cf478366aab8d5b3c8a3acfba4d755` |

Run output of the main script (exit 0, "FAILURES: none", 44 PASS):
`/tmp/strand4-row3-check-output.txt`,
md5 `dee2dc38b6433f067268da7ed7b87fef` (final rerun). Rerunning
`python3 reviews/strand4-row3-check.py` reproduces it (requires only
Python 3 + SymPy; no repo files are read). The `strand4-row2-j.py`
output (equal j-invariants, ratios `1/16`, `1/64`, `1/4096`) was
verified in-session; its script is preserved alongside.

Repo facts were read from the `/tmp` extraction at the pin; paths and
line numbers above refer to that extraction, which is byte-identical
to the pin tree (`git archive d477b59`). Line numbers for
`CENSUS_EXTENDED.tsv` rows: 20736, 21051, 21052, 21201, 21398, 21563.
CI pages were read signed-out on Dec 4, 2026 (crawl timestamps
03:57 UTC in the fetched pages); git remote state was read via
read-only `ls-remote`/`for-each-ref`/`cat-file` the same session.
