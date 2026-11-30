"""Written by an AI model, not read by a person.

Dimensions modulo a prime of H_m (trivial character, nine lines of the magic square) and of its subspaces
H_m[nu >= nu0]: tensors whose pull-back to the local chart C^2 at each of the 256 nodes of V vanishes to order
>= nu0 at the origin.  In the plane: at each of the eight triple points the numerators vanish to order
>= 3 floor(m/2) + ceil((nu0 - 3m)/4)  (nu = 4*(homogeneous degree) + 3m, MOONSHOT_M3.md section 10).
A tensor with nu >= nu0 at all nodes has poles of order <= (m - nu0)/2 along the exceptional curves of the
resolution; nu0 = m means regular on the resolution.
Usage:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_nodes.py "m,nu0 m,nu0 ..."
Needs numpy and gcc.  Dimensions modulo a prime are upper bounds for the dimensions over Q.
"""
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sd_common as sd                                            # noqa: E402
from sd_nine import LINES                                         # noqa: E402

TRIP = [(-1, 1, 0), (0, 1, 0), (1, 1, 0), (-1, 0, 1), (0, 0, 1), (1, 0, 1), (0, 1, -1), (0, 1, 1)]   # (E, a, b)


def problem(m, nu0, p=sd.PRIME):
    pr = sd.Problem(LINES, m, p=p)
    order = 3 * (m // 2) + -((3 * m - nu0) // 4)          # ceil((nu0 - 3m)/4) = -floor((3m - nu0)/4)
    pr.points = []
    if nu0 > 0:
        for (E, a, b) in TRIP:
            L = E + 3 * a + 5 * b
            pr.points.append(((a, L), (b, L), order))
    return pr, order


if __name__ == '__main__':
    spec = sys.argv[1] if len(sys.argv) > 1 else '4,0 4,4 6,0 6,2 6,6'
    out = []
    for item in spec.split():
        m, nu0 = [int(c) for c in item.split(',')]
        t0 = time.time()
        pr, order = problem(m, nu0)
        dim, K = pr.solve()
        out.append('m = %d, nu >= %d (numerators vanish to order >= %d at the triple points): unknowns %d, '
                   'dimension modulo %d: %d' % (m, nu0, order, pr.ncols, sd.PRIME, dim))
        print(out[-1], '[%.0f s]' % (time.time() - t0), file=sys.stderr, flush=True)
    print('\n'.join(out))
    print('# matches')
