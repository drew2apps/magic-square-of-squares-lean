# Data files of push4_twist

Written with Claude (an AI model), 8 December 2026. Tier D. The `.jsonl`, `.log` and `*_out.txt` files in this
folder are machine output of the labelled scripts named in them; JSON lines cannot carry a comment, so the label is
given here for all of them.
- `census_k<k>_r<range>.jsonl` (`twist_sel.py`): one line per fibre: k, pi, tau = [r, s], s = [s1, s2] (T made
  primitive), ncand, nsel, sel (the fake 2-Selmer set: tuples (d1, ..., d5)), insol (a prime with no local point, if
  the run stopped there), nprimes, dropped (undetermined primes; always empty), secs.
- `quiet_k2534641_G120.jsonl` (`twist_sel.py` with G = 120), `harmless_k5233_r30.jsonl` (`harmless_primes.py`).
- `badprime_k<k>_r8.jsonl` (`badprime_filter.py`): Selmer set with bad primes only, e-classes (n, root number w,
  Monsky s, ellrank upper bound hi, dead), f-classes (ellrank and torsion of F_T^(+-fk), dead), alive pairs, closed.
- `sel_k5233_r12.jsonl`: first census (r <= 12), superseded by `census_k5233_r40.jsonl`.
- `harmless_k5233_r30.jsonl`, `harmless_k5233_r12_G60.jsonl`, `harmless_k5233_r12_G30.jsonl` (`harmless_primes.py`):
  k, tau, (s1, s2), nsel with only the primes < G at which every fibre is locally soluble (Lemma P), insol (always
  empty), nprimes.
- `census_k1513_r60.jsonl`, `census_k2753_r101_200.jsonl`, `census_k5233_r101_300.jsonl`: as the other census files.
