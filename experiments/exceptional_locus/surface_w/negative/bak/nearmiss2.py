# Written with Claude (an AI model). BAK_W: near-miss points of W with C1 = N(Z1), C2 = N(Z2) squares (the genus-5
# quotient of F_tau: w, c1, c2), found by a float sieve with exact checks.  For each: core(D1) (Bak's curve with the
# mark P_0, x = E), core(D2) (the curve with the marks Q_{+-1}, x = C1, C2), and the Theorem 1(d) class d of Z1 Z2.
import sys, math, json
import numpy as np
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from swlib import issq, core, gmul
R = int(sys.argv[1]); P = int(sys.argv[2])
pp, qq = np.meshgrid(np.arange(1, P+1), np.arange(1, P+1), indexing='ij')
pp = pp.ravel(); qq = qq.ravel()
g = np.gcd(pp, qq); keep = (g == 1)
pp, qq = pp[keep], qq[keep]
t1 = (pp*pp - qq*qq).astype(np.float64); t2 = (2*pp*qq).astype(np.float64)
def fsq(x):
    rt = np.sqrt(np.abs(x)); return (x >= 0) & (np.abs(rt - np.rint(rt)) < 1e-3)
def dclass(s1, s2, p, q):
    sg4 = gmul(gmul((p, q), (p, q)), gmul((p, q), (p, q)))
    Z = (s1*s1*sg4[0] - s2*s2*sg4[0], s1*s1*sg4[1] + s2*s2*sg4[1])
    c = math.gcd(Z[0], Z[1]); z = (Z[0]//c, Z[1]//c); w = math.isqrt(z[0]**2 + z[1]**2)
    for k, u in enumerate([(1, 0), (0, -1)]):
        zz = gmul(z, u)
        for sg in (1, -1):
            x0 = sg*zz[0]
            if (w + x0) % 2 == 0 and issq((w + x0)//2) and issq((w - x0)//2): return core(c*(2 if k else 1))
    return None
out = []
for r in range(2, R+1):
  for s in range(1, r):
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    C1 = a*a*t1*t1 + b*b*t2*t2; C2 = b*b*t1*t1 + a*a*t2*t2
    idx = np.nonzero(fsq(C1) & fsq(C2) & (t1 != t2))[0]
    for i in idx:
        p, q = int(pp[i]), int(qq[i]); T1, T2 = p*p - q*q, 2*p*q
        c1 = a*a*T1*T1 + b*b*T2*T2; c2 = b*b*T1*T1 + a*a*T2*T2
        if not (issq(c1) and issq(c2)) or T1*T2 == 0 or abs(T1) == abs(T2): continue
        N, Ns = r*r + s*s, p*p + q*q; E = (N*Ns)**2
        D1 = 2*s1*s2*(T1*T1 - T2*T2); D2 = 2*T1*T2*(s1*s1 - s2*s2)
        assert E + D1 == c1 and E - D1 == c2
        d = dclass(s1, s2, p, q)
        out.append(dict(r=r, s=s, p=p, q=q, coreD1=core(D1), coreD2=core(D2), d=d,
                        n_d=(core(d*s1*s2) if d else None), C3=issq(E + D2), C4=issq(E - D2)))
json.dump(out, open(f'nm2_{R}_{P}.json', 'w'), indent=0)
from collections import defaultdict
fib = defaultdict(list)
for h in out: fib[(h['r'], h['s'])].append(h)
print('hits', len(out), 'fibres', len(fib), 'd found', sum(h['d'] is not None for h in out))
print('core(D1) == n_d:', sum(h['coreD1'] == h['n_d'] for h in out), '; core(D2) == n_d:', sum(h['coreD2'] == h['n_d'] for h in out))
print('C3 or C4 square too:', sum(h['C3'] or h['C4'] for h in out))
multi = {k: v for k, v in fib.items() if len(v) > 1}
print('fibres with >=2 hits', len(multi), 'with >=2 distinct core(D1)', sum(len({h['coreD1'] for h in v}) > 1 for v in multi.values()),
      'with >=2 distinct d', sum(len({h['d'] for h in v}) > 1 for v in multi.values()))
for h in out[:12]: print(h)
