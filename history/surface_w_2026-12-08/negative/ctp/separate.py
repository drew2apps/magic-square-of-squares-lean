# Written with Claude (an AI model). Tier D. Which sub-system of the five forms first separates a residual class d
# that is realised on the genus-one quotient (case (i))? At good primes p = 1 mod 4 (as in goodimg.py) compute the
# set of residue symbols of the class (g_A = 2(y + X)/|ab| on y^2 = C1 C2, resp. g_B = 2(y + X) on y^2 = C3 C4) over
# the F_p-points of the sub-system "each listed product of forms is a square"; d is excluded at p iff (d/p) = -1 and
# the symbol 1 (non-residue) does not occur. Systems are lists of tuples of form indices (0..4 = C1, C2, C3, C4, Wt).
import sys, json
sys.path.insert(0, '../../fibre_laws'); sys.dont_write_bytecode = True
from goodimg import chi, sqrt_tab, is_good

NAMES = ['C1', 'C2', 'C3', 'C4', 'Wt']
SYS = {
 'A': [('E12', [(0, 1)]), ('E12xKMS {C1C2,Wt}', [(0, 1), (4,)]), ('E12xE1w {C1C2,C1Wt}', [(0, 1), (0, 4)]),
       ('E12xE13 {C1C2,C1C3}', [(0, 1), (0, 2)]), ('E12xE14 {C1C2,C1C4}', [(0, 1), (0, 3)]),
       ('E12xE34 {C1C2,C3C4}', [(0, 1), (2, 3)]), ('{C1,C2}', [(0,), (1,)]),
       ('{C1C2,C3}', [(0, 1), (2,)]), ('{C1C2,C4}', [(0, 1), (3,)]),
       ('{C1,C2,Wt}', [(0,), (1,), (4,)]), ('{C1,C2,C3}', [(0,), (1,), (2,)]), ('{C1,C2,C4}', [(0,), (1,), (3,)]),
       ('F_tau', [(0,), (1,), (2,), (3,), (4,)])],
 'B': [('E34', [(2, 3)]), ('E34x{Wt} (genus 3)', [(2, 3), (4,)]), ('E34xE3w {C3C4,C3Wt}', [(2, 3), (2, 4)]),
       ('E34xE13 {C3C4,C1C3}', [(2, 3), (0, 2)]), ('E34xE23 {C3C4,C2C3}', [(2, 3), (1, 2)]),
       ('E34xE12 {C3C4,C1C2}', [(2, 3), (0, 1)]), ('{C3,C4}', [(2,), (3,)]),
       ('{C3C4,C1}', [(2, 3), (0,)]), ('{C3C4,C2}', [(2, 3), (1,)]),
       ('{C3,C4,Wt}', [(2,), (3,), (4,)]), ('{C3,C4,C1}', [(2,), (3,), (0,)]), ('{C3,C4,C2}', [(2,), (3,), (1,)]),
       ('F_tau', [(0,), (1,), (2,), (3,), (4,)])]}

def vals(r, s, t1, t2, p):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s; A = a*b
    Wt = t1*t1 + t2*t2
    F = [a*a*t1*t1 + b*b*t2*t2, b*b*t1*t1 + a*a*t2*t2, N*N*Wt + 2*A*t1*t2, N*N*Wt - 2*A*t1*t2, Wt]
    return [v % p for v in F], A * (t1*t1 - t2*t2) % p, A

def image(r, s, p, which, conds, T):
    out = set()
    for (t1, t2) in [(x, 1) for x in range(p)] + [(1, 0)]:
        F, X, A = vals(r, s, t1, t2, p)
        ok = True
        for c in conds:
            v = 1
            for j in c: v = v * F[j] % p
            if v and v not in T: ok = False; break
        if not ok: continue
        P = F[0] * F[1] % p if which == 'A' else F[2] * F[3] % p
        y = T[P] if P else 0
        z = (y + X) % p
        if z == 0: z = (X - y) % p
        if z == 0: continue
        cl = chi(2 * z, p) ^ (chi(abs(A), p) if which == 'A' else 0)
        out.add(cl)
    return out

def first_killers(r, s, which, d, PMAX=400):
    res = {}
    for p in range(17, PMAX, 4):
        if not all(p % k for k in range(2, int(p**.5) + 1)) or not is_good(r, s, p): continue
        if chi(d, p) == 0: continue
        T = {}
        for w in range(p): T.setdefault(w*w % p, w)
        for name, conds in SYS[which]:
            if name in res: continue
            if 1 not in image(r, s, p, which, conds, T): res[name] = p
    return res

if __name__ == '__main__':
    items = json.loads(sys.argv[1]) if len(sys.argv) > 1 else [[12, 1, 'A', 1169], [18, 17, 'B', 17], [24, 17, 'B', 4879]]
    for (r, s, which, d) in items:
        k = first_killers(r, s, which, d)
        print((r, s), which, d, {n: k.get(n) for n, _ in SYS[which]}, flush=True)
