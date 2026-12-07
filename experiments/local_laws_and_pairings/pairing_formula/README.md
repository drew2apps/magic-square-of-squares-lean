Written with Claude (an AI model) for this project (RS, the executor of release 0.9.0's restructure).

# `pairing_formula/`: the Cassels–Tate pairing on `E_08`, `E_LU` in closed form (research session, run 10)

Added in 0.9.0: these
files were the top of `experiments/research-pairing/` until release 0.8.5 (that folder no longer exists:
[history/MOVED_IN_0.9.0.md](../../../history/MOVED_IN_0.9.0.md)); the files are unchanged apart from path updates.

**What.** Run 10: on the pair curves `E_08`, `E_LU` (Frey curves of a Pythagorean triple) the Cassels–Tate pairing in
closed form, checked on the pilot's kill lines (`check_local.py` with `parse.py`, `ct08.py`; outputs
`check_local_08.txt`, `check_local_LU.txt`), with controls and the natural points of (627,364). **Read.** `NOTES.md`, then
the session's `PAIRING_FORMULA.md`. **Tier.** D (computed; the closed form is a written argument read by no person);
`LEDGER.md`, the tier-D rows on the pair curves. **CI.** The job `research` of `research.yml` reruns `check_local.py 08` and
`LU` from `../good_prime_removals_and_pairing/` (they read the pilot's files there) and puts this folder on `PYTHONPATH` for
the second pairing note (`../note2/`), whose scripts import `parse.py` and `ct08.py`.
