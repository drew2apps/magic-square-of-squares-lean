# Separate AI review (Claude) r2: controls for r2_pari.py.
# (1) E08 (ellfromeqn) isomorphic over Q to L = x(x-A)(x-B), and ELU to L^(-1), E' to D^(2ab) (c4,c6 scaling test);
# (2) meaning of ellrank's 2+R+s checked against #ell2cover and on congruent-number curves;
# (3) negative controls: mutated rules / factors must be caught.
import sys, math, random
sys.path.insert(0, '/home/claude/scratch_r2/mine')
import r2_pari as R
pari = R.pari

def isomorphic(E1, E2):
    c41, c61, c42, c62 = E1[9], E1[10], E2[9], E2[10]
    if c41 == 0 or c42 == 0: return None
    u2 = (c62 * c41) / (c61 * c42)
    return bool(pari.issquare(u2)) and u2**2 == c42 / c41

def main():
    rnd = random.Random(7)
    rats = list(R.ratios_exhaustive(40)) + list(R.ratios_random(300, 10**6, 11))
    iso = [0, 0, 0]; tot = 0; tot_ep = 0
    for (m, n) in rats:
        a, b = m*m - n*n, m*m + n*n; A, B = a*a, b*b
        E08 = pari(f'E08({m},{n})'); L = pari.ellinit([0, -(A + B), 0, A*B, 0])
        Lm = pari.ellinit([0, (A + B), 0, A*B, 0])  # L^(-1): x(x+A)(x+B)
        ELU = pari(f'ELU({m},{n})')
        tot += 1
        iso[0] += isomorphic(E08, L); iso[1] += isomorphic(ELU, Lm)
        d = 2*a*b  # D^(d): x(x + d m^2)(x - d n^2)
        e1, e2 = -d*m*m, d*n*n
        Dd = pari.ellinit([0, -(e1 + e2), 0, e1*e2, 0])
        iso[2] += isomorphic(pari(f'Ep({m},{n})'), Dd); tot_ep += 1
    print(f'(1) isomorphism over Q by c4/c6 scaling: E08~L {iso[0]}/{tot}, ELU~L^(-1) {iso[1]}/{tot}, Ep~D^(2ab) {iso[2]}/{tot_ep}')
    # control: E08 is NOT isomorphic to L^(-1) in general
    nonisom = sum(1 for (m, n) in rats[:200] if not isomorphic(pari(f'E08({m},{n})'), pari.ellinit([0, (m*m-n*n)**2 + (m*m+n*n)**2, 0, (m*m-n*n)**2*(m*m+n*n)**2, 0])))
    print(f'    control: E08 not ~ L^(-1) on {nonisom}/200 (isomorphism test discriminates)')
    # (2) ellrank vs ell2cover
    agree = 0; tot2 = 0; ex = []
    for (m, n) in list(R.ratios_exhaustive(30))[:150]:
        E = pari(f'E08({m},{n})')
        r = pari.ellrank(E); c = pari.ell2cover(E)
        tot2 += 1
        if 2 + int(r[1]) + int(r[2]) == len(c): agree += 1
        else: ex.append((m, n, list(map(int, r[:3])), len(c)))
    print(f'(2) 2+R+s == #ell2cover on {agree}/{tot2}; disagreements (m,n,[r,R,s],#covers): {ex[:10]}')
    known = {1: 2, 2: 2, 3: 2, 5: 3, 6: 3, 7: 3, 34: 4}
    out = []
    for N, d in known.items():
        E = pari.ellinit([0, 0, 0, -N*N, 0]); r = pari.ellrank(E)
        out.append((N, 2 + int(r[1]) + int(r[2]), d))
    print('    congruent-number curves y^2=x^3-N^2x, (N, PARI 2+R+s, classical value, from memory):', out)
    # (3) negative controls on the Selmer rule: drop the 4th equation / drop gamma'
    orig = R.sel_rule
    def mut1(m, n):  # pretend eps=0 always
        mn = m*n
        if mn % 4 == 0:
            # rule as if v2(mn)=1: no gamma', no 4th equation
            return orig(m, n) - 1 + 0  # crude: removes gamma' unknown; caught if wrong
        return orig(m, n)
    bad = 0; tt = 0
    for (m, n) in list(R.ratios_exhaustive(40)):
        E = pari(f'E08({m},{n})'); r = pari.ellrank(E); pd = 2 + int(r[1]) + int(r[2])
        tt += 1; bad += (mut1(m, n) != pd)
    print(f'(3a) mutated Selmer rule (one unknown fewer when 4|mn): caught on {bad}/{tt}')
    # (3b) negative control on root numbers: flip E08's w2
    bad = 0; tt = 0
    for (m, n) in list(R.ratios_random(300, 10**6, 13)):
        w = R.local_claims(m, n)['E08']; w[2] = -w[2]
        tt += 1; bad += (int(pari.ellrootno(pari(f'E08({m},{n})'))) != R.global_claim(w))
    print(f'(3b) E08 with w2 flipped: caught on {bad}/{tt}')
    bad = 0; tt = 0
    for (m, n) in list(R.ratios_random(300, 10**6, 14)):
        w = R.local_claims(m, n)['ELU']
        for p in list(w):
            if p > 2 and (m*n) % p == 0: w[p] = -1   # wrong: forget the (-1/p)
        tt += 1; bad += (int(pari.ellrootno(pari(f'ELU({m},{n})'))) != R.global_claim(w))
    print(f'(3c) ELU with w_p=-1 at odd p|mn (no (-1/p)): caught on {bad}/{tt}')

main()
