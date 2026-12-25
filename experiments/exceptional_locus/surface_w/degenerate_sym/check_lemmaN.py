# Written with Claude (an AI model). Tier D. c0sym_fix MUST-4: Lemma N for every rho.
# (1) exact: at the 16 points (t; e1, e2), t^4 = 1, zB(R1) = i^k zO (e1 = +) or t0 - i^k zO, zB(R2) = i^-k zO or t0 - i^-k zO,
#     so z_1 = a zO + b t0 with a in Z[i] given below; a = 0 (and b t0 in Lambda) for the points of Q_1^*(O) listed in the proof.
# (2) numerical (PARI, 19+ digits): Q_1 = O, Q_tau3 = O, N_c = 0 at the predicted points only, for several rho.
import sys, math, cmath
sys.path.insert(0, '.')
import sympy as sp
I = sp.I
print('(1) zO-coefficients of z_1 at (t = i^k; e1, e2):')
pred = {}
for cname, c in (('1', 1), ('i', I)):
    for k in range(4):
        for e1 in (1, -1):
            for e2 in (1, -1):
                a1 = I**k if e1 == 1 else -I**k
                a2 = I**(-k) if e2 == 1 else -I**(-k)
                b = (0 if e1 == 1 else 1) + (0 if e2 == 1 else c)       # multiple of t0
                a = sp.expand(a1 + c*a2 - (1 + c))
                # b t0 in Lambda iff b in (1+i)Z[i]  (t0 = (1+i) omega0 / 2 up to a unit; 2 t0, (1+i) t0 in Lambda, t0, i t0 not)
                bt0_in = sp.simplify(b) in (0, 2, 1 + I, -1 - I, 1 + 1) or sp.expand(b) in (sp.Integer(0), sp.Integer(2), 1 + I)
                pred[(cname, k, e1, e2)] = (a == 0 and bt0_in)
                if a == 0: print('   c=%s k=%d (%+d,%+d): a = 0, b = %s -> Q_1 = O: %s' % (cname, k, e1, e2, b, bt0_in))
import geval_hp as G
from geval_hp import pari, zB, lam
om = [complex(w) for w in G.OM]
def dist(z):
    mm = G.M2i*pari.matrix(2, 1, [z.real, z.imag]); a = float(mm[0, 0]); b = float(mm[1, 0])
    return abs(z - (round(a)*om[0] + round(b)*om[1]))
bad = 0
for rho in (0.013, 0.3, 0.5, 0.75, 0.9, 0.999):
    R = G.Rho(rho)
    for cname, c in (('1', 1), ('i', 1j)):
        for k in range(4):
            t = 1j**k
            for e1 in (1, -1):
                for e2 in (1, -1):
                    v1 = e1*math.sqrt(1 - rho**2); v2 = e2*math.sqrt(1 - rho**2)
                    zz = {}
                    for f1 in (1, -1):
                        for f2 in (1, -1):
                            zz[(f1, f2)] = complex(zB(pari(math.sqrt(rho)*t), pari(f1*v1))) + c*complex(zB(pari(math.sqrt(rho)/t), pari(f2*v2))) - (1 + c)*complex(R.zO)
                    q1 = dist(zz[(1, 1)]) < 1e-9; q3 = dist(zz[(-1, -1)]) < 1e-9
                    w = v1*v2*t*t
                    P = ((1 + rho**2)**2*t*t - 2*rho**2*(1 + t**4))/(1 - rho**2) if cname == '1' else (1 - rho**2)*t*t
                    N0 = abs(w - P) < 1e-12
                    exp_q1 = pred[(cname, k, e1, e2)]
                    exp_q3 = pred[(cname, k, -e1, -e2)]
                    exp_N = (e1*e2 == 1) and (cname == 'i' or k in (0, 2))
                    if (q1, q3) != (exp_q1, exp_q3) or N0 != exp_N or N0 != (q1 or q3):
                        bad += 1; print('MISMATCH', rho, cname, k, e1, e2, q1, q3, N0, exp_q1, exp_q3, exp_N)
print('(2) 6 rho x 2 c x 16 points: mismatches =', bad, '(Q_1 = O or Q_tau3 = O  <=>  N_c = 0  <=>  e1 e2 = +1 [and t = +-1 for c = 1])')
