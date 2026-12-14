# Written with Claude (an AI model). Tier D. Check of R3b step 3 mod p: for c in {1, i}, the solutions Z of
# x(-cZ) x(Z) = 1 on E (i.e. the points (R1, R2) = (-cZ, Z) of phi_c^*(O) on Y) satisfy
# sum R1 = (N(c) - c) kappa (+ torsion), kappa = sum of a fibre of x = O + kappa0 (kappa0 = image of (u,v) = (0,-q)).
# Done over F_p at primes where all 2N(c)+2 solutions are F_p-rational.
import sys
sys.path.insert(0, '.')
from step1 import *
from step2_sieve import qred, ec_add, red_pt
import step4_mwsieve as M4
r, s = int(sys.argv[1]), int(sys.argv[2])
B = build(r, s)
EW = B['EW']; a1, a2, a3 = EW[0], EW[1], EW[2]
kappa0 = P.ellchangepoint([-a2, a1*a2 - a3], B['chg'])   # on S
bad = abs(2*B['n']*B['e0']*B['k']*B['s1']*B['s2'])
def neg(R, p): return None if R is None else (R[0], (-R[1]) % p)
def imul(R, rho, p): return None if R is None else ((-R[0]) % p, (rho*R[1]) % p)
def emul(R, k, A, p):
    out = None; base = R
    if k < 0: base = neg(R, p); k = -k
    while k:
        if k & 1: out = ec_add(out, base, A, p)
        base = ec_add(base, base, A, p); k >>= 1
    return out
done = 0
for p in range(101, 20000):
    if p % 4 != 1 or not P.isprime(p) or bad % p == 0: continue
    rho = [g for g in range(2, p) if g*g % p == p - 1][0]
    A = qred(B['A'], rho, p)
    chg = B['chg']
    c8 = [qred(chg[1], rho, p), qred(chg[2], rho, p), qred(chg[3], rho, p), qred(B['q'], rho, p), B['C'] % p, B['D'] % p,
          (-B['e0']*B['s2']**2) % p, (4*(-B['e0']*B['s2']**2)) % p, qred(a1*a2 - a3, rho, p)]
    if any(z is None for z in c8) or c8[3] == 0 or A is None or A == 0: continue
    k0 = red_pt(kappa0, rho, p)
    pts = [None]
    for X in range(p):
        rhs = (X**3 + A*X) % p
        if rhs == 0: pts.append((X, 0)); continue
        if pow(rhs, (p-1)//2, p) == 1:
            Y = int(P.lift(P.sqrt(P.Mod(rhs, p)))); pts += [(X, Y), (X, (-Y) % p)]
    def xv(R):
        v = M4.xD_val(R, c8, p)
        return v
    ok = True; res = {}; dbg = []
    for cname in ['1', 'i']:
        sols = []
        for Z in pts:
            R1 = neg(Z, p) if cname == '1' else neg(imul(Z, rho, p), p)
            v1 = xv(R1); v2 = xv(Z)
            if v1 is None or v2 is None: ok = False; break
            if (v1[0]*v2[0] - v1[1]*v2[1]) % p == 0: sols.append(R1)
        if not ok: break
        Nc = 1
        if len(sols) not in (1, 2, 4):
            dbg.append((cname, len(sols))); ok = False; break
        mult = 4 // len(sols)
        tot = None
        for R in sols: tot = ec_add(tot, emul(R, mult, A, p), A, p)
        res[cname + '_nsol'] = len(sols)
        if cname == '1': pred = None   # (1 - 1) kappa
        else:  # (1 - i) kappa0
            pred = ec_add(k0, neg(imul(k0, rho, p), p), A, p)
        diff = ec_add(tot, neg(pred, p), A, p)
        # torsion check: diff in E[2]?
        res[cname] = (diff is None) or (diff[1] == 0)
    if not ok:
        if p < 400: print('skip', p, dbg, flush=True)
        continue
    print(p, res, flush=True); done += 1
    if done >= 6: break
