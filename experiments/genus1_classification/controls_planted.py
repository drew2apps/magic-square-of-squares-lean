"""Written by an AI model (g1e), not read by a person.

Planted and null controls for line_cert.py (the certificate logic, not the real tensors).

PLANTED: nine fake 'tensors' N_i = c_i Q + g^2 G_i + g h H_i + h^2 K_i (x, y, u), g = y - x^2 - 1/2*... (a conic
not among the special lines), h = the tangent-lift equation of g = 0 (h = g_y u + g_x), Q, G, H, K random integer
polynomials (u-degree up to 24).  Along the tangent lift of g = 0 the rows (N; a; b) have rank <= 1, so the
conic's points on L must appear in the mod-p gcd as NON-special roots and the certificate must FAIL.
NULL: the same with the planted terms replaced by random polynomials: no curve is planted; the certificate must
not report non-special roots.

usage: python3 controls_planted.py [c1 c0]
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint  # noqa: E402
import g1e_lib as L  # noqa: E402
import line_cert as LC  # noqa: E402

C3 = flint.fmpz_mpoly_ctx.get(('x', 'y', 'u'), 'lex')
x, y, u = C3.gens()


def rand_poly(rnd, dxy, du, lo=-3, hi=3):
    terms = {}
    for i in range(dxy + 1):
        for j in range(dxy + 1 - i):
            for k in range(du + 1):
                c = rnd.randint(lo, hi)
                if c:
                    terms[(i, j, k)] = c
    return C3.from_dict(terms)


def rows_from_polys(Ns, c1, c0):
    """(N, a, b) restricted to y = c1 x + c0, in the format of g1e_lib.rows_on_line."""
    X1 = flint.fmpz_mpoly_ctx.get(('x',), 'lex')
    out = ([], [], [])
    for Nn in Ns:
        a = Nn.derivative('x') + u * Nn.derivative('y')
        b = Nn.derivative('u')
        for slot, P in enumerate((Nn, a, b)):
            d = {}
            for (i, j, k), c in P.to_dict().items():
                d.setdefault(k, {})
                d[k][(i, j)] = d[k].get((i, j), 0) + int(c)
            res = {}
            for k, dd in d.items():
                poly = flint.fmpz_poly([])
                for (i, j), c in dd.items():
                    poly += c * flint.fmpz_poly([0] * i + [1]) * flint.fmpz_poly([c0, c1]) ** j
                res[k] = poly
            out[slot].append(res)
    return out


def main():
    c1, c0 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (7, 3)
    rnd = random.Random(424242)
    g = y - x * x - 5                       # conic y = x^2 + 5 (not a special line)
    h = g.derivative('y') * u + g.derivative('x')
    Q = rand_poly(rnd, 2, 24)
    for mode in ('PLANTED', 'NULL'):
        Ns = []
        for i in range(9):
            ci = rnd.randint(1, 9)
            G, H, K = rand_poly(rnd, 1, 22), rand_poly(rnd, 1, 22), rand_poly(rnd, 1, 22)
            if mode == 'PLANTED':
                Ns.append(ci * Q + g * g * G + g * h * H + h * h * K)
            else:
                Ns.append(ci * Q + rand_poly(rnd, 3, 24))
        rows = rows_from_polys(Ns, c1, c0)
        out = LC.certify_rows(rows, c1, c0, LC.P_DEFAULT, LC.make_Cs(9, 1))
        mp = out.get('modp', {})
        # the planted conic meets L where x^2 + 5 = c1 x + c0
        print('%s: line y = %d x + %d; planted conic meets L at the roots of x^2 - %d x + %d' % (mode, c1, c0, c1,
                                                                                               5 - c0))
        print('  mod-p gcd: affine degree %s, non-special part degree %s, factors %s, roots %s' % (
            mp.get('deg_gcd_affine'), mp.get('nonspecial_degree_modp'), mp.get('nonspecial_factors_modp'),
            mp.get('nonspecial_roots_modp')))
        p = LC.P_DEFAULT
        conic = flint.nmod_poly([(5 - c0) % p, (-c1) % p, 1], p)
        print('  conic polynomial factors mod p: %s, roots %s' % ([(f.degree(), m) for f, m in conic.factor()[1]],
                                                                  sorted(int(r) for r, m in conic.roots())))
        print('  VERDICT: %s' % out['verdict'])


if __name__ == '__main__':
    main()
