# Written with Claude (an AI model). Rebuild explicit l-adic magic squares of squares from the circle sampler and
# check: (1) all eight relations of the Lucas form, (2) class of (z2+z4)^2+(z8+z6)^2 vs 2 t_a t_b.
import random, sys
sys.path.insert(0, '.')
import cypari2
from circimg import rp, red_cls, PREC
pari = cypari2.Pari()

def circ_from_t(t):
    c = t*t+1; x = (t*t-1)/c; y = 2*t/c
    return x, y, c
def circ_from_s(s):
    out = []
    D = 1 - s*s
    if D == 0 or not pari.issquare(D): return out
    r = pari.sqrt(D)
    for re in (r, -r):
        W = 2*(1+re)
        if W == 0 or not pari.issquare(W): continue
        w = pari.sqrt(W)
        out.append(((1+re)/w, s/w, 2+w))
    return out
def zs(x, y): return x - y, x + y   # (1+i)(x+iy) = (x-y) + i(x+y)

def run(l, N, want=None):
    random.seed(3); found = {}; bad = 0; checked = 0
    for _ in range(N):
        td, te = rp(l), rp(l)
        xd, yd, cd = circ_from_t(td); xe, ye, ce = circ_from_t(te)
        sd = 2*xd*yd; se = 2*xe*ye           # Im eta^2 = 2xy
        for (xa, ya, ca) in circ_from_s(sd+se):
            for (xb, yb, cb) in circ_from_s(sd-se):
                z2, z8 = zs(xa, ya); z4, z6 = zs(xb, yb); z9, z1 = zs(xd, yd); z7, z3 = zs(xe, ye)
                a = z1**2 - 1; b = z3**2 - 1
                rels = [z9**2-(1-a), z7**2-(1-b), z2**2-(1-a-b), z8**2-(1+a+b), z4**2-(1-a+b), z6**2-(1+a-b)]
                ok = all(r == 0 or pari.valuation(r, l) >= PREC-12 for r in rels)
                # magic: rows of squares sum to 3
                sq = [z1**2, z2**2, z3**2, z4**2, 1, z6**2, z7**2, z8**2, z9**2]
                lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
                mag = all((sum(sq[i] for i in L) - 3) == 0 or pari.valuation(sum(sq[i] for i in L) - 3, l) >= PREC-12 for L in lines)
                F = (z2+z4)**2 + (z8+z6)**2
                k1 = red_cls(F, l); k2 = red_cls(2*ca*cb, l)
                checked += 1
                if not (ok and mag and k1 == k2): bad += 1
                key = ','.join(red_cls(c, l) for c in (ca, cb, cd, ce))
                if key not in found: found[key] = (k1, str(pari.truncate(td))[:30], str(pari.truncate(te))[:30])
    return found, checked, bad

l = int(sys.argv[1])
found, checked, bad = run(l, int(sys.argv[2]))
print('l', l, 'points checked', checked, 'failures (relations, magic sums, class identity):', bad)
for k in sorted(found):
    if k.split(',')[0] != k.split(',')[1]: print('  tuple', k, 'class of (z2+z4)^2+(z8+z6)^2:', found[k][0], 't_d, t_e =', found[k][1], found[k][2])
