# Written with Claude (an AI model). Local images of the four circle classes on V (the magic squares of squares).
# A point of V with centre e = 1 is four points eta_a, eta_b, eta_d, eta_e of the unit circle (middle column,
# middle row, diagonal, antidiagonal: eta = (x + i y)/(1+i) for the pair (x, y) = (z2,z8), (z4,z6), (z9,z1), (z7,z3)),
# with Im eta_a^2 = Im eta_d^2 + Im eta_e^2 and Im eta_b^2 = Im eta_d^2 - Im eta_e^2.
# Class c(eta) = 2(1 + Re eta) in Q_l*/<squares, 2> (sign changes of single roots multiply a class by 2).
# Split l = 1 mod 4: eta <-> x in Q_l* (x + i y -> x + iota y), c(eta) = x mod squares, Im eta^2 = g(x)/(2 iota),
# g(x) = x^2 - x^-2; the relations become g(a) = g(d) + g(f), g(b) = g(d) - g(f).
# Inert l and l = 2: sample the Lucas form e^2 +- a, e^2 +- b, e^2 +- (a+b), e^2 +- (a-b) (e = 1, a, b rational),
# test the eight values for squares exactly, take l-adic roots (PARI) and the classes of 2 + z2 + z8, etc.
# Output: the set of class tuples found (a lower bound for the local image: every tuple has an explicit point).
import random, sys, json
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari()
PREC = 60

def red_cls(x, l):
    """class of the nonzero l-adic x in Q_l*/<squares, 2>"""
    v = int(pari.valuation(x, l)); u = x / pari(l)**v
    if l == 2:
        um = int(pari.lift(pari.Mod(pari.truncate(u), 8)))
        return ('2', um if um in (1, 5) else {3: 5, 7: 1}[um] if False else um)   # raw unit mod 8 (should be 1 or 5)
    if l % 8 in (3, 5):
        return (v % 2,)
    chi = int(pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), l))), l))
    return (v % 2, chi)

def rand_padic(l, vmin=-4, vmax=4):
    v = random.randint(vmin, vmax)
    u = random.randint(1, l**12)
    while u % l == 0: u = random.randint(1, l**12)
    return pari(l)**v * (u + pari(f"O({l}^{PREC})"))

def solve_g(sig, l):
    """all x (up to sign/inversion-type choices) with x^2 - x^-2 = sig; returns list of x"""
    D = sig*sig + 4
    if D == 0 or not pari.issquare(D): return []
    r = pari.sqrt(D); out = []
    for A in ((sig + r)/2, (sig - r)/2):
        if A != 0 and pari.issquare(A): out.append(pari.sqrt(A))
    return out

def g(x): return x*x - 1/(x*x)

def split_image(l, N=4000, seed=1):
    random.seed(seed); img = {}
    charts = ['ab', 'df', 'ad', 'af', 'bd', 'bf']
    for _ in range(N):
        ch = random.choice(charts)
        x, y = rand_padic(l), rand_padic(l)
        gx, gy = g(x), g(y)
        sols = []
        if ch == 'ab':
            for d in solve_g((gx+gy)/2, l):
                for f in solve_g((gx-gy)/2, l): sols.append((x, y, d, f))
        elif ch == 'df':
            for a in solve_g(gx+gy, l):
                for b in solve_g(gx-gy, l): sols.append((a, b, x, y))
        elif ch == 'ad':   # x=a, y=d
            for f in solve_g(gx-gy, l):
                for b in solve_g(2*gy-gx, l): sols.append((x, b, y, f))
        elif ch == 'af':   # x=a, y=f
            for d in solve_g(gx-gy, l):
                for b in solve_g(gx-2*gy, l): sols.append((x, b, d, y))
        elif ch == 'bd':   # x=b, y=d
            for f in solve_g(gy-gx, l):
                for a in solve_g(2*gy-gx, l): sols.append((a, x, y, f))
        elif ch == 'bf':   # x=b, y=f
            for d in solve_g(gx+gy, l):
                for a in solve_g(gx+2*gy, l): sols.append((a, x, d, y))
        for s in sols:
            t = tuple(red_cls(c, l) for c in s)
            if t not in img: img[t] = [str(c) for c in s][:4] and ch
    return img

def is_sq_rat(q, l):
    q = Fr(q)
    if q == 0: return False
    num, den = q.numerator, q.denominator
    v = 0
    while num % l == 0: num //= l; v += 1
    while den % l == 0: den //= l; v -= 1
    if v % 2: return False
    u = num * den   # same class as num/den
    if l == 2: return u % 8 == 1
    return pow(u % l, (l-1)//2, l) == 1

def rand_rat(l, vmin=-4, vmax=4, H=10**6):
    v = random.randint(vmin, vmax)
    n = random.randint(-H, H)
    while n == 0 or n % l == 0: n = random.randint(-H, H)
    d = random.randint(1, 1000)
    while d % l == 0: d = random.randint(1, 1000)
    return Fr(n, d) * Fr(l)**v

def lucas_image(l, N=200000, seed=1):
    random.seed(seed); img = {}; hits = 0
    for _ in range(N):
        a, b = rand_rat(l), rand_rat(l)
        vals = [1+a, 1-a, 1+b, 1-b, 1+a+b, 1-a-b, 1+a-b, 1-a+b]
        if not all(is_sq_rat(x, l) for x in vals): continue
        hits += 1
        z1, z9, z3, z7, z8, z2, z6, z4 = [pari.sqrt(pari(x.numerator)/pari(x.denominator) + pari(f"O({l}^{PREC})")) for x in vals]
        ts = []
        for (x, y) in ((z2, z8), (z4, z6), (z9, z1), (z7, z3)):
            c = 2 + x + y
            if c == 0: c = 2 - x + y
            ts.append(red_cls(c, l))
        t = tuple(ts)
        img.setdefault(t, (str(a), str(b)))
    return img, hits

if __name__ == '__main__':
    ls = [int(x) for x in sys.argv[1].split(',')]
    out = {}
    for l in ls:
        if l == 2 or l % 4 == 3:
            img, hits = lucas_image(l, N=int(sys.argv[2]) if len(sys.argv) > 2 else 200000)
            print(l, 'lucas hits', hits, 'tuples', len(img), sorted(img)[:20], flush=True)
        else:
            img = split_image(l, N=int(sys.argv[3]) if len(sys.argv) > 3 else 4000)
            print(l, 'split tuples', len(img), flush=True)
        out[l] = [list(map(list, t)) for t in img]
    json.dump(out, open(f'img_{sys.argv[1].replace(",", "_")[:40]}.json', 'w'))
