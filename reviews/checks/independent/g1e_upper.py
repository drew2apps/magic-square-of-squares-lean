# Written with Claude (an AI model), 6 December 2026 (UTC), as an independent check (release 0.9.1).
# Own recomputation of Computation 4.7 (upper side) of the G1E paper (papers/genus-one/) at c* = -2 modulo p = 67108763: degrees of
# R_01, R_02 (FLINT's bivariate resultant in u), of their gcd, the multiplicity at each affine special point, and the
# degree of the non-special part. Usage: python3 -I -B g1e_upper.py <new24_exact.json>
import sys, json, random, time
from fractions import Fraction as Fr
import flint
t0 = time.time(); p = 67108763; c = -2
txt = open(sys.argv[1]).read(); txt = txt[txt.index('{'):]
T = json.loads(txt)['tensors']
C3 = flint.fmpz_mpoly_ctx.get(('x', 'y', 'u'), 'lex'); x, y, u = C3.gens()
X3 = x**3 - x; Y3 = y**3 - y
N = []
for i in range(1, 10):
    tot = C3.from_dict({})
    for k, Q in T['pp_%d' % i].items():
        k = int(k)
        q = C3.from_dict({(int(e.split(',')[0]), int(e.split(',')[1]), 0): int(cf) for e, cf in Q.items()})
        tot += X3**(12 - k // 2) * Y3**(12 - (24 - k) // 2) * q * u**(24 - k)
    N.append(tot)
A = [n.derivative('x') + u * n.derivative('y') for n in N]
B = [n.derivative('u') for n in N]
rnd = random.Random(20261202)
Cs = [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(9)] for _ in range(3)]
C2 = flint.fmpz_mpoly_ctx.get(('x', 'u'), 'lex'); X, U = C2.gens()
rows = [[q.compose(X, c * (X - 2) + 5, U, ctx=C2) for q in R] for R in (N, A, B)]
M = []
for Cm in Cs:
    G = [[sum((Cm[i][k] * rows[r][i] for i in range(9) if Cm[i][k]), C2.from_dict({})) for k in range(3)] for r in range(3)]
    M.append(G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1]) - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
             + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
Cp = flint.nmod_mpoly_ctx.get(('x', 'u'), modulus=p)
Mp = [Cp.from_dict({k: int(v) % p for k, v in m.to_dict().items()}) for m in M]
print('u-degrees mod p:', [m.degrees() for m in Mp], ' %.0f s' % (time.time() - t0), flush=True)
R = []
for j in (1, 2):
    r = Mp[0].resultant(Mp[j], 'u')
    d = r.to_dict()
    coeffs = [0] * (max(int(k[0]) for k in d) + 1)
    for k, v in d.items(): coeffs[int(k[0])] = int(v)
    R.append(flint.nmod_poly(coeffs, p))
    print('deg R_0%d = %d  (%.0f s)' % (j, R[-1].degree(), time.time() - t0), flush=True)
g = R[0].gcd(R[1])
print('affine gcd degree:', g.degree(), ' homogeneous D_p =', g.degree() + (33086 - max(R[0].degree(), R[1].degree())), '(if both R have degree 30164)')
cF = Fr(c)
specials = {'x=0': Fr(0), 'x=1': Fr(1), 'x=-1': Fr(-1), 'y=0': (2*cF-5)/cF, 'y=1': (2*cF-4)/cF, 'y=-1': (2*cF-6)/cF,
            'x+y=2': (2*cF-3)/(cF+1), 'x+y=-2': (2*cF-7)/(cF+1), 'x+y=0': (2*cF-5)/(cF+1), 'alpha=0': (2*cF-5)/(cF-1),
            'alpha=beta': (2*cF-3)/(cF-1), 'alpha=-beta': (2*cF-7)/(cF-1)}
rest = g; tot = 0
for nm, s in specials.items():
    r0 = s.numerator * pow(s.denominator, -1, p) % p
    lin = flint.nmod_poly([(-r0) % p, 1], p); mult = 0
    while rest.degree() > 0 and (rest % lin).is_zero(): rest = rest // lin; mult += 1
    tot += mult
    print('  %-12s x = %-8s multiplicity %d' % (nm, s, mult))
print('sum of affine multiplicities', tot, '; non-special part degree', rest.degree(), ' total time %.0f s' % (time.time() - t0))
