Written with Claude (an AI model) for this project (INT33, release 0.9.1, 7 December 2026). The papers themselves are
Drew Carlson's (the author line of each); this page only describes them.

# The three papers written from this repository

Each folder holds a paper of its author's final versions of 6–7 December 2026, with the fixes of a separate AI review
of those versions (PAPREF) applied by an AI editor (PAPFIX3); the author approved these versions and posted them on
aiXiv (aixiv.online, not arXiv) on 7 December 2026, as aiXiv:2612.00004v2, aiXiv:2612.02329v1 and aiXiv:2612.02330v1
(see `CHANGES.md`, 0.9.1; each aiXiv page shows a content hash, the SHA-256 of the posted LaTeX source, and its printed
digits, `3f655dd3…350c`, `31762ba8…d973` and `b3048f26…28a1`, are those of the SHA-256 of the `.tex` files posted).
The genus-one paper's version 2, posted the same day as aiXiv:2612.02329v2 with two improvements suggested by an
outside reader, is kept beside version 1, not over it (files listed in a `SHA256SUMS` never change, `CONTRIBUTING.md`
rule 6): `genus-one/Carlson_genus_one.{pdf,tex}` are version 1 as posted, `genus-one/Carlson_genus_one_v2.{pdf,tex}`
version 2; v2's record's content hash, `5543705f…830f`, is the SHA-256 of the uploaded source zip (the v2 `.tex` here and
`anc/G1E_supplement.zip`, the supplement here, unchanged). Each folder holds the PDF, its LaTeX source and the
supplement archive, byte for byte (SHA-256 in [SHA256SUMS](SHA256SUMS), checked by `scripts/checks/check_sums.py`). They are
preprints, not peer-reviewed. What this repository says about each result, and how far it can be trusted, is in
[LEDGER.md](../LEDGER.md); the papers do not change a tier or a count.

| Folder | Title | Date | aiXiv | Pages | Supplement |
|---|---|---|---|---|---|
| [rational-curves/](rational-curves/) | Rational curves on the surface of 3×3 magic squares of squares | 6 December 2026 | [aiXiv:2612.00004v2](https://aixiv.online/abs/2612.00004) (v1 of 1 December 2026 is an earlier version) | 31 | `rational_curves_supplement.zip` |
| [genus-one/](genus-one/) | Curves of genus at most one on the surface of 3×3 magic squares of squares | 6 December 2026 (v1); revised 7 December 2026 (v2, `Carlson_genus_one_v2.*`) | [aiXiv:2612.02329](https://aixiv.online/abs/2612.02329) v1 and v2 | 26 | `G1E_supplement.zip` (unpacked: `experiments/curves_on_the_surface/genus1_classification/G1E_supplement/`) |
| [edge-ratios/](edge-ratios/) | Edge ratios of 3×3 magic squares of squares: an infinite family and a positive proportion excluded | 7 December 2026 | [aiXiv:2612.02330v1](https://aixiv.online/abs/2612.02330) | 33 | `edge_ratios_supplement.zip` |

## What each proves (in the papers' own terms; `V` the surface of 3×3 magic squares of squares in `P⁸`, `Ṽ` its minimal resolution)

- **Rational curves.** Over an algebraically closed field of characteristic 0, the irreducible curves of geometric
  genus 0 on `Ṽ` are exactly the 256 exceptional curves and the strict transforms of 128 conics; so there is no
  non-constant one-parameter rational family of magic squares of nine distinct squares. The paper states that this
  classification was first stated by Dzoba (an unrefereed document of October 2026) and confirmed by an independent
  computer check of Jandhyala, and claims no priority; its contribution is a complete written proof (an explicit
  symmetric 4-differential `ω₄`, the first integral of its web, the genera), part of whose algebra is checked in Lean
  (`lean_rank/LeanRank/M3*.lean`). In this repository: M3-12, tier C (`LEDGER.md`).
- **Genus at most one.** Every irreducible curve of geometric genus at most 1 on `Ṽ` maps to a point or to one of
  thirteen lines of the plane; the curves of genus 1 are exactly the 16 curves of Auel and Singer over the line where
  the centre vanishes, the curves of genus 0 the 256 exceptional curves and the 128 conics. With Faltings' theorem no
  curve on the surface carries infinitely many magic squares of nine distinct rational squares up to scaling. Three
  steps rest on verified computation, each done by at least two independently written programs. In this repository:
  Theorem G1E, tier C.
  An outside reader, Vamshi Jandhyala, found no gap in it and recomputed three of its computations with his own code
  (`LEDGER.md`, section "Genus 1, the classification"). Version 2 (aiXiv:2612.02329v2, 7 December 2026;
  `genus-one/Carlson_genus_one_v2.{pdf,tex}`) has his two suggested improvements and a paragraph on his check (§8);
  version 1 (`genus-one/Carlson_genus_one.{pdf,tex}`) stays beside it, byte for byte as in v0.9.1.
- **Edge ratios.** For coprime `m > n ≥ 1` the forced 2-descent class `c = (1, 2b, 2b)`, `b = m² + n²`, lies in the
  2-Selmer group of `E′` exactly under a local law; on an explicit family the Cassels–Tate pairing of `c` with a
  second Selmer class is `(−1)^{s/4}`, so for `s ≡ 4 (mod 8)` neither the ratio nor its partner is the edge ratio of a
  magic square of squares; an explicit infinite set of ratios passing the census's congruence tests is excluded, and,
  ordered by `N`, a proportion at least 0.52097 of the partner classes that pass those tests. The paper says that it
  does not decide whether a magic square of nine distinct squares exists. In this repository: section "The forced
  Cassels–Tate class" of `LEDGER.md` (tier C for these written proofs since the owner's decision of 7 December 2026).

## Cited by

Work that cites these papers, as found by this project; each entry says which results it uses and how.

- C. D. Long, *Exceptional equations and effective enumeration for magic squares of squares*, Hexagon
  [hexagon:2612.01455v1](https://hexagonmath.org/2612.01455) (12 December 2026). It cites the genus-one paper
  (version 2) and uses its Theorem 1.1 twice: as a stated hypothesis of its conditional Theorem 1.2 (an effective
  enumeration that also assumes the prescribed-constant form of an effective Vojta statement from another preprint),
  and in its §3.1 to conclude that every curve on the surface meeting the locus of distinct entries has geometric
  genus at least two. It credits the qualitative finiteness under non-density to Corollary 1.3 (finiteness given
  Bombieri–Lang). Both uses match the statements as printed in version 2. That preprint says that OpenAI Codex
  generated most of its text and that its human verification is partial. Theorem 1.1 rests on three verified
  computations, was written with an AI model, has been checked by separate AI reviews and one outside reader, and is
  not peer-reviewed (Theorem G1E, tier C, `LEDGER.md`, section "Genus 1, the classification").

## The repository version they cite, and why that pin stays valid

All three cite this repository at **release v0.9.0, commit `5322aec9036da2e8e88cdb1e300ac5bc059c0f1d`** (6 December
2026), Zenodo version DOI [10.5281/zenodo.24885474](https://doi.org/10.5281/zenodo.24885474) (all versions:
[10.5281/zenodo.24435351](https://doi.org/10.5281/zenodo.24435351)), and say that every file they cite is taken at
that commit; the supplements give the SHA-256 of many of those files. The pin stays valid in this and later releases:
the commit stays in the history and in the Zenodo archive of v0.9.0, and release 0.9.1 changes and moves none of the
files the papers cite. [CITED_FILES.tsv](CITED_FILES.tsv) lists every repository file named in the three supplement
READMEs and in the papers' reproducibility sections, with its SHA-256 at `5322aec` and the hash the paper or
supplement prints, where it prints one; `scripts/checks/check_cited_files.py` (run by `scripts/checks/quick.sh`)
checks that each file is still at its path with that hash.

## How to build and rerun

- **The PDFs.** In each folder: `pdflatex` three times on the `.tex` file (the bibliography is inline; no BibTeX).
- **Rational curves.** Unzip `rational_curves_supplement.zip`; `python3 -I parity_data.py` (SymPy) rewrites
  `parity_data.json` and `parity_data.csv`; the supplement's README gives the commands that rerun the repository's
  programs at `5322aec` (`experiments/curves_on_the_surface/round16_moonshot/`) and compare them with the committed
  outputs, and the Lean build (`lean_rank/`); on this release a plain `lake build` in `lean_rank/` also builds the 60
  census rows of 0.9.1 (`LeanRank/QF78/`, hours): to build only the paper's nine files,
  `(cd lean_rank && lake build LeanRank.M3Identities LeanRank.M3Finite LeanRank.M3Rank LeanRank.M3K14Up LeanRank.M3K14R1
  LeanRank.M3K14Web LeanRank.M3K14Misc LeanRank.M3K14Kummer LeanRank.M3K14Square)`, or check out `5322aec`.
- **Genus at most one.** Unzip `G1E_supplement.zip` (or use the unpacked copy in
  `experiments/curves_on_the_surface/genus1_classification/G1E_supplement/`); its README gives each command, with the
  tensor file `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json` (SHA-256
  `5f7b4a7c…`, checked first) as `TENSORS`, the running times (minutes each) and the expected output.
- **Edge ratios.** Unzip `edge_ratios_supplement.zip`; `sha256sum -c SHA256SUMS`; `python3 -I ctp_check.py` (last line
  `ALL AGREE`) and `python3 -I numbers_check.py [X]` (default `X = 10⁷`; `ALL CHECKS PASSED`); Python 3, SymPy, NumPy.

## How AI was used (as the papers print it, in their acknowledgements)

- Rational curves: "AI tools were used in this work, including in finding the differential ω₄, in finding and writing
  the proofs, in the computations, programs and Lean formalisation, in the literature search and in writing and editing
  the text; the author takes full responsibility for the paper."
- Genus at most one: "AI tools were used in this work, including in finding the differentials, in finding and writing
  the proofs, in the computations and programs, in the literature search and in writing and editing the text; the
  author takes full responsibility for the paper."
- Edge ratios: "AI tools were used in finding and writing the proofs, in writing the programs of the supplement, in the
  literature search and in writing and editing the text; the author takes full responsibility for the paper."
