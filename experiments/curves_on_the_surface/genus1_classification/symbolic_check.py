"""Written by an AI model (g1e), not read by a person.

symbolic_check.py -- a cross-check of Lemma D (G1E.md sec. 5.2) at the three special points with constant
coordinate, x = 0, 1, -1: the minors M_j(x, u; c) of the GENERIC line L_c : y = c(x - 2) + 5 are computed with c as a
variable (modulo a 62-bit prime q, as nmod_mpoly in (x, c, u)), and the claim of the specialisation argument is
checked directly: every coefficient of u^i x^a (a polynomial in c) below the reference region vanishes.
This is EVIDENCE (modulo q), not part of the proof; the proof is Lemma D + the 240 exact specialisations.

usage: python3 symbolic_check.py [j [POINT,POINT,...]]   (j = minor index, default 0; optional list of points)
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint  # noqa: E402
import g1e_lib as L  # noqa: E402
import line_cert as LC  # noqa: E402

Q = (1 << 62) - 57          # prime


def main():
    j = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    t0 = time.time()
    ctx = flint.nmod_mpoly_ctx.get(('x', 'c', 'u'), ordering='lex', modulus=Q)
    x, c, u = ctx.gens()
    one = ctx.from_dict({(0, 0, 0): 1})
    y = c * (x - 2) + 5
    X = x ** 3 - x
    Y = y ** 3 - y
    dX = 3 * x ** 2 - 1
    dY = 3 * y ** 2 - 1
    xp = [one]
    yp = [one]
    for _ in range(80):
        xp.append(xp[-1] * x)
        yp.append(yp[-1] * y)
    Xp = [one]
    Yp = [one]
    for _ in range(13):
        Xp.append(Xp[-1] * X)
        Yp.append(Yp[-1] * Y)
    T = L.Tensors('pp')
    rows = [[], [], []]
    for i in range(T.nt):
        Nn, aa, bb = ctx.from_dict({}), ctx.from_dict({}), ctx.from_dict({})
        for k in range(25):
            q = T.Q[i][k]
            Qv = ctx.from_dict({})
            Qx = ctx.from_dict({})
            Qy = ctx.from_dict({})
            for (a, b), cf in q.items():
                cf %= Q
                Qv += cf * xp[a] * yp[b]
                if a:
                    Qx += (cf * a % Q) * xp[a - 1] * yp[b]
                if b:
                    Qy += (cf * b % Q) * xp[a] * yp[b - 1]
            al, be = L.ALPHA[k], L.BETA[k]
            W = Xp[al] * Yp[be]
            Wx = al * Xp[al - 1] * dX * Yp[be] if al else ctx.from_dict({})
            Wy = be * Yp[be - 1] * dY * Xp[al] if be else ctx.from_dict({})
            A = W * Qv
            Ax = Wx * Qv + W * Qx
            Ay = Wy * Qv + W * Qy
            e = 24 - k
            Nn += A * u ** e
            aa += Ax * u ** e + Ay * u ** (e + 1)
            if e:
                bb += e * A * u ** (e - 1)
        rows[0].append(Nn)
        rows[1].append(aa)
        rows[2].append(bb)
    print('rows (generic line, mod q): %.0f s; terms of N_1: %d' % (time.time() - t0, len(rows[0][0])), flush=True)
    C = LC.make_Cs(T.nt, LC.SEED_DEFAULT)[j]
    G = [[sum((C[i][cc] % Q) * rows[r][i] for i in range(T.nt)) for cc in range(3)] for r in range(3)]
    M = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1]) - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
         + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
    print('minor M_%d over F_q[x, c, u]: degrees %s, %d terms, %.0f s' % (j, M.degrees(), len(M), time.time() - t0),
          flush=True)
    # reference regions from the specialisation file of generic_cert at the first slope c = -2
    ref = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_spec', 'spec_c-2.json')))['data']
    ctx4 = flint.nmod_mpoly_ctx.get(('x', 'c', 'u', 'w'), ordering='lex', modulus=Q)
    X4, C4, U4, W4 = ctx4.gens()
    Md = M.to_dict()
    # x-homogenised (degree 233) and u-homogenised (degree 71) versions, in 4 variables
    Mxh = ctx4.from_dict({(a, cc, i, L.DEGX - a): v for (a, cc, i), v in Md.items()})
    del Md
    one4 = ctx4.from_dict({(0, 0, 0, 0): 1})
    pts = {
        'x=0': ((0, 1), 'uinf'), 'x=1': ((1, 1), 'uinf'), 'x=-1': ((-1, 1), 'uinf'),
    }
    # x_s = P(c)/Q(c) as pairs of polynomials in C4 (pencil y = c(x - 2) + 5)
    for k in (0, 1, -1):
        pts['y=%d' % k] = ((2 * C4 + k - 5, C4), ('u', 0, 1))
    for k in (0, 2, -2):
        pts['x+y=%d' % k] = ((k - 5 + 2 * C4, 1 + C4), ('u', -1, 1))
    pts['alpha=0'] = ((5 - 2 * C4, 1 - C4), ('u', 1, 1))
    pts['alpha=beta'] = ((2 * C4 - 3, C4 - 1), ('u', 1, 1))
    pts['alpha=-beta'] = ((2 * C4 - 7, C4 - 1), ('u', 1, 1))
    extra = {'x+y=0': [('u', 1, 1)], 'alpha=0': [('u', -1, 1)], 'alpha=beta': [('u', 5 * C4 - 6, C4 - 2)],
             'alpha=-beta': [('u', C4 + 4, 8 - 3 * C4)]}

    def region_ok(sup_iter, cont, chain):
        bad = 0
        seen = False
        for (a, b) in sup_iter:
            aa = a - cont
            inside = aa >= 0
            if inside and b < chain[0][1]:
                for (x1, y1), (x2, y2) in zip(chain, chain[1:]):
                    if y2 <= b <= y1:
                        inside = (aa - x1) * (y1 - y2) >= (x2 - x1) * (y1 - b)
                        break
            bad += not inside
            seen |= (a == cont)
        return bad, seen

    def asP(v):
        return v if not isinstance(v, int) else v * one4

    only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    for nm in list(pts) + ['inf']:
        if only and nm not in only:
            continue
        if nm == 'inf':
            # xi^233 M(1/xi, u): swap x <-> w in the x-homogenised form, then x = 1
            Mloc = Mxh.compose(one4, C4, U4, X4)                 # x -> 1, w -> xi (written X4)
            centres = [('curve',)]
        else:
            (P, Qd), cen = pts[nm]
            Mloc = Mxh.compose(asP(P) + asP(Qd) * X4, C4, U4, asP(Qd))   # Q^233 M(P/Q + e, u), e written X4
            centres = [cen] + extra.get(nm, [])
        sups_ok = []
        for ci, ce in enumerate(centres):
            if ce == 'uinf':
                Dd = Mloc.to_dict()
                sup = {(a, L.DEGU - i) for (a, cc, i, w), v in Dd.items() if int(v)}
            elif ce[0] == 'curve':
                # u = c + (5 - 2c) xi + t
                Mc = Mloc.compose(X4, C4, C4 + (5 - 2 * C4) * X4 + U4, W4)
                sup = {(a, i) for (a, cc, i, w), v in Mc.to_dict().items() if int(v)}
            else:
                R_, S_ = asP(ce[1]), asP(ce[2])
                Muh = ctx4.from_dict({(a, cc, i, L.DEGU - i): v for (a, cc, i, w), v in Mloc.to_dict().items()})
                Mc = Muh.compose(X4, C4, R_ + S_ * U4, S_)        # S^71 M(., R/S + t)
                sup = {(a, i) for (a, cc, i, w), v in Mc.to_dict().items() if int(v)}
            cont = ref[nm]['content'][j]
            chain = ref[nm]['centres'][ci]['minors'][j]['chain']
            bad, seen = region_ok(sup, cont, chain)
            sups_ok.append((bad, seen))
        print('  %-12s generic support outside the reference region (per centre): %s; content %d attained: %s (%.0f s)'
              % (nm, [b for b, s in sups_ok], ref[nm]['content'][j], all(s for b, s in sups_ok), time.time() - t0),
              flush=True)


if __name__ == '__main__':
    main()
