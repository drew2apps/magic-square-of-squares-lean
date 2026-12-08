# Written with Claude (an AI model). The genus-1 quotient E_R: y^2 = R(T) = C1C2(T) * q(T), T = x^2, of the genus-3 curve
# y^2 = C1 C2 C3 C4 (q(T) = N^2 (T+1)^2 - 4 M^2 T is C3 C4 at x^2 = T). This is the census's curve "w*f0*f8" (one map,
# so rank 0 is needed). Where PARI's ellrank gives the upper bound 0, every rational point of the quartic is listed
# (point count matched against the torsion order, as in fibres2.py), and x = +-sqrt(T) is tested in the five forms.
import os, sys, math, json, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import BAD, params, five
from fractions import Fraction as Fr
P = cypari2.Pari(); P.allocatemem(2 * 10 ** 9, silent=True)
def issq(q): q = Fr(q); return q >= 0 and math.isqrt(q.numerator) ** 2 == q.numerator and math.isqrt(q.denominator) ** 2 == q.denominator
out = {}
for r, s in BAD + [(int(a), int(b)) for a, b in (x.split(',') for x in sys.argv[1:])]:
    s1, s2, A, B, N, M = params(r, s)
    Rs = '(%d*x+%d)*(%d*x+%d)*(%d*(x+1)^2-%d*x)' % (A * A, B * B, B * B, A * A, N * N, 4 * M * M)
    E = P.ellinit(P.ellfromeqn(P('y^2-(%s)' % Rs)))
    rk = P.ellrank(E); rec = dict(rank=[int(rk[0]), int(rk[1])])
    if int(rk[1]) == 0:
        Tn = int(P.elltors(E)[0]); Rp = P(Rs); pts = set(); H = 400
        for b in range(1, H + 1):
            for a in range(-H, H + 1):
                if math.gcd(a, b) != 1: continue
                v = P.substpol(Rp, 'x', P(a) / b) * b ** 4
                if P.issquare(v): pts.add((a, b))
        npts = sum(1 if P.substpol(Rp, 'x', P(a) / b) == 0 else 2 for a, b in pts)
        lead = P.pollead(Rp); npts += 2 if P.issquare(lead) and lead != 0 else 0
        rec.update(tors=Tn, npts=npts, Ts=sorted('%d/%d' % ab for ab in pts), inf=bool(P.issquare(lead)))
        assert npts == Tn, ('point count does not match the torsion order', npts, Tn)
        nondeg = []
        for a, b in pts:
            T = Fr(a, b)
            if T > 0 and issq(T):
                for x in (Fr(math.isqrt(a), math.isqrt(b)), -Fr(math.isqrt(a), math.isqrt(b))):
                    if all(issq(w) for w in five(r, s, x)) and x != 0: nondeg.append(str(x))
        rec['nondeg'] = nondeg
        rec['verdict'] = 'closed (rank 0)' if not nondeg else 'ALERT'
    out['%d,%d' % (r, s)] = rec; print((r, s), rec, flush=True)
json.dump(out, open('er_rank0.json', 'w'), indent=1)
