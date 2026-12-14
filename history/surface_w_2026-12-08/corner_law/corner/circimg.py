# Written with Claude (an AI model). Local images of the four circle classes on V by a "circle chart" sampler,
# valid at every prime l (split, inert, 2). Circles: eta = (t+i)/(t-i) has c(eta) = t^2+1 and
# Im eta^2 = Im((t+i)^4)/(t^2+1)^2 = 4t(t^2-1)/(t^2+1)^2.  A circle with prescribed s = Im zeta (zeta = eta^2) is solved by
# Re zeta = +-sqrt(1-s^2), w = +-sqrt(2(1+Re zeta)), c(eta) = 2 + w.  Relations: s_a = s_d + s_e, s_b = s_d - s_e.
# Classes are reported in Q_l*/<squares, 2>; each found tuple has an explicit l-adic point (lower bound for the image).
import random, sys
import cypari2
pari = cypari2.Pari()
PREC = 50

def red_cls(x, l):
    v = int(pari.valuation(x, l)); u = x / pari(l)**v
    if l == 2:
        if int(pari.padicprec(u, 2)) < 3: return '?'
        um = int(pari.lift(pari.Mod(pari.truncate(u), 8)))
        return {1: '1', 5: '5', 3: '3!', 7: '7!'}[um]   # mod <squares, 2>: valuation irrelevant; norms give 1 or 5
    if l % 8 in (3, 5):
        return 'p' if v % 2 else '1'
    chi = int(pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), l))), l))
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def rp(l, pv0=0.6):
    v = 0 if random.random() < pv0 else random.randint(-4, 4)
    u = random.randint(1, l**10)
    while u % l == 0: u = random.randint(1, l**10)
    return pari(l)**v * (u + pari(f"O({l}^{PREC})"))

def free_circle(t):
    c = t*t + 1
    s = 4*t*(t*t-1)/(c*c)
    return s, c

def solve_circle(s):
    out = []
    D = 1 - s*s
    if D == 0 or not pari.issquare(D): return out
    r = pari.sqrt(D)
    for re in (r, -r):
        W = 2*(1+re)
        if W == 0 or not pari.issquare(W): continue
        w = pari.sqrt(W)
        for ww in (w, -w):
            c = 2 + ww
            if c != 0: out.append(c)
    return out

def image(l, N, seed=1, pv0=0.6):
    random.seed(seed); img = {}
    for _ in range(N):
        ch = random.randrange(6)
        t1, t2 = rp(l, pv0), rp(l, pv0)
        try:
            (s1, c1), (s2, c2) = free_circle(t1), free_circle(t2)
        except Exception:
            continue
        if c1 == 0 or c2 == 0: continue
        if ch == 0:   # free d, e
            A = solve_circle(s1+s2); B = solve_circle(s1-s2); tups = [(a, b, c1, c2) for a in A for b in B]
        elif ch == 1: # free a, b: s_d = (s_a+s_b)/2, s_e = (s_a-s_b)/2
            D = solve_circle((s1+s2)/2); E = solve_circle((s1-s2)/2); tups = [(c1, c2, d, e) for d in D for e in E]
        elif ch == 2: # free a, d: s_e = s_a - s_d, s_b = 2 s_d - s_a
            E = solve_circle(s1-s2); B = solve_circle(2*s2-s1); tups = [(c1, b, c2, e) for b in B for e in E]
        elif ch == 3: # free a, e: s_d = s_a - s_e, s_b = s_a - 2 s_e
            D = solve_circle(s1-s2); B = solve_circle(s1-2*s2); tups = [(c1, b, d, c2) for b in B for d in D]
        elif ch == 4: # free b, d: s_e = s_d - s_b, s_a = 2 s_d - s_b
            E = solve_circle(s2-s1); A = solve_circle(2*s2-s1); tups = [(a, c1, c2, e) for a in A for e in E]
        else:         # free b, e: s_d = s_b + s_e, s_a = s_b + 2 s_e
            D = solve_circle(s1+s2); A = solve_circle(s1+2*s2); tups = [(a, c1, d, c2) for a in A for d in D]
        for tp in tups:
            key = ','.join(red_cls(c, l) for c in tp)
            img[key] = img.get(key, 0) + 1
    return img

if __name__ == '__main__':
    N = int(sys.argv[2])
    for l in [int(x) for x in sys.argv[1].split(',')]:
        img = image(l, N)
        ks = sorted(img)
        diff = [k for k in ks if k.split(',')[0] != k.split(',')[1]]
        print(l, l % 8, 'tuples', len(ks), 'with t_a != t_b:', len(diff), '|', ' '.join(ks) if len(ks) <= 40 else '', flush=True)
