# Written with Claude (an AI model). Tier D. 2-adic solubility of the descent curve D = {sigma : Z1(sigma), Z2(sigma)
# squares in Q_2(i)} (sigma primitive in Z_2^2). Square test in Q_2(i): v = v_pi(z) (pi = 1+i) even and
# z / (2i)^(v/2) congruent to a unit square mod 16 (1 + 16 Z_2[i] consists of squares). sigma runs over P^1(Z/2^K);
# a residue class is decided when v_pi(Z_j) + 8 <= 2K for both j. Reports 'points', 'NO POINTS' or 'undecided'.
import sys
K = 12; M = 2**K
def gmul(x, y, m): return ((x[0]*y[0] - x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0]) % m)
US16 = set()
for a in range(16):
    for b in range(16):
        if (a + b) % 2 == 1: US16.add(gmul((a, b), (a, b), 16))
def vpi(z, m):
    x, y = z[0] % m, z[1] % m
    k = 0
    while (x, y) != (0, 0) and k < 2*K:
        if (x + y) % 2: return k, (x, y)
        # divide by (1+i): (x+iy)/(1+i) = ((x+y) + i(y-x))/2
        x, y = ((x + y)//2) % m, ((y - x)//2) % m
        k += 1
    return None, None
def unit_part(z, k):
    # z / (2i)^(k/2) = z * (-i/2)^(k/2): divide by 2 and multiply by -i, k/2 times (exact for integer z)
    x, y = z
    for _ in range(k // 2):
        x, y = y // 2, -x // 2       # (x + iy) * (-i) / 2 = (y - i x)/2
    return (x % 16, y % 16)
def classify(s1, s2, u, v):
    # exact integer arithmetic for the representative (u, v); decided if valuations small
    sg2 = (u*u - v*v, 2*u*v); sb2 = (u*u - v*v, -2*u*v)
    Z1 = (s1*sg2[0] + s2*sb2[0], s1*sg2[1] + s2*sb2[1]); Z2 = (s1*sg2[0] - s2*sb2[0], s1*sg2[1] - s2*sb2[1])
    out = []
    for Z in (Z1, Z2):
        if Z == (0, 0): return 'undecided'
        x, y = Z; k = 0
        while (x + y) % 2 == 0:
            x, y = (x + y)//2, (y - x)//2; k += 1
        if k + 8 > 2*K: return 'undecided'
        if k % 2: return False
        # unit part: Z/(1+i)^k = (x + iy); for even k, (1+i)^k = (2i)^(k/2) so Z/(2i)^(k/2) = (x+iy)
        if (x % 16, y % 16) not in US16: return False
    return True
def D2adic(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    und = False
    for u in range(M):
        c = classify(s1, s2, u, 1)
        if c is True: return 'points'
        if c == 'undecided': und = True
    for v in range(0, M, 2):
        c = classify(s1, s2, 1, v)
        if c is True: return 'points'
        if c == 'undecided': und = True
    return 'undecided' if und else 'NO POINTS'
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        r, s = map(int, arg.split(','))
        print(arg, D2adic(r, s), flush=True)
