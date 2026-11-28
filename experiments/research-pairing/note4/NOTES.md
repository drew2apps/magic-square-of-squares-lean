> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> the review first: `reviews/review_z20.md` (part 1; its checks in `../../referee_z20/`). This folder is committed
> unchanged apart from this note.**
>
> **Verdict (z20).** Formula (2), Lemmas 1–2, (i)–(v), the Proposition on `S′` and formula (3) **hold, given T1–T4**
> (tier C: a written proof resting on quoted inputs; "proved" below means "given T1–T4"). `h2_check.py` reruns (2 s,
> output identical) and refuses four forged formulas; the reviewer's own implementation from the text, with Cassels'
> formula (1) evaluated directly at two local points per place, agrees with (2) on 23,152 of 23,152 pairs on 60 new
> curves within H2, and (2) fails on exactly half the pairs of each of 6 controls outside H2. Every number of the note
> matches the committed outputs. `CHANGES.md` holds with gaps: review z12's Naskręcki reference (arXiv:1210.6933, Acta
> Arith. 160 (2013)) was dropped, and `l_u, l_v, l_w`, `T_1, T_2` are used undefined.
>
> **Corrections (exact text in the review, not applied to the session's files).** The sign of `√δ` in (2) needs a line
> (the two choices change `T_v` by `(−1, b_r)_v = 1`); the H2 sentence of §1.2 holds for the pair of curves, not for
> each curve (H2 on `E_08` iff `4 | mn` or `m, n` both odd; on `E_LU` iff opposite parity or `m ≡ ±n (mod 8)`); `S′ =
> ι(S^(φ)(E/ℚ))` has a written proof in the review (§1.7), and `Θ` is Fisher's `Θ_1` (Math. Comp. 86 (2017), Theorem 2.1(i), `m
> = 1`). Prior art §8: `E_08/⟨(0,0)⟩ = Y² = X(X + m⁴)(X + n⁴)` and `E_LU/⟨(0,0)⟩ = Y² = X(X + (m − n)⁴)(X + (m + n)⁴)`
> hold at every ratio (sympy, z20; the note had "by hand, not run" for `E_LU`); "Fisher–Schaefer–Stoll … generalise
> the construction" is unsupported (they prove Theorem 5.2 only); the non-isogeny with the Halbeisen–Hungerbühler
> curves holds at the ratios tested, not for all ratios; Wang (arXiv:1703.05909) assumes `a² + b² = 2c²` and `dim Sel²
> = 2`; Halbeisen–Hungerbühler–Shamsi Zargar is Indag. Math. (N.S.) 36 (2025) 903–911; no "part II" was found.
>
> **Not done.** Numbered sources for T1 and T2 (Cassels 1998 has still not been opened by anyone here; Wang cites its
> Lemma 7.2 for the good-prime step); the printed version of Fisher 2017. A number theorist could not referee the note
> as it stands without these.

Written by an AI model, not read by a person.

# note4: the pairing formula on `E_08`, `E_LU`, revision 4 (27 November 2026, UTC)

Work of the sub-agent `r4`. Nothing here changes a census count. No existing repository file was edited.

## Files

| File | What it is |
|---|---|
| `PAIRING_FORMULA_4.md` | The self-contained write-up: hypotheses, inputs from the literature (T1 to T4), formula (2), proofs of every local term, `S′` and `Θ`, tests with counts per distinct case, prior art, what is not proved. |
| `CHANGES.md` | Every change against revision 3, with the review finding it answers; what was not applied and why. |
| `h2_check.py`, `h2_check.txt` | Formula (2), `S′`, `Θ` against the general engine on five curves, one of them outside H2. Replaces `../note2/h2_check.py`, which could not run. |
| `prior_art_curves.py`, `prior_art_curves.txt` | Relation of the Halbeisen–Hungerbühler curves `Γ_{a,b}`, `Γ_{a²,b²}`, `Γ_{a³,b³}` to `E_08`, `E_LU`, `E⁺`, `E⁻` and to the census curve `Y² = X(X + m⁴)(X + n⁴)`. |

## How to run (from the repository root)

    python3 -I experiments/research-pairing/note4/h2_check.py          > experiments/research-pairing/note4/h2_check.txt           # 3 s
    python3 -I experiments/research-pairing/note4/prior_art_curves.py  > experiments/research-pairing/note4/prior_art_curves.txt  # under 1 s

Both need `cypari2`; `h2_check.py` also `sympy` and `mpmath` (through the modules it loads from `../explore3/` and
`../note2/`). Both are deterministic and end with `# matches`. The first line of `h2_check.txt`, "PARI stack size
set to ...", is printed by cypari2 when the loaded modules allocate memory (twice); it is the same on every run
here but may differ on another installation.

## What is proved (and on what it depends)

- Formula (2) for `⟨(1, δ, δ), b⟩` on `E: y² = x(x − A²)(x − C²)` under H2, and the description of
  `{b ∈ Sel² : b_r = 1}` as `S′` with the pairing `Θ` (3): proofs written out step by step in sections 3 and 4 of
  the note. They depend on: T1 Cassels' formula in the form (1) (matched to Fisher–Schaefer–Stoll 2010 §3 through
  the common-factor argument; Cassels 1998 not opened), T2 local constancy, T3 FSS Theorem 5.2, T4 standard local
  facts. Revisions 2 and 3 of these proofs were checked by reviewer z13; revision 4's text by its author only.

## What is tested (counts per distinct case)

- `h2_check.py` (run here): within H2, 896 of 896 pairs `(a, b)` on 4 curves of 3 ratios agree with the engine
  `cassels.py`; outside H2, at `E_LU` of (725,497), 32 of 64 pairs disagree (the necessity example). `S′ = {b_r = 1}`
  on 5 of 5 curves; `Θ` on 16 + 16 + 16 + 16 + 256 pairs, all agree.
- Reviewer z13 (not rerun here): 194,504 of 194,504 pairs on 362 curves (336 distinct) of 181 ratios outside the
  pilot; `S′` on 362 of 362; `Θ` on 96,632 of 96,632; 16 controls outside H2 wrong on 3,188 of 6,376.
- `../note2/closed_formula.py`, `isogeny_part.py`, `shape.py`, `radical.py` (rerun here as `../note2/NOTES.md` says:
  67 s, 25 s, 4 s, 16 s on the committing machine; outputs identical to the committed ones apart from PARI's
  banner line): 69,304 + 35,096 pairs against `ct08`'s stored values; `S′` on 146 + 133 curves; `Θ` on
  29,484 + 11,928 pairs.
- `prior_art_curves.py` (run here): at 10 ratios none of `Γ_{A,B}`, `Γ_{A²,B²}`, `Γ_{A³,B³}` is isogenous to `E_08`,
  `E_LU`, `E⁺`, `E⁻` or to a quadratic twist of one of them (120 of 120 comparisons, each by a good prime with
  different `a_p²`); the census curve is the quotient of `E_08` by `(0, 0)` at 12 of 12 ratios and is
  `Γ_{m²,n²}` with torsion `ℤ/8 × ℤ/2` at the 5 square-type ratios among them; `Γ_{m,n}`, `Γ_{m³,n³}` there are again
  not isogenous to any of the four (40 of 40).

## What failed

- The arXiv author listing for L. Halbeisen could not be opened (rate limit, two attempts).
- The first version of `prior_art_curves.py` called `ellisomat` with the wrong flag (fixed before the run kept
  here).

## What was not done

- Cassels 1998, FSS 2010, Fisher 2017 and Fisher 2022 (beyond its abstract) were not opened by me; the statements
  about them are the reviewers' (z13) or from abstracts.
- No "part II" of the Pythagorean-pairs series and no copy of Mokrani's thesis was found; neither is confirmed to
  exist or not.
- `two.py`, `two2.py` were not rerun; the distinct counts 90 and 154 are z13's.
- Revision 4 has not been reviewed. Nothing was put in CI. Nothing was pushed or published.
