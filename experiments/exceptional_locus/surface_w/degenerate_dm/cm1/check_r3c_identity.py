# Written with Claude (an AI model). Tier D. Exact-height sanity checks of R3c on the 16 degenerate pairs (the
# Q(i)-points of Y): (1) sum_tau chi(tau) F_c(tau y) = 8 Psi_c(y); (2) at the 8 real ones, Psi_1 = Im(beta^2) h(G),
# Psi_i = -Re(beta^2) h(G), beta = alpha - (1+i)/2.
import sys, json
sys.path.insert(0, '.')
from hside import *
r, s = int(sys.argv[1]), int(sys.argv[2])
F = setup(r, s); S = F['S']
G = D_to_S(F, W, F['q']); iG = [-G[0], W*G[1]]; kap = D_to_S(F, P(1), -F['q'])
hh = lambda Pt: 0.0 if len(Pt) == 1 else float(P.ellheight(S, Pt))/2.0
def pair(A, B): return (hh(P.elladd(S, A, B)) - hh(A) - hh(B))/2.0
def cm(R, c): return R if (c == '1' or len(R) == 1) else [-R[0], W*R[1]]
def neg(R): return P.ellneg(S, R)
hG = hh(G)
deg = [D_to_S(F, x, sg*F['q']) for x in [P(1), P(-1), W, -W] for sg in [1, -1]]
pairs = [(R1, R2) for R1 in deg for R2 in deg if S_to_D(F, R1)[0]*S_to_D(F, R2)[0] == 1]
def Fc(R1, R2, c): return hh(P.elladd(S, R1, cm(R2, c))) - hh(R1) - hh(R2)
def Psi(R1, R2, c):
    return pair(R1, cm(R2, c)) - pair(R1, cm(kap, c))/2 - pair(kap, cm(R2, c))/2 + pair(kap, cm(kap, c))/4
maxdev = 0.0
for (R1, R2) in pairs:
    t1 = (R1, P.elladd(S, kap, neg(R2))); t2 = (P.elladd(S, kap, neg(R1)), R2); t3 = (P.elladd(S, kap, neg(R1)), P.elladd(S, kap, neg(R2)))
    for c in ('1', 'i'):
        lhs = Fc(*[R1, R2], c) - Fc(*t1, c) - Fc(*t2, c) + Fc(*t3, c)
        maxdev = max(maxdev, abs(lhs - 8*Psi(R1, R2, c)))
print('max |sum chi F - 8 Psi| over 16 pairs x 2 c:', maxdev)
# real ones: R2 = conj(R1)
def conjP(R): return R if len(R) == 1 else [P.Mod(P.subst(P.lift(R[0]), 'w', -P('w')), P('w^2+1')), P.Mod(P.subst(P.lift(R[1]), 'w', -P('w')), P('w^2+1'))]
for R1 in deg:
    R2 = conjP(R1)
    # find alpha in {0,1,i,1+i} and torsion with R1 = alpha G + T
    found = None
    for (a, b) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
        D_ = P.elladd(S, R1, neg(P.elladd(S, P.ellmul(S, G, a), P.ellmul(S, iG, b))))
        if len(D_) == 1 or int(P.ellorder(S, D_)) in (2,):
            found = (a, b); break
    beta = complex(found[0] - 0.5, found[1] - 0.5)
    print('alpha =', found, ' Psi_1/hG =', round(Psi(R1, R2, '1')/hG, 6), ' Im(beta^2) =', round((beta**2).imag, 6),
          ' Psi_i/hG =', round(Psi(R1, R2, 'i')/hG, 6), ' -Re(beta^2) =', round(-(beta**2).real, 6))
print('Psi at all 16 Q(i)-points of Y (in units of h(G)):')
vals = []
for (R1, R2) in pairs:
    vals.append((round(Psi(R1, R2, '1')/hG, 6), round(Psi(R1, R2, 'i')/hG, 6), 'real' if (len(R2) == len(conjP(R1)) and (len(R2) == 1 or (R2[0] == conjP(R1)[0] and R2[1] == conjP(R1)[1]))) else 'non-real'))
print(sorted(vals))
