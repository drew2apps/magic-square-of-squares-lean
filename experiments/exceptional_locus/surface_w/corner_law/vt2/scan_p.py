# Written with Claude (an AI model). Tier D. For primes p = 1 mod 8 with (2/p)_4 = 1: the level-2 image at p on V^(T),
# T = (p,1,1,1): which classes u_d*u_b, u_e*u_b, u_d*u_e occur (Q_p*/squares), against p mod 16 and (2/p)_8.
import sys
sys.path.insert(0, '.')
from img_p import run
from sympy import primerange
def mul(x, y):
    v = (('p' in x) + ('p' in y)) % 2; e = (('e' in x) + ('e' in y)) % 2
    return ('p' if v else '') + ('e' if e else '') or '1'
rows = []
for p in primerange(17, int(sys.argv[1])):
    if p % 8 != 1 or pow(2, (p-1)//4, p) != 1: continue
    img, n, bad, notT, _ = run(p, int(sys.argv[2]), seed=p)
    o8 = 1 if pow(2, (p-1)//8, p) == 1 else -1
    db = sorted(set(mul(t[2], t[1]) for t in img)); eb = sorted(set(mul(t[3], t[1]) for t in img)); de = sorted(set(mul(t[2], t[3]) for t in img))
    ua = sorted(set(t[0] for t in img)); ub = sorted(set(t[1] for t in img))
    fam = all(pow(p % q, (q-1)//2, q) == 1 for q in (7, 23, 31, 47))
    print(f'p={p:6d} p%16={p%16:2d} (2/p)_8={o8:2d} family={fam!s:5} pts={n:4d} fail={bad} tuples={len(img):2d} u_a:{ua} u_b:{ub} u_d*u_b:{db} u_e*u_b:{eb} u_d*u_e:{de}', flush=True)
