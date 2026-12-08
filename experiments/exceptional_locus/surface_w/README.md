Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `surface_w/`: the surface W (both edge ratios of exceptional type)

**Tier D, every result here (not counted; no census count changes).** If one edge ratio of a 3×3 magic square of squares
obeys the corner law (`m² + n²` a square or twice a square), the square is a rational point of the surface W: Gaussian
integers `τ, σ` with the four corners `N(Z1), …, N(Z4)` squares. This is the case `c = 1` of
`docs/G1_FULL_SYSTEM.md` (Lean `IsMSS.primitive_factorization`, `IsMSS.two_mul_norms_isSquare`, tier A) in Gaussian
form, and as a set it is the exceptional family of the long-runner's L2′ search (hence this topic). The research of 7–8
December 2026 studied W fibre by fibre. The results, their tiers, what they rest on and their reviews are in
[LEDGER.md](../../../LEDGER.md), section "The surface W" (14 rows); the account is [docs/SURFACE_W.md](../../../docs/SURFACE_W.md).
Labels carry the suffix "(surface W)". Reviews (separate AI reviews, not peer review): review_closure, review_r3c,
rev010_A, rev010_B ([reviews/](../../../reviews/README.md)). Among the results are negative ones: the Fermat closure is
a remark whose hypothesis is false if Schinzel's Hypothesis H holds, and is not a route to a proof.

| Folder | What | LEDGER row |
|---|---|---|
| [`reduction/`](reduction/README.md) | W in Gaussian form; the reduction (already in the repository; review_closure's text applied) | The surface W |
| [`fibres/`](fibres/README.md) | the fibres `F_τ`; [`dm/`](fibres/dm/README.md) the 14 bad fibres (13 by Demjanenko–Manin); [`tower/`](fibres/tower/README.md) the tower and the Fermat closure (a remark) | The fibres `F_τ`; The Fermat closure, a remark |
| [`fibre_laws/`](fibre_laws/README.md) | Proposition L, laws A and B on 202,861 fibres | Proposition L and laws A, B |
| [`corner_law/`](corner_law/README.md) | [`corner/`](corner_law/corner/README.md) one condition, L1, L2; [`twist/`](corner_law/twist/README.md) `W_k` and its census; [`vt2/`](corner_law/vt2/README.md) level 2 | The corner law as one condition; The twisted surfaces `W_k`; Negative results |
| [`congruent/`](congruent/README.md) | [`aprime/`](congruent/aprime/README.md), [`cong/`](congruent/cong/README.md) Theorem 1(d), Theorem T, Corollary F; [`qiq/`](congruent/qiq/README.md) Theorem E1234 | Theorem 1(d); Theorem T and Corollary F; Theorem E1234 |
| [`degenerate_dm/`](degenerate_dm/README.md) | [`cm1/`](degenerate_dm/cm1/README.md) R3c; [`heights/`](degenerate_dm/heights/README.md); [`certify/`](degenerate_dm/certify/README.md); [`harden/`](degenerate_dm/harden/README.md) Theorem 108, 108-ρ, NA-1..3; [`allclass/`](degenerate_dm/allclass/README.md); [`rank2/`](degenerate_dm/rank2/README.md) | R3c, Theorem 108 and Theorem 108-ρ; Lemmas AC-A..AC-C; Rank two |
| [`search/`](search/README.md) | the box `r, p ≤ 300`; [`census/`](search/census/README.md) Censuses A–C; [`joint/`](search/joint/README.md) Conjecture J (refuted) | Searches of W; Negative results |
| [`negative/`](negative/README.md) | [`ctp/`](negative/ctp/README.md) the Cassels–Tate route on `E12`, `E34` | Negative results |
| [`sunit/`](sunit/README.md) | a second write-up of Theorem S (no row) | — |

## Checks (`check_surface_w.py`; each in a temporary directory, exit 0/1, each with a `--selftest` that plants a fault)

| Check | What | Where it runs | Time (dry run, 2 shared cores) |
|---|---|---|---|
| C1 `identities` | the W square and its corners, the swap, the fibre forms against the census five forms, the one-condition identity, the two edge-ratio laws agree, the `W_k` squares (random integers) | CI `quick`; `scripts/checks/quick.sh` | 0.1 s |
| C2 `ap` | Theorem 1(d)'s point counts `#D_d(𝔽_p) = p + 1 − a_p(E_core(dm))` (4 `τ`, 4 `d`, `13 ≤ p < 200`); the wrong twist refused | CI `quick`; `quick.sh` | 0.05 s |
| C3 `twist_local` | `W_5233`, fibres `r ≤ 20`: fake 2-Selmer set empty, killing primes as Lemma P allows; `k = 1` control; `k = 13, 85, 113` killed; selftest: planted points found | `research.yml` job `surface-w` | 3.5 s (selftest 2.6 s) |
| C4 `fibre108` | `τ = 2 + i` at "sampled + 3": certified sups by ball arithmetic, 0 uncovered boxes, `C0* < (5/2)(1/2) log(c_h/2)` (the archimedean input only); selftest: a threshold below the sampled sup refused, and 1,200 point values at random points of 200 accepted boxes lie in the accepted enclosures (REF010 S3; a midpoint-only evaluation in `driver.py` fails it) | `research.yml` job `surface-w` | 7.6 s (selftest 30 s) |

From the repository root: `python3 -I -B experiments/exceptional_locus/surface_w/check_surface_w.py NAME [--selftest]`.
`check_review_texts_applied.py` (also in the job `surface-w`, under a second) checks that the 18 replacement texts of the
four reviews occur verbatim in the 24 places they were applied to (a planted one-word change is refused).
Large outputs are not committed; each folder README lists them with size and sha256, and `docs/OUTPUTS.md` lists the
commands. Machine paths of the research workspace were replaced on copy (programs: relative paths; text: `<workspace>/`);
the copy script and its log are not in the repository. In the copied reports, `<workspace>/next/…` and "the conductor's reports folder" are names of the research workspace, not paths of this repository (REF010 N6).
