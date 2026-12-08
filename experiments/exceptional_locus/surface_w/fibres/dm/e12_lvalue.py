# Written with Claude (an AI model). (13,10) and the other fibres where E12: y^2 = C1 C2 (or E34: y^2 = C3 C4) has PARI
# rank bounds [0,2]: PARI's numerical analytic rank (ellanalyticrank; L(E,1) != 0 gives rank 0 by Kolyvagin and
# modularity), then all rational points of the quartic listed (count = torsion order) and tested in the five forms.
# The curve y^2 = C1 C2 at (r,s) is 2-isogenous to the census curve 'w*f0*f8' of the ratio (|s1+s2|, |s1-s2|).
import os, sys, math, json, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import params, five
from fractions import Fraction as Fr
P = cypari2.Pari(); P.allocatemem(4 * 10 ** 9, silent=True)
def issq(q): q = Fr(q); return q >= 0 and math.isqrt(q.numerator) ** 2 == q.numerator and math.isqrt(q.denominator) ** 2 == q.denominator
out = {}
for (r, s, pair) in ((13, 10, 'C1C2'), (8, 7, 'C1C2'), (12, 7, 'C3C4'), (13, 8, 'C3C4')):
    s1, s2, A, B, N, M = params(r, s)
    F = {'C1C2': '(%d*x^2+%d)*(%d*x^2+%d)' % (A * A, B * B, B * B, A * A),
         'C3C4': '(%d*(x^2+1)+(%d)*x)*(%d*(x^2+1)-(%d)*x)' % (N, 2 * M, N, 2 * M)}[pair]
    E = P.ellinit(P.ellfromeqn(P('y^2-(%s)' % F)))
    Em = P.ellminimalmodel(E)
    cond = P.ellglobalred(Em)[0]
    ar = P.ellanalyticrank(Em)
    rec = dict(pair=pair, conductor=str(cond), analytic_rank=int(ar[0]), L=str(P.round(ar[1] * 10 ** 8) / 10 ** 8))
    if int(ar[0]) == 0:
        Tn = int(P.elltors(Em)[0]); Q = P(F); pts = set(); H = 300
        for b in range(1, H + 1):
            for a in range(-H, H + 1):
                if math.gcd(a, b) == 1 and P.issquare(P.substpol(Q, 'x', P(a) / b) * b ** 4): pts.add((a, b))
        npts = sum(2 for _ in pts) + (2 if P.issquare(P.pollead(Q)) else 0)
        rec.update(tors=Tn, npts=npts, xs=sorted('%d/%d' % ab for ab in pts))
        assert npts == Tn, ('count != torsion', npts, Tn)
        nondeg = [ '%d/%d' % (a, b) for a, b in pts if a != 0 and all(issq(w) for w in five(r, s, Fr(a, b)))]
        rec['nondeg'] = nondeg; rec['verdict'] = 'closed (analytic rank 0, numerical)' if not nondeg else 'ALERT'
    out['%d,%d' % (r, s)] = rec; print((r, s), rec, flush=True)
json.dump(out, open('e12_lvalue.json', 'w'), indent=1)
