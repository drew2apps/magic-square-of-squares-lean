# Written with Claude (an AI model). All six circle charts; rebuild explicit l-adic magic squares of squares and check
# the Lucas relations, the eight magic sums, and the class identity (z2+z4)^2+(z8+z6)^2 = 2 t_a t_b (mod squares, 2).
import random, sys, json
sys.path.insert(0, '.')
import cypari2
from circimg import rp, red_cls, PREC
pari = cypari2.Pari()

def circ_from_t(t):
    c = t*t+1; return ((t*t-1)/c, 2*t/c, c)
def circ_from_s(s):
    out = []; D = 1 - s*s
    if D == 0 or not pari.issquare(D): return out
    r = pari.sqrt(D)
    for re in (r, -r):
        W = 2*(1+re)
        if W == 0 or not pari.issquare(W): continue
        w = pari.sqrt(W); out.append(((1+re)/w, s/w, 2+w))
    return out
def S(c): return 2*c[0]*c[1]
def zs(c): return c[0]-c[1], c[0]+c[1]

def points(l, N, seed=5, pv0=0.6):
    random.seed(seed)
    for _ in range(N):
        ch = random.randrange(6); t1, t2 = rp(l, pv0), rp(l, pv0)
        C1, C2 = circ_from_t(t1), circ_from_t(t2)
        if C1[2] == 0 or C2[2] == 0: continue
        s1, s2 = S(C1), S(C2)
        if ch == 0:
            for A in circ_from_s(s1+s2):
                for B in circ_from_s(s1-s2): yield (A, B, C1, C2), (ch, t1, t2)
        elif ch == 1:
            for D in circ_from_s((s1+s2)/2):
                for E in circ_from_s((s1-s2)/2): yield (C1, C2, D, E), (ch, t1, t2)
        elif ch == 2:
            for E in circ_from_s(s1-s2):
                for B in circ_from_s(2*s2-s1): yield (C1, B, C2, E), (ch, t1, t2)
        elif ch == 3:
            for D in circ_from_s(s1-s2):
                for B in circ_from_s(s1-2*s2): yield (C1, B, D, C2), (ch, t1, t2)
        elif ch == 4:
            for E in circ_from_s(s2-s1):
                for A in circ_from_s(2*s2-s1): yield (A, C1, C2, E), (ch, t1, t2)
        else:
            for D in circ_from_s(s1+s2):
                for A in circ_from_s(s1+2*s2): yield (A, C1, D, C2), (ch, t1, t2)

def close(x, l): return x == 0 or pari.valuation(x, l) >= PREC - 15

def check(l, N):
    found = {}; checked = bad = 0
    for (A, B, D, E), info in points(l, N):
        z2, z8 = zs(A); z4, z6 = zs(B); z9, z1 = zs(D); z7, z3 = zs(E)
        sq = [z1**2, z2**2, z3**2, z4**2, 1, z6**2, z7**2, z8**2, z9**2]
        lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        mag = all(close(sum(sq[i] for i in L) - 3, l) for L in lines)
        F = (z2+z4)**2 + (z8+z6)**2
        k1 = red_cls(F, l); k2 = red_cls(2*A[2]*B[2], l)
        checked += 1; bad += not (mag and k1 == k2)
        key = ','.join(red_cls(c[2], l) for c in (A, B, D, E))
        if key not in found:
            found[key] = {'cls_F': k1, 'z': [str(pari.truncate(z + pari(f"O({l}^12)"))) for z in (z1, z2, z3, z4, z6, z7, z8, z9)]}
    return found, checked, bad

if __name__ == '__main__':
    l = int(sys.argv[1]); found, checked, bad = check(l, int(sys.argv[2]))
    print('l', l, 'points', checked, 'failures (magic sums / class identity):', bad, 'tuples', len(found))
    for k in sorted(found):
        if k.split(',')[0] != k.split(',')[1]: print('  t_a != t_b:', k, 'class of (z2+z4)^2+(z8+z6)^2 =', found[k]['cls_F'])
    json.dump(found, open(f'witness_{l}.json', 'w'))
