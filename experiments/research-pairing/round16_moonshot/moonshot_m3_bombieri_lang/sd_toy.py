"""Written by an AI model, not read by a person.

Test of sd_common.py on an arrangement with a known answer: the complete quadrilateral (six lines through the
pairs of four general points) with weight 2 on every line.  Its orbifold Chern numbers are c_1^2 = 0, c_2 = 0;
the pair is the quotient of an abelian surface by a crystallographic group whose linear part is the reflection
group G(4,2,2) of order 16 (six mirrors, invariants of degrees 4 and 4; quoted from memory).  So the invariant
symmetric differentials are the invariant polynomials: dim H_m = m/4 + 1 if 4 | m, and 0 otherwise.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_toy.py
Needs numpy and gcc.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sd_common as sd                                            # noqa: E402

quad = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, -1), (1, 0, -1)]
G = [[1, 2, 3], [2, 5, 11], [3, 7, 17]]                           # a general change of coordinates
lines = sd.transform(quad, G)
ok = all(l[2] % sd.PRIME != 0 for l in lines)
out = ['lines after the change of coordinates: %s' % lines]
for m in range(1, 9):
    pr = sd.Problem(lines, m)
    dim, _ = pr.solve()
    want = m // 4 + 1 if m % 4 == 0 else 0
    out.append('m = %d: unknowns %d, dimension modulo %d: %d (expected %d)' % (m, pr.ncols, sd.PRIME, dim, want))
    ok &= (dim == want)
print('\n'.join(out))

# Twisted piece: T = all six lines.  The corresponding semi-invariants of G(4,2,2) (every reflection acts by -1)
# are the Jacobian of the two basic invariants (degree 6, the product of the six mirrors) times the invariants:
# expected dimension 1 for m = 6, 2 for m = 10, 0 for m = 1..5, 7, 8, 9.
ok2 = True
out2 = []
for m in range(1, 11):
    pr = sd.Problem(lines, m, T=range(6))
    dim, _ = pr.solve()
    want = {6: 1, 10: 2}.get(m, 0)
    out2.append('T = all six lines, m = %d: unknowns %d, dimension %d (expected %d)' % (m, pr.ncols, dim, want))
    ok2 &= (dim == want)
print('\n'.join(out2))
print('# matches' if ok and ok2 else '# DIFFERS')
