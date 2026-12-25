# degenerate images in terms of G_f := image of (x, V) = (i, +2N). Written with Claude (an AI model), agent B1. Tier D.
import sys; sys.path.insert(0, '.')
from fside_id import *
def run(r, s):
    d, EW, ES, R = setup(r, s)
    Gf = R(I, 2*d['N'])
    d, ES, G, out = ident(r, s, K=2, G=Gf)
    cG = [conjz(z) for z in Gf]
    m = pari.sqrtint(-ES[3]); Ts = [[0], [0, 0], [m, 0], [-m, 0]]
    rel = [(x, y, j) for x in range(-2, 3) for y in range(-2, 3) for j in range(4) if eq(ES, cG, lin(ES, (x, y), Gf, Ts[j]))]
    rk = pari.ellrank(ES); G0 = list(rk[3][0])
    rel0 = [(x, y, j) for x in range(-3, 4) for y in range(-3, 4) for j in range(4) if eq(ES, G0, lin(ES, (x, y), Gf, Ts[j]))]
    return d, out, rel, rel0
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        r, s = map(int, arg.split('+'))
        d, out, rel, rel0 = run(r, s)
        print(arg, 'a,b =', d['a'], d['b'], {('x=i^%d' % k[0], k[1]): v for k, v in out.items()}, 'conj Gf =', rel, ' G_Q =', rel0)
