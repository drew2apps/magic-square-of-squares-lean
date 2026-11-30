"""Written by an AI model, not read by a person.

Dimensions modulo a prime of the spaces H_m^T of orbifold symmetric differentials for the nine lines
E + i a + j b = 0 (i, j in {-1, 0, 1}) of the Lucas form of the 3x3 magic square (cells E + i a + j b); the
surface V of magic squares of squares is the (Z/2)^8-cover of this P^2 branched on the nine lines, and H_m^T is
the piece of the character T (an even subset of the lines) of the symmetric m-differentials regular on the
smooth locus of V.  See sd_common.py and MOONSHOT_M3.md, section 10.
Usage:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_nine.py [mmax]
(default mmax = 7; the trivial character and a list of other characters).  Needs numpy and gcc.
"""
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sd_common as sd                                            # noqa: E402

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
# E = Z0 - 3 Z1 - 5 Z2, a = Z1, b = Z2:  line of the cell (i, j):  Z0 + (i - 3) Z1 + (j - 5) Z2
LINES = [(1, i - 3, j - 5) for (i, j) in CELLS]


def tname(T):
    return '{' + ', '.join('(%d,%d)' % CELLS[k] for k in sorted(T)) + '}'


if __name__ == '__main__':
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    centre = CELLS.index((0, 0))
    corners = [CELLS.index(c) for c in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
    edges = [CELLS.index(c) for c in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    TS = [(), tuple(corners), tuple(edges), tuple(corners + edges)]
    out = []
    ok = True
    for T in TS:
        for m in range(1, mmax + 1):
            t0 = time.time()
            pr = sd.Problem(LINES, m, T=T)
            dim, K = pr.solve()
            out.append('T = %s, m = %d: N = %d, unknowns %d, dimension modulo %d: %d'
                       % (tname(T), m, pr.N, pr.ncols, sd.PRIME, dim))
            print(out[-1], '  [%.0f s]' % (time.time() - t0), file=sys.stderr, flush=True)
    print('\n'.join(out))
    print('# matches' if ok else '# DIFFERS')
