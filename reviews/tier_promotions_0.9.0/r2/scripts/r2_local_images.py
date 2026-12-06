# Separate AI review (Claude) r2: own check of the local images of Lemmas 2-8 (E08 selmer PROOF.md).
# For L: y^2 = x(x-A)(x-B), sample rational x close to the roots / of negative valuation, keep those with
# f(x) a nonzero square in Q_v, and compare the generated image group with the lemma's set (containment + size).
import math, random
from fractions import Fraction as Fr

def vp(x, p):
    if x == 0: return 10**9
    x = Fr(x); k = 0; a, b = x.numerator, x.denominator
    while a % p == 0: a //= p; k += 1
    while b % p == 0: b //= p; k -= 1
    return k

def unit(x, p):
    x = Fr(x); k = vp(x, p); return x / Fr(p)**k

def cls(x, p):
    """class of x in Q_p*/Q_p*^2 as a hashable tuple (v mod 2, unit invariant)."""
    k = vp(x, p); u = unit(x, p)
    if p == 2:
        r = (u.numerator * pow(u.denominator, -1, 8)) % 8
        return (k % 2, r)
    r = (u.numerator * pow(u.denominator, -1, p)) % p
    return (k % 2, 1 if pow(r, (p - 1) // 2, p) == 1 else -1)

def mul(c1, c2, p):
    if p == 2: return ((c1[0] + c2[0]) % 2, (c1[1] * c2[1]) % 8)
    return ((c1[0] + c2[0]) % 2, c1[1] * c2[1])

def is_sq(x, p):
    if x == 0: return False
    c = cls(x, p)
    return c == ((0, 1) if p == 2 else (0, 1))

def leg(a, p): return 1 if pow(a % p, (p - 1) // 2, p) == 1 else -1

def claimed(m, n, p):
    """predicate on (c1, c2) (classes of d1, d2) and expected group size"""
    a, b, mn = m*m - n*n, m*m + n*n, m*n
    one = (0, 1)
    if p == 2:
        if vp(mn, 2) == 1: return (lambda c1, c2: c1[0] == 0 and c1[1] in (1, 5) and c2[0] == 0), 8, 'Lemma 7(i)'
        return (lambda c1, c2: c1 == one), 8, 'Lemma 7(ii)'
    if mn % p == 0: return (lambda c1, c2: c1 == one), 4, 'Lemma 3'
    if b % p == 0: return (lambda c1, c2: c2 == one), 4, 'Lemma 4'
    if a % p == 0:
        if p % 4 == 1: return (lambda c1, c2: c1 == c2), 4, 'Lemma 5'
        return (lambda c1, c2: c1[0] == 0 and c2[0] == 0), 4, 'Lemma 6'
    return (lambda c1, c2: c1[0] == 0 and c2[0] == 0), 4, 'Lemma 8'

def image_group(m, n, p, rnd, tries=4000):
    a, b = m*m - n*n, m*m + n*n; A, B = a*a, b*b
    f = lambda x: x * (x - A) * (x - B)
    tors = [((A*B), -A), (A, A*(A - B)), (B*(B - A), B)]  # (0,0),(A,0),(B,0)
    imgs = set()
    for d1, d2 in tors: imgs.add((cls(d1, p), cls(d2, p)))
    span = 0
    for _ in range(tries):
        r = rnd.choice([0, A, B, None])
        j = rnd.randrange(0, 2 * max(vp(A, p), vp(B, p), vp(B - A, p)) + 8)
        u = rnd.randrange(1, 10**6)
        if r is None:
            x = Fr(u, p**rnd.randrange(1, 6))
        else:
            x = r + Fr(p)**j * u * rnd.choice([1, -1])
        y2 = f(x)
        if y2 != 0 and is_sq(y2, p):
            imgs.add((cls(x, p), cls(x - A, p)))
    # close under multiplication
    grp = {((0, 1), (0, 1))}
    changed = True
    while changed:
        changed = False
        for g in list(grp):
            for h in imgs:
                k = (mul(g[0], h[0], p), mul(g[1], h[1], p))
                if k not in grp: grp.add(k); changed = True
    return grp

def main():
    rnd = random.Random(2026)
    rats = []
    for m in range(2, 160):
        for n in range(1, m):
            if math.gcd(m, n) == 1 and (m - n) % 2: rats.append((m, n))
    rnd.shuffle(rats); rats = rats[:700]
    stats = {}; bad = 0; low = 0
    for (m, n) in rats:
        a, b, mn = m*m - n*n, m*m + n*n, m*n
        ps = {2}
        for x in (abs(a), b, abs(mn)):
            d = 3
            while d * d <= x:
                while x % d == 0: ps.add(d); x //= d
                d += 2
            if x > 1 and x % 2: ps.add(x)
        ps.add(next(q for q in (5, 7, 11, 13, 17, 19, 23, 29, 31) if (a*b*mn) % q))  # one good prime
        for p in ps:
            pred, size, name = claimed(m, n, p)
            grp = image_group(m, n, p, rnd)
            key = name + (' p=3' if p == 3 else '') + (' v_p(a)>=2' if p > 2 and a % (p*p) == 0 else '')
            st = stats.setdefault(key, [0, 0, 0])
            st[0] += 1
            okc = all(pred(c1, c2) for c1, c2 in grp)
            if not okc: bad += 1; st[1] += 1; print('NOT CONTAINED', m, n, p, name)
            if len(grp) != size: low += 1; st[2] += 1
    for k in sorted(stats): print(f'{k:28s} places {stats[k][0]:5d}  image not in lemma set {stats[k][1]}  sampled image smaller than |E/2E| {stats[k][2]}')
    print(f'total: containment failures {bad}; places where sampling did not reach the full size {low}')

main()
