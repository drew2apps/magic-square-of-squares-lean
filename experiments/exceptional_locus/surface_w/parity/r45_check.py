# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# R4/R5: numeric local data of the closed-form Q-forms (both twists +-1) and global checks.
# Written with Claude (an AI model), agent RANKSTONES. Tier D (PARI).
import sympy as sp, pickle, random, math, sys, collections, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
sys.path.insert(0, 'inputs')
from cf46 import curves
r_, s_ = sp.symbols('r s')
Q = pickle.load(open('r45_qforms.pkl', 'rb'))
PQ = {k: (sp.Poly(A, r_, s_), sp.Poly(B, r_, s_)) for k, (A, B) in Q.items()}
def ev(P, R, S): return sum(int(c) * R**i * S**j for (i, j), c in P.terms())
def qcurves(R, S):
    out = {}
    for k, (PA, PB) in PQ.items():
        A, B = ev(PA, R, S), ev(PB, R, S)
        for sg in (1, -1): out[(k, sg)] = pari.ellinit([0, 0, 0, A, sg*B])
    return out
random.seed(int(sys.argv[1])); n = int(sys.argv[2]); R1 = int(sys.argv[3])
st2 = collections.Counter(); st3 = collections.Counter(); glob = collections.Counter(); bad = []
for _ in range(n):
    while True:
        R = random.randint(2, R1); S = random.randint(1, R - 1)
        if (R - S) % 2 and math.gcd(R, S) == 1: break
    C = qcurves(R, S); C.update(curves(R, S))
    a = R*R + 2*R*S - S*S; b = R*R - 2*R*S - S*S
    w2 = {k: int(pari.ellrootno(C[(k, 1)], 2)) * int(pari.ellrootno(C[(k, -1)], 2)) for k in ('M4a', 'M4c', 'M4e', 'M4b', 'M6')}
    k2 = 'r even' if R % 2 == 0 else 's even'
    st2[(k2, tuple(sorted(w2.items())))] += 1
    f3 = tuple((k, int(pari.elllocalred(C[(k, 1)], 3)[0])) for k in ('M4a', 'M4c', 'M4b', 'M4e'))
    st3[f3] += 1
    if R1 <= 400:
        wK = {k: int(pari.ellrootno(C[(k, 1)])) * int(pari.ellrootno(C[(k, -1)])) for k in ('M4a', 'M4c', 'M4e', 'M4b')}
        sab = 1 if a*b > 0 else -1
        R4 = wK['M4c'] * wK['M4e'] * sab; R5 = wK['M4a'] * wK['M4c'] * wK['M4b']
        glob[(R4, R5)] += 1
        if R4 != 1 or R5 != 1: bad.append((R, S))
print('2-adic pair products:', dict(st2))
print('conductor exponent at 3 (M4a, M4c, M4b, M4e):', dict(st3))
print('global (R4 = w(M4c/K) w(M4e/K) sign(ab), R5 = w(M4a/K) w(M4c/K) w(M4b/K)) counts:', dict(glob), 'violations', bad[:5])
