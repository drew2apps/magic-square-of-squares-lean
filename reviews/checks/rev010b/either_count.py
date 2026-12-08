# Written with Claude (an AI model). rev010_B: item (b): fibres closed by Corollary F ("both" F^(+-d) rank 0) versus
# the X8-R3 form ("either" rank 0), K_B from my own criterion code (corF_check.KB), primitive tau with r <= R.
import sys, math
sys.path.insert(0, '.')
import corF_check as C
pari = C.pari
R = int(sys.argv[1])
tot = both = either = 0
cache = {}
def rk0(dd, a, b):
    key = (dd, a, b)
    if key not in cache:
        E = pari.ellinit([0, dd*(a*a - b*b), 0, -dd*dd*a*a*b*b, 0])
        cache[key] = int(pari.ellrank(E)[1]) == 0 and int(pari.elltors(E)[0]) == 4
    return cache[key]
for r in range(2, R + 1):
    for s in range(1, r):
        if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        K, a, b = C.KB(r, s); tot += 1
        okb = all(rk0(d, a, b) and rk0(-d, a, b) for d in K)
        oke = all((rk0(d, a, b) or rk0(-d, a, b)) if d == 1 else (rk0(d, a, b) and rk0(-d, a, b)) for d in K)
        both += okb; either += oke
print('r <=', R, 'fibres', tot, '| closed with BOTH twists rank 0 (Corollary F):', both, '| with EITHER (X8 R3 form):', either)
