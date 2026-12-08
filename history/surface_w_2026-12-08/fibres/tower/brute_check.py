# Written with Claude (an AI model). Independent check of the local images of fibre_selmer.py:
# integer points (t1,t2) on a grid mod p^k, p-adic square roots by PARI, class of w+X read off directly.
# Every class found here must lie in the disc-method image (closed under signs and unit scaling).
import sys, itertools
sys.path.insert(0, '.')
import cypari2
from fibre_selmer import forms, local_image, units, mulcls, negcls
pari = cypari2.Pari()

def qcls(z, p):
    v = int(pari.valuation(z, p)); u = z / pari(p)**v
    if p == 2:
        return (v % 2, int(pari.lift(pari.Mod(pari.truncate(u), 8))))
    return (v % 2, 0 if pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), p))), p) == 1 else 1)

def brute(fs, p, k, K=30):
    found = set(); pts = 0
    grid = [(t, 1) for t in range(p**k)] + [(1, p*t) for t in range(p**(k-1))]
    for (t1, t2) in grid:
        cl = []
        for (A, B, C, D) in fs:
            X = A*t1 + B*t2; Y = C*t1 + D*t2; N = X*X + Y*Y
            if N == 0: cl = None; break
            Np = pari(N) + pari(f"O({p}^{K})")
            if not pari.issquare(Np): cl = None; break
            w = pari.sqrt(Np)
            z = w + X if (Y != 0 or X > 0) else w - X
            if z == 0 or pari.valuation(z, p) > K - 10: z = w - X
            cl.append(qcls(z, p))
        if cl is not None: found.add(tuple(cl)); pts += 1
    return found, pts

if __name__ == '__main__':
    bad = 0
    for (r, s, p, k) in [(2,1,2,8),(2,1,3,5),(2,1,5,4),(2,1,7,3),(2,1,13,2),(2,1,17,2),(4,1,2,8),(4,1,5,4),(4,1,17,2),(5,2,3,5),(5,2,7,3),(5,2,29,2),(4,3,5,4),(4,3,3,5),(8,5,13,2),(8,5,2,8)]:
        s1, s2, fs = forms(r, s)
        img, und, nd = local_image(fs, p)
        f, pts = brute(fs, p, k)
        miss = [c for c in f if c not in img]
        # images closed: compare closure of brute with img
        clo = set()
        for t in f:
            for lam in units(p):
                b = [mulcls(c, lam, p) for c in t]
                for ch in itertools.product(*[(c, negcls(c, p)) for c in b]): clo.add(ch)
        bad += len(miss)
        print((r, s), 'p', p, 'k', k, 'points', pts, 'brute classes', len(f), 'not in disc image', len(miss), '| closure(brute)', len(clo), 'disc image', len(img), 'undet', und)
    print('TOTAL brute classes missing from disc images:', bad)
