"""Written by an AI model, not read by a person.

End-to-end control of the elimination (cl_lib.line_gcd, cl_lib.fibre) on a planted example.
d = 6 polynomials of degree 24 in u,
    N_i = c_i Q + g^2 G_i + g h G'_i + h^2 G''_i,    g = y - x^2,   h = u - 2x,
with Q, G_i, G'_i, G''_i random modulo p.  Along the tangent lift of the parabola y = x^2 (g = h = 0) the three
rows N, a = N_x + u N_y, b = N_u are proportional to (c_i): rank 1.  So on every line the elimination must find
the two intersection points with the parabola, with u0 = 2 x0, rank <= 2, N != 0, and (generically) nothing else.
A second run with six random polynomials (no planted curve) must find nothing (gcd of degree 0).
Run from the repository root:  python3 -I experiments/research-pairing/round17_contracted_locus/cl_toy.py
Needs numpy, python-flint, cypari2, sympy.  Last line: # matches / # DIFFERS against cl_toy.txt.
"""
import random
import sys
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import cl_lib as cl                                                # noqa: E402

p = cl.P_A
x, y, u = sp.symbols('x y u')
out = []
ok = True


def rpoly(rnd, dxy, du):
    return sum(rnd.randrange(p) * x ** a * y ** b * u ** e for a in range(dxy + 1) for b in range(dxy + 1 - a)
               for e in range(du + 1))


def to_array(Ns, n):
    A = np.zeros((len(Ns), 25, n, n), dtype=np.int64)
    for i, N in enumerate(Ns):
        for (a, b, e), c in sp.Poly(sp.expand(N), x, y, u).terms():
            A[i, 24 - e, a, b] = int(c) % p
    return A


for planted in (True, False):
    rnd = random.Random(20261130 + planted)
    g = y - x ** 2
    h = u - 2 * x
    Q = rpoly(rnd, 2, 24)
    if planted:
        Ns = [rnd.randrange(1, p) * Q + g ** 2 * rpoly(rnd, 1, 22) + g * h * rpoly(rnd, 1, 22)
              + h ** 2 * rpoly(rnd, 1, 22) for _ in range(6)]
    else:
        Ns = [rpoly(rnd, 3, 24) for _ in range(6)]
    A = to_array(Ns, 8)
    for trial in range(2):
        c1, c0 = rnd.randrange(2, p), rnd.randrange(2, p)
        res = cl.line_gcd(A, c1, c0, p, rnd)
        gg = res['g']
        fac = gg.factor()[1] if gg.degree() > 0 else []
        desc = []
        good = True
        para = None
        for hh, mult in fac:
            pts, _ = cl.fibre(res, hh, p)
            desc.append((hh.degree(), mult, [(q['u'] if q.get('deg_u') != 1 else 'u0', q.get('rank'), q.get('N_zero'))
                                             for q in pts]))
            if planted:
                # the factor must divide x^2 - c1 x - c0 and the root must be u0 = 2 t
                import flint
                par = flint.nmod_poly([(-c0) % p, (-c1) % p, 1], p)
                good &= (par % hh).is_zero()
                pari = cl._pari()
                tt = pari.ffgen(pari.Pol([int(c) for c in hh.coeffs()][::-1], 'x') * pari.Mod(1, p), 't')
                good &= len(pts) == 1 and pts[0].get('deg_u') == 1 and pts[0]['u_obj'] == 2 * tt
                good &= pts[0]['rank'] <= 2 and not pts[0]['N_zero']
        if planted:
            good &= sum(hh.degree() for hh, _ in fac) == 2
        else:
            good &= gg.degree() == 0
        ok &= good
        out.append('%s, line %d: formal u-degrees of the three combinations %s, degrees of the two resultants %d, %d; '
                   'gcd of degree %d; factors (degree in x, multiplicity, [(u, rank, N = 0)]): %s; as expected: %s'
                   % ('planted parabola' if planted else 'no planted curve', trial + 1, res['degs'], res['deg01'],
                      res['deg02'], gg.degree(), desc, good))
        print(out[-1], flush=True)

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / 'cl_toy.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
