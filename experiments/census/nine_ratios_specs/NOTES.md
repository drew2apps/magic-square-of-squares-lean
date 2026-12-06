Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z43 (`reviews/review_z43.md`: holds with gaps); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not read by a person.

# NOTES: `experiments/census/nine_ratios_specs/`

Agent `spec`, research round 10, 28 November 2026 (UTC). Task: two specification documents on top of the nine
referee sheets of `../nine_ratios_sheets/`: the local step as a finite specification for a Lean builder, and the
height statements behind (809,409) and (609,200) with their sources. Experiment, not counted; the census and its
counts are unchanged; no existing file was edited; nothing was sent anywhere. Repository at `2bbb935`.

## Files

| file | what it is |
|---|---|
| `LOCAL_STEP_SPEC.md` | what "the local step" is for (195,28), (223,167), (440,279), (719,161) and in general; five readings; the statement in three equivalent forms; Lemmas A, B, C, D, Q with hypotheses and proof sketches; the size of the finite check; what Lean and Mathlib have and lack; two certificate formats; a work plan of 14 theorems |
| `HEIGHT_CONSTANTS.md` | the height statements H1–H5 of `experiments/census/ea_dm/` at (809,409) and (609,200); what each source says as read through a fetch tool; a table constant by constant (where used, value, source, matches / differs / could not be checked); a one-hour checklist for a person |
| `local_step_sizes.py`, `local_step_sizes.txt` | read-off: primes, exponents and residue counts of the local step at the four ratios |
| `height_readoff.py`, `height_readoff.txt` | read-off: the height constants of `ea_dm.py` at the two ratios, term by term |
| `NOTES.md` | this file |

## How to run (from the repository root)

    python3 -I experiments/census/nine_ratios_specs/local_step_sizes.py     # 0.4 s here
    python3 -I experiments/census/nine_ratios_specs/height_readoff.py       # 1.4 s here

Each prints its output and, on the last line, `# matches` or `# DIFFERS` (comparison with the committed `.txt`);
`--write` rewrites the `.txt`. Deterministic, no random choice, no PARI, no absolute paths. The first needs numpy
and sympy (it imports `experiments/census/local_step_exhaustion/local_bf.py` for its function `exponent`); the second needs only the
standard library and the repository's `scripts/census/g1_full/sigma_exact.py`, `rank_indep.py` and
`scripts/census/second_descent/exact_last_pair.py`. Each was run twice here: `# matches`. Run with
`PYTHONDONTWRITEBYTECODE=1`; `git status` shows only this folder (and the round's `nine_ratios_sheets/`) as new.

## What the scripts do, and do not

- `local_step_sizes.py` runs **no descent**. It parses `experiments/census/local_step_exhaustion/local_bf_five.txt`, `local_bf_four.txt`
  (sizes `|D_j|`, the primes where the count changes, the counts), `reviews/checks/z21/my_five.txt`,
  `my_four.txt` (`|W_p|` for `p ≤ 29`) and the list `masks` of `CoverDescentTable.lean`; it calls
  `local_bf.exponent` for the exponent `N` at each prime (and asserts that it equals the committed exponent
  wherever the committed file prints one: all printed exponents of the 4 ratios in both systems); it counts
  residues by arithmetic on `(p, N)`; it recomputes the Lean lists `candA`, `candB` from their definition
  (factorisation of `2mn`, `2(m+n)(m−n)`). 4 ratios, 2 systems.
- `height_readoff.py` recomputes **no rank, saturation or listing**. It rebuilds the model of `ea_dm.model`, reads
  `ea_dm_hints.json`, calls `exact_last_pair.height_bounds` and `lam_exact` (the latter runs its small search:
  `|a|, e² ≤ 63`, resp. 259), re-types the two formulas term by term and asserts that the terms add up to what the
  functions return. 2 ratios. Its numbers agree with `ea_dm.txt` to the printed digits (read by eye, not by a diff).

## What is established, and how

- **Certified: nothing.** No Lean was written or built.
- **Proved here** (arguments written step by step in `LOCAL_STEP_SPEC.md` §3, by an AI model, read by nobody):
  Lemma A (reduction; depends on nothing), Lemma B (normal form; depends on a finite hypothesis on unit
  representatives), Lemma C with Corollaries C1, C2 (from Hensel's lemma), Lemma Q (Q1–Q4, from Hensel's lemma and
  from `Res(f, f′) ∈ (f, f′)`). They are standard; no claim of novelty. Lemma D is quoted from `local_bf.py`'s
  docstring and review z21, not re-derived.
- **Read off (tested on 4 ratios × 2 systems, and 2 ratios):** the tables of sizes and of height terms.
- **Sources read through a fetch tool** (an AI reading; details and URLs in `HEIGHT_CONSTANTS.md` §1): the AMS page
  of Silverman 1990 (bibliographic data), a third-party scan of that paper (theorem numbers, pages, the constants
  0.973 and 1.07; fractions illegible), the authors' preprints of Cremona–Prickett–Siksek, Cremona–Siksek and
  Siksek 1995, and Müller–Stoll's paper (normalisation). Result: every constant that could be compared matches;
  the non-archimedean part of `B` (Silverman's Theorems 1.1 and 4.1: the fractions) and the component-group facts
  could not be checked; one label differs ("Theorem 1" for Theorem 1.1).

## Findings a reader should not miss

1. The sheets are unambiguous that "the local step" is step 3 of `SECOND_DESCENT_CHAIN.md`; the task brief's form
   (local solubility of one quartic `y² = f(x)`) is **not** what the census uses. Five readings are separated in
   `LOCAL_STEP_SPEC.md` §1.
2. Only the exclusion half of the step is used, and for it **no Hensel lemma and no `ℤ_p` is needed** (Lemma A):
   a check on residues modulo `p^N` is sound for every `N`. Hensel enters only for the unit representatives
   (replaceable by `decide`), for small tables at `37²` and `13³`, for statements over `ℤ_p`, and for exactness.
3. The library already has a kernel checker for the four-class local step (`recs4`, `line4`, `exists_foldl_line4`,
   used by `table4` on four ratios without a degenerate solution). For a ratio with a degenerate solution it lacks a
   terminal theorem (one page) and the bridge to the class of `Q_b`; its lines at 8 and 25, resp. 8 and 13 suffice at
   (195,28), (440,279) (review z43).
4. The finite check is small in normal form: 3,428 to 10,228 evaluations per ratio at six to nine primes; the
   committed runs use 47 or 48 primes and up to `2.8·10⁸` evaluations, almost all beyond the last change.
5. `SHEET_809_409.md` step 5 cites Silverman's Theorem 1.1 "as quoted in `height_sides.py`", but that file quotes
   only Cremona–Prickett–Siksek's Theorem 15 and says Silverman's paper "has not been seen".

## What failed

- The AMS PDF of Silverman's paper could not be opened (the fetch tool reported a client error; the sandbox's
  `curl` is refused by the proxy for that host). The scan that could be opened has garbled fractions.
- A search result offered as the Cremona–Siksek paper (`arxiv.org/pdf/math/0508160`) is another paper (Petsche);
  not used. A core.ac.uk link offered for Cremona–Prickett–Siksek is Müller–Stumpe's paper; used only for the
  bibliographic line of [CPS].
- `|W_p|` at 31, 37, 41, 61 and a prime per excluded tuple are not in any committed file: "not available".

## What was not done

No Lean build, no kernel timing, no certificate file. No descent, rank, saturation or listing recomputed. Format
A of `LOCAL_STEP_SPEC.md` §6 was not tried in Python. No copy of Mathlib was available: every Mathlib name is from
memory or from its use in the repository, and is marked "to be confirmed". Not opened: the printed
Cremona–Prickett–Siksek article, Dem'yanenko, Manin, Bruin–Stoll, any reference for Kodaira–Néron, PARI's
documentation, Birch–Swinnerton-Dyer, Cremona's book, `reviews/review_z21.md`, `review_z26.md` in full,
`scripts/census/cover_descent/lean_cert.py`. The kernel-cost figures (85 µs per step; masks at modulus 128 but not 241)
come from notes on kernel certificates kept outside the repository, not measurements of this session. Nothing is claimed as new,
so no prior-art search was made; the web was used only for the sources above (searches: the titles of Silverman
1990 and of Cremona–Prickett–Siksek 2006 with their constants).
