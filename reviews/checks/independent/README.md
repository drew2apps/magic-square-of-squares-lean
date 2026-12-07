Written with Claude (an AI model), 6 December 2026 (UTC), for release 0.9.1; reworded on 7 December 2026 (INT33). Not checked by a person.

# `reviews/checks/independent/`: independent checks of the 155-digit prime and of the G1E certificate

Programs written by an AI model (Claude) on 6 December 2026, separately from the programs they check, with their
outputs. They check a prime of the forced-class research and part of the G1E certificate a third time; nothing here
changes a statement, count or tier. No CI job runs them. Run each with `python3 -I -B` from any folder; `<repo>` is
the repository root.

What they check, and the tier of what they check:

- **The primality of Corollary 3's `q`** (`LEDGER.md`, section "The forced Cassels–Tate class", row "Theorem B (forced
  class), with Corollaries 1–3"; tier C since the owner's decision of 7 December 2026). `q = A² + B²`, `A = 1 + 187·8M`, `B = 8M`, `M` the product of the 34 primes of
  `scripts/census/g1_full/modp_classes.txt`, is the `q` of `forced_class/theorem_b/corollary.out` (155 digits). With
  REV-B's `../revb/cor3_check.py` (PARI's ECPP certificate, checked by PARI) and REF091's `../ref091/bls_q.py`
  (Brillhart–Lehmer–Selfridge), this is the third independent check.
- **Table 1 and Computation 4.7 of the G1E paper** (`LEDGER.md`, section "Genus 1, the classification", row
  "Theorem G1E"; tier C): a third implementation, written from the G1E paper's printed definitions (`papers/genus-one/`) with
  python-flint, sharing with the repository's code only the pinned tensor file and the seed of the matrices `C_j`.
  It is evidence at a sample of slopes, not a replacement for the 544 slopes of `gen_check.txt`.

| File | What | Command; time here |
|---|---|---|
| `qalpha_pock.py`, `qalpha_pock.out` | a Pocklington–Lehmer proof that `q` is prime, in pure Python (no PARI): `q − 1 = 16M(139880M + 187)`; the factored part `F = 2⁴·3²·17²·19·197·(M/17)` (that is `2⁴·3²·17·19·197·M`) divides `q − 1`, `F² > q` (log₁₀ F = 80.91 > log₁₀ √q = 77.12), and for each prime `ℓ \| F` a base `a` with `a^(q−1) ≡ 1` and `gcd(a^((q−1)/ℓ) − 1, q) = 1` (the program finds `a = 5` for `ℓ = 2`, `a = 2` for odd `ℓ`); then gmpy2's strong BPSW and Miller–Rabin and SymPy's `isprime` as evidence | `qalpha_pock.py <repo>/scripts/census/g1_full/modp_classes.txt > qalpha_pock.out`; under a second |
| `gen_cert.py`, `qalpha_cert.json` | PARI 2.17.4's `primecert` (an Atkin–Morain ECPP certificate of `q`, 21 steps, 0.6 s), saved as JSON with PARI's `primecertisvalid` | `gen_cert.py <repo>/scripts/census/g1_full/modp_classes.txt qalpha_cert.json` (cypari2); a new run may give a different certificate |
| `verify_ecpp.py`, `verify_ecpp.out` | an own verifier of that certificate, in pure Python (Goldwasser–Kilian / Atkin–Morain criterion in affine arithmetic; the last `q = 2663718250179730729` by deterministic Miller–Rabin): CERTIFICATE VALID | `verify_ecpp.py qalpha_cert.json > verify_ecpp.out`; under a second |
| `g1e_chains.py`, `g1e_chains.out` | the three minors on the line of slope `c = −2` have formal degrees (233, 71); their contents and Newton-chain vertices at `x = 0, ±1`, `x + y = 0`, `α = 0` and at infinity are chains A–G of the G1E paper's Table 1 | `g1e_chains.py <repo>/experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json > g1e_chains.out`; 15 s |
| `g1e_table1.py`, `g1e_table1.out` | every row of Table 1 (contents and 2·covol at every centre, including the moving centres) for all three minors at the slopes `c = −2, −3, 7, 13, −50, 101, −277`, and Σλ = 27184 at each | `g1e_table1.py <tensor file> -2 -3 7 13 -50 101 -277 > g1e_table1.out`; about 6 min |
| `g1e_upper.py`, `g1e_upper.out` | Computation 4.7 at `c* = −2` modulo `p = 67108763` with FLINT's bivariate resultant: `deg R_01 = deg R_02 = 30164`, affine gcd degree 24262, the multiplicity at each of the 12 affine special points equal to its λ, non-special part of degree 0, so `D_p = 27184` | `g1e_upper.py <tensor file> > g1e_upper.out`; about 2.5 min |

Reruns from this folder (6 December 2026; Python 3, python-flint 0.9.0, gmpy2, SymPy 1.14.0):
`qalpha_pock.out` and `verify_ecpp.out` byte-identical; `g1e_chains.out`, `g1e_upper.out` and `g1e_table1.out`
identical except for the timings (13 s, 138 s and 307 s here). `gen_cert.py` was not rerun.

Not here: other small programs of the same session (constants of Theorems P, P′; the forced-class number checks; the
algebra of the M3-12 paper's Proposition 5.5; the slope list and tensor degrees of G1E), which were not kept.
