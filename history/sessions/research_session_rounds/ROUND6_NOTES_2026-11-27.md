> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> each folder's `NOTES.md` (each opens with the review's verdict) and the reviews first: z18 (`../../census/theta4_440_279/`), z19
> (`../../local_laws_and_pairings/five_form_pairing/`, `../../local_laws_and_pairings/family_theorem/`), z20 (`../../local_laws_and_pairings/note4/`, `../../local_laws_and_pairings/explore_rev/`, `../../local_laws_and_pairings/fisher2017_check/`), in `reviews/`.
> Committed unchanged apart from this note.** Where this summary and a review differ, the review holds; in particular:
> the root assignment of the class map has a written proof (z19); (15409,11440) is "the only such ratio among the 3,272 tested",
> and the good prime 17 removes its two four-form tuples; Theorem F excludes no new ratio `m ≤ 15000` and none of the
> nine open ones; the `Θ₄` computations of `../../census/theta4_440_279/` and `../../census/theta4_719_161/` are one implementation run in two
> orientations (tier C, beside the `L`-value route); with full 2-torsion on the Jacobian of `C3` all three partitions
> of the cones are Galois-stable (item 4 of §1 says "all four cones are rational"); the orientation with `C4` under
> `E1` was done by r12e, with a gap closed by z18. No census count changes.

# Round 6 (27 November 2026, evening): corrections, the five-form pairing, law (b), Fisher check, (440,279)

Written by an AI model, not read by a person. Tier D; no counts change; nothing was sent or published.
Each folder below is meant to sit under `experiments/research-pairing/` of the repository (main at c8b677a) and has
its own NOTES.md with run commands and run times. The folders were written by sub-agents (other instances of the
same AI model) under the coordinator's instructions. "Re-run" below means the coordinator ran the script again from
the repository root with `python3 -I` and saw `# matches`. Nothing else in the folders was checked by the coordinator.

| folder | what | re-run by the coordinator |
|---|---|---|
| `../../local_laws_and_pairings/note4/` | PAIRING_FORMULA revision 4 (self-contained write-up of the E_08/E_LU formula), CHANGES.md, `h2_check.py` running from the repository, prior-art comparison | `h2_check.py` (3 s) |
| `../../local_laws_and_pairings/explore_rev/` | corrected EXPLORATION_3, 4, 5 with CHANGES.md (z14, z15, z16), corrected `rank0.py` | `rank0.py` |
| `../../local_laws_and_pairings/fisher2017_check/` | Fisher 2017 (arXiv:1509.03234 v1) against every statement the repository cites: 23 items | no scripts |
| `../../local_laws_and_pairings/five_form_pairing/` | priority B: the four pair curves with the centre, class map, tests | `check_curves.py`, `analyse.py`; second sample added by the coordinator |
| `../../local_laws_and_pairings/family_theorem/` | priority C: law (b) in all cases, Theorem A (shape laws), Theorem F (conditional family) | `lawb_check.py` (6 s) |
| `../../census/theta4_440_279/` | priority A: see section 1 | see section 1 |

## 1. Priority A: (440,279) and (719,161)

Curve `E1: y² = x(x + 161²)(x − 719²)`.

Computed by the coordinator (`../../census/theta4_440_279/bsd_class.py`, PARI through cypari2; floating-point L-values, so the Sha
orders are analytic and only a guide): conductor `1929934048 = 2⁵·7·23·521·719`; the 2-power isogeny class has 4 curves.

| curve | torsion | Tamagawa product | analytic order of Sha | PARI `ellrank` |
|---|---|---|---|---|
| E1 (full 2-torsion) | Z/2 × Z/2 | 128 | 16 | [0, 2] |
| E2 | Z/4 | 128 | 16 | [0, 2] |
| E3 | Z/4 | 256 | 16 | [0, 2] |
| E4 | Z/2 | 16 | 64 | [0, 2] |

Consequences (hand argument, conditional on these Sha groups; it predicts where a descent can succeed and proves nothing):

1. No 2-descent with the Cassels–Tate pairing on any curve of the class can decide the rank: on each curve every
   element of order 2 of Sha should be twice another element (on E1, E2, E3 the 2-part should be `(Z/4)²`).
2. For a 2-isogeny `φ: E → E′` between two curves with Sha[2^∞] = `(Z/4)²`: `φ̂` is adjoint to `φ` for the
   Cassels–Tate pairings, so `|ker φ| = |coker φ̂|` on Sha, and equal orders give `|ker φ| = |ker φ̂|`. Order 1 would
   make the φ-descent prove rank 0 (it gives the bound 2). Order 4 would give `φ̂φ = 0`, not 2. So both kernels have order 2.
3. In Fisher's filtration `S_1 ⊇ S_2 ⊇ …`, the class `x` of `Sha(E)[φ]` is in `S_m` exactly when `x` is in the image
   of the alternating composite of length `m − 1`. Write `x = 2z`. Levels 2 and 3 hold. Level 4 holds because
   `2·im φ̂ = 2·⟨x⟩^⊥ = ⟨x⟩`. Level 5 would need `x ∈ 4·Sha = 0`. So `Θ₂ = Θ₃ = 0` and **`Θ₄` should have rank 1**,
   which gives `rank ≤ dim S_5 + dim S′_5 − 2 = 0`. Use E1 ↔ E2 or E1 ↔ E3. For E1 ↔ E4 the same count gives
   `|ker φ| = 4`, `|ker φ̂| = 1`, and the first non-zero pairing is `Θ₅`, one level deeper.
4. So the shortest exact 2-power route is `Θ₄` on E1 ↔ E2 (or E3): the pairing of a 4-covering with a first-descent
   class. The repository already computes `Θ₄` for five curves with one rational 2-torsion point
   (`scripts/census/g1_full/rank_fisher_theta4*.py`). The Fisher check flags one point for this curve: Lemma 7.1 needs the
   two cones attached to the kernel of the isogeny; with full 2-torsion all four cones are rational, so the choice matters.

**Result of the sub-agent (`../../census/theta4_440_279/`; re-run by the coordinator: `theta4_E1.py`, 17 s, output identical, `# matches`).**
`Θ₄` was computed in exact arithmetic with the repository's own modules, for both 2-isogenies from E1 to the curves
with torsion Z/4:

| kernel of `φ` | `S_1 = S^φ(E1)` | `S′_1 = S^φ̂(E′)` | `Θ₂` | `Θ₄` |
|---|---|---|---|---|
| `(0, 0)` | `{1, 2, 521, 1042}` | `{±1, ±719}` | 0 on all 4 level-2 lifts | `Θ₄(521, 719) = 1/2` |
| `(−161², 0)` | `{±1, ±719}` | `{1, 2, 521, 1042}` | 0 on all 4 level-2 lifts | `Θ₄(719, 521) = 1/2` |

Each line gives `rank E1(ℚ) ≤ 1 + 1 − 2 = 0`, as the hand analysis predicted (`Θ₃` vanishes because it is alternating
on a group of order 4 with the torsion class in its kernel). **Status: computed, with controls; not "proved".**
It rests on written arguments that no person and no reviewer has read:
- three changes to how the repository's code is driven (no module edited): two assertions refusing "`a² − 4b` a
  square" are bypassed; both cone pairs lie over one field (`ℚ(√521)`, resp. `ℚ(√719)`), which `rank_fisher5` step (4)
  refuses; the primes where the pushout form degenerates are added to the twist places;
- a new written argument for which pair of cones belongs to the kernel of the isogeny (the Lemma 7.1 point);
- the 4-covering is taken as a torsor under the Z/4 curve, so that step (I4) of the repository stays valid;
- Fisher's statements as in `../../local_laws_and_pairings/fisher2017_check/` (arXiv v1, read through a fetch tool).
Controls: (72,65) reproduces its recorded non-zero value; on a rank-2 curve with full 2-torsion the pairing is zero
on the classes of points (3 and 7 classes); two other curves with analytic Sha 16 give non-zero (a prediction, not
a known answer); 3 of 8 control cases were refused by exact checks and not computed. Not done: a rank-0 control
where the value must be 0, the third isogeny, the orientation with the 4-covering under E1.
The sub-agent calls my step "order 4 contradicts `φ̂φ = 2`" invalid in general; it is meant only for two curves
whose Sha is `(Z/4)²` on both sides, and the sub-agent derives the same orders from the Selmer groups instead.

What a reviewer should check first: the cone-pair argument and the two bypassed assertions in `theta4_E1.py`.

## 2. Priority B: the pairing on the five-form problem (`../../local_laws_and_pairings/five_form_pairing/`)

- The four new pair curves `y² = F_j·F4` have full rational 2-torsion (the sub-agent's check, symbolic, against the
  invariants of the quartics): `04` and `84` share `E_c1: Y² = X(X − 2C(m−n)²)(X − 2C(m+n)²)`; `L4` and `U4` share
  `E_c2: Y² = X(X − 16Cn²)(X − 16Cm²)`, `C = m² + n²`. So the engine of explore3/4 applies unchanged.
- Class map: derived; the assignment of roots is tested, not proved (5,040 local points, more than 100 rational
  points, 84 degenerate cases; 0 failures).
- The 71 tier-A ratios of the 937: 29 keep 260 5-tuples; the old six pairings leave 0; the new four alone leave 0.
- First sample beyond 15000 (800 tier-A passers): 7 ratios keep 84 5-tuples; 0 left.
- Second sample (mine; 2,401 tier-A passers, (15176,8739) to (15700,12433)): 21 ratios keep 188 5-tuples. The old
  six leave 4; the new four alone leave 0; all ten leave 0.
- **(15409, 11440)** passes both tier-A tests and keeps two four-form tuples, (1,2,1,1) and (1,2,2,2), through all
  six old pairings. It is the first such ratio seen, and the tuples are not of the "ghost shape", so that regularity
  of EXPLORATION_4 has a counter-example. Its four 5-tuples are killed on `E_c1`. Re-checked with explore4's pipeline.
- In total: 3,272 tier-A-passing non-degenerate ratios tested (71 + 800 + 2,401); 57 keep a 5-tuple (532 5-tuples);
  none is left after the ten pairings. Tested, not proved.
- Degenerate controls (80 ratios): none of the 160 solution tuples is killed. Ten other 5-tuples survive all ten
  curves at five degenerate ratios; not examined.

## 3. Priority C: law (b) and a family (`../../local_laws_and_pairings/family_theorem/`)

- Law (b) is now proved in every case, given note2's Lemmas 1 and 2: a new Lemma 3 gives the 2-adic image when
  `mn ≡ 2 (mod 4)` (there H2 fails). Check: 4,000 of 4,000 ratios.
- Side result: `mn ≡ 2 (mod 4)` forces `m² + n² ≡ 5 (mod 8)`, so those ratios are already excluded at tier A.
- Theorem A (elementary, odd primes only): proves law (a) and a companion; 0 exceptions in 82,538 (tuple, prime) cases.
- Theorem F (conditional on formula (3) of the pairing note, which is tier C): if the radical of Θ is `{±1}` on
  `E_08` and an odd prime `≡ ±3 (mod 8)` divides `mn` to an odd power (or the same on `E_LU` with `m² − n²`), the
  ratio has no four-form solution. It covers 2,625 of the 9,736 class-keeping ratios, of which 121 are not already
  excluded at tier A. No explicit congruence family; infinitude not proved.

## 4. Corrections (`../../local_laws_and_pairings/note4/`, `../../local_laws_and_pairings/explore_rev/`) and the Fisher check (`../../local_laws_and_pairings/fisher2017_check/`)

- Every correction of the list was applied; each CHANGES.md maps changes to review findings and lists what was not applied.
- arXiv numbers: 2303.05059 (Zhang, comparison of Cassels pairings) was right in the first note; revision 3's "correction" was wrong.
- Halbeisen–Hungerbühler curves: not isogenous to E_08, E_LU or E±, even up to quadratic twist (160 comparisons).
  One exact relation: `E_08/⟨(0,0)⟩` is `Y² = X(X + m⁴)(X + n⁴)`, their curve for the pair `(m², n²)` at square-type ratios.
- The "part II" of that series was not found (4 searches; the arXiv author listing was rate-limited). Mokrani's thesis and Cassels 1998 were not opened.
- Fisher 2017: 23 cited items; 15 agree, 5 differ in wording or attribution only, 1 not confirmed, 2 partly confirmed.
  No difference found that changes a computed result. Only arXiv v1 was read, through a fetch tool, not verbatim.
