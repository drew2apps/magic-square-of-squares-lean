Written by an AI model, not read by a person.

# The ranks behind the last pair (627,364), (991,263)

28 November 2026 (UTC), agent `lastp`. Experiment, not counted; it changes nothing in the census, and no existing
file was edited. No claim of novelty is made and no prior-art search was run (nothing here is presented as new).
Status words: "computed (PARI)" = output of PARI through cypari2; "computed (exact)" = the repository's exact
descent modules with their asserted checks; "proved" only where an argument is written out, with what it depends on.

Notation. `d = 521266`, `K = Q(i)`, `S = m² + n²`, `q₊ = S s² − 2(m² − n²)s + S`, `s = −it`.
`Q13 = q₊(m − ns)(n + ms)` (`Q₁` of `LAST_PAIR.md`), `Q24 = q₊(m + ns)(n − ms)` (`Q₂`), `Q14 = q₊(m − ns)(n − ms)`,
`Q23 = q₊(m + ns)(n + ms)`. `E(key, ±d)` is the Jacobian of `Y² = ±d·Q_key(s)`. At (627,364): `E1 = E(13, d)`,
`E2 = E(13, −d) = E(24, d)`. At (991,263) the same recipe gives `E1′ = E(13, d)`, `E2′ = E(13, −d)`.

## 1. The four curves and their ranks (task a)

Script `lp_ranks.py`, output `lp_ranks.txt` (19 s).

| curve | minimal model `[a1,a2,a3,a4,a6]` | conductor | torsion | root number |
|---|---|---|---|---|
| `E1` | `[0, 1, 0, 15223208213202973031750280786182975, 372517508636065850025943055293341065999858640587423]` | `2⁶·3·5·7·11·13·19·29·37·181·263²·991²·23490241·395249137273` ≈ 2.2·10⁴² | `Z/2` | −1 |
| `E2` | `[0, −1, 0, 15223208213202973031750280786182975, −372517508636065850025943055293341065999858640587423]` | the same | `Z/2` | +1 |
| `E1′` | `[0, 0, 0, 1167707536829734848966544488266308, 464122658533893810276011324079654285082852997630976]` | `2⁵·5·29·37·181·263²·991²·23490241·395249137273` ≈ 2.0·10³⁷ | `Z/2` | +1 |
| `E2′` | `[0, 0, 0, 1167707536829734848966544488266308, −464122658533893810276011324079654285082852997630976]` | the same | `Z/2` | +1 |

Each isogeny class has two curves (the 2-isogeny), both with torsion `Z/2` (PARI `ellisomat`).
`E1′`, `E2′` are **not** among the curves of (627,364) (comparison of minimal models): they are, over `K`, the "corner"
quartics of (627,364) (`KCTP_627.md` type: two rational linear factors and one root of each of `GL`, `GU` that do not
form `q₊` or `q₋`), which become rational in the coordinate of (991,263). The other two curves of (991,263),
`E(14, ±d)` and `E(23, ±d)`, are curves of (627,364): `E(14, d)[991] = E(14, −d)[627]`, `E(23, d)[991] = E(23, d)[627]`.

**LP-R (the four ranks; computed, two methods for the upper bounds).**

| curve | lower bound | by | upper bound, PARI | upper bound, exact descent | agree |
|---|---|---|---|---|---|
| `E1` | 1 | the trace `G = P + σP` of the degenerate point (height 20.0067) | 1 | 1 (`|Sel φ| ≤ 2`, `|Sel φ̂| ≤ 64`, second descent) | yes |
| `E2` | 1 | the anti-trace `P − σP` (height 19.8280); the trace `R + σR` from `Q24` is the same point up to sign and torsion | 2 | 2 (`≤ 4`, `≤ 16`, second descent to 2, Cassels–Tate matrix between the two open cosets: 0) | yes |
| `E1′` | 1 | the point over `s = ∞` or `s = 0` (height 13.1156) | 2 | 2 (`≤ 8`, `≤ 8`, second descent to 2) | yes |
| `E2′` | 1 | the point over the other of `s = 0, ∞` (height 13.0168) | 2 | 2 (`≤ 8`, `≤ 8`, second descent to 2) | yes |

- Method 1 (complete descent with Cassels–Tate): `scripts/census/g1_full/rank_second.py`, `analyse_general` (exact first
  descent with certified local images, exact second descent, the pairing between the cosets left open; conic points
  are hints from PARI's `qfsolve`, checked there). Both isogeny sides are inside this one computation.
- Method 3 (PARI): `ellrank`, effort 1, least upper bound over the isogeny class; `ellrootno`.
- Method 4 (points): built in exact arithmetic over `Q(i)` in the script (not PARI's points): on the curve, and of
  infinite order because the torsion is `Z/2` (gcd of `#E(F_p)` over good `p ≤ 59` is 2) and `y ≠ 0`. Heights are
  PARI's (floating point).
- **The three ranks that are not decided: `E2`, `E1′`, `E2′` have `1 ≤ rank ≤ 2`.** The root number is +1 and the
  2-parity theorem (Monsky; Dokchitser–Dokchitser; quoted from memory, not opened) makes the corank of the
  `2^∞`-Selmer group even, so **rank = 2 unless `Sha[2^∞]` is infinite**. A second independent point was not found:
  PARI's `ellrank` at efforts 0 to 6 on both curves of each class returns one point class each time
  (`session_search_log.txt`).
- Method 2 (Fisher's `Θ₄`) was **not run**, with a reason: on these three curves the 2-Selmer bound (after the
  pairing) already equals the value forced by parity, so if the standard conjecture holds there is no element of
  order 4 in `Sha` for `Θ₄` to detect; it could only lower a bound that is expected to be sharp. The open question
  is a second point (a search on 4-coverings), not a deeper descent.
- Not done: analytic ranks and `L`-values (conductors 10³⁷ and 10⁴²: out of reach); `ellheegner` (the three open
  curves have even expected rank); saturation or generators for the rank-2 candidates; a point search on the
  second-descent curves `D_λ`.

**LP-N (negative result; proved, given the exact checks of `lp_ranks.py` and one standard fact).**
`rank E1(K) = rank E1(Q) + rank E2(Q) ≥ 2`, and `rank E1′(K) = rank E1′(Q) + rank E2′(Q) ≥ 2`.
*Proof.* For an elliptic curve `E` over `Q` and a quadratic field `K`, `E(K) ⊗ Q` is the sum of the `σ`-invariant
part `E(Q) ⊗ Q` and the anti-invariant part, which is `E^(−1)(Q) ⊗ Q` (standard). Each of the four curves has an
explicit rational point of infinite order (table above). ∎
Expected values: 3 at (627,364) and 4 at (991,263).

## 2. What the ranks imply (task b)

**Elliptic-curve Chabauty over `Q(i)` cannot be used, at either ratio.** The curve would be `C₁: Y² = d·Q₁(s)`
over `K`, isomorphic to `E1` over `K` by `x = A₀/(s − r)`, with the map `s: E1 → P¹` of degree 2, and the points
wanted are those of `E1(K)` with `i·s ∈ P¹(Q)`. The method needs `rank E1(K) < [K : Q] = 2`. By LP-N the rank is at
least 2 (unconditionally), so the condition fails; the same for `C₂` (`E2(K) = E1(K)`), for the two curves of
(991,263), and, with the bounds of section 3, for `E(14, ·)` and `E(23, ·)` unless one of two undecided ranks is 0.
No Mordell–Weil sieve was run for this route: without the rank condition a sieve on `E1(K)` gives no finiteness, and
only one of the (expected) two generators of `E2(Q)` is known.

**Why one map and one generator is not enough, and what Theorem A does instead.** A solution gives
`P ∈ E1(K)`, a group of rank ≥ 2 (expected 3): the single map `W → E1` over `K` puts no constraint of
Demjanenko–Manin type on `P`. `LAST_PAIR.md` §§2–3 already accounts for this. It uses two maps defined over `Q`,
`α = P + σP` and `β = θ(R − σR)`, both into `E1(Q)` (the trace of `P` and the trace of `θR`), independent by
Lemma 2(3). So `E1` occurs twice in the Jacobian of the curve of solutions over `Q` and has rank 1 < 2: this is the
Demjanenko–Manin condition, and [CVV] Theorem 1.2 is its explicit form for a curve in `E1²`.

Which rank is used where in `LAST_PAIR.md`:

- `rank E1(Q) = 1`: Lemma 1; then the sentence after it (`A = ±(aG + εT)`, `B = ±(bG + ε′T)`), the hypothesis
  "a point of rank at most 1" of [CVV] in Lemma 5, and the sieve of Lemma 6. Confirmed here by both methods.
- `rank E2(Q)`: used nowhere in Theorem A. The anti-traces `P − σP` and `R + σR` lie in `E2(Q)`; they are discarded.
- §10, "the twist" (run the route with `−d`): needs `rank E2(Q) = 1`. **Not available for this pair**: the upper
  bound is 2 by both methods and, by parity, cannot be lowered to 1 by any descent unless `Sha[2^∞]` is infinite.
- `SECOND_DESCENT.md` (a summand of rank 0): not available on `E1`, `E2`, `E1′`, `E2′`: each has a point of
  infinite order. This agrees with the record "no summand of rank 0" (`second_123.jsonl`) (a record that used a
  quartic only when `d0 = d∞`; X9's case split, run 16, finds rank-0 summands outside the four-form covers).
- **The route is one-sided.** In its own coordinate, (991,263) has `E1′`, `E2′`, both of expected rank 2 with
  multiplicity 2: the argument of Theorem A cannot be started at (991,263) (rank ≤ 1 cannot be shown). The Corollary's
  use of the partner map is therefore necessary, not a convenience.

**What could replace the height constants of [CVV] (assessment; papers not opened in this session).**
(i) Elliptic Chabauty over `K`: no, by LP-N. (ii) Chabauty–Coleman on the image `C ⊂ E1²`: no, `E1²(Q)` has rank 2,
equal to the dimension. (iii) Chabauty–Coleman on the genus-9 curve `W` over `Q`: needs rank of the Jacobian < 9;
the lower bounds here give ≥ 9 (2 from `E1²`, 2 from `E2²`, 4 from classical factors with points, 1 from the analytic rank of `Eb`), so the condition fails, and 11 or more
if the parity predictions hold (section 3): no. (iv) What fits the situation "rank equal to
dimension, with extra endomorphisms" is quadratic Chabauty on a quotient with Jacobian isogenous to `E1²`
(Néron–Severi rank 3): a candidate, not attempted; no such quotient of small genus was exhibited here. (v) The
elementary Demjanenko–Manin argument: tried in `LAST_PAIR.md` §7 and not achieved. So nothing found here replaces
[CVV]; the reading of its three statements remains the weakest link.

## 3. Quotients over `Q` (task c)

Scripts `lp_quotients.py` (10 s) and `lp_ranks.py`.

**LP-J (decomposition; argued, not proved step by step).** Let `W` be the genus-9 curve of Theorem B, as a curve
over `Q` whose rational points are the solutions with class `d`. Over `K` the seven characters of its `(Z/2)³` cover
of the `t`-line give `Jac(W) ~ E(f₁)·E(f₂)·E(f₃)·E(f₄) · Jac(y² = F0·F8) · Jac(y² = GL·GU) · Jac(y² = F0·F8·GL·GU)`
(genera 1+1+1+1+1+1+3 = 9). The last three are defined over `Q` and are `Jac(X)`. The four `E(fᵢ)` are `E1` or `E2`
over `K`, in two conjugate pairs; over `Q` each pair is the restriction of scalars of `E1` from `K`, isogenous to
`E1 × E2`. The genus-3 curve has the automorphisms `t → −t`, `t → 1/t` and splits into three elliptic curves
(identities checked at 9 points by the script). So

    Jac(W) ~ Ea × Eb × Ec × Ed × Ee × E1² × E2²   over Q.

Not checked by a program: the restriction-of-scalars step and the splitting of the genus-3 Jacobian as a product
of the three quotients (standard for a group `(Z/2)³` containing the hyperelliptic involution). No genus-2 factor
occurs: every isogeny factor is elliptic.

| factor | from | times | rank (this folder) | rank < times? |
|---|---|---|---|---|
| `E1` | `d·Q13`, traces | 2 | 1 (both methods) | **yes** (Theorem A) |
| `E2` | `d·Q13`, anti-traces | 2 | 1 ≤ r ≤ 2; 2 by parity | no, unless `Sha[2^∞]` infinite |
| `Ea` | `y² = F0·F8` | 1 | 1 ≤ r ≤ 1 | no |
| `Eb` | `y² = GL·GU` | 1 | r ≤ 1, root number −1; PARI finds no point at efforts 1–4; analytic rank 1, `L′(1) ≈ 17.19` (PARI `ellanalyticrank`, conductor 3.5·10¹³, `lp_eb_analytic.txt`), so rank 1 by Gross–Zagier and Kolyvagin (quoted) | no |
| `Ec` | `T = t²` | 1 | 1 ≤ r ≤ 3 | no |
| `Ed` | `z = t + 1/t` | 1 | 1 ≤ r ≤ 3 | no |
| `Ee` | `z = t − 1/t` | 1 | 1 ≤ r ≤ 1 | no |

The five classical classes are the same at both ratios (the script compares the isogeny classes; `Ea ↔ Eb`,
`Ec ↔ Ed` under the partner map). All five have root number −1.

**The larger curve.** Lean gives the class `d` for all eight products (`class_of_mem_structTable`), so a solution
lifts to the cover `Z` of the `t`-line on which all sixteen quartics "one root of each of `F0, F8, GL, GU`" times
`d` are squares (group `(Z/2)⁵`, 8 branch points, genus 33 by Riemann–Hurwitz; its quotient without the class is
the four-form curve of genus 17). Its new part has dimension 16 and is, by the same argument,

    E1² × E2² × E1′² × E2′² × E(14, d) × E(14, −d) × E(23, d) × E(23, −d)   over Q.

| factor | times | conductor | root number | rank bounds (PARI, least over the class of 4 curves) | rank < times? |
|---|---|---|---|---|---|
| `E1′`, `E2′` | 2 each | 2.0·10³⁷ | +1 | 1 ≤ r ≤ 2 | no (by parity) |
| `E(14, −d)`, `E(23, d)` | 1 each | 3.9·10²⁸, 9.8·10²⁸ | −1 | r ≤ 1 | no (by parity; no point computed here) |
| **`E(14, d)`, `E(23, −d)`** | 1 each | 3.9·10²⁸, 9.8·10²⁸ | +1 | **0 ≤ r ≤ 2** | **undecided: rank 0 or 2** |

**The second, shorter route, if it exists, is here.** If `E(14, d)` or `E(23, −d)` has rank 0, the pair is closed by
the argument of `SECOND_DESCENT.md` alone (the conjugate of the point is `±P + T`; a finite check), with no height
bound and no [CVV]. The repository's record for these curves is "no summand of rank 0" with bounds `[2, 1]`,
`[1, 2]`; what this folder adds: each class has four curves, one with full 2-torsion; PARI's `ellrank` (2-descent with
the Cassels pairing) gives upper bound 2 on that curve and finds no point on any of the eight curves at efforts 5
and 8 (`session_search_log.txt`). So either the rank is 2 with generators out of reach of that search, or the rank
is 0 and `Sha` has elements of order 4: exactly the situation of `theta4_440_279/`, where `Θ₄` decided for rank 0.
**Not done**: `Θ₄` on these two classes (their targets have torsion `Z/2`, the case in which that folder's control
`(−9,193)` found no level-4 twist), the exact descent of `rank_second.py` on them, an `L`-value (conductor 10²⁸,
about 10¹⁴ terms: out of reach here). This is the experiment I would run next.

## 4. Summary

1. `rank E1(Q) = 1` (two methods agree). `E2`, `E1′`, `E2′`: `1 ≤ rank ≤ 2` (two methods agree on 2; one explicit
   point each), and 2 unless `Sha[2^∞]` is infinite.
2. `rank E1(Q(i)) ≥ 2` and `rank E1′(Q(i)) ≥ 2`, unconditionally: elliptic Chabauty over `Q(i)` is excluded.
3. Theorem A already has the right shape: it uses only `rank E1(Q) = 1` through two maps to `E1` over `Q`. It can be
   run only on `E1` of (627,364); not with `−d`, and not at (991,263) in its own coordinate.
4. Of 13 isogeny factors over `Q` (7 of the genus-9 curve, 6 more of the genus-33 curve), one satisfies
   "rank < multiplicity" (`E1`; computed by two methods), two are undecided between rank 0 and 2 (`E(14, d)`,
   `E(23, −d)`), and the other ten have rank at least their multiplicity, by a point, by an analytic rank (`Eb`), or
   by parity only (`E2`, `E1′`, `E2′`, `E(14, −d)`, `E(23, d)`).

## 5. Follow-up: `E(14, d)` and `E(23, −d)` (the possible shorter route) — outcome: undecided

Added 28 November 2026, same agent, after the coordinator's follow-up. Scripts `lp_theta4.py` (output `lp_theta4.txt`,
log `lp_theta4_detail.txt`) and `lp_cover_search.py` (output `lp_cover_search.txt`). Nothing above was changed.

**The curves** (minimal models; `d = 521266`; computed (PARI) unless marked).

| | `E(14, d)` of (627,364) | `E(23, −d)` of (627,364) |
|---|---|---|
| at (991,263) it is | `E(14, −d)` | `E(23, −d)` (the same sign) |
| model | `[0, 1, 0, 2886129688298164378106722684590591, 148998179056972314020148649018293041677827927734271]` | `[0, 1, 0, −9021844464060727080567249465409409, −1065536839977348440557569074642072134560212252985729]` |
| conductor | `2⁶·3·7·11·13·19·37·181·263²·991²·23490241` ≈ 3.9·10²⁸ | `2⁶·3·7·11·13·19·263²·991²·395249137273` ≈ 9.8·10²⁸ |
| torsion, root number | `Z/2`, +1 | `Z/2`, +1 |
| isogeny class | 4 curves: `F` with torsion `Z/2 × Z/2` and its three 2-isogenous curves, torsion `Z/2` | the same shape |
| `F: y² = (x − r₁)(x − r₂)(x − r₃)` | `(−199774115933228932, 71538173569198332, 128235942364030596)` | `(−281076185895814404, −261967375367361668, 543043561263176068)` |
| 2-isogeny Selmer orders `(|S₁|, |S′₁|)` for the kernels `r₁, r₂, r₃` (exact, every local image certified) | (8, 8), (4, 64), (2, 128): bounds 4, 6, 6 | (16, 4), (2, ≥128), (2, 32): bounds 4, ·, 4 |
| complete 2-descent on `F` (exact, `rank_second.full_selmer2`) | `dim Sel² = 6` | `dim Sel² = 6` |
| Cassels–Tate pairing on `Sel²(F)` (exact, `DFull`) | symmetric, alternating, rank 2 | the same |
| bound | `rank ≤ 6 − 2 − 2 = 2`, **after** the pairing, on `F` | the same |
| PARI `ellrank` on `F` | `[0, 2, 2]`: agrees | `[0, 2, 2]`: agrees |

(The Selmer orders for the kernels `r₁`, `r₂` are from the session's exploration with the same functions; the
script prints the kernel `r₃` only. The order for `r₂` on the second curve was not counted exactly.)

**The shape of what survives.** The kernel of the pairing on `Sel²(F)` has order 16: the 2-torsion (order 4) and
two more generators. For the isogeny `φ` with kernel `(r₃, 0)`: `S₁ = S^φ(F) = {1, d}`, the class `d` is the image
of a kernel element (so `d ∈ S₃ = S₄`; `Θ₁`, `Θ₃` are alternating on a group of order 2), and `S′₄` has order 8: the
four torsion classes and the coset of one class `y` (`y = −114` for the first curve, `−14991` for the second). So
`dim S₄ + dim S′₄ − 2 = 1 + 3 − 2 = 2`, and **one value decides: `Θ₄(d, y)`**. If it is non-zero, `S₅ = {1}`,
`S′₅` = torsion, rank 0. If the rank is 0, `Sha(F)[2]` has order 16 with the pairing of rank 2 on it, so `Sha(F)`
contains `(Z/4)² × (Z/2)²` at least: yes, elements of order 4, as at (440,279), but with a larger `Sel²`
(there `|S₁| = |S′₁| = 4`; here `|S′₁| = 128` or 32).

**`Θ₄`: set up, not computed.** `lp_theta4.py` runs the functions of `theta4_440_279/theta4_E1.py` (imported, not
edited) with one change (`run2`): the level-2 lifts `D_λ` are searched for one orthogonal to a basis of `S′₁`
(at (440,279) every lift is; here `S′₂ ≠ S′₁`). On both curves it completes: the first descent, the level-2 lifts
(128 and 32), `Θ₂(d, z) = +1` for `y` and the torsion classes on every lift examined (4 and 1), a level-3 curve `C₃`
certified locally soluble. Then it needs points on two conics over the cone field, which is **`Q(√521266)`** for
both curves. The repository's finder (`rank_fisher_theta4_find`, `conic_lattice_find`) fails there: with PARI's
default call no generator of the principal ideal is returned; with generators forced (`QF3` in the script) the
process was killed for memory at 6 GB after 110 s, twice. So **`Θ₄(d, y)` was not computed for either curve.**

- *Controls, with the same `run2`* (2 of 2 as expected): isogeny A of (440,279), `Θ₄(521, 719) ≠ 0` (rank 0, Sha of
  order 16: killed, as it must be); `y² = x(x + 17)(x − 9)`, rank 2: `Θ₄ = 0` on the 3 classes of its points (not
  killed). No control with `|S′₁| > |S′₂|` and known rank was run, so the lift search of `run2` is tested only
  where it changes nothing. That is a gap.
- *Next step, precisely:* the conic points over `Q(√521266)` by the norm-equation finder that the repository used
  for (945,248) (`rank_fisher_theta4_norm.py`: Legendre-type descent, `rnfisnorm`), or the other orientation
  (lift `y`; cone fields `Q(√−114)` and `Q(√−14991)`, imaginary quadratic and small), which needs a new argument
  for step (I4) because `F(Q)[2]` has four elements (`theta4_440_279/NOTES.md` says the same).

**Point searches (PARI; `lp_cover_search.py`, 80 s).** On all 8 curves of the two classes: `ell2cover` (3 to 7
quartics per curve, 46 in all) and `hyperellratpoints` with height bound 200000: the only points found are on two
coverings of each `F`, and they map to torsion points. `ellrank` at efforts 5 and 8 on the 8 curves: no point
(`session_search_log.txt`). 4-coverings: PARI has none; the level-2 lifts `D_λ` were not searched.

**`L(E, 1)`: not attempted.** The conductors are 3.9·10²⁸ and 9.8·10²⁸; a value of `L(E, 1)` with a proved error
bound needs about `√N ≈ 2·10¹⁴` to `3·10¹⁴` coefficients, far beyond 10 minutes here (the repository's largest such
run, (700,529), has conductor below 10¹⁴). For the record: `E` is modular, so `L(E, 1) ≠ 0` would give rank 0
unconditionally (Kolyvagin, with Gross–Zagier and the non-vanishing theorems; no BSD needed), provided the
non-vanishing is certified by an enclosure with exact `aₙ`, conductor and root number, as `census_lvalue_exact.py`
does; a floating-point value alone would be evidence, not a proof. Neither was obtained.

**Outcome per curve.**

| curve | lower | upper | status |
|---|---|---|---|
| `E(14, d)` [627,364] | 0 | 2 (PARI; exact 2-descent + Cassels–Tate on `F`: agree) | **undecided, 0 or 2** (root number +1; parity as in §1). Not rank 2 by a point: none found. Not rank 0: `Θ₄` not computed (conic points over `Q(√521266)`), `L`-value out of reach |
| `E(23, −d)` [627,364] | 0 | 2 (the same two methods) | **undecided, 0 or 2**, for the same reasons |

**No Theorem LP-B is proposed**, because rank 0 is not established. What it would be, so that the dependency is on
record: *if `rank E(14, d)(Q) = 0` (or `rank E(23, −d)(Q) = 0`), then the only solutions at (627,364) are `t = ±1`.*
Chain: (1) a solution has class `d` on all eight products (Lean, `class_of_mem_structTable`), so `d·Q14(−it)` is a
square in `Q(i)` (the identification of `Q14` with one of the eight products: by hand, as for `Q₁` in
`SHEET_627_364.md` K0; not done for `Q14`); (2) so `P = ψ(s, Y) ∈ E(14, d)(Q(i))` with `s = −it`, `σ(s) = −s`;
(3) `P + σP ∈ E(14, d)(Q)` is torsion, i.e. `σP = −P + T`, the hypothesis of `SECOND_DESCENT.md` (a summand of
rank 0; `second_descent.py`, `try_curve`, with `rp = 0`); (4) the finite equations `x(−P + T) = x(P)` composed with
`s → −s`, for the torsion points `T` over `Q(i)`; (5) the rational `t` among the roots are tested on the five forms;
(6) the partner map gives (991,263). **One more thing a referee must check, found here:** `Q14` is carried to itself
by `s → 1/s` (`Q14(1/s)·s⁴ = Q14(s)`), and the recorded runs of `second_descent.py` report "equation identically
satisfied" for the quartics that are even in `s`; whether an identity of the same kind occurs for `Q14` with
`s → −s` composed with this symmetry was not examined. If it does, step (4) gives no condition for one torsion
point and rank 0 would not close the pair by this curve. For `E(23, −d)` the same remark applies with `Q23` and the
twist `−d` (`rm = 0` in `try_curve`).

## 6. Third round: the conic over `Q(√521266)`, `Θ₄`, and the torsion route — outcome

Added 28 November 2026, same agent, after the coordinator's second follow-up. Sections 1–5 are unchanged; where §5
says "`Θ₄` not computed for either curve" and raises a caveat about `Q14`, this section supersedes it.

**Outcome per curve.**

| curve | outcome |
|---|---|
| `E(23, −d)` of (627,364) (the same curve at (991,263)) | **`Θ₄(d, y) = 0`: no information, rank 0 or 2.** Computed (exact, conditional as `theta4_440_279/`), with controls: `Θ₄(521266, −14991) = 0` on the lift `λ = −3`, `ξ = 789`; K2 (the 3 torsion classes pair to 0), K3 (2 further level-4 twists), K5 agree; the same value on a second level-2 lift (`λ = −11`; session run, not in the script). So `S₅ = S₄`, `S′₅ = S′₄` and the bound stays 2 |
| `E(14, d)` of (627,364) (`E(14, −d)` at (991,263)) | **not computed**, because the conic points over `Q(√521266)` were not found within the time box: the descent reaches ideals of norm about 10⁹ and 10¹², and PARI's `rnfisnorm` over `K(√α)` did not finish in 150 s, 240 s or 420 s (three attempts); a longer descent (120 rounds) was still running when the time box ended. Rank 0 or 2, as before |

No point of infinite order was found on either curve, and no rank was decided. **No Theorem LP-B.**

*Reading of the zero, labelled as an inference and not a result:* if `rank E(23, −d) = 0`, the class `d` would be an
element of `Sha` divisible by 8 at least (it survives `Θ₁` to `Θ₅`); the ordinary expectation is then rank 2 with
generators beyond the searches of §5. Nothing here proves that.

**Attempts on the conic, in order** (task item 1; each is a finder, the point is re-checked exactly by
`rank_fisher5.analyse`):

1. Repository lattice finder with forced generators (§5): killed for memory (6 GB).
2. `rank_fisher_theta4_norm.py` as the repository intends (class-group reduction, Legendre-type descent,
   `rnfisnorm`, quaternion reduction), unchanged: `ZeroDivisionError` in its `short_vectors` (the Gram determinant is 0
   at 150 digits: `Q(√521266)` has class group `Z/4`, regulator 446, a fundamental unit of 194 digits, so elements
   cannot be balanced within 150 digits). A run under `ulimit -v` failed earlier for a different reason (PARI could
   not reserve its stack); the memory guard used afterwards watches the resident size instead (limit 4 GB; the PARI
   stack is the modules' own, at most 3 GB).
3. The same with `short_vectors` at 2000 digits (`short_vectors_hp` in `lp_theta4.py`): the descent stalls at norms of
   10 and 17 digits (second curve), 18 and 9 digits (first curve), above the finder's threshold `N(J_A)·N(J_B) ≤ 10¹¹`.
4. `rnfisnorm` tried whenever the smaller norm is at most 10¹² (`RNF_MAX`): **succeeds on the second curve** (U conic:
   point of 121 digits; V conic: norms of 5 and 5 digits, point of 195 digits; the whole run 34 s). On the first
   curve `rnfisnorm` exceeds 420 s.
5. The descent with the relative weight of the two real embeddings drawn from `exp(±900)` instead of `exp(±4)`
   (`descend_wide`; the narrow range is why step 3 stalls): on the first curve it reaches 9 and 12 digits after 37
   rounds; `rnfisnorm` still exceeds 150 s and 240 s.
   
Not tried: restriction of scalars to a rational quadric (one conic over `K` gives two rational quadrics in six
variables, not one, so `qfsolve` does not apply directly); `bnfcertify` (not needed: a point found is checked exactly;
a certificate would matter only for a claim of insolubility, which is not made); another 2-isogeny (the cone field
is `Q(√lifted class)`: `Q(√521266)` for the kernel `r₃`, `Q(√157314143977)` resp. `Q(√395249137273)` for `r₂`, and for
`r₁` both surviving classes lie on the same side, where the pairing is `Θ₃`, which the repository does not
implement); the other orientation (fields `Q(√−114)`, `Q(√−14991)`), which needs a new argument for step (I4).

**Controls** (in `lp_theta4.txt`, same function `run2`): (440,279) isogeny A, `Θ₄ ≠ 0`; the rank-2 curve
`y² = x(x + 17)(x − 9)`, `Θ₄ = 0`: 2 of 2 as expected. The comparison "at every step" with (440,279): both reach the
same checks (I1)–(I4), K2, K3, K5. Still missing: a control with `S′₂ ≠ S′₁` and known rank, and a control through
the norm finder with known answer `≠ 0`.

**Independent evidence (task item 3).** A second descent on each 2-covering by PARI is not available (PARI has
no 4-descent); the exact computation (A) of §5 is that test for the full-2-torsion curve (the kernel of the
Cassels–Tate pairing is the set of 2-coverings with an everywhere locally soluble 4-covering), and `Θ₄` goes two
levels further. The level-4 curves `C₄` built for the second curve are everywhere locally soluble (points found at
every place of `S`). No point search on `C₃`, `C₄` was run: in the coordinates available (not minimised or
reduced) a search up to height `H` reaches no further than the 2-covering search of §5 (`4·log H` in naive height
for both).

**The referee caveat of §5 (task item 4): resolved, the torsion route does not degenerate**
(`lp_torsion_route.py`, exact; output `lp_torsion_route.txt`).

- `Q14` and `Q23` are among Lean's eight products up to a square: `P0·P8·conj(PL)·conj(PU) = 2i·v⁴·Q14(−iu/v)` and
  `conj(P0·P8·PL·PU) = 2i·v⁴·Q23(−iu/v)`, `2i = (1 + i)²` (checked at 12 integer points; degree 4, so an identity).
  So at a solution `d·Q14(−it)` and `d·Q23(−it)` are squares in `Q(i)`.
- At the degenerate solution `t = 1` the point that must be torsion under the hypothesis is torsion: the trace
  `P + σP` on `E(14, d)` has order 2, and the anti-trace on `E(23, −d)` has order 2. (The other halves have infinite
  order: `rank E(14, −d) ≥ 1`, `rank E(23, d) ≥ 1`, by explicit points.) So rank 0 is not excluded by the known
  solution, on either curve.
- The equations `x(σP) = x(P + T)`, `T ∈ {O, T₂}`, are not identities (degrees 2 and 3 in `x`); `s → 1/s` is a
  symmetry of `Q14`, `Q23`, but `s → −s` is not, and only the latter makes them degenerate. Their roots in `Q(i)`
  give `t ∈ {0, ∞}` (`T = O`) and `t ∈ {1, −1}` plus one non-rational value (`T = T₂`), for both curves.

**What would follow, exactly (not established).** *If `rank E(14, d)(Q) = 0` or `rank E(23, −d)(Q) = 0`, then every
solution at (627,364) has `t ∈ {0, ±1, ∞}`; `t = 0, ∞` are not solutions there (`F4 = 2S·(u² + v²)` is `2S`, not a
square, as `S` is a square), so `t = ±1`; and (991,263) follows by the partner map.* Dependencies: Lean's class
statement and the two identities above; `E(Q)_tors = Z/2` for the curve used; the three bullets above; and the rank 0,
which is the missing input. A referee would check the reduction "rank 0 of the invariant (resp. anti-invariant) part
⇒ `σP = −P + T` (resp. `P + T`)" and that `T` ranges over the rational torsion only.

## 7. Fourth round: `Θ₄` on both curves, what else could detect rank 0, and heuristics

Added 28 November 2026, same agent, after the coordinator's third follow-up. Sections 1–6 are unchanged; this section
supersedes the line of §6 on `E(14, d)`.

**Outcome per curve.**

| curve | outcome |
|---|---|
| `E(14, d)` of (627,364) (`E(14, −d)` at (991,263)) | **`Θ₄(d, y) = 0`: no information, rank 0 or 2.** `Θ₄(521266, −114) = 0`, the same on two level-2 lifts, each with K2, K3 (2 further level-4 twists), K5 |
| `E(23, −d)` of (627,364) (the same curve at (991,263)) | **`Θ₄(d, y) = 0`: no information, rank 0 or 2.** `Θ₄(521266, −14991) = 0`, the same on two level-2 lifts, each with K2, K3, K5 |

Computed (exact, conditional on Fisher's statements and the written arguments as in `theta4_440_279/`), with the
controls below; `lp_theta4.py`, 70 s, reproducible from the saved conic points. No point of infinite order was
found (a new targeted search, below). **No rank is decided. No Theorem LP-B.**

**How the conic for `E(14, d)` was solved (item 1).** The long attempt (one `rnfisnorm`, limit 75 minutes;
`lp_conic_e14.py` in its first form) was stopped after 10 minutes, because the cause of the difficulty was found
meanwhile: the repository's finder computes the two real embeddings of the integral basis to about 15 digits, and
over `Q(√521266)` the short vectors of the descent have coordinates of hundreds of digits (multiples of a unit of
194 digits), so the "short" vectors were not short and the descent handed `rnfisnorm` conics it could not finish.
With the embeddings to 2000 digits (`emb_rows_hp`) the descent reaches ideals of norm 10³ to 10⁵ and each conic is
solved in seconds; on one lift the reduced coefficient is not needed at all. `lp_conic_e14.py` (41 s) writes each
point to `lp_conic_e14_points.json` as it is found and then computes `Θ₄`; `lp_theta4.py` reads the cached points.

**What else could detect rank 0 (item 2; an argument, not machine-checked).** Let `F` be the curve with full
2-torsion, `γ₁, γ₂` the two classes that span the kernel of the Cassels–Tate pairing on `Sel²(F)` modulo the
2-torsion (as elements of `Sha(F)[2]` if the rank is 0).

- If the rank is 0 (and `Sha` finite): `Sha(F)[2]` has dimension 4, the pairing on it has rank 2 with kernel
  `⟨γ₁, γ₂⟩ = 2·Sha(F)[4]`, so `Sha(F)[4] ≅ (Z/4)² × (Z/2)²`. The next pairing is the alternating form
  `ε(γ₁, γ₂) = ⟨h₁, γ₂⟩`, `2h₁ = γ₁`, on the two-dimensional space `⟨γ₁, γ₂⟩`: **one value in `Z/2`**.
  `ε ≠ 0` ⟺ the form is non-degenerate ⟺ `Sha(F)[2^∞] = (Z/4)² × (Z/2)²`; `ε = 0` ⟺ `γ₁, γ₂ ∈ 4·Sha(F)`, so
  `Sha(F) ⊇ (Z/8)² × (Z/2)²`, of order at least 256.
- Every level-4 pairing of the isogeny class is this one value, by `⟨φa, b⟩ = ⟨a, φ̂b⟩`:
  for the kernel `r₃` (`γ₁` is the image of the class `d` of `S₁`, `y` the image of `γ₂` in `S′₁`),
  `Θ₄(d, y) = ⟨c₄, φγ₂⟩ = ⟨φ̂c₄, γ₂⟩ = ε`; for the kernel `r₂` likewise with the lifted class `157314143977`
  (resp. `395249137273`); for the kernel `r₁` both classes lie in `S₁`, and the value is `Θ₃` of that isogeny, again
  `ε`; exchanging the two sides gives `⟨h₂, γ₁⟩ = ε` by symmetry; another representative of `y` modulo the torsion
  classes changes the value by `Θ₄(d, torsion) = 0` (computed: K2). The three other curves of the class have one
  rational 2-isogeny each, the one back to `F`.
- So there is nothing further to compute at level 4. **`ε = 0` does not prove rank 2, even with `Sha` finite: it
  leaves "rank 2" or "rank 0 with `Sha(F)` containing `(Z/8)² × (Z/2)²`".** The next test is the level-8 form on
  `⟨γ₁, γ₂⟩` (`Θ₆` of the kernel-`r₃` isogeny), which nothing in the repository computes.

Values computed: `ε` through the kernel `r₃`, on the side where `d` is lifted, on two lifts and three level-4 twists
each, for all four representatives of `y`, on both curves: 0. Not computable here: the kernel `r₂` (cone fields
`Q(√157314143977)`, `Q(√395249137273)`: regulators 1.96·10⁵ and 8.7·10⁵, units of 85,000 and 379,000 digits); the
kernel `r₁` (`Θ₃`, not implemented); the exchanged sides (step (I4) needs a new argument, and one of its two cone
fields is again one of the large ones). On one test curve below the two available isogenies give the same value,
as the argument predicts (1 curve).

**Controls in the shape of the targets** (`dim Sel²(F) = 6`, pairing of rank 2; `lp_theta4_control.py`,
`lp_control_analytic.py`, `lp_theta4_shape_batch.py`), all through the same function `run2`:

- 7 curves of rank 2 (one by two explicit points, six by analytic rank 2, PARI, floating point; rank 0 would need
  `L(E,1)` between 45 and 180 on those six): `Θ₄ = 0` on 7 of 7, as it must be.
- Larger curves of the same shape and unknown rank (`e₁, e₂` up to 6·10⁶, conductors 10¹⁷ to 10¹⁹): 8 values on 7
  curves, **4 non-zero (4 curves), 4 zero (3 curves)**; e.g. `y² = x(x + 223642)(x − 339979)`, `Θ₄(127, 74) ≠ 0`.
  So the method is not blind in this shape. On the one curve with two usable isogenies the two values agree
  (both 0). The non-zero values are not checked independently (they would mean rank 0 for those curves).
- (440,279) isogeny A with its conic points from the norm-equation finder: not computed (no level-4 twist found on
  the lifts tried); with the lattice finder it is non-zero as before. So there is still no control with a known
  non-zero value through the norm finder; the repository's own (945,248) is one, with the unmodified finder.

**Point search (new).** `lp_kernel_cover_search.py`: the twelve 2-coverings of `F` that lie in the kernel of the
pairing and are not torsion classes (the only ones that can carry points if the rank is 2; PARI's `ell2cover` gives
a basis of `Sel²` only), built from the conics of the complete 2-descent, minimised and reduced by PARI, searched to
height 3·10⁵ (default) and 10⁶ (`lp_kernel_cover_search_1e6.txt`): no point on any of the 24, on either curve.

**Heuristics (item 3; labelled as such; `lp_bsd_heuristic.py`).** `Ω·c/T²` for `F` is 5.3·10⁻⁴ (class of
`E(14, d)`) and 5.7·10⁻⁵ (class of `E(23, −d)`).

- *If the rank is 0:* BSD needs `L(E, 1) = Ω c |Sha(F)|/T² ≥ 0.14`, resp. `≥ 0.015` (with `|Sha(F)| ≥ 256`).
  Unremarkable values: rank 0 with a large `Sha` is not strained.
- *If the rank is 2:* `Reg(F)·|Sha(F)| = (L″(E,1)/2)·T²/(Ω c) ≈ 1.9·10³·(L″/2)`, resp. `1.8·10⁴·(L″/2)`. On the six
  small curves of the same shape `L″(E,1)/2` is between 110 and 320 at `log N ≈ 28`; here `log N ≈ 66`. With
  `L″/2` between 10² and 10³ and `|Sha(F)| = 4` (the least the descent allows for rank 2), two generators of
  comparable height would have height about 200 to 700, resp. 700 to 2000 (PARI's normalisation: numerators of `x`
  with hundreds of digits). The searches here reach naive height about 55. **So if the rank is 2, no point search of
  this kind can find the generators**, and a 4- or 8-descent with minimised models would not either; unless the
  two generators are very unequal.
- *Which is likelier:* under rank 0, `ε = 0` means the `(Z/2^k)²` part of `Sha(F)` has `k ≥ 3`; the usual
  heuristics for `Sha` make that a minority case (of the order of one in four; a guess, not computed here), and it
  would have to happen on both curves. The test curves of unknown rank do not sharpen this: non-zero values at
  "needed `L(E,1)`" 3.0, 4.1, 4.8, 15.2 and zeros at 6.2, 6.7, 10.4. **So the evidence leans to rank 2 on both
  curves, weakly; it is not proved, no point was found, and by the estimate above none is to be expected.** If so, the shorter route through `E(14, d)` or `E(23, −d)` does not exist; Theorem A remains the only argument through the
  four-form covers with class d; X9 (`plain_descent_routes/LEANABLE_ROUTES.md`, review z46) proposes a rank-0 route at
  (991,263) through quartics with γ4 and the case class 263. (Review z48.)
