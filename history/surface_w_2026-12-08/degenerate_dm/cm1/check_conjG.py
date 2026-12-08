# Written with Claude (an AI model). Tier D. Check conj(G) = iG (+ torsion?) over Q(i)(t) in the symbolic model.
import sys
sys.argv = ['x', '0']
sys.path.insert(0, '.')
from step3_symbolic import *
G = deg_point(W, 1)
def conj(X):
    if len(X) == 1: return X
    return [P.Mod(P.subst(P.lift(X[0]), 'w', -P('w')), P('w^2+1')), P.Mod(P.subst(P.lift(X[1]), 'w', -P('w')), P('w^2+1'))]
cG = conj(G); assert oncurve(cG)
T = [[0], [P(0), P(0)], [2*W*ab*m, P(0)], [-2*W*ab*m, P(0)]]
for name, f in [('G', lambda X: X), ('-G', neg), ('iG', iS), ('-iG', lambda X: neg(iS(X)))]:
    for ti, Tt in enumerate(T):
        Q = add(f(G), Tt)
        if len(Q) > 1 and Q[0] == cG[0] and Q[1] == cG[1]: print('conj(G) =', name, '+ T[%d]' % ti)
# also the degenerate point x = -i (v = +q) image
print('image of x=-i (+):', 'equals iG' if str(deg_point(-W, 1)) == str(iS(G)) else 'not iG')
print('conj of base-point structure: AS rational?', P.lift(AS))
