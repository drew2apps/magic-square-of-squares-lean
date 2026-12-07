# Supplement to "Curves of genus at most one on the surface of 3×3 magic squares of squares" (v4)

Independent recomputation of the large computations in the paper, and the short programs behind Appendices A and C.
These programs were written separately from the programs cited in the paper and share no code with them. They use
only Python 3 (integers and `fractions`) and NumPy, except `eta1check.py`, which also uses SymPy to expand one small
polynomial. The folder also holds the output of a rerun of the repository's `check_more.py` (SymPy) for
Computation 3.2, kept as a second, independent check.

## Input

The tensors are read from the repository at commit `5322aec9036da2e8e88cdb1e300ac5bc059c0f1d`:

    experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json
    SHA-256 5f7b4a7c29d571491b01251af45932cadddef6e846efffbf7fbd4de9ff0639f5

Check it first:

    sha256sum experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json

The file is one line of text followed by a JSON object; the programs here skip the first line.

The matrices C_0, C_1, C_2 are drawn inside `minors.py` with `random.Random(20261202)`, entry by entry,
C_0 first, each row in turn, entries in [-9, 9]; the tensors are `pp_1`, ..., `pp_9` in that order.

## Programs

| file | what it does |
|---|---|
| `minors.py` | Shared module. Restricts the nine tensors to the line y = c1·x + c0 and computes the minors M_0, M_1, M_2 exactly (bidegree (233, 71)), with Kronecker substitution on Python integers. |
| `local.py` | Computation 4.8 (lower side). At each of the 13 special points and its centres: the content γ, the Newton chain of each minor, and λ = 71(γ_0 + γ_j) + Σ 2·covol of the union. Prints Table 1 and the sum of min λ. |
| `modp.py` | Computation 4.9 (upper side). Evaluates M_0, M_1, M_2 modulo p at 33087 consecutive x, takes the resultants in u by Euclid, interpolates R_01 and R_02 (self-checked at 3 random points against a Sylvester determinant), takes their gcd, and finds the multiplicity of each affine special point. |
| `special_lines_check.py` | Computation 5.2 (Table 3). For each of the 13 special lines: n, b, r, the number of components and their genus, by exact F_2 linear algebra. |
| `parity_table.py` | Table 5 (Appendix C). For each special line, the points P with v_P ≠ 0 and their parity vectors; ends with the same n, b, r and genus as Table 3. |
| `resorders.py` | Table 2. Orders of R_01 and R_02 themselves (not only of their gcd) at each affine special point, modulo p; with the lower bounds λ these show the Newton bounds are exact on the reference line. |
| `symcheck.py` | Appendix A.1. Checks A_{24−k}(x,y) = A_k(y,x) and A_k(−x,−y) = A_k(x,y) for all nine tensors. |
| `eta1check.py` | Appendix A.3. Checks that `pp_1` is a constant multiple of ω_4^6, with ω_4 the 4-differential of the companion paper. |
| `regtriple.py` | Appendix A.4. The criterion along the exceptional lines over the five affine triple points (least t-degree of each S_K). With `--dump FILE` it also writes the low-degree coefficients of `pp_2` at the origin. |
| `reglines.py` | Appendix A.2, A.5, A.6, A.7. The criteria along x = c, y = c, x + y = c, the line at infinity and the exceptional lines over the three points at infinity. |
| `regcontrols.py` | Appendix A.8. Negative controls: changes one coefficient of one tensor and reports which criteria fail; every criterion except those along x = c and y = c (which hold by construction, Lemma A.1) fails for some change. |

## Commands and expected output

Run from this folder, with `TENSORS` the path to the tensor file above. Times are from one cloud
machine core and are indicative only.

    python3 -I local.py TENSORS -2           # about 1 min
    python3 -I local.py TENSORS -3 7         # about 2 min
    python3 -I local.py TENSORS 101 -9       # about 4 min
    python3 -I local.py TENSORS 13 -50       # about 4 min
    python3 -I local.py TENSORS -277         # about 4.5 min

(Several slopes may be given in one call; the times are for the whole call.)

Each slope prints the 13 rows of Table 1 (γ, λ and the Newton chains, equal for M_1 and M_2) and ends
with `sum of min lambda = 27184`. The λ values are 2809 (x=0, y=0, x+y=±2), 2539 (x=±1, y=±1),
2565 (x+y=0), 295 (α=0), 5 (α=±β) and 2922 (β=0).

    python3 -I modp.py TENSORS -2 67108763   # about 4 min  -> outputs/upper_c-2.txt
    python3 -I modp.py TENSORS -2 67108859   # about 3 min  -> outputs/upper_c-2_p67108859.txt
    python3 -I modp.py TENSORS 7 67108763    # about 3 min  -> outputs/upper_c7.txt

Expected, for each of the three: `deg R01 = deg R02 = 30164`, affine gcd degree 24262, D_p = 24262 + 2922 = 27184, the
multiplicity at each affine special point equal to its λ, and non-special part of degree 0.

(The bound is deterministic: Lemma 4.4 holds for every prime at which the specialised resultant is non-zero. The
second prime and the second slope are extra checks, not used in the proof.)

    python3 -I special_lines_check.py        # under 1 s

Expected: corner cells genus 17 (4 components), edge cells genus 5 (8), centre genus 1 (16),
α=0 and β=0 genus 0 (64), α=±β genus 5 (16), as in Table 3.

    python3 -I parity_table.py              # under 1 s   -> outputs/parity_table.txt

Expected: the same n, b, r and genus as Table 3 for each line.

    python3 -I resorders.py TENSORS -2 67108763   # about 9 min -> outputs/resorders_c-2.txt

Expected: ord R01 = ord R02 = ord gcd = λ at each of the 12 affine special points; each sum 24262; order 2922 at
infinity.

Appendix A (regularity, Computation 3.2):

    python3 -I symcheck.py TENSORS          # about 1 s   -> outputs/symcheck.txt
    python3 -I eta1check.py TENSORS         # about 1 s   -> outputs/eta1check.txt
    python3 -I regtriple.py TENSORS --dump outputs/regtriple_dump.txt
                                            # about 1 min -> outputs/regtriple.txt
    python3 -I reglines.py TENSORS          # about 1 min -> outputs/reglines.txt
    python3 -I regcontrols.py TENSORS       # about 5 min -> outputs/regcontrols.txt

Expected: `swap True neg True` for each tensor; `ratio lhs/rhs constant: True`; `all conditions hold` from both
`regtriple.py` and `reglines.py`; and, from `regcontrols.py`, a list of eight changes in which every criterion other than
those along x = c and y = c fails at least once, while the unchanged `pp_1` passes.

Computation 3.2 was also rerun on 6 December 2026 with the repository's own program at the pinned commit
(not part of this folder):

    cd experiments/curves_on_the_surface/genus1_bound/r17check
    python3 -I check_more.py ../../round17/round17_tensor_scan/new20_exact.json \
                             ../../round17/round17_tensor_scan/new24_exact.json   # about 10 min

Expected: for each of `pp_1`, ..., `pp_9`, `True` on the nine cell lines, at the five affine triple points, at the
three triple points at infinity and along the line at infinity, and at the end `all positive items pass: True` and
`negative control fails (expected): True`. Output: `outputs/check_more_rerun.txt`.

The files in `outputs/` are the outputs of these runs on 6 December 2026. In the paper the slopes
−2, −3, 7, −9, 13, −50, 101 and −277 are the ones recomputed here; every one gives 27184.

## Hashes (SHA-256)

    d3492101a859346341b2951843827f1fc7223958e832cd5db98de9f0ea8738e6  eta1check.py
    362869943a8e733d09ab200bae1bc08614cd919dddaa5c63bef886ded9113a58  local.py
    139be9c1243ba701463aca346dba378fe50c85a26c7265edd1f6ba7a8a9026eb  minors.py
    8a647f988b83f956ea3428165c262bb5fc106828deb58334cf312895c713b0eb  modp.py
    8696de192b9c06f0646b08175114df7830e97573e7de987f695c3fc859d490ae  parity_table.py
    d2de555ee0ccadefd83d6b3cde69b7fd2894df4b6db644ddeff5caf59f8e6428  regcontrols.py
    655c99759074f09d45bf4b5cf293e5872181b041b77c3ee84b3b8411011460fa  reglines.py
    839253103939f40340100712c8139cecf9cb39352c283b832776890f7271567d  regtriple.py
    71cf50e43be1f43234e701d58530b37e9c5b17f7447e6d9f242093bd9ba90dd6  resorders.py
    803be202d70432ad815a3ce1f2f942d1d32d67ee7c912112f82a5c78e43a7dbc  special_lines_check.py
    670833d1d1cc896d26b14cb4c4a71d678129de3f0f883c176762ec1947df686b  symcheck.py
    d21b5aae849a67843ca2ece99655e83aef9c92f64a34eaf14a445c021e844601  outputs/check_more_rerun.txt
    8a61be881b28697b36ac04529ef53abc7db2a619e78d4eed83595eac4462d058  outputs/eta1check.txt
    bd121aef633469a3c26deb10d5a70a732ae8c8e7e19026ca481460e66ae03fa6  outputs/lower_-2.txt
    3f0dd24d88972847fc468a8c18435212d3ba9e6d071bdb32311c91a96706566c  outputs/lower_-277.txt
    6de6e26296940a7049f7e789140fd0b796e09d32ce28101f9680d80d48978dbc  outputs/lower_-3_7.txt
    df677a93f607cdf36068827d28af5cc7a6c50e10c067a0b9ab69fcd9799bb600  outputs/lower_101_-9.txt
    edc42d2b9337735c64f8ea0b2840873d6321e5a86f03845a192083942595029e  outputs/lower_13_-50.txt
    c1caf46cc911792fccca9f781671ba47254a3eba4d0146c7979655ba1ef2463c  outputs/parity_table.txt
    221e938effb8af53842e34348891ab0086aca5cfcfc774102f8ab0dc64c29480  outputs/regcontrols.txt
    092fccdaafefe7c74f05a307ff23210eb899a3d6873e9f401ffc7fe7377b32e5  outputs/reglines.txt
    ba5921685c767cd91e7186a263fcd73aaadd036198d047913c4099438ee736ac  outputs/regtriple.txt
    af0bd4a740f76501ac3be66e3f2159a35cc1494fa321a47c7b8f1c2e8aa59def  outputs/regtriple_dump.txt
    2f1498bd4f1d7df007bab790149dccafa9182786eec188c1648bfe9a9a145939  outputs/resorders_c-2.txt
    1fb5117731b11f09603d81b38764e5855985343a929de305aaca2b33c7a88a99  outputs/special_lines.txt
    bc61ba40d52187043f3feabf845d7b0ff046b4343ce642a5ac1c1946d4d7a447  outputs/symcheck.txt
    4d74774f64da92982170f74d3da7230d471d87c003915748beb082152a3aff7a  outputs/upper_c-2.txt
    7bd6d728a4f641dbc3b40bf4114587652eb141cc95cb5fd3c2febc84bea01a5e  outputs/upper_c-2_p67108859.txt
    ef2c7a53313df105db1045656b875c9b74f7cf9c3298861362b16548ddbd41e5  outputs/upper_c7.txt

The same hashes are printed in §8.2 of the paper. README.md itself is not hashed there.
