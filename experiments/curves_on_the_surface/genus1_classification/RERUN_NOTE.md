Written with Claude (an AI model) for this project (POL, release 0.9.1, 7 December 2026). A note only: no program
of this folder was changed.

# Rerunning G1E's programs: the tensor file's path

`g1e_lib.py` (line 22) and `p6_sage.py` (line 27) load the tensors `pp_1..pp_9` from an absolute path of the machine
that made the certificates:

    TENSORS = '/home/claude/conductor/ref082/experiments/research-pairing/round17/round17_tensor_scan/new24_exact.json'

That path does not exist in a clone. The two files are kept byte for byte, on purpose:

- the genus-one paper in [papers/](../../../papers/README.md) cites `p6_sage.py` (its table of computations and their
  independent recomputations) and pins the repository at v0.9.0, commit `5322aec`; `papers/CITED_FILES.tsv` and
  `scripts/checks/check_cited_files.py` check that no cited file changes;
- the 1977 line certificates of `run_1977/` and the ten of `certs_pencil_test/` record the SHA-256 of `line_cert.py`
  and `g1e_lib.py`, and `run_1977/check_certs_1977.py` (in `quick.sh` and CI) requires those hashes to equal the files
  in this folder.

So the bundle's path fix for these two files and `MANIFEST.txt` (7 December 2026) was not applied in 0.9.1; the
integrator's report gives the steps that would apply it if the owner accepts changing a cited file.

## How to rerun

1. **The repository's way, nothing edited:** run every Python script of G1E through [`g1e_run.py`](g1e_run.py). It
   checks the SHA-256 of the repository's tensor file,
   `experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json` (SHA-256 `5f7b4a7c…0639f5`), and
   loads G1E's modules with the machine path replaced by that file's path, in memory only. The commands, with times:
   [README.md](README.md), section on rerunning.
2. **`p6_sage.py` (Sage), or a script run on its own:** make a local copy outside the repository and change only its
   `TENSORS` line to the path of `round17/round17_tensor_scan/new24_exact.json` in your clone (the folder `round17/` is
   a sibling of this one); check that file's SHA-256 first. Do not commit the copy: the committed bytes are pinned.
3. **The paper's own supplement:** [`G1E_supplement/`](G1E_supplement/README.md) (the unpacked
   `G1E_supplement.zip` of the genus-one paper) recomputes the large computations with separately written programs
   that read the tensors from the repository path above; its README gives each command and the SHA-256 to check.
