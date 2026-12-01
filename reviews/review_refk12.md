> Integrator's note (k12, run 18): the report of REFK12, the separate hostile review of build agent K12's general checker `LeanRank.QuadCert` (full 2-descent over ℚ × ℚ(√D), `finrank_eq_zero_of_cert`) and of K12's triage of the 78 rank-0 computation-only closures and K7's 118 Sha-blocked rows, copied unedited from the conductor's reports folder (`reports/refk12.md`, as of 01:32 UTC 1 December 2026, sha256 49956fe4…a05c) by K12 itself, the builder it reviews, at the conductor's request (no separate integrator has read it). Verdicts: A (`finrank_eq_zero_of_cert`, the controls, the demonstrations) holds; B (none of the 136 rows reachable by a 2-descent) holds with gaps in wording only; no count changes. Applied on `run18_k12` after a2d6f06: finding 1 (the PARI-path values of `k12/selpari.py` are a lower bound for `dim Sel²` only if PARI's generators are independent modulo squares, which it does not check; REFK12's own exact bounds give `dim Sel² > dim E(ℚ)[2]` on all 772 curves) and findings 2–5 in K12's report (`reports/k12.md`, outside the repository); nit 6 (`gen_quad_cert.py` prints plain integers and the options given; `QuadCert809`, `QuadCert861` regenerated, docstring lines only); nit 7 (`hab_of` no longer takes the unused `hP`); nit 8 (`QuadCertChecks` C4 says "definitionally equal statements"); nit 9: `QuadCertChecks` and `QuadCertForge` (17 errors at their own lines) added to the rank job of `ci_new.yml` (not of `ci.yml` or `lean-ci.yml`); REFK12's `RefK12Forge.lean` is not in the repository. REFK12's scripts (`refk12/`) are outside the repository. Line numbers in it are of a2d6f06; paths under `/home/claude/conductor/`, `lean_ci/` and `reports/` are outside the repository. Written by an AI model (k12), not read by a person.

# REFK12: hostile review of K12 (run 18)

Written by an AI model (refk12), not read by a person.

Started Tue Dec  1 00:25 UTC 2026. Scratch worktree `/home/claude/conductor/refk12_wt` (detached at a2d6f06), my scripts
`/home/claude/conductor/refk12/`. Nothing committed or pushed. Hard stop 18:00 UTC 1 Dec 2026.
Tools here: Python 3.13 + cypari2 (PARI 2.17.4). `sage` exists in PATH but is broken (`sage-eval: not found`); no
mwrank, no Magma, no Lean toolchain locally.

## Log
- 00:25 read BRIEF_COMMON17, BRIEF_LEAN17, reports/k12.md; worktree created.
- 00:30 read QuadCert.lean (all), QuadDescent.lean (statements; h90, reduce, prime_of_k, descentQ in full), the ten
  instance files, the forge and check files, gen_quad_cert.py, k12/{sel2,selpari,triage,summarize_triage}.py.
- 00:33 CI evidence checked on the device (read only): `lean_ci/out/k12-13/final.txt` says run 46543691211, mode full,
  `rank` job success, 1631 `#print axioms` lines answered, 0 non-standard; `logs-rank/build.txt` shows every
  QuadCert*/QuadDescent module built with `[propext, Classical.choice, Quot.sound]`; the forge log shows the
  17 errors. The tarball `lean_ci/in/k12-13/k12_13.tgz`: sha256 of all 15 K12 files equals a2d6f06's (I hashed
  both). `changes.txt`: 18 files new/changed against main e3c8fb6, all K12's (plus a stray `.pyc`), 0 deleted.
- 00:35 Stoll's library at the pinned rev 2164fb5 (`/home/claude/ext/EllipticCurves`): `fg_point_of_numberField`
  (MordellWeil.lean:116), `card_range_μ` (SelmerGroup.lean:967), `card_ker_nsmul_two` (SelmerGroup.lean:184) are
  theorems; the only `sorry` in that tree is in `comparator/Challenge.lean` (a statement file, not imported).
- 00:40 own programs: `refk12/isog_sel.py` (exact lower bound for dim Sel^2 through the 2-isogeny, no PARI in the
  bound; sanity: L <= PARI's C on 298 random small curves, equal on 188) and `refk12/full2.py` (complete 2-descent
  over Q x Q for full 2-torsion; equals PARI's C on 199/199 random curves, all local images complete).
  `refk12/triage_check.py` runs both on K12's curves (sample of 45 + the 2 lower-bound curves: done,
  `refk12/triage_sample.tsv`; all 772: running, `refk12/triage_all.tsv`).
- 00:42 prior-art searches (web) done; Stoll's README and RankExample.lean read.
- 00:44 Lean forge `refk12/lean/RefK12Forge.lean` (5 forged claims on the rank-1 curves y^2 = x^3 - 2x and
  y^2 = x^3 - 6x, 12 controls) sent to lean-ci as `refk12-1` (only `rank`, target LeanRank.QuadCert, run file).
- 00:48 **lean-ci refk12-1, run 46547707183: success** (rank job, target LeanRank.QuadCert built in 20 s; tree =
  a2d6f06 + my forge file; helper's changes.txt lists exactly K12's 15 files, my file and `.lean-ci`).
  `scripts/RefK12Forge.lean`: errors at lines 131 133 135 137 140 143 = F1, F2, F3, F4 and F5 (140: "`decide`
  proved that the proposition `certA.check = true` is false"; 143 is a by-product in my own F5 script, a `simpa`
  type mismatch after the failed `decide`); none at the 12 controls (lines 146-161): the forged certificates
  evaluate to `false`, F1 fails at stage 2 only, F2 at the survivor count only, F3 at stage 1; the class
  (-1, 1) of the real point (-1, 1) of y^2 = x^3 - 2x passes every stage-1 and stage-2 test of the certificate.
- 00:58 recheck of all 772 curves done (`refk12/triage_all.tsv`): my exact lower bound L > dim E(Q)[2] on 771;
  on 1 curve (a = -709289630404, b = 20882706457600000000, t2 = 1, PARI C = 3 = K12's value) the 2-isogeny bound
  gives only L = 1 (the excess lies in the lift of Sel^phihat(E')); being handled separately.
  L equals PARI's C on 612, below it on 160, above it on none. PARI's C (recomputed here) equals K12's value on 771
  and exceeds it on 1 (the selsmall curve of (924,535): C = 3, K12's lower bound 2). The 277 full-2-torsion curves:
  my complete descent over Q x Q is exact (all local images complete) and > 2 on all.
- 01:05 the one curve left (a = -709289630404, b = 20882706457600000000 = (2^8 5^4 13^4)^2, D = 17*23*911):
  `refk12/lift_witness.py` (my code: exact v-adic witnesses at infinity and every prime of 2bDfdck, candidates
  pruned by K12's Lean-proved tests) finds everywhere-local witnesses for (d, k) = (1, 2) [trivial], (1, -2),
  (1, 1822), (1, -1822), (13, 13): the classes 1, -1, 911, -911 (d = 1) are distinct modulo K*^2 and (13, 13) has
  d = 13 != 1, so dim Sel^2(E) >= 3 = PARI's C = K12's value > 1. Output `refk12/lift_witness_709.txt`.
  **So all 772 curves: dim Sel^2 > dim E(Q)[2], confirmed by my own exact lower bounds (no K12 code; PARI only to
  propose torsion points, each checked on the curve).**
- 01:20 scope screen (`refk12/partner_check.py`, PARI, untrusted): K7/K12 looked at 16 curves per row (12 of the
  pair, 4 of the partner); the partner's forms are the pair's forms (`G1.partner_forms`), so the partner's other 8
  curves could also close a row. On all 136 rows x 8 = 1088 such curves: 651 have a point of infinite order (PARI
  r1 >= 1); the other 437 have r1 = 0 and C > T on every curve of their isogeny class (ellisomat). None is
  reachable by a 2-descent. `refk12/partner_check.jsonl`.
- 01:24 census spot-check (`refk12/census_spot.py`, output `refk12/census_spot.txt`): 20 random rows of the 60
  rank-0 computation-only rows closed by `ellrank` (global.py's own `analyse` re-run on the pair: the closing
  curves are `w*f0*f8` and/or `w*K` in every one) and 6 of the 18 L-value rows (curve named in the census table):
  the isogeny class of every closing curve is one of K12's classes for that row (26/26).
- 01:30 (log times above corrected from `date -u`; they were first written from estimates.)
- 01:30 Python hostile tests on positive-rank curves: `refk12/forge_posrank.py` (output `forge_posrank.txt`) and
  `refk12/forge_alltests.py` (output `forge_alltests.txt`); results in section 1 below.
- 01:35 `refk12/closure_check.py` (exact, no PARI): the 109 classes are closed under rational 2-isogenies
  (772 curves, 1326 = 495 + 3*277 two-isogenies, 0 failures). Odd-degree isogenies need no check (they induce
  isomorphisms of E[2] and Sel^2), so PARI's `ellisomat` is not trusted for anything that matters to claim B.

## 1. Statement audit (claim A)

**Restated.** Let `c : QCert` with integers `a = c.a`, `b = c.b`. Hypotheses: (H1) the kernel evaluates
`c.check` to `true`; (H2) every number in the list `c.primes` is prime. Conclusion:
`Module.finrank ℤ (Wc (a : ℚ) (b : ℚ)).Point = 0`, where `Wc a b = ⟨0, a, 0, b, 0⟩` (E1RankGlue.lean:36) is
`y² = x³ + a x² + b x` over ℚ and `.Point` is Mathlib's group of affine points with the point at infinity. With
Stoll's `fg_point_of_numberField` (Mordell–Weil, proved, at the pinned rev 2164fb5) this is the Mordell–Weil
rank; `finite_of_cert` (same hypotheses) gives `E(ℚ)` finite, so the `finrank`-is-0-for-infinite-rank convention
plays no role. (H1) contains, as checked Bools: `b ≠ 0`; `a² − 4b = f²·D`, `f ≠ 0`, `D ≠ 0, 1`; `|D|` = product of
`facD`, each listed prime dividing `D` once; `|b|`, `|f|`, `|d·c|` = products of listed primes; stage 1, the `η`
table, the 2-adic mask, stage 2, `#surv ≤ 1`, trivial classes, prime-power tables. Under (H2) these give: `E`
non-singular (disc = 16·b²·f²·D ≠ 0), `D` square-free ≠ 1 hence not a square (`nonsq_of`), `x² + ax + b`
irreducible, `#E(ℚ)[2] = 2`.

**Right object?** Yes: the same `Module.finrank ℤ (Wc …).Point` as K8's `Descent861.finrank_E861` (line 615) and
`Descent809.finrank_E809` (line 550); `QuadCertChecks` C4 checks the two pairs are definitionally equal (`rfl` on
the proofs) and the texts agree up to the namespace prefix of `Wc`.

**Vacuity.** `b = 0`, `a² − 4b = 0`: refused by `checkBasic` (`b ≠ 0`, `f ≠ 0`, `D ≠ 0`). `D` a square: `D = 1`
refused; any other square has a prime `p` with `p² | D`, refused by `(D/p) % p ≠ 0` (D = 4: `facD = [2,2]`, 4/2 = 2
≡ 0). Empty `D1`/`S1`: allowed, but then every class must be excluded by tests whose soundness is proved, so the
conclusion is then true, not vacuous (and `d = 1` can never be excluded by a local test: the class of the identity).
Omitted bad primes: impossible — `facb`, `facD`, `facf`, `η`'s `fac` must multiply to `|b|`, `|D|`, `|f|`, `|dc|`
and lie in `S1`/`S2` ⊆ `primes`; the primes of `a` alone are not bad (disc = 16b²f²D). A composite in `primes`
makes (H2) unprovable. **(H2) is discharged in all ten uses** (`cert_primes` by `norm_num`, lines 45–51 of each
instance file); the ten `finrank_*`/`finite_*` theorems have no hypotheses.

**Forgeries on curves of positive rank (must be impossible).**
- Lean, built on GitHub (lean-ci `refk12-1`, run 46547707183, success; file `refk12/lean/RefK12Forge.lean`, sent as
  `lean_rank/scripts/RefK12Forge.lean`): `y² = x³ − 2x` (rank 1, point (−1, 1)) and `y² = x³ − 6x` (rank 1,
  (−2, 2)). K12's generator leaves 3 non-trivial classes on each. F1 (keep only the class of (0,0)), F2 (the honest
  3-survivor certificate), F3 (drop the stage-1 class −1 of x(P)), F4 (second curve, one survivor), F5 (F1 fed to
  `finrank_eq_zero_of_cert`): **all five fail** — errors at lines 131, 133, 135, 137, 140 (and 143, a by-product of
  my own F5 script after the failed `decide`). Controls, no error: the checker evaluates F1, F3, F4 to `false`; F1
  fails at stage 2 only, F2 at `#surv ≤ 1` only, F3 at stage 1; the class (d, k) = (−1, 1) of the real point
  (−1, 1) passes every stage-1 and stage-2 test.
- Python, K12's twins (`refk12/forge_posrank.py`, `forge_posrank.txt`): 120 curves of positive rank with
  `a² − 4b` not a square (|a| ≤ 12, |b| ≤ 40, PARI point found): the generator leaves ≥ 2 non-trivial survivors on
  all 120; 1480 real points (combinations of generators and (0,0)): each class (d, k), computed from x(P) as the
  Lean proof does, is listed and excluded by no test; 450 cut certificates and 88 "survivor declared trivial"
  certificates all rejected by `check_cert`. `refk12/forge_alltests.py` (`forge_alltests.txt`): all candidate tests
  (before the generator prunes them) on 158 curves (40 positive-rank curves and their rescalings by u = 3, 5, 15 so
  that p | a, p | f occur): 872 real points, 0 excluded, every one of the 12 test kinds evaluated (eulC, eulZ, tab,
  neg, nRam, eq, eq0, cl, t4, re, tM, tP; nInert never applicable); 10 kinds excluded random classes (live).

## 2. Soundness sketch (claim A)

Structure (all kernel-checked; CI evidence below): Stoll's `μ : E(ℚ) → Aˣ/(Aˣ)²`, `A = ℚ[X]/(X·g)`,
`g = X² + aX + b`, with `#range μ = 2^rank · #E(ℚ)[2]` (`card_range_μ`). K12's `Ψ = (ev_{X↦0}, ev_{X↦θ}) :
Aˣ/□ → ℚˣ/□ × Kˣ/□`, `K = ℚ[X]/(g)`, injective by interpolation (`Ψ_injective`, needs only `b ≠ 0`). For
`P = (x, y)`, `x ≠ 0`: stage 1 (K8's `descent_isog'`) gives `x = n/e²`, `n = d·u²`, `d ∈ D1`,
`N(α) = d(2N)²` with `α = (2n + ae²) − fe²√D ∈ ℤ[√D]`; stage 2 (`descentQ`): `z = α·η̄_d` has square norm, Hilbert
90 by hand (`h90`: `β = (re z + m) + im z·√D`, `β² = 2(re z + m)·z`), square factors removed (`reduce`, using
`D` square-free to get `q | β`), prime support in `2Ddcf` (`prime_of_k`), normalisation by `q₀` (twist `k ↦ kD/q₀²`)
or by sign (`D = −1`); every `(d, k)` not listed is excluded by a test with a soundness theorem whose hypotheses are
exactly the Bool side conditions in `T1.excl`/`T2.excl`; `mem_Tset`: `Ψ(μ(P)) = (d, 2kd·ι(η_d))` is in `Tset =
{1, Ψ(μ(T)), img surv}`; counting `2^r·2 ≤ #Tset ≤ 2 + #surv ≤ 3`. The torsion point is inserted as
`Ψ(μX 0)` rather than computed — correct, since `T`'s class need not be known.

The mathematics needs, at each step, nothing that the Lean statement omits: the final theorem is reached by a
closed kernel-checked chain from (H1), (H2), so no intermediate statement can be "too weak" without the build
failing. What I checked instead is that the build is the code under review: the helper's tarball for k12-13
(`lean_ci/in/k12-13/k12_13.tgz`) has the same sha256 as a2d6f06 for all 15 K12 files; `changes.txt` lists only
those (plus a stray `.pyc`) against main e3c8fb6; `logs-rank/build.txt` shows every `QuadCert*`/`QuadDescent`
module built and every `#print axioms` answered `[propext, Classical.choice, Quot.sound]`; CI totals 1631/1631,
0 non-standard. Trusted base: Lean kernel (with its GMP-accelerated `Nat` operations, used by `decide +kernel`),
Mathlib v4.36.0, Stoll's library at 2164fb5 (`sorry`-free per its README; the only `sorry` in the tree is
`comparator/Challenge.lean`, a statement file not imported), the CI runner. Limits (completeness, not
soundness): `#surv ≤ 1` means the checker can only succeed when its tests cut Sel² down to `{1, T}`; `D = 1` is not
covered; 2-adic depth (K12's 1 of 32 sample curves); `T1`/`T2` test families are a subset of the local conditions.

## 3. Triage recheck (claim B)

Restated: for each of the 136 rows (78 rank-0 computation-only ∪ K7's 118), on every curve of every closing
isogeny class (109 classes, 772 curves), `dim Sel²(E/ℚ) > dim E(ℚ)[2]`; hence no full 2-descent (and no
2-isogeny descent, whose bound is never better) on any curve of those classes proves rank 0.

- **Independent exact lower bounds, all 772 curves** (`refk12/triage_check.py` → `triage_all.tsv`; no code shared
  with K12; PARI only proposes torsion points, each checked on the curve exactly):
  - 495 curves with `E(ℚ)[2] = ℤ/2`: `dim Sel² ≥ dim Sel^φ(E) − 1 + dim α(E(ℚ)_tors)`, with `Sel^φ(E)` bounded
    below by sampled local images (`isog_sel.py`). This gives `> 1` on 494; on the last one
    (a = −709289630404, b = 20882706457600000000) everywhere-local witnesses (`lift_witness.py`, exact v-adic tests
    at ∞ and all primes of 2bDfdck) for (d, k) = (1, −2), (1, ±1822), (13, 13) give `dim Sel² ≥ 3`.
  - 277 curves with full 2-torsion: complete descent over ℚ × ℚ (`full2.py`), every local image complete, so the
    value is exact: `> 2` on all 277.
  - Per row, minimum excess (my bounds) 1 on 56 rows, 2 on 78, 3 on 2; never 0.
  - Sanity of my programs: isogeny bound ≤ PARI's C on 298/298 random curves; `full2` = PARI's C on 199/199.
- **PARI `ellrank` recomputed** (C = T + r2 + s, unconditional per PARI's documentation): equals K12's value on
  771/772; on the selsmall curve of (924,535) C = 3 > K12's lower bound 2. My bound equals C on 612 curves.
- **Requested sample**: 45 random curves + the 2 lower-bound curves (`refk12/triage_sample.tsv`) are included in
  the above (all `> dim E[2]`; the two lower-bound curves: mine 5 and 2, PARI 5 and 3, K12 5 and 2).
- **Classes complete**: closed under rational 2-isogenies, checked exactly (`closure_check.py`, 1326 isogenies,
  0 failures); odd-degree isogenies preserve Sel² and E[2], so nothing rests on PARI's `ellisomat`.
- **Closing classes included** (`census_spot.py`, `census_spot.txt`): 20 random rows of the 60 rank-0 rows
  (global.py's own `analyse` re-run; closing curves `w*f0*f8` and/or `w*K`) and 6 of the 18 `L`-value rows: 26/26
  closing classes are among K12's classes for the row.
- **Scope screen** (`partner_check.py`, PARI, untrusted): the partner pair's other 8 curves (K7/K12 used only 4 of
  the partner's 12): 1088 curves, 651 with a point of infinite order, 437 with C > T on every curve of the class;
  none reachable.
- **Defect in K12's text**: `sel2.selmer` returns the dimension of the kernel in the coefficient space of the
  given generators. That is a lower bound for `dim Sel²` only if the generators are independent modulo `K*²`;
  `selsmall.py` checks this (characters at 120 primes), `selpari.py` does not. So "exact lower bound" for the 770
  PARI-path curves is overstated (true if PARI's S-unit basis is right; corroborated by PARI's `ellrank` on 771,
  and now by my exact bounds).

## 4. Prior art (brief)

Searched: web (formal 2-descent / Selmer / rank-0 certificates in Lean, Isabelle, Coq), Stoll's README and
`RankExample.lean`. Found: Stoll's `EllipticCurves` (Lean 4) has the 2-Selmer group, local images, Mordell–Weil,
and one show-piece rank bound (`y² = x³ − x + 1`, rank ≤ 1 via class number 1 and unit rank of the cubic field —
class-group/unit input, not a certificate checker); Baanen–Best–Coppola–Dahmen, *Formalized class group
computations and integral points on Mordell elliptic curves* (CPP 2023, Lean 3): certificate-checked class groups
for Mordell equations (integral points, not ranks); group-law formalisations (Mathlib: Angdinata–Xu; Coq:
Bartzia–Strub, Théry; Isabelle: Hales–Raya). In this repository: K7's full-2-torsion rows certificates, K8's
`GaussDescent`/`Sqrt2Descent` (D = −1, 2), `RankZeroIsog`. **Not found in the sources searched:** a
proof-assistant checker for full 2-descent over ℚ × ℚ(√D) for every square-free D, certificate-driven, needing no
class group or units. The mathematics is classical (the K-component of a class with norm d·□ is η_d·ℚˣ·K*² by
Hilbert 90; local conditions; this is the second descent on the 2-isogeny coverings) and K12 rightly claims no
novelty for it.

## Findings (ranked)

**Fatal:** none.

**Must fix (text only; no theorem or count changes):**
1. *K12 report, Triage counts, "Method and trust" and the Final's tier line*: the PARI-path value is called an
   "exact lower bound" and PARI is said to be "used only in the direction that keeps the bounds exact". Not so:
   `sel2.selmer` counts the kernel in the coefficient space of PARI's generators, which over-counts if they are
   dependent modulo squares; `selpari.py` does not check independence. Replacement text: "global group from PARI's
   `S`-units (untrusted). The kernel is counted in the coefficient space of these generators, so the value is a
   lower bound for `dim Sel²` only if they are independent modulo squares, which `selpari.py` does not check
   (`selsmall.py` does); it equals PARI's `ellrank` (`C = T + r2 + s`) on 771 of the 772 curves. Exact lower bounds
   with no PARI in the bound, from separate code (REFK12: `refk12/isog_sel.py`, `full2.py`, `lift_witness.py`,
   `triage_all.tsv`), give `dim Sel² > dim E(ℚ)[2]` on all 772 curves."

**Should fix:**
2. *Scope of "no 2-descent"*: K12 checks the classes of K7's 16 curves per row (12 of the pair, 4 of the partner).
   Replacement for "NONE can be closed by any 2-descent": "none can be closed by a 2-descent (full, or along
   2-isogenies) on any curve of the isogeny classes of the 12 curves of the pair or the 4 full-2-torsion curves of
   the partner; a PARI screen (REFK12) of the partner's other 8 curves finds none either. Other quotient curves,
   3-descents and Cassels–Tate/second descents are not covered."
3. *"0 of the 192 computation-only closures move to Lean"*: the triage covers the 78 rank-0 ones. Replacement:
   "0 of the 78 rank-0 computation-only closures move to Lean (the other 114 computation-only closures are
   Demjanenko–Manin or four-point closures and were not triaged); the split stays 233 / 192."
4. *"(exact on 770, exact lower bound on 2)"* in the conductor's summary of claim B: replace by "an exact lower bound
   on all 772 (REFK12's code); K12's own values equal PARI's `ellrank` on 771 and are a lower bound on 1".
5. *Class lists from PARI*: add "the classes are closed under rational 2-isogenies (checked exactly); odd-degree
   isogenies preserve `Sel²` and `E[2]`, so `ellisomat` is not relied on for the conclusion".

**Nits:**
6. `QuadCert861.lean` module docstring prints `mpz(17755657)`, `mpz(1648310906281)` (generator prints a list repr
   with gmpy integers); fix: `[int(d) for d in C["D1"]]` in the header f-string of `gen_quad_cert.py`.
7. Unused section variable `hP` in `QuadCert.hab_of` (the one warning in the build); K12 lists it.
8. `QuadCertChecks` C4 says "same statements": it checks definitional equality (`rfl` on the proofs); the texts
   differ by the `MagicSquareOfSquares.E1Rank.` prefix in K8's 809 file. Say "definitionally equal statements".
9. Forge/check files not yet in `ci.yml` (K12 says so); REFK12's `RefK12Forge.lean` could join them with expected
   error lines `131 133 135 137 140 143` (143 is a by-product of F5; tidying F5 to `exact h` would remove it).

## Verdicts

- **A (`finrank_eq_zero_of_cert`, the controls, the demonstrations): holds.** Statement is the Mordell–Weil rank of
  the stated curve with only (H1), (H2); (H2) discharged in every use; build = a2d6f06 (hashes), standard axioms;
  forged certificates for two rank-1 curves fail in the kernel, and real points' classes pass every test.
- **B (136 rows, none reachable by 2-descent): holds with gaps.** `dim Sel² > dim E(ℚ)[2]` on all 772 curves is now
  confirmed by independent exact lower bounds; the gaps are wording (findings 1–5): the "exact lower bound" label
  for K12's PARI path and the scope of "any 2-descent".

## Final

Bottom line: A holds; B holds with gaps (text only). No fatal finding. What I did: read all of K12's Lean and
scripts; verified the CI build is the reviewed tree; built a positive-rank forge on GitHub (5/5 forged claims fail,
12 controls pass); ran K12's twins hostilely on 120 positive-rank curves and 158 more (40 of them rescaled by u = 1, 3, 5, 15) (0 real points excluded, all forgeries
rejected); recomputed `dim Sel²` on all 772 curves with my own exact code (all `> dim E[2]`), checked the classes'
2-isogeny closure exactly, spot-checked 26 census rows' closing classes (26/26), screened the partner's other 8
curves (none reachable). Not done: no person read anything; my programs were reviewed by no one; the partner screen
rests on PARI; I did not re-verify K12's coverage claim (31 of 32) or the eight demonstration curves' class numbers;
`#E(ℚ)_tors` points came from PARI (checked on the curve, which suffices for a lower bound).
Files: `/home/claude/conductor/refk12/` (isog_sel.py, full2.py, lift_witness.py, triage_check.py, closure_check.py,
census_spot.py, partner_check.py, forge_posrank.py, forge_alltests.py, gen_forge_lean.py, lean/RefK12Forge.lean, and
their outputs); scratch worktree `/home/claude/conductor/refk12_wt` (detached a2d6f06, with my uncommitted forge
file and `.lean-ci/`). Nothing committed or pushed except the helper's `lean-ci/refk12-1` branch (deleted by it).
