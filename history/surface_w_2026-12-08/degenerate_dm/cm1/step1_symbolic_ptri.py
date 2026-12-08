# Written with Claude (an AI model). Tier D. Over Q(i)(t) (r = t, s = 1): is P_tri = 2*unit*G + T, with
# G = image of the degenerate point x = i (sigma in (1+i)Q) on S? (S: y^2 = x^3 + A x, E_n -> S by lam = 1+i.)
import sys
sys.argv = ['x', '0']
sys.path.insert(0, '.')
from step3_symbolic import *
n = s1*s2*ab
print('A_S / (-n^2) =', AS/(-n**2))
lam = 1 + W
c = s1**2 + s2**2; la = s1**2 - s2**2; lb = 2*s1*s2
Ptri = [c**2/4, c*(la**2 - lb**2)/8]
assert Ptri[1]**2 == Ptri[0]**3 - n**2*Ptri[0]
PtriS = [lam**2*Ptri[0], lam**3*Ptri[1]]
assert oncurve(PtriS)
G = deg_point(W, 1)
T = [[0], [P(0), P(0)], [2*W*ab*m, P(0)], [-2*W*ab*m, P(0)]]
units = {'1': lambda X: X, '-1': neg, 'i': iS, '-i': lambda X: neg(iS(X))}
for un, f in units.items():
    for k in [1, 2]:
        Q = mul(f(G), k)
        for ti, Tt in enumerate(T):
            if str(add(Q, Tt)) == str(PtriS) or (len(add(Q, Tt)) > 1 and add(Q, Tt)[0] == PtriS[0] and add(Q, Tt)[1] == PtriS[1]):
                print('P_tri =', k, '*', un, '* G + T[%d]' % ti)
# also: is G itself (up to unit/torsion) on E_n(Q)? i.e. is u*G + T fixed by complex conjugation for some unit u, T
def conj(X):
    if len(X) == 1: return X
    return [P.subst(P.lift(X[0]), 'w', -P('w'))*P(1) if False else P.Mod(P.subst(P.lift(X[0]), 'w', -P('w')), P('w^2+1')),
            P.Mod(P.subst(P.lift(X[1]), 'w', -P('w')), P('w^2+1'))]
for un, f in units.items():
    for ti, Tt in enumerate(T):
        Q = add(f(G), Tt)
        if len(Q) > 1 and conj(Q)[0] == Q[0] and conj(Q)[1] == Q[1]:
            print('rational point:', un, '* G + T[%d]' % ti, '; x on E_n =', Q[0]/lam**2)
