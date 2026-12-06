Written by an AI model (p18), not read by a person.

# `p18_retest/`: the scan M3-S redone with the exact regularity criterion at the nodes (run 18, 30 November 2026)

Agent p18 (an AI model that took no part in research round 16 or in run 17's verification). What it settles:
`../../moonshot_m3_bombieri_lang/ERRATUM_M3.md` §5. Summary: for `m ≤ 8` and all 256 characters, the symmetric
differentials regular on the minimal resolution `Ṽ` are `ω₄` and `ω₄²` only (the same counts as the research's
`ν ≥ m` scan, orbit by orbit), so the "retest pending" rows of the erratum hold; M3-14 to M3-17 are unchanged.
Beyond the brief: `m = 9` (all characters) and `m = 10, 11` (trivial character only): nothing regular.

| file | what | time (this container, 2 cores, `nice`) |
|---|---|---|
| `sdx.py` | the library: `H_m^T` in the normal-form basis of `H⁰(S^mΩ(N + m))`, line conditions (f-jets at `N + 1` sample values), exact node conditions (`node_conditions`), the old `ν ≥ m` conditions, vanishing on a line / the exceptional curves / the conics; ranks modulo a prime with python-flint | — |
| `scan.py`, `scan_m2345.txt`, `scan_m678.txt` | the scan, `m = 2..5` and `m = 6, 7, 8`, all 51 orbits | 25 s; 121 + 553 + 1728 s |
| `scan_m9.txt`, `scan_m10_trivial.txt`, `scan_m11_trivial.txt` | the same beyond the brief (`python3 -I scan.py 9`; `scan.py 10 1000000007 trivial`): `m = 9`, all 256 characters: `Σ d0 = 6880`, nothing regular; `m = 10, 11`: trivial character only (the header line then counts the one orbit scanned): `d0 = 68, 81`, nothing regular | 4032 s; 233 s, 226 s (3 GB of memory) |
| `compare_research.py`, `.txt` | orbit-by-orbit comparison with `sd_scan_m345.txt`, `sd_scan_m6.txt`, `_m7.txt`, `_m8.txt` | < 1 s |
| `node_formula_check.py`, `.txt` | the exact node conditions against a direct sympy expansion of `A = t²`, `B = t²s²`, 40 cases (`m = 2..6`, all pole patterns): same row spaces | 214 s |
| `controls.py`, `.txt` | `ω₄` satisfies every condition; `ω₃` (`m = 3`), `ω₃²` (`m = 6`) fail the exact node conditions exactly over `(0 : 1 : ±1)`; `ω₄·E/ℓ₍₁,₀₎` fails along `ℓ₍₁,₀₎` | 3 s |
| `m6_exact_pari.py`, `m6_exact_pari.txt`, `m6_exact_pari_m4control.txt` | PARI over `ℚ` (cypari2), no use of `sdx.py`: the research's exact basis of `H_6` (`sd_basis_m6.txt`) in the chart of m3v's `v1c_m4_space.py`, three values of `s`: rank 10, so the regular subspace is 0; with argument `4`: dimension 1 (`ω₄`), the positive control | 160 s; 40 s |
| `twisted_exact_check.py`, `.txt` | the seven orbits with `dim H_m^T = 1` at `m = 4, 5`: the tensor lifted to `ℚ` (eight primes, rational reconstruction), checked to be in `H_m^T`, and its square has a pole along exceptional curves (PARI, no use of `node_conditions`) | 31 s |
| `magma_gen.py`, `p18_magma_1.m`, `p18_magma_1_output.txt`, `p18_raw.txt` | a third system: the public Magma calculator (V2.29-10), sent through the owner's computer (`ask.py`, 18:53 UTC): `ω₄²` has `t`-order 0 at all eight triple points; the `H_4^T` tensor for `T = {(-1,-1),(0,0)}` has the same negative orders as in PARI. `p18_raw.txt` is the request/response log copied unchanged from the client's folder on the owner's computer (outside the repository; sha256 `b1872ece…c36a3e`, 8,257 bytes; its input is byte-identical to `p18_magma_1.m` up to the final newline) | 0.06 s on the calculator |

Rerun: `python3 -I scan.py "2 3 4 5" > out.txt` etc. with numpy and python-flint 0.9 (a Python environment with
python-flint); `m6_exact_pari.py` needs only cypari2; `twisted_exact_check.py` and `magma_gen.py` import `sdx.py` (python-flint) for
the lift; `node_formula_check.py` needs sympy.
A dimension computed modulo `p = 10⁹ + 7` is an upper bound for the dimension over `ℚ`; 0 is a proof. The two
non-zero counts (`m = 4`, `m = 8`, trivial character) are attained by `ω₄`, `ω₄²`, which are regular.

Reruns by p18 at the end of the run (30 November 2026, 20:03–20:09 UTC): `node_formula_check.py`, `controls.py`,
`twisted_exact_check.py`, `compare_research.py` byte-identical to the committed outputs; `scan.py "2 3 4 5"` identical
up to the timings.
