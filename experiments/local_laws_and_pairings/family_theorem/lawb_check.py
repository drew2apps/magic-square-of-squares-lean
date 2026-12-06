"""Written by an AI model, not read by a person.

Law (b) for the ghost class (1, 2mn, 2mn) on E_08: y^2 = x(x - A^2)(x - C^2), A = m^2-n^2, B = 2mn, C = m^2+n^2,
checked with the repository's general engine (explore3/sel.py local images; not the closed formula).

 1. 2-adic lemma (LAW_B_AND_FAMILY.md, Lemma 3): for mn = 2 (mod 4) the image of E_08(Q_2) in (Q_2^*/squares)^2
    (components at e_r = 0 and e_m = A^2) is exactly {(a, b): a in {1,5}, b in {1,3,5,7}} (8 classes), and the three
    explicit points x = 0, x = A^2 + 16c (c = 20 + w^2 mod 32, w = mn/2), x = A^2 + 4 have the classes (1,-1), (1,5), (5,1).
 2. Law (b) on distinct random coprime ratios (C not a square): (1, 2mn, 2mn) is in Sel^2(E_08) exactly when m, n have
    opposite parity and no prime = 5 (mod 8) divides m^2 - n^2.  Membership is tested at every prime of 2ABC with the
    engine's local images (random p-adic points, dimension checked) and at the real place.
 3. For mn = 2 (mod 4): m^2+n^2 = 5 (mod 8), and the set S' of note2 (isogeny_part.Sprime) has no even element.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/family_theorem/lawb_check.py [N]"""
import sys, random, collections, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
RP = HERE.parent
sys.path.insert(0, str(RP / 'explore3')); sys.path.insert(0, str(RP / 'note2'))
KEEP = list(sys.path)
import cassels as CA
import sel as SE
sys.path[:] = KEEP                 # the engine's two files each add a folder of their authors to sys.path; dropped here
from isogeny_part import Sprime
from sympy import factorint

def sqf(x): return math.prod(q for q, e in factorint(abs(x)).items() if e % 2)
def span(basis):
    s = {0}
    for b in basis: s |= {x ^ b for x in s}
    return s
ok = True
# ---- 1
want = {SE.cls2(a, b, 2) for a in (1, 5) for b in (1, 3, 5, 7)}
n1 = bad1 = 0; rng = random.Random(5)
for m in range(2, 61):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or (m * n) % 4 != 2: continue
        A, C = m*m - n*n, m*m + n*n; e = (0, A*A, C*C); w = m*n//2
        img = span(SE.local_image(e, 2, rng))
        c = (20 + w*w) % 32
        pts = [(A*A + 16*c, SE.cls2(1, 5, 2)), (A*A + 4, SE.cls2(5, 1, 2))]
        good = (img == want) and SE.cls2(e[1]*e[2], -e[1], 2) == SE.cls2(1, -1, 2)
        for x, cl in pts:
            f = [x - e[i] for i in range(3)]
            good &= CA.issq_int(f[0]*f[1]*f[2], 2) and SE.cls2(f[0], f[1], 2) == cl
        n1 += 1; bad1 += not good
print('1. mn = 2 (mod 4), all coprime m <= 60: %d ratios; 2-adic image = {(a,b): a in {1,5}, b odd} and the three explicit points have the stated classes: %d of %d' % (n1, n1 - bad1, n1))
ok &= bad1 == 0
# ---- 2
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
rng = random.Random(2711); seen = set(); cnt = collections.Counter(); wrong = 0
while len(seen) < N:
    m = rng.randrange(2, 3000); n = rng.randrange(1, m)
    if math.gcd(m, n) != 1 or (m, n) in seen: continue
    A, B, C = m*m - n*n, 2*m*n, m*m + n*n
    if math.isqrt(C)**2 == C: continue
    seen.add((m, n)); e = (0, A*A, C*C); beta = sqf(B); r2 = random.Random(m*100003 + n)
    ins = True
    for p in sorted({2} | set(factorint(A)) | set(factorint(B)) | set(factorint(C))):
        if not SE.inspan(SE.local_image(e, p, r2), SE.cls2(1, beta, p)): ins = False; break
    typ = 'both odd' if (m*n) % 2 else ('4 | mn' if (m*n) % 4 == 0 else 'mn = 2 mod 4')
    five = any(q % 8 == 5 for q in factorint(A))
    rule = (typ != 'both odd') and not five
    cnt[(typ, 'prime 5 mod 8 | m^2-n^2' if five else 'no prime 5 mod 8 | m^2-n^2', 'in Sel^2' if ins else 'not in Sel^2')] += 1
    wrong += (ins != rule)
print('2. law (b), %d distinct random coprime ratios m < 3000 (seed 2711), C not a square: rule agrees on %d of %d' % (N, N - wrong, N))
for k, v in sorted(cnt.items()): print('     %-14s %-30s %-13s %d' % (k + (v,)))
ok &= wrong == 0
# ---- 3
n3 = bad3 = 0
for m in range(2, 201):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or (m * n) % 4 != 2: continue
        A, C = m*m - n*n, m*m + n*n
        n3 += 1; bad3 += (C % 8 != 5) or any(b % 2 == 0 for b in Sprime(A, C))
print('3. mn = 2 (mod 4), all coprime m <= 200: %d ratios; C = 5 (mod 8) and note2\'s S\' has no even element: %d of %d' % (n3, n3 - bad3, n3))
ok &= bad3 == 0
print('# matches' if ok else '# DIFFERS')
