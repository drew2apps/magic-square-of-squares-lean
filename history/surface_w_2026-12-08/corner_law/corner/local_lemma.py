# Written with Claude (an AI model). Lemma L1 checks.
# L1: p = 1 mod 4 split, alpha', beta' in Q_p(i) with N = e^2 and v_pi(alpha') - v_pi(beta') odd. Then each corner
#     e^2 +- a, e^2 +- b is nonzero and = 2 mod Q_p*^2  (a = (Im alpha'^2 + Im beta'^2)/2, b = (Im alpha'^2 - Im beta'^2)/2).
# (A) exact: all pairs of Gaussian integers of norm e^2 for several e, every split p | e.
# (B) p-adic (PARI): random a1, b1 in Q_p* (pi-components of alpha'/e, beta'/e), all valuation patterns, and
#     the classes of the four corners for each pattern (odd and even).
import random, itertools
from math import isqrt
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari()

def vp(n, p):
    if n == 0: return 10**9
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def cls_p(n, p):
    """class of the nonzero rational n in Q_p*/Q_p*^2 (p odd): (v mod 2, legendre of unit part)"""
    n = Fr(n); v = vp(n.numerator, p) - vp(n.denominator, p)
    u = n / Fr(p)**v
    uu = (u.numerator * pow(u.denominator, -1, p)) % p
    return (v % 2, pow(uu, (p-1)//2, p) == 1)
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def ggcd(a, b):
    while b != (0, 0):
        N = b[0]**2+b[1]**2; num = gmul(a, (b[0], -b[1]))
        q = (round(Fr(num[0], N)), round(Fr(num[1], N))); qb = gmul(q, b)
        a, b = b, (a[0]-qb[0], a[1]-qb[1])
    return a
def vpi(A, pi):
    k = 0; N = pi[0]**2+pi[1]**2
    while A != (0, 0):
        num = gmul(A, (pi[0], -pi[1]))
        if num[0] % N or num[1] % N: break
        A = (num[0]//N, num[1]//N); k += 1
    return k
def split_pi(p):
    x = next(x for x in range(2, p) if (x*x+1) % p == 0)
    return ggcd((p, 0), (x, 1))

# (A)
stats = {}
for e in [65, 85, 145, 185, 205, 221, 255, 377, 425, 493, 697, 1105, 1445, 2465, 3485, 4505]:
    reps = [(x, y) for x in range(-e, e+1) for y in [isqrt(e*e-x*x)] if x*x+y*y == e*e]
    reps += [(x, -y) for (x, y) in reps if y != 0]
    ps = [p for p in range(5, e+1, 4) if e % p == 0 and all(p % q for q in range(2, isqrt(p)+1))]
    for p in ps:
        pi = split_pi(p)
        for A in reps:
            for B in reps:
                if (vpi(A, pi) - vpi(B, pi)) % 2 == 0: continue
                I1 = 2*A[0]*A[1]; I2 = 2*B[0]*B[1]          # Im alpha'^2, Im beta'^2
                for c in (2*e*e + I1 + I2, 2*e*e - I1 - I2, 2*e*e + I1 - I2, 2*e*e - I1 + I2):   # = 2*corner
                    key = (p % 8, 'zero' if c == 0 else cls_p(c, p))
                    stats[key] = stats.get(key, 0) + 1
print('(A) exact, odd pattern, class of 2*corner at p (v mod 2, unit square?):', stats)

# (B) p-adic
def padic_cls(x, p):
    v = int(pari.valuation(x, p)); u = x / pari(p)**v
    return (v % 2, int(pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), p))), p)) == 1)
res = {}
random.seed(7)
for p in [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113, 137, 157, 193, 241]:
    prec = 30
    iota = pari.sqrt(pari(-1) + pari(f"O({p}^{prec})"))
    for _ in range(400):
        x = random.randint(-3, 3); y = random.randint(-3, 3)
        a1 = pari(p)**x * (random.randint(1, p-1) + p*random.randint(0, 10**6)) + pari(f"O({p}^{prec+x})")
        b1 = pari(p)**y * (random.randint(1, p-1) + p*random.randint(0, 10**6)) + pari(f"O({p}^{prec+y})")
        X = a1*b1; Y = a1/b1
        S = (X - 1/X)*(Y + 1/Y)/(4*iota); T = (X + 1/X)*(Y - 1/Y)/(4*iota)
        cs = []
        for c in (1+S, 1-S, 1+T, 1-T):
            if c == 0 or int(pari.valuation(c, p)) > prec//2: cs.append('?'); continue
            cs.append(padic_cls(c/2, p))      # class of corner/2: (0, True) means corner = 2 mod squares
        patt = 'odd' if (x-y) % 2 else ('even,vX=0' if x+y == 0 else ('even,vY=0' if x == y else 'even,both!=0'))
        allsq = all(c == (0, True) for c in cs) if '?' not in cs else None
        # all four corners squares?
        sq = []
        for c in (1+S, 1-S, 1+T, 1-T):
            sq.append(c != 0 and int(pari.valuation(c, p)) % 2 == 0 and padic_cls(c, p) == (0, True))
        k = (p % 8, patt)
        r = res.setdefault(k, [0, 0, 0])
        r[0] += 1; r[1] += (allsq is True); r[2] += all(sq)
print('(B) p-adic: (p mod 8, pattern): [samples, all four corners = 2 mod squares, all four corners squares]')
for k in sorted(res): print('  ', k, res[k])
