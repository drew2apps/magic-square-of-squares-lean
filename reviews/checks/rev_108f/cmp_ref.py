# rev_108f: compare own Psi with p2proof's at p2proof's point X = 193/49 + 158/7 i (fibre 2+i). Written with Claude (an AI model).
import sys; sys.path.insert(0, '.')
import mypts
from mypts import pari
orig = mypts.build
def b2(r, s, d, m0, m1):
    B = orig(r, s, None, ('0', '0'), (0, 0))
    I = B['I']; a, b = B['a'], B['b']
    X = pari(193)/49 + pari(158)/7*I
    q = (2*a*a*X + 2*b*b)*(2*a*a + 2*b*b*X)
    nfi = pari.nfinit(pari('z^2+1'))
    rt = pari.nfroots(nfi, pari('y^2') - pari.lift(q))
    w = pari.Mod(rt[0], pari('z^2+1'))
    B['X'] = X; B['w'] = w
    return B
mypts.build = b2
o = mypts.run(2, 1, None, None, None)
print(o['psi'], o['arch'], o['ident'])
