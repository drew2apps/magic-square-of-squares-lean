# Written with Claude (an AI model). Level-2 law test: do the Selmer classes force N(sigma) in sq u 2sq?
# For a prime l = 1 mod 4 not dividing the bad set, look for l-adic points of F_tau with v_l(w_W) odd
# (w_W = N(sigma) for primitive (t1,t2) with t1+i t2 = sigma^2) whose class tuple is the local image of a
# global Selmer class. Such points sit in the resolved discs around the zeros x = +-i of Wt (form index 4).
import sys, itertools, json
sys.path.insert(0, '.')
import fibre_selmer as F

def wt_branch_tuples(fs, p, maxdepth=12):
    stack = [(1, a, 1) for a in range(p)]
    found = set()
    while stack:
        chart, a, e = stack.pop()
        res = F.disc_classes(fs, p, chart, a, e)
        if res[0] == 'split':
            if e < maxdepth: stack.extend((chart, a + p**e * b, e + 1) for b in range(p))
            continue
        if res[0] != 'ok': continue
        # is this a branch disc of Wt (N_W undetermined on the disc, i.e. contains a zero of t1^2+t2^2)?
        NW = (a*a + 1) % p**e
        need = 1
        if NW == 0 or F.vp(NW, p) > e - need:
            found.add(res[1])
    img = set()
    for t in found:
        for lam in F.units(p):
            base = [F.mulcls(c, lam, p) for c in t]
            for ch in itertools.product(*[(c, F.negcls(c, p)) for c in base]): img.add(ch)
    return img

if __name__ == '__main__':
    data = json.load(open(sys.argv[1]))
    LMAX = int(sys.argv[2])
    for key, S in data.items():
        r, s = map(int, key.split(','))
        s1, s2, fs = F.forms(r, s)
        sel = [tuple(c) for c in S['sel']]
        ok_primes = []
        for l in range(5, LMAX, 4):
            if any(l % k == 0 for k in range(2, int(l**.5) + 1)) or l in S['bad']: continue
            img = wt_branch_tuples(fs, l)
            hits = [c for c in sel if tuple(F.cls_of(d, l) for d in c) in img]
            if hits: ok_primes.append(l)
        print((r, s), 'N(tau)=', r*r + s*s, 'primes l=1 mod 4 <', LMAX, 'with local points of a Selmer class and v_l(N(sigma)) odd:', ok_primes, flush=True)
