# rev_108f: own sign prediction at p2proof's reference points (both sheets). Written with Claude (an AI model).
import sys; sys.path.insert(0, '.')
import mypts
from mypts import pari
orig = mypts.build
def mk(Xp, Xq, sheet):
    def b2(r, s, d, m0, m1):
        B = orig(r, s, None, ('0', '0'), (0, 0)); I = B['I']; a, b = B['a'], B['b']
        X = pari(Xp) + pari(Xq)*I
        q = (2*a*a*X + 2*b*b)*(2*a*a + 2*b*b*X)
        rt = pari.nfroots(pari.nfinit(pari('z^2+1')), pari('y^2') - pari.lift(q))
        B['X'] = X; B['w'] = sheet*pari.Mod(rt[0], pari('z^2+1')); return B
    return b2
for Xp, Xq, sh in (('193/49', '158/7', 1), ('193/49', '158/7', -1)):
    mypts.build = mk(Xp, Xq, sh)
    B = mypts.build(2, 1, None, None, None)
    pr = mypts.predict(B, 2, 1)
    print(Xp, Xq, sh, [(p['sgn'], p['absval'], p['pred']) for p in pr['places']])
