"""Written by an AI model, not read by a person.

The six sextics attached to H_4 (trivial character; basis sd_basis_m4.txt).

The 6 x 5 matrix F(X, Y) of coefficients of the six quartic tensors has rank 5 at a general point; the vector
n = (n_1, ..., n_6) of its signed maximal minors spans the left kernel.  Each minor is (product of the nine
lines)^6 times a sextic S_i (sd_locus.py).  If a curve Gamma (not one of the nine lines) and a non-zero constant
vector c are such that (omega_1(Gamma'), ..., omega_6(Gamma')) is proportional to c along Gamma (this is what a
curve of genus 1 on V avoiding the nodes gives: every regular symmetric differential restricts to a constant
multiple of dz^4), then c lies in the image of F along Gamma, so  sum_i c_i n_i = 0  on Gamma:  Gamma is a
component of the sextic  sum_i (+-) c_i S_i = 0.
This script computes the six sextics exactly, checks that they are linearly independent (so the sextic is not
identically zero for any c), and prints their common zeros count indicator: the gcd of all six, and the
resultant-based count of the common points of S_1, S_2 on a line is not attempted.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_sextics.py
Needs cypari2.  About 20 seconds.
"""
import sys
from pathlib import Path

import cypari2

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
pari = cypari2.Pari()
pari.allocatemem(2000 * 10**6, silent=True)
X, Y, T = pari('X'), pari('Y'), pari('T')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LS = [1 + (i - 3) * X + (j - 5) * Y for (i, j) in CELLS]
PROD = pari(1)
for l in LS:
    PROD = PROD * l

rows = [pari(l) for l in (HERE / 'sd_basis_m4.txt').read_text().splitlines()[1:]]
rows = [r * pari.denominator(pari.content(r)) for r in rows]
ok = (len(rows) == 6)
sext = []
for skip in range(6):
    idx = [i for i in range(6) if i != skip]
    det = pari.matdet(pari.matrix(5, 5, [rows[i][j] for i in idx for j in range(5)]))
    q = pari.divrem(det, PROD**6, Y)
    ok &= (q[1] == 0)
    sext.append((-1)**skip * q[0])


def tdeg(P):
    return int(pari.poldegree(pari.subst(pari.subst(P, X, T * X), Y, T * Y), T))


out = ['total degrees of the six residual polynomials S_i: %s' % [tdeg(S) for S in sext]]
ok &= all(tdeg(S) == 6 for S in sext)
# n . F = 0
for j in range(5):
    ok &= (sum(sext[i] * rows[i][j] for i in range(6)) == 0)
out.append('sum_i S_i * (row i of F) = 0 identically: %s' % ok)
mons = [(a, b) for a in range(7) for b in range(7 - a)]
M = pari.matrix(6, len(mons), [pari.polcoef(pari.polcoef(S, a, X), b, Y) for S in sext for (a, b) in mons])
rk = int(pari.matrank(M))
out.append('rank of the six sextics in the 28-dimensional space of sextics: %d' % rk)
ok &= (rk == 6)
g = sext[0]
for S in sext[1:]:
    g = pari.gcd(g, S)
out.append('gcd of the six sextics has total degree %d' % (tdeg(g) if g != 0 else -1))
ok &= (tdeg(g) == 0)
with open(HERE / 'sd_sextics_m4.txt', 'w') as fh:
    fh.write('\\\\ Written by an AI model, not read by a person. The six sextics S_1..S_6 (affine X = a/L, Y = b/L, L = E+3a+5b).\n')
    for S in sext:
        fh.write(str(S / pari.content(S)) + '\n')
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
