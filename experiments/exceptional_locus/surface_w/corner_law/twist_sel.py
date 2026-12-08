# Written with Claude (an AI model). push4_twist: fake 2-Selmer set of the fibres of the twisted surface W_k.
# Fibre over T = pi*tau^2 (made primitive, s1 + i s2): the four corner forms C1..C4 of the reviewer's descent
# (sel_review.py = copy of next/push/review/sel.py) with (s1, s2) from T, and the fifth form twisted:
# W^k = |conj(pi) S|^2 = k (t1^2 + t2^2), X + iY = conj(pi)(t1 + i t2)  (pi = c + i d, N(pi) = k).
# A rational point (t1 : t2) of the five-form system is exactly a point of W_k in the fibre over T (step 1).
# Release 0.9.2 (R092): the fake 2-Selmer set of the fibres of the twisted surface W_k (the twist census: python3 -I
# -B twist_sel.py k R0 R G out.jsonl; run_census.sh runs four k). Supports the LEDGER row "The corner law, the twisted
# surfaces W_k and Lemma P" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, math, time
sys.path.insert(0, '.')
from sel_review import local_image, cls_pm, rad_divisors, det, point_classes, sqfree, resultant_primes
from sympy import factorint, primerange, sqrt_mod, isprime

import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'lib'))
from swlib import gmul
def ggcd(x, y):
    def rdiv(a, b): return (2*a+b)//(2*b)
    while y != (0, 0):
        n = y[0]**2+y[1]**2; num = gmul(x, (y[0], -y[1])); q = (rdiv(num[0], n), rdiv(num[1], n))
        qy = gmul(q, y); x, y = y, (x[0]-qy[0], x[1]-qy[1])
    return x

def gauss_prime(p):
    x = int(sqrt_mod(-1, p)); g = ggcd((p, 0), (x, 1))
    a, b = abs(g[0]), abs(g[1])
    return (max(a, b) if max(a, b) % 2 else min(a, b), min(a, b) if max(a, b) % 2 else max(a, b))  # odd real part

def pi_of_k(k):
    pi = (1, 0)
    for p in sorted(factorint(k)):
        pi = gmul(pi, gauss_prime(p))
    return pi

def fibre_T(pi, r, s):
    T = gmul(pi, gmul((r, s), (r, s)))
    g = math.gcd(T[0], T[1])
    return (T[0]//g, T[1]//g)

def forms_twist(s1, s2, pi):
    c, d = pi
    return [((s1+s2, 0), (0, s1-s2)), ((s1-s2, 0), (0, s1+s2)), ((s1, s1), (s2, -s2)), ((s1, -s1), (s2, s2)),
            ((c, d), (-d, c))]          # X = c t1 + d t2, Y = -d t1 + c t2 : X + iY = (c - i d)(t1 + i t2)

def selmer_pruned(fl, primes, maxdepth=60):
    imgs = []; used = []; dropped = []
    for p in primes:
        img, und = local_image(fl, p, maxdepth)
        if und: dropped.append(p); continue
        used.append(p); imgs.append((p, img))
        if not img: break                    # locally insoluble at p: Selmer set empty
    k = len(fl)
    pref = [[{t[:j] for t in img} for j in range(k+1)] for p, img in imgs]
    divs = [rad_divisors(2*det(f)) for f in fl]
    loc = [[{d: cls_pm(d, p) for d in L} for L in divs] for p, _ in imgs]
    part = [((), [()]*len(imgs))]
    ncand = 1
    for j in range(k):
        ncand *= len(divs[j]); new = []
        for g, lp in part:
            for d in divs[j]:
                nl = []; ok = True
                for i in range(len(imgs)):
                    x = lp[i] + (loc[i][j][d],)
                    if x not in pref[i][j+1]: ok = False; break
                    nl.append(x)
                if ok: new.append((g + (d,), nl))
        part = new
    return [g for g, _ in part], ncand, used, dropped, [p for p, img in imgs if not img]

def prime_list(s1, s2, k, fl, G, resbound=5000):
    ps = {2}
    for n in (s1, s2, s1+s2, s1-s2, k):
        ps |= set(factorint(abs(n)).keys())
    cls = sorted(ps)
    ps |= resultant_primes(fl, resbound)
    ps |= set(primerange(3, G))
    rest = sorted(ps - set(cls))
    return cls + rest

def build_cands(fl, imgs):
    kk = len(fl)
    pref = [[{t[:j] for t in img} for j in range(kk+1)] for p, img in imgs]
    divs = [rad_divisors(2*det(f)) for f in fl]
    loc = [[{d: cls_pm(d, p) for d in L} for L in divs] for p, _ in imgs]
    part = [((), [()]*len(imgs))]
    ncand = 1
    for j in range(kk):
        ncand *= len(divs[j]); new = []
        for g, lp in part:
            for d in divs[j]:
                nl = []; ok = True
                for i in range(len(imgs)):
                    x = lp[i] + (loc[i][j][d],)
                    if x not in pref[i][j+1]: ok = False; break
                    nl.append(x)
                if ok: new.append((g + (d,), nl))
        part = new
    return [g for g, _ in part], ncand

def selmer_staged(fl, s1, s2, k, G, maxdepth=60):
    """local images at primes < G in increasing order (stop at the first empty local image); then the candidate set;
    while it is non-empty, add the bad primes (2, primes of s1, s2, s1+-s2, k) in increasing order, then the
    pairwise-resultant primes <= 5000, re-pruning after each. Using fewer primes only enlarges the set, so an empty
    result is valid whatever subset of primes was used."""
    bad = {2}
    for n in (s1, s2, s1+s2, s1-s2, k):
        bad |= set(factorint(abs(n)).keys())
    imgs = []; used = []; dropped = []
    order = sorted(set(primerange(2, G)) | {q for q in bad if q < G})
    def add(p):
        img, und = local_image(fl, p, maxdepth)
        if und: dropped.append(p); return True
        used.append(p); imgs.append((p, img)); return bool(img)
    for p in order:
        if not add(p): return [], None, used, dropped, [p]
    cands, ncand = build_cands(fl, imgs)
    if not cands: return [], ncand, used, dropped, []
    for p in sorted(bad - set(order)):
        if not add(p): return [], None, used, dropped, [p]
        cands, ncand = build_cands(fl, imgs)
        if not cands: return [], ncand, used, dropped, []
    for p in sorted(resultant_primes(fl, 5000) - set(order) - bad):
        if not add(p): return [], None, used, dropped, [p]
        cands, ncand = build_cands(fl, imgs)
        if not cands: return [], ncand, used, dropped, []
    return cands, ncand, used, dropped, []

def run(k, pi, r, s, G):
    s1, s2 = fibre_T(pi, r, s)
    fl = forms_twist(s1, s2, pi)
    t = time.time()
    sel, n0, used, dropped, insol = selmer_staged(fl, s1, s2, k, G)
    return dict(k=k, pi=list(pi), tau=[r, s], s=[s1, s2], ncand=n0, nsel=len(sel), sel=sel, insol=insol,
                nprimes=len(used), dropped=dropped, secs=round(time.time()-t, 2))

def taus_upto(R, Rmin=1):
    out = []
    for r in range(max(1, Rmin), R+1):
        for s in range(-r+1, r):
            if math.gcd(r, s) == 1 and (r - s) % 2 == 1: out.append((r, s))
    return out

if __name__ == '__main__':
    k = int(sys.argv[1]); R0 = int(sys.argv[2]); R = int(sys.argv[3]); G = int(sys.argv[4]); out = sys.argv[5]
    pi = pi_of_k(k)
    print('k', k, 'pi', pi, flush=True)
    done = set()
    try:
        for x in open(out): done.add(tuple(json.loads(x)['tau']))
    except FileNotFoundError: pass
    with open(out, 'a') as fh:
        for r, s in taus_upto(R, R0):
            if (r, s) in done: continue
            d = run(k, pi, r, s, G)
            fh.write(json.dumps(d) + '\n'); fh.flush()
            if d['nsel']:
                print(json.dumps({x: d[x] for x in ['tau', 's', 'ncand', 'nsel', 'sel', 'dropped', 'secs']}), flush=True)
