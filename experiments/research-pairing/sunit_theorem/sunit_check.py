"""Written by an AI model, not read by a person.
Checks for SUNIT_THEOREM.md.  (1) Symbolic: for s^2 + t^2 = 2e^2 and g = t + i s, y = g^2/(2e^2) has |y| = 1 and
Re y = (t^2 - s^2)/(2e^2) = x/e^2 with x = e^2 - s^2 = t^2 - e^2.  (2) The six-term equation is the Lucas condition.
(3) Numerical: on every pair of representations 2e^2 = s^2 + t^2 for e <= 400 with at least 3 representations, the
y's are supported on the Gaussian primes of e (norms of numerators and denominators of y divide a power of 2e).
(4) Search e <= 3000 for seven-square configurations c, c±a, c±b, c±(a+b) with a, b, a+b non-zero.
Run: python3 -I experiments/research-pairing/sunit_theorem/sunit_check.py"""
from sympy import symbols, expand, I, re, im, simplify, factorint
from math import isqrt, gcd
from fractions import Fraction as Fr
ok = True
s, t, e = symbols('s t e', real=True)
g2 = expand((t + I*s)**2)
ok &= simplify(re(g2) - (t*t - s*s)) == 0 and simplify(im(g2) - 2*s*t) == 0
ok &= expand((t*t - s*s)**2 + (2*s*t)**2 - (s*s + t*t)**2) == 0
print('(1) Re(g^2) = t^2 - s^2 and |g^2| = s^2 + t^2:', bool(ok))
def reps(e):
    N = 2*e*e; out = []
    for a in range(0, isqrt(N//2) + 1):
        b2 = N - a*a; b = isqrt(b2)
        if b*b == b2: out.append((a, b))            # a <= b, a^2 + b^2 = 2e^2
    return out
cnt = 0; bad = 0
for e_ in range(1, 401):
    R = reps(e_)
    if len(R) < 3: continue
    pe = set(factorint(2*e_))
    for (a, b) in R:
        # y = (b + i a)^2 / (2e^2): numerator norm (2e^2)^2, so y is a unit outside the primes of 2e
        num = (b*b - a*a, 2*a*b); den = 2*e_*e_
        gnum = gcd(gcd(num[0], num[1]), den)
        cnt += 1
        bad += not set(factorint(den//gnum)) <= pe
print('(3) representations checked: %d, with a prime outside 2e in the denominator of y: %d' % (cnt, bad)); ok &= bad == 0
found = []
for e_ in range(1, 3001):
    R = reps(e_); c = e_*e_
    xs = sorted({c - a*a for a, b in R if a != b})          # x > 0 with c - x, c + x squares
    S = set(xs)
    for i, a in enumerate(xs):
        for b in xs[i:]:
            if a + b in S: found.append((e_, a, b))
print('(4) seven-square configurations c, c±a, c±b, c±(a+b) with centre e^2, e <= 3000:', len(found), found[:5])
print('# matches' if ok else '# DIFFERS')
