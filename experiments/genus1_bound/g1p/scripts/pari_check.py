"""Written by an AI model (g1p), not read by a person.

Second program (PARI/GP 2.17 through cypari2) for the rank and torsion statements of centre_curves.py and
descent_qq.py:
  1. the Jacobian of C0 (quartic model Z^2 = t^4 - 6t^2 + 1) by ellfromeqn is isomorphic over Q to E: y^2 = x^3 - x;
  2. E and its twist by -1 (the same curve): ellrank bounds over Q; analytic rank and L(E,1) (ellanalyticrank);
  3. E over K = Q(i): elltors (torsion structure), and ellrank over K if this PARI version accepts a number field;
  4. the model of the repository's ranks.py (y^2 = s^4 - 1, Jacobian y^2 = x^3 + 4x) is isomorphic to E over Q(i)
     (ellisomorphic over the number field), so the two descriptions of the 16 curves agree;
  5. controls: y^2 = x^3 - 25x (rank 1 over Q, so rank 2 over Q(i)), and y^2 = x^3 - 4x (rank 0).
Run:  python3 -I pari_check.py   (seconds)
"""
import cypari2

pari = cypari2.Pari()
pari.setrand(1)
pari.allocatemem(200 * 10**6)
ok = True
out = []

gp = pari                                                    # GP strings: variables persist in the session
gp('E = ellinit([0,0,0,-1,0]); J = ellinit(ellfromeqn(y^2 - (x^4 - 6*x^2 + 1)))')
iso = int(gp('type(ellisisom(E, J)) != "t_INT"'))
out.append('1  Jacobian of Z^2 = t^4-6t^2+1 (ellfromeqn): %s; isomorphic over Q to y^2 = x^3 - x: %s'
           % (gp('ellfromeqn(y^2 - (x^4 - 6*x^2 + 1))'), bool(iso)))
ok &= bool(iso)

gp('r = ellrank(E); Tw = ellinit(elltwist(E, -4)); rt = ellrank(Tw); ar = ellanalyticrank(E)')
r0, r1, t0, t1, a0 = (int(gp(v)) for v in ('r[1]', 'r[2]', 'rt[1]', 'rt[2]', 'ar[1]'))
isotw = int(gp('type(ellisisom(E, Tw)) != "t_INT"'))
out.append('2  E: y^2 = x^3 - x: conductor %s, ellrank bounds [%d, %d]; twist by -1 (elltwist(E,-4), discriminant of Q(i)): %s, isomorphic to E over Q: %s, '
           'ellrank bounds [%d, %d]; ellanalyticrank = %d, L(E,1) = %s'
           % (gp('ellglobalred(E)[1]'), r0, r1, gp('ellinit(elltwist(E,-4))[1..5]'), bool(isotw), t0, t1, a0,
              gp('precision(ar[2], 19)')))
ok &= (r0 == r1 == 0 and t0 == t1 == 0 and a0 == 0 and bool(isotw))

gp('K = nfinit(w^2 + 1); EK = ellinit([0,0,0,-1,0], K); tK = elltors(EK)')
out.append('3  E over Q(i): torsion order %s, structure %s, generators %s' % (gp('tK[1]'), gp('tK[2]'), gp('tK[3]')))
ok &= (int(gp('tK[1]')) == 8 and str(gp('vecsort(tK[2])')) == '[2, 4]')
try:
    rK = gp('ellrank(EK)')
    out.append('3b ellrank over Q(i): %s' % (rK,))
    ok &= (int(gp('ellrank(EK)[2]')) == 0)
except Exception as e:                                       # ellrank is for curves over Q in PARI 2.17
    out.append('3b ellrank over a number field not available in this PARI: %s' % str(e).split('\n')[0][:160])

gp('E4K = ellinit([0,0,0,4,0], K); E4 = ellinit([0,0,0,4,0])')
iso4 = int(gp('type(ellisisom(EK, E4K)) != "t_INT"'))
iso4Q = int(gp('type(ellisisom(E, E4)) != "t_INT"'))
out.append('4  y^2 = x^3 + 4x (ranks.py model) isomorphic to E over Q(i): %s (over Q: %s; 2-isogenous there)'
           % (bool(iso4), bool(iso4Q)))
ok &= bool(iso4) and not bool(iso4Q)

for d, expect in ((5, 1), (2, 0)):
    gp('Ed = ellinit([0,0,0,-%d,0]); rd = ellrank(Ed)' % (d * d))
    lo, hi = int(gp('rd[1]')), int(gp('rd[2]'))
    out.append('5  control y^2 = x^3 - %d x: ellrank bounds [%d, %d] (expected rank %d over Q, so %d over Q(i))'
               % (d * d, lo, hi, expect, 2 * expect))
    ok &= (lo == hi == expect)

print('Written by an AI model (g1p), not read by a person.')
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
