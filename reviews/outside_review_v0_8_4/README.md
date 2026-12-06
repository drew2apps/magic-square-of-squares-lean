Written by an AI model (I25, the integrator of release 0.8.5), not read by a person. 4 December 2026 (UTC).

# The outside "push-through" review of `d477b59` (release 0.8.4), 3 December 2026

Reports of an outside AI session that the owner ran on 3 December 2026 against the public tree at `d477b59` (release
0.8.4) and the unreleased notes of 1–3 December as uploaded to it (G1E, G2, MS, Lemma F, PRIOR, the round-23 notes,
the Selmer notes). They are **AI-written, tier D, read by no person**; they are copied here as records (the two that
did not carry the AI-written line got a one-line integrator's note at the top; the other seven are byte for byte the
received files, which are also byte-identical to the uploads `*-strand*-d477b59.md`, `*-past-the-wall-pushthrough-
d477b59.md` and `*-past-the-wall-doc-update-20261203.md`). The session's bundle (`past-the-wall-pushthrough-20261203.tar.gz`,
sha256 `04efe007c2bf9ca8…12bf4a8`) also held its scripts (`selmer_matrix_e08.py`, the strand scripts), copies of the
notes it read, and the "past the wall" documents; **those are not included** (the Selmer script is in
`experiments/fibre_arithmetic_and_selmer/selmer_e08/other_session/`, with its correction; the notes are in the release in their final form).

| file | what |
|---|---|
| `past-the-wall-pushthrough-d477b59.md` | the synthesis; **read its SUPPLEMENT (at the end) first**: it supersedes the draft's strand-1 sections; per-barrier verdicts A–F |
| `strand1-selmer-A-E-d477b59.md` | strand 1: the Selmer discrepancy (the identity `dim Sel² = dim Sel^φ + dim Sel^φ̂` fails; only ≤ holds), barriers A and E |
| `strand2-G1E-G2-D-d477b59.md` | strand 2: G1E (route (a) avoids the degree bound as written; Lemma D's degree premises recomputed from the tensor file), G2, barrier D |
| `strand3-prior-MS-C-F-d477b59.md` | strand 3: the citations of PRIOR (Auel–Singer, Loughran–Smeets, Salberger, Stoll–Testa), MS's density statement and law, barriers C and F |
| `strand4-rows-CI-d477b59.md` | strand 4: the six hard rows of the extended census (all already closed at tier D; the row-3 model corrected), CI and the tag |
| `selmer-matrix-and-checks-d477b59.md` | the earlier Selmer-matrix report (its identity is the one strand 1 corrects) |
| `blockers-A-to-F-research.md` | the earlier research on the barriers A–F (pin `0f3cc52`); its addendum, the owner's feedback to the outside session, is not kept from release 0.9.0 on (it is in the history, release v0.8.5; its mathematical corrections are in `docs/BEYOND_THE_WALL.md`) |
| `past-the-wall-doc-update-20261203.md` | a proposed update of the "past the wall" document |

**What the release took from them, and what is stale.** Their checkable findings are used where the release's folders
say so: the Selmer identity's correction (`experiments/fibre_arithmetic_and_selmer/selmer_e08/`), the row-3 model without the factor 2
(used by `experiments/fibre_arithmetic_and_selmer/selmer_e08/row3_qi/` and `row3_chabauty/`), "all six hard rows already closed"
(`experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/README.md`), MS's
density statement as a special case of Loughran–Smeets (`moonshot_arithmetic/`), the citation cautions (Salberger, Stoll–Testa)
in the header of `docs/archive/PRIOR_ART_2026-12.md`. The reviews read **earlier versions** of the notes and none of the
scripts or data: their remarks that G1E's and the 1977-line run's scripts, logs and certificates were absent, that
P1 was only cited, and that genus 2 at degree 8 stood at 34 of 81, describe what they were given, not this release
(`experiments/curves_on_the_surface/genus1_classification/` with `h1/` and `run_1977/`; `experiments/curves_on_the_surface/genus2/README.md`: 47 exact, 22 modulo
a prime, 12 open). Nothing in them changes a census count or a tier of this repository.
