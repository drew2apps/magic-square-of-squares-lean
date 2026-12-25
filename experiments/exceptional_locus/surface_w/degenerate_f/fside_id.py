# identify the 8 degenerate images as alpha*G + T on the short model. Written with Claude (an AI model), agent B1. Tier D.
import sys; sys.path.insert(0, '.')
from fside import *
def ident(r, s, K=3, G=None):
    d, EW, ES, R = setup(r, s)
    a, b, N = d['a'], d['b'], d['N']
    m2 = -ES[3]; m = pari.sqrtint(m2) if pari.issquare(m2) else None
    pts = {}
    for k in range(4):
        for sg in (1, -1):
            if k == 0 and sg == 1: pts[(k, sg)] = [0]; continue
            if k == 0 and sg == -1: continue
            pts[(k, sg)] = R(I**k, sg*2*N)
    pts[(0, -1)] = add(ES, pts[(2, 1)], pts[(2, -1)])
    if G is None:
        rk = pari.ellrank(ES); G = list(rk[3][0]) if len(rk[3]) else None
    Ts = [[0], [0, 0], [m, 0], [-m, 0]]
    out = {}
    for key, P in pts.items():
        hit = []
        for x in range(-K, K+1):
            for y in range(-K, K+1):
                for j, T in enumerate(Ts):
                    Q = lin(ES, (x, y), G, T)
                    if eq(ES, P, Q): hit.append((x, y, j))
        out[key] = hit
    return d, ES, G, out
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    d, ES, G, out = ident(r, s)
    print(d, 'G', G)
    for k, v in out.items(): print('x = i^%d, V sign %+d :' % k, v)
    cG = [conjz(z) for z in G]; print('conj G = G (G rational)')
