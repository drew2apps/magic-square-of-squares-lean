Written with Claude (an AI model) for this project (agent g1f).

# `prop/`: the quintic systems with derived vanishing orders (g1f, 2 December 2026)

- `gen_prop.py`: G1C's generator (`../gen_magma_compact.py`) strengthened by vanishing orders derived automatically
  from the configuration (see its docstring and `../magma_g1f/README.md`); writes Magma requests (system built inside
  Magma) and Singular scripts (system expanded with sympy); `orders` mode prints the derived orders; `raw` mode drops them.
- `prop_selftest.py` / `.txt`: soundness and tightness of the derived orders, negative control. PASS.
- `g1f_pr_0..8.m`: the nine Magma requests that were sent (REFG1B's 9 classes); all **unit** (`../magma_g1f/g1f_raw.txt`).
- `run_sing.py`: Singular (passagemath's binary) on the same systems, time limit, memory cap, process group killed on
  timeout. `sing_prop_m9.txt`, `sing_prop_m9b.txt`: REFG1B #1, #2, #4, #7, #8, #9 **unit** (0.1–0.5 s); #3, #5, #6
  (pattern D) time out at 120 s. `sing_prop_v3.txt`: the first class of the 48-list (a class of g1c's 39) times out at
  300 s; further attempts (slimgb, facstd, modulo 32003 with three variable orders, without the Rabinowitsch generator,
  the sqrt encoding, a sympy linear pre-solve `presolve.py`) did not finish either (`../../../reports/g1f.md`). So
  Singular is not a usable second program for g1c's 39 classes with these encodings.
- Two classes of the 48 (v3 indices 44 and 47 = g1c's v2 35 and 38, all four odd points over the centre line) are
  impossible by the derived orders alone: the centre-line form would vanish to order 7 > 5, i.e. identically, so the
  image would lie in the centre line.
