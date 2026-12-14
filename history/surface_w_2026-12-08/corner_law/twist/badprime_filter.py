# Written with Claude (an AI model). push4_twist step 3, like-for-like comparison with W's Corollary F:
# the fake 2-Selmer set of F_T^k using ONLY the bad primes (2 and the primes of s1, s2, a, b, k), as Proposition L /
# K_B did on W, then the two global filters on its (e, f) classes:
#   e = d1 d2 is killed if E_core(e m k) has rank 0 (Monsky 2-Selmer rank s = 0, Heath-Brown's form, copied from
#     push3_cong/monsky.py, which agreed with ellrank on 4,418 n; else PARI ellrank upper bound 0), Theorem 1(d)^k;
#   f = d3 d4 is killed if F_T^(fk) and F_T^(-fk) both have rank 0 (PARI ellrank upper bound 0) and E'(Q(i)) has no
#     torsion beyond E'[2] (checked: elltors over Q of both twists has order 4, and core(fk) != 1), Theorem T^k.
# A fibre is CLOSED if every tuple of the bad-prime Selmer set has its e or its f killed.
import sys, json, math, time
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist, taus_upto
from sel_review import local_image, cls_pm, rad_divisors, det, sqfree
from sympy import factorint
import numpy as np
import cypari2
pari = cypari2.Pari(); pari.allocatemem(600*10**6)

def L(a, p): return 0 if pow(a % p, (p - 1)//2, p) == 1 else 1
def rank2(M):
    M = M.copy() % 2; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r
def monsky_s(n):
    ps = [p for p in factorint(n) if p != 2]
    t = len(ps)
    if t == 0: return None
    A = np.zeros((t, t), dtype=np.int64)
    for i in range(t):
        for j in range(t):
            if i != j: A[i, j] = L(ps[j], ps[i])
        A[i, i] = A[i].sum() % 2
    D = lambda a: np.diag([L(a, p) for p in ps])
    if n % 2: M = np.block([[A + D(2), D(2)], [D(2), A + D(-2)]])
    else: M = np.block([[D(2), A + D(2)], [A.T + D(2), D(-1)]])
    return 2*t - rank2(M % 2)
def rootE(n):  # root number of E_n, n squarefree positive
    return 1 if n % 8 in (1, 2, 3) else -1

def selmer_bad(fl, s1, s2, k, maxdepth=60):
    bad = {2}
    for n in (s1, s2, s1+s2, s1-s2, k):
        bad |= set(factorint(abs(n)).keys())
    imgs = []; dropped = []
    for p in sorted(bad):
        img, und = local_image(fl, p, maxdepth)
        if und: dropped.append(p); continue
        imgs.append((p, img))
        if not img: return [], sorted(bad), dropped, p
    kk = len(fl)
    pref = [[{t[:j] for t in img} for j in range(kk+1)] for p, img in imgs]
    divs = [rad_divisors(2*det(f)) for f in fl]
    loc = [[{d: cls_pm(d, p) for d in Ls} for Ls in divs] for p, _ in imgs]
    part = [((), [()]*len(imgs))]
    for j in range(kk):
        new = []
        for g, lp in part:
            for d in divs[j]:
                nl = []; ok = True
                for i in range(len(imgs)):
                    x = lp[i] + (loc[i][j][d],)
                    if x not in pref[i][j+1]: ok = False; break
                    nl.append(x)
                if ok: new.append((g + (d,), nl))
        part = new
    return [g for g, _ in part], sorted(bad), dropped, None

Fcache = {}
def f_killed(a, b, g):
    """rank F^(g) = rank F^(-g) = 0 (ellrank upper bounds) and torsion orders 4 -> True"""
    key = (a, b, g)
    if key in Fcache: return Fcache[key]
    res = True; info = []
    for gg in (g, -g):
        E = pari.ellinit([0, gg*(a*a - b*b), 0, -(gg*gg)*(a*a)*(b*b), 0])
        rk = pari.ellrank(E)
        hi = int(rk[1]); tor = int(pari.elltors(E)[0])
        info.append((int(rk[0]), hi, tor))
        if hi > 0 or tor != 4: res = False
    if sqfree(g) == 1: res = False      # f = k: extra 4-torsion over Q(i), not handled here
    Fcache[key] = (res, info)
    return Fcache[key]

def run(k, pi, r, s):
    t0 = time.time()
    s1, s2 = fibre_T(pi, r, s); a, b = s1 + s2, s1 - s2; m = s1*s2
    fl = forms_twist(s1, s2, pi)
    sel, bad, dropped, insol = selmer_bad(fl, s1, s2, k)
    es = sorted({sqfree(t[0]*t[1]) for t in sel}); fs = sorted({sqfree(t[2]*t[3]) for t in sel})
    edead = {}; fdead = {}
    for e in es:
        n = sqfree(e*m*k); sM = monsky_s(n); hi = None
        if sM != 0:
            rk = pari.ellrank(pari.ellinit([0, 0, 0, -n*n, 0])); hi = int(rk[1])
        edead[e] = dict(n=n, w=rootE(n), s=sM, hi=hi, dead=(sM == 0 or hi == 0))
    for f in fs:
        res, info = f_killed(a, b, f*k)
        fdead[f] = dict(dead=res, info=info)
    pairs = sorted({(sqfree(t[0]*t[1]), sqfree(t[2]*t[3])) for t in sel})
    alive = [(e, f) for (e, f) in pairs if not edead[e]['dead'] and not fdead[f]['dead']]
    return dict(k=k, tau=[r, s], s=[s1, s2], nsel=len(sel), insol=insol, dropped=dropped, pairs=pairs,
                e=edead, f=fdead, alive=alive, closed=(len(alive) == 0 and not dropped),
                closed_e=all(edead[e]['dead'] for e in es) and not dropped,
                closed_f=all(fdead[f]['dead'] for f in fs) and not dropped, secs=round(time.time()-t0, 1))

if __name__ == '__main__':
    k = int(sys.argv[1]); R = int(sys.argv[2]); out = sys.argv[3]
    R0 = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    pi = pi_of_k(k)
    done = set()
    try:
        for x in open(out): done.add(tuple(json.loads(x)['tau']))
    except FileNotFoundError: pass
    with open(out, 'a') as fh:
        for r, s in taus_upto(R, R0):
            if (r, s) in done: continue
            d = run(k, pi, r, s)
            fh.write(json.dumps(d, default=str) + '\n'); fh.flush()
