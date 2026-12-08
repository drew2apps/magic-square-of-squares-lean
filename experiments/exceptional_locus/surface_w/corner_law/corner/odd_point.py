# Written with Claude (an AI model). Explicit p-adic magic squares of squares in the odd pattern (Lemma L1) and the
# classes of all four circles (Lemma L2: t_d = t_e = lambda * (the one of t_a, t_b with larger |valuation|),
# lambda = class of sqrt(2) in Q_p*, i.e. the quartic character of 2 mod p).
import sys, random
import cypari2
pari = cypari2.Pari()
PREC = 60

def cls(x, p):
    v = int(pari.valuation(x, p)); u = x / pari(p)**v
    chi = int(pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), p))), p))
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def build(p, a1, b1):
    """e = 1; alpha'/e -> (a1, 1/a1), beta'/e -> (b1, 1/b1). Return the nine roots (z5 = 1) or None."""
    O = pari(f"O({p}^{PREC})")
    iota = pari.sqrt(-1 + O)
    def circ(x):  # pi-component x -> eta = X + iY with X = (x+1/x)/2, Y = (x-1/x)/(2 iota)
        return (x + 1/x)/2, (x - 1/x)/(2*iota)
    Xa, Ya = circ(a1); Xb, Yb = circ(b1)
    z2, z8 = Xa - Ya, Xa + Ya; z4, z6 = Xb - Yb, Xb + Yb
    a = ((z8**2 - z2**2) + (z6**2 - z4**2))/4; b = ((z8**2 - z2**2) - (z6**2 - z4**2))/4
    vals = [1 + a, 1 - a, 1 + b, 1 - b]
    if not all(pari.issquare(v) for v in vals): return None
    z1, z9, z3, z7 = [pari.sqrt(v) for v in vals]
    return (z1, z2, z3, z4, 1 + O, z6, z7, z8, z9)

def tuple_cls(z, p):
    z1, z2, z3, z4, z5, z6, z7, z8, z9 = z
    out = []
    for (x, y) in ((z2, z8), (z4, z6), (z9, z1), (z7, z3)):
        c = 2 + x + y
        if c == 0: c = 2 - x + y
        out.append(cls(c, p))
    return out

def magic_ok(z, p):
    sq = [w**2 for w in z]
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return all((sum(sq[i] for i in L) - 3) == 0 or pari.valuation(sum(sq[i] for i in L) - 3, p) >= PREC - 15 for L in lines)

def lam(p):
    return 1 if pow(2, (p-1)//4, p) == 1 else -1

if __name__ == '__main__':
    random.seed(11)
    for p in [int(x) for x in sys.argv[1].split(',')]:
        L = lam(p); bad = 0; n = 0; seen = set()
        for _ in range(int(sys.argv[2])):
            va = random.randint(-3, 3); vb = random.randint(-3, 3)
            if (va - vb) % 2 == 0: continue
            ua = random.randint(1, p**8); ub = random.randint(1, p**8)
            if ua % p == 0 or ub % p == 0: continue
            O = pari(f"O({p}^{PREC})")
            a1 = pari(p)**va * (ua + O); b1 = pari(p)**vb * (ub + O)
            z = build(p, a1, b1)
            if z is None: bad += 1; continue
            if not magic_ok(z, p): bad += 1; continue
            t = tuple_cls(z, p); n += 1
            ca, cb = cls(a1, p), cls(b1, p)
            big = ca if abs(va) > abs(vb) else cb
            def mul(c, l):  # multiply class c by lambda
                if l == 1: return c
                if 'e' in c: c2 = c.replace('e', ''); return c2 or '1'
                return (c if c != '1' else '') + 'e'
            pred = [ca, cb, mul(big, L), mul(big, L)]
            if t != pred: bad += 1
            seen.add(','.join(t))
        print(f'p={p} (p mod 8 = {p%8}, lambda={L}): odd-pattern points {n}, failures (not a point / magic / L2 prediction): {bad}; tuples {len(seen)}')
        if '--show' in sys.argv: print('   ', ' '.join(sorted(seen)))
